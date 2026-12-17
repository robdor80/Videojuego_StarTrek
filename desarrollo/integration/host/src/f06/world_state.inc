// Included inside the HOST bridge namespace, only in the opt-in B11 test.
namespace f06 {
enum class ValueKind : U { integer = 1, real, boolean, text, unknown, absent,
                          empty_list, empty_object };
struct Property { unsigned field; ValueKind kind; U bits; };
struct Link { unsigned label, target; };
struct Record {
    const char* definition;
    int container, population;
    U people;
    unsigned property_begin, property_end, link_begin, link_end;
};
struct Change { U tick; unsigned record; Property value; };
using Vector = std::array<std::int64_t, 3>;
struct Checkpoint { U tick; unsigned ship; Vector position, delta; U interval; };
#include "f06_world_data.h"

constexpr U field_base = 0xE000;
constexpr U link_base = 1024;
constexpr U stamp_base = 0xDFF0;
constexpr U record_count = std::size(f06_data::records);

bool is_private(const WorldState& world, EntityId id) {
    const auto* definition = world.definition_of(id);
    return definition && definition->value().starts_with("trek.f04:b11_");
}

void catalog(std::vector<ContentDefinitionInput>& definitions) {
    std::set<std::string_view> names;
    for (const auto& row : f06_data::records)
        if (names.insert(row.definition).second)
            definitions.emplace_back(ResourceDefinition{
                *DefinitionId::parse(std::string("trek.f04:") + row.definition),
                *ResourceKind::parse("structural")});
}

U stamp(std::size_t index) {
    U value = 0;
    for (char digit : f06_data::fingerprint.substr(index * 12, 12))
        value = value * 16 + static_cast<U>(digit <= '9' ? digit - '0' : digit - 'a' + 10);
    return value;
}

U property_kind(unsigned field) { return (field_base + 2 * field) << 48; }

void append(std::vector<EntityRelation>& relations, EntityId id, const Property& property) {
    const U kind = property_kind(property.field);
    relations.push_back({id, RelationKind{kind | (property.bits & FOREVER)}, id});
    const U type_and_high_bits = (static_cast<U>(property.kind) << 16) | (property.bits >> 48);
    relations.push_back({id, RelationKind{(kind + (1ULL << 48)) | type_and_high_bits}, id});
}

std::vector<EntityRelation> expected(U base, unsigned index, U tick) {
    const auto& row = f06_data::records[index];
    const EntityId id{base + index};
    std::vector<EntityRelation> relations;
    relations.reserve(2 * (row.property_end - row.property_begin) + row.link_end - row.link_begin + 6);
    for (unsigned i = row.property_begin; i < row.property_end; ++i) {
        Property property = f06_data::properties[i];
        for (const auto& change : f06_data::changes) {
            if (change.tick > tick) break;
            if (change.record == index && change.value.field == property.field) property = change.value;
        }
        append(relations, id, property);
    }
    for (unsigned i = row.link_begin; i < row.link_end; ++i) {
        const auto& link = f06_data::relations[i];
        relations.push_back({id, RelationKind{link_base + link.label}, EntityId{base + link.target}});
    }
    if (index == 0)
        for (std::size_t i = 0; i < 6; ++i)
            relations.push_back({id, RelationKind{((stamp_base + i) << 48) | stamp(i)}, id});
    std::sort(relations.begin(), relations.end());
    return relations;
}

EntityId id_at(U base, int index) { return index < 0 ? EntityId{} : EntityId{base + static_cast<U>(index)}; }

bool schema(const Campaign& campaign, U original_people) {
    const auto& world = campaign.world;
    const auto roots = all(world, "b11_root");
    if (roots.size() > 1) return false;
    const U base = roots.empty() ? 0 : roots.front();
    const auto private_id = [&](EntityId id) {
        return base && id.value() >= base && id.value() - base < record_count;
    };
    std::size_t matched = 0;
    U groups = 1, people = original_people;
    for (const auto entity : projected_ids(world)) {
        if (is_private(world, entity) != private_id(entity)) return false;
        if (!base) continue; // Historical campaigns have no B11 vocabulary in their graph.
        const auto container = world.container_of(entity).container;
        const auto relations = world.relations_from(entity);
        if (private_id(entity)) {
            ++matched;
            const auto index = static_cast<unsigned>(entity.value() - base);
            const auto& row = f06_data::records[index];
            if (!type(world, entity.value(), row.definition) || container != id_at(base, row.container) ||
                world.population_origin(entity).value_or(EntityId{}) != id_at(base, row.population) ||
                !world.knowledge_of(entity).empty()) return false;
            if (row.people) {
                ++groups;
                people += row.people;
                if (world.population_of(entity) != PopulationRecord{entity, row.people, 0}) return false;
            } else if (world.population_of(entity)) return false;
            const auto required = expected(base, index, campaign.time.now());
            if (!std::equal(relations.begin(), relations.end(), required.begin(), required.end())) return false;
        } else {
            if (private_id(container) || std::any_of(relations.begin(), relations.end(), [&](const auto& r) {
                    return private_id(r.target);
                })) return false;
            for (const auto& known : world.knowledge_of(entity)) {
                if (private_id(known.fact.key.subject) || private_id(known.fact.key.target) ||
                    private_id(known.fact.reference)) return false;
            }
        }
    }
    return matched == (base ? record_count : 0) && world.populations().size() == groups &&
           world.population_memberships().size() == people;
}

bool install(Campaign& campaign, const ContentCatalog& content) {
    need(campaign.time.now() == 0 && !segmented(campaign), F04_DENIED);
    if (!all(campaign.world, "b11_root").empty()) return false;
    need(resident(campaign) + record_count <= 65536, F04_CAPACITY);
    auto& world = campaign.world;
    const U base = world.entity_count() + 1;
    for (unsigned index = 0; index < record_count; ++index) {
        const auto& row = f06_data::records[index];
        const EntityId id{base + index};
        if (row.population >= 0) {
            if (!world.contains(id)) {
                const auto group = id_at(base, row.population);
                U remaining = world.population_of(group).value().latent;
                need(remaining <= record_count - index, F04_INTERNAL);
                U offset = 0;
                while (remaining) {
                    const U count = std::min<U>(remaining, 256);
                    const auto result = world.materialize_population(group, count);
                    need(result.status == MaterializationStatus::applied &&
                         result.first == EntityId{id.value() + offset} && result.count == count, F04_INTERNAL);
                    offset += count;
                    remaining -= count;
                }
            }
        } else {
            need(world.create_entity() == id, F04_INTERNAL);
        }
        const auto def = DefinitionId::parse(std::string("trek.f04:") + row.definition);
        need(def && world.bind_definition(id, content, *def) == DefinitionBindingChange::applied, F04_INTERNAL);
        if (row.people)
            need(world.declare_population(id, row.people) == PopulationChange::applied, F04_INTERNAL);
    }
    for (unsigned index = 0; index < record_count; ++index) {
        const EntityId id{base + index};
        const auto parent = id_at(base, f06_data::records[index].container);
        if (parent.is_valid())
            need(world.place_entity(id, parent) == ContainmentChange::applied, F04_INTERNAL);
        for (const auto& relation : expected(base, index, 0))
            need(world.add_relation(relation) == RelationChange::applied, F04_INTERNAL);
    }
    invalidate_index();
    return true;
}

void advance(Campaign& campaign, U previous) {
    const U now = campaign.time.now();
    if (previous == now) return;
    const auto roots = all(campaign.world, "b11_root");
    if (roots.empty()) return;
    auto& world = campaign.world;
    for (const auto& change : f06_data::changes) {
        if (change.tick <= previous) continue;
        if (change.tick > now) break;
        const EntityId id{roots.front() + change.record};
        const U kind = property_kind(change.value.field);
        std::vector<EntityRelation> old, replacement;
        for (const auto& relation : world.relations_from(id)) {
            const U prefix = relation.kind.value() & ~FOREVER;
            if (prefix == kind || prefix == kind + (1ULL << 48)) old.push_back(relation);
        }
        need(old.size() == 2, F04_INTERNAL);
        append(replacement, id, change.value);
        for (std::size_t i = 0; i < old.size(); ++i) {
            if (old[i] == replacement[i]) continue;
            need(world.remove_relation(old[i]) == RelationChange::applied &&
                 world.add_relation(replacement[i]) == RelationChange::applied, F04_INTERNAL);
        }
    }
    invalidate_index();
}

std::optional<Property> read(const WorldState& world, EntityId id, std::string_view path) {
    const auto it = std::lower_bound(std::begin(f06_data::fields), std::end(f06_data::fields), path);
    if (it == std::end(f06_data::fields) || *it != path) return std::nullopt;
    const auto field = static_cast<unsigned>(it - std::begin(f06_data::fields));
    const U kind = property_kind(field);
    std::optional<U> low, tag;
    for (const auto& relation : world.relations_from(id)) {
        const U prefix = relation.kind.value() & ~FOREVER;
        if (prefix == kind) low = relation.kind.value() & FOREVER;
        if (prefix == kind + (1ULL << 48)) tag = relation.kind.value() & FOREVER;
    }
    if (!low || !tag) return std::nullopt;
    return Property{field, static_cast<ValueKind>(*tag >> 16), *low | ((*tag & 0xFFFF) << 48)};
}

std::string_view text(const WorldState& world, EntityId id, std::string_view path) {
    const auto property = read(world, id, path);
    need(property && property->kind == ValueKind::text && property->bits < std::size(f06_data::strings),
         F04_INTERNAL);
    return f06_data::strings[property->bits];
}

std::int64_t integer(const WorldState& world, EntityId id, std::string_view path) {
    const auto property = read(world, id, path);
    need(property && property->kind == ValueKind::integer, F04_INTERNAL);
    return std::bit_cast<std::int64_t>(property->bits);
}

template<trek::f06::Unit U>
trek::f06::Quantity<U> measurement(const WorldState& world, EntityId id, std::string_view path) {
    using trek::f06::Availability;
    using Measurement = trek::f06::Quantity<U>;
    const auto property = read(world,id,path);
    if (!property || property->kind == ValueKind::unknown) return Measurement::missing(Availability::unknown);
    if (property->kind == ValueKind::absent) return Measurement::missing(Availability::absent);
    need(property->kind == ValueKind::real, F04_INTERNAL);
    return Measurement::known(std::bit_cast<double>(property->bits));
}

EntityId linked(const WorldState& world, EntityId source, std::string_view label) {
    const auto it = std::lower_bound(std::begin(f06_data::links), std::end(f06_data::links), label);
    need(it != std::end(f06_data::links) && *it == label, F04_INTERNAL);
    const RelationKind kind{link_base + static_cast<U>(it - std::begin(f06_data::links))};
    for (const auto& link : world.relations_from(source))
        if (link.kind == kind) return link.target;
    return {};
}

struct Kinematics { Vector metres; Vector delta_metres; U seconds{1}; };

Kinematics kinematics(const Campaign& campaign, EntityId ship) {
    const auto& world = campaign.world;
    const auto mission = linked(world, ship, "mission");
    std::vector<std::pair<U, Vector>> route;
    for (const auto id : all(world, "b11_waypoint")) {
        const EntityId node{id};
        if (world.container_of(node).container != mission) continue;
        const auto location = linked(world, node, "location");
        const Vector position{integer(world, location, "position_m.0"),
                              integer(world, location, "position_m.1"),
                              integer(world, location, "position_m.2")};
        route.emplace_back(static_cast<U>(integer(world, node, "tick")), position);
    }
    need(route.size() >= 2, F04_INTERNAL);
    std::sort(route.begin(), route.end());
    const U now = campaign.time.now();
    if (now < route.front().first) return {route.front().second, {}};
    if (now >= route.back().first) return {route.back().second, {}};
    const auto after = std::upper_bound(route.cbegin(), route.cend(), now,
                                      [](U tick, const auto& point) { return tick < point.first; });
    const auto before = std::prev(after);
    const U elapsed = now - before->first;
    Kinematics state{before->second, {}, after->first - before->first};
    for (std::size_t axis = 0; axis < state.metres.size(); ++axis) {
        const auto delta = after->second[axis] - before->second[axis];
        const auto duration = static_cast<std::int64_t>(state.seconds);
        // Authoring limits from the reference bound the product by 2e17.
        const auto product = delta * static_cast<std::int64_t>(elapsed);
        const auto floor = product / duration - (product % duration < 0 ? 1 : 0);
        state.metres[axis] += floor;
        state.delta_metres[axis] = delta;
    }
    return state;
}
} // namespace f06
