// Private to the existing F04 session translation unit.
struct A2Position {
    U stable, department, section, ordinal;
    uint32_t group, team;
    bool critical;
    const char *station, *id, *name, *rank, *minimum, *division, *department_name,
        *service, *position, *specialty, *regime, *shift, *watch_window, *team_ref,
        *supervisor, *target_profile, *rest, *source, *history;
};
#include "f04_ag02_generated.h"

constexpr U a2_nominal = std::size(a2_positions);
constexpr Field a2_person_id = static_cast<Field>(192);
constexpr U a2_day = 86400;
constexpr U a2_watch = 28800;

bool a2_world(const WorldState& world) {
    return val(world, 1, TEMPLATE) == F04_A2_PROFILE;
}

bool a2_daily_agenda(U start, U end) {
    return (start == 0 && end == 0) || (start < end && end <= a2_day);
}

U a2_identity(const WorldState& world, U identity) {
    for (U person : all(world, "person"))
        if (has(world, person, a2_person_id) && val(world, person, a2_person_id) == identity)
            return person;
    return 0;
}

void a2_initialize(Campaign& campaign, const ContentCatalog& catalog, const F04A2Config& config) {
    need(config.size == sizeof(config) && config.instance_id && config.configuration_id);
    need(std::strcmp(config.instance_id, F04_A2_INSTANCE_ID) == 0 &&
         std::strcmp(config.configuration_id, F04_A2_CONFIGURATION_ID) == 0, F04_SCOPE);
    need(config.operational_state == F04_A2_OPERATIONAL, F04_DENIED);
    need(!config.crew_count || config.crew_identity_ids);
    need(config.crew_count <= a2_nominal && config.temporary_passengers < 8192 &&
         config.maximum <= 8192, F04_CAPACITY);
    const U count = 1 + config.crew_count + config.temporary_passengers;
    need(count <= 8192 && (!config.maximum || count <= config.maximum), F04_CAPACITY);
    std::set<U> identities{F04_A2_GUINAN_ID};
    for (U index = 0; index < config.crew_count; ++index) {
        const U identity = config.crew_identity_ids[index];
        need(identity && identity <= FOREVER && identities.insert(identity).second, F04_SCOPE);
    }

    campaign.random = RandomStreams{config.seed};
    need(make(campaign, catalog, "class_galaxy") == 1, F04_INTERNAL);
    set(campaign, 1, SCHEMA, 3);
    set(campaign, 1, PATTERN, 3);
    set(campaign, 1, ALERT, 1);
    set(campaign, 1, SHIP_ID, F04_A2_SHIP_ID);
    set(campaign, 1, NOMINAL_CREW, a2_nominal);
    set(campaign, 1, NOMINAL_RESIDENTS, 1);
    set(campaign, 1, MAXIMUM, config.maximum);
    set(campaign, 1, INITIAL, count);
    set(campaign, 1, TEMPLATE, F04_A2_PROFILE);
    set(campaign, 1, EQUIPMENT, 0);
    set(campaign, 1, SEEDED, 1);
    set(campaign, 1, ALPHA_START, 0);
    set(campaign, 1, ALPHA_END, 0);

    need(make(campaign, catalog, "population") == 2, F04_INTERNAL);
    need(campaign.world.declare_population(EntityId{2}, count) == PopulationChange::applied, F04_INTERNAL);
    need(campaign.world.materialize_population(EntityId{2}, count, 8192).status ==
         MaterializationStatus::applied, F04_INTERNAL);
    const auto person_type = *DefinitionId::parse("trek.f04:person");
    for (U index = 0; index < count; ++index) {
        const U person = index + 3;
        const bool crew = index < config.crew_count;
        const bool guinan = index == config.crew_count;
        need(campaign.world.bind_definition(EntityId{person}, catalog, person_type) ==
             DefinitionBindingChange::applied, F04_INTERNAL);
        link(campaign, person, SHIP, 1);
        set(campaign, person, MEMBER, 1);
        set(campaign, person, CATEGORY, crew ? 1 : guinan ? 2 : 3);
        set(campaign, person, RANK, 0);
        set(campaign, person, DEPT, 0);
        set(campaign, person, QUAL, 0);
        set(campaign, person, UNTIL, 0);
        if (crew) set(campaign, person, a2_person_id, config.crew_identity_ids[index]);
        if (guinan) {
            set(campaign, person, a2_person_id, F04_A2_GUINAN_ID);
            set(campaign, person, AGENDA_START, 0);
            set(campaign, person, AGENDA_END, 0);
        }
        action(campaign, person, PlaceEntityAction{EntityId{person}, EntityId{1}});
    }

    std::map<U, U> departments, sections;
    for (const auto& spec : a2_positions) {
        auto [dept, new_dept] = departments.try_emplace(spec.department, 0);
        if (new_dept) {
            dept->second = make(campaign, catalog, "department");
            link(campaign, dept->second, SHIP, 1);
            set(campaign, dept->second, DEPT, spec.department);
        }
        auto [section, new_section] = sections.try_emplace(spec.section, 0);
        if (new_section) {
            section->second = make(campaign, catalog, "section");
            link(campaign, section->second, SHIP, 1);
            link(campaign, section->second, DEPARTMENT, dept->second);
            set(campaign, section->second, DEPT, spec.department);
            set(campaign, section->second, SECTION_KEY, spec.section);
        }
        const U slot = make(campaign, catalog, "slot");
        link(campaign, slot, SHIP, 1);
        link(campaign, slot, SECTION, section->second);
        set(campaign, slot, DEPT, spec.department);
        set(campaign, slot, STABLE_ID, spec.stable);
        set(campaign, slot, ORDINAL, spec.ordinal);
    }
}

bool a2_schema(const WorldState& world) {
    if (val(world, 1, SCHEMA) != 3 || !type(world, 1, "class_galaxy") ||
        val(world, 1, SHIP_ID) != F04_A2_SHIP_ID || val(world, 1, NOMINAL_CREW) != a2_nominal ||
        val(world, 1, NOMINAL_RESIDENTS) != 1 || val(world, 1, PATTERN) != 3 ||
        val(world, 1, SEEDED) != 1 || val(world, 1, EQUIPMENT) ||
        val(world, 1, ALPHA_START) || val(world, 1, ALPHA_END)) return false;

    std::set<U> people;
    U resident = 0;
    for (U person : all(world, "person")) {
        const U category = val(world, person, CATEGORY);
        const U identity = val(world, person, a2_person_id);
        if (!member(world, person) || world.container_of(EntityId{person}).container != EntityId{1} ||
            val(world, person, RANK) || val(world, person, DEPT) ||
            val(world, person, QUAL) || val(world, person, UNTIL)) return false;
        if (category == 3) {
            if (has(world, person, a2_person_id)) return false;
        } else if (!identity || !people.insert(identity).second) {
            return false;
        }
        if (category == 2) {
            if (resident || identity != F04_A2_GUINAN_ID ||
                !has(world, person, AGENDA_START) || !has(world, person, AGENDA_END) ||
                !a2_daily_agenda(val(world, person, AGENDA_START), val(world, person, AGENDA_END))) return false;
            resident = person;
        } else if (identity == F04_A2_GUINAN_ID || has(world, person, AGENDA_START) ||
                   has(world, person, AGENDA_END)) {
            return false;
        }
    }
    if (!resident || people.size() > a2_nominal + 1 ||
        all(world, "person").size() != val(world, 1, INITIAL)) return false;

    // Nominal posts carry no effective authority, appointment or duty.
    for (const char* kind : {"appointment", "activity", "delegation", "mandate", "order", "function", "task"})
        if (!all(world, kind).empty()) return false;
    const auto slots = all(world, "slot");
    if (slots.size() != a2_nominal ||
        all(world, "department").size() != a2_departments ||
        all(world, "section").size() != a2_sections) return false;
    std::map<U, U> departments, sections;
    // IDs are allocated in catalog order. Demand the original immutable
    // slot-to-position binding before admitting a restored world.
    for (size_t index = 0; index < slots.size(); ++index) {
        const U slot = slots[index], section = ref(world, slot, SECTION);
        const U department = ref(world, section, DEPARTMENT);
        const auto& spec = a2_positions[index];
        if (!type(world, section, "section") || !type(world, department, "department") ||
            val(world, slot, DEPT) != spec.department || val(world, slot, STABLE_ID) != spec.stable ||
            val(world, slot, ORDINAL) != spec.ordinal || val(world, section, SECTION_KEY) != spec.section ||
            val(world, section, DEPT) != spec.department || val(world, department, DEPT) != spec.department)
            return false;
        if (departments.try_emplace(spec.department, department).first->second != department ||
            sections.try_emplace(spec.section, section).first->second != section) return false;
    }
    return true;
}

U a2_critical_stations() {
    return std::count_if(std::begin(a2_positions), std::end(a2_positions),
        [](const A2Position& position) { return position.team == 1 && position.critical; });
}

std::span<const U> a2_compatible_organization_services(const WorldState& world) {
    // The existing station bitmask lacks OPS. A2 coverage is exposed using
    // the policy's station IDs instead of projecting it as an unrelated post.
    if (a2_world(world)) throw Denial{F04_REVIEW};
    return organization_services(world);
}

uint32_t a2_template_sections(F04SectionSpec* out, U capacity, U* count) {
    if (!count || (!out && capacity)) return F04_ARGUMENT;
    *count = a2_sections;
    if (capacity < *count) return F04_CAPACITY;
    std::map<U, F04SectionSpec> sections;
    for (const auto& spec : a2_positions) {
        auto [row, added] = sections.try_emplace(spec.section, F04SectionSpec{
            spec.section, spec.department, 0, 0, 0, 0, 0, spec.service, "", ""});
        ++row->second.total;
    }
    for (const auto& [id, row] : sections) *out++ = row;
    return F04_OK;
}
