#include "f04_enterprise_d_a2_operations.h"

#include <corerpg/campaign_persistence.hpp>
#include <algorithm>
#include <array>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <memory>
#include <set>
#include <stdexcept>
#include <string_view>
#include <vector>

#if defined(A2_TEST_F05)
#include "f05_initiative.h"
#endif
#if defined(A2_TEST_F06)
#include "f06_sensors.h"
#endif
#if defined(A2_TEST_F11)
#include "f11_promotions.h"
#endif

namespace {
using U = uint64_t;
using Bytes = std::vector<uint8_t>;
using Session = std::unique_ptr<F04Session, decltype(&f04_destroy)>;
using namespace corerpg;

void check(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

constexpr std::array<U, 2> crew_ids{54001, 54002};

F04A2Config configuration() {
    return {sizeof(F04A2Config), F04_A2_OPERATIONAL, F04_A2_INSTANCE_ID,
            F04_A2_CONFIGURATION_ID, 404, 2, 5000, crew_ids.size(), crew_ids.data()};
}

Session a2(F04A2Config config = configuration()) {
    F04Session* pointer = nullptr;
    const auto code = f04_a2_create(F04_A2_ABI, &config, &pointer);
    if (code != F04_OK) throw std::runtime_error("A2 create status " + std::to_string(code));
    return {pointer, &f04_destroy};
}

Session legacy() {
    F04Session* pointer = nullptr;
    check(f04_create(1, "miranda", &pointer) == F04_OK, "legacy creation");
    return {pointer, &f04_destroy};
}

F04Handles handles(F04Session* session) {
    F04Handles result{};
    check(f04_handles(session, &result) == F04_OK, "handles");
    return result;
}

F04Stats stats(F04Session* session) {
    F04Stats result{};
    check(f04_stats(session, &result) == F04_OK, "stats");
    return result;
}

F04A2Population population(F04Session* session) {
    F04A2Population result{};
    check(f04_a2_population(session, &result) == F04_OK, "A2 population");
    return result;
}

F04Ref person(F04Session* session, U identity) {
    F04Ref result{};
    check(f04_a2_person(session, identity, &result) == F04_OK && result.id, "A2 identity");
    return result;
}

Bytes save(F04Session* session) {
    U size{};
    check(f04_save(session, nullptr, 0, &size) == F04_CAPACITY && size, "archive size");
    Bytes bytes(size);
    check(f04_save(session, bytes.data(), bytes.size(), &size) == F04_OK && size == bytes.size(),
          "archive bytes");
    return bytes;
}

void tick(F04Session* session, U time) {
    U processed{};
    check(f04_advance(session, time, 4096, &processed) == F04_OK, "advance");
}

F04Resident guinan(F04Session* session, U residents=20) {
    F04Resident result{};
    U count{}, total{};
    // This is the captain handle an existing ABI1 client receives and uses.
    const auto observer = handles(session).captain;
    check(f04_residents_page(session, observer, 0, nullptr, 0, &count, &total) == F04_OK &&
          count == 0 && total == residents, "resident count");
    check(f04_residents_page(session, observer, 0, &result, 1, &count, &total) == F04_OK &&
          count == 1 && total == residents, "resident page");
    F04Resident extra{};
    check(f04_residents_page(session, observer, residents, &extra, 1, &count, &total) == F04_OK &&
          count == 0 && total == residents, "resident end page");
    return result;
}

void selection() {
    const auto config = configuration();
    auto with_a2 = a2(config);
    check(population(with_a2.get()).profile == F04_A2_PROFILE_CURRENT, "A2 selected");
    F04Session* generic_population = nullptr;
    check(f04_create(1, "galaxy", &generic_population) == F04_OK, "generic Galaxy diagnosis");
    Session generic(generic_population, &f04_destroy);
    generic_population = nullptr;
    const F04PopulationConfig old{F04_A2_SHIP_ID, 404, 1282, 1, 0, 0};
    check(f04_create_population(1, "galaxy", &old, &generic_population) == F04_ARGUMENT &&
          !generic_population, "Galaxy still has no generic nominal complement");
    check(f04_create_population(1, "valhalla", &old, &generic_population) == F04_OK,
          "historical class accepts the configured headcount");
    Session same_numbers(generic_population, &f04_destroy);
    F04A2Population result{};
    check(f04_a2_population(generic.get(), &result) == F04_SCOPE &&
          f04_a2_population(same_numbers.get(), &result) == F04_SCOPE, "class and counts do not select");
    generic_population = nullptr;
    check(f04_create_population(1, F04_A2_INSTANCE_ID, &old, &generic_population) != F04_OK &&
          !generic_population, "ABI1 does not accept a canonical instance as class");
}

void rejected() {
    auto live = a2();
    auto before = save(live.get());
    auto config = configuration();
    F04Session* candidate = nullptr;
    config.operational_state = F04_A2_UNDER_CONSTRUCTION;
    check(f04_a2_create(1, &config, &candidate) == F04_DENIED && !candidate, "works lock");
    config.operational_state = F04_A2_OPERATIONAL;
    config.instance_id = "gen:starfleet:galaxy:test";
    check(f04_a2_create(1, &config, &candidate) == F04_SCOPE && !candidate, "procedural identity denied");
    config.instance_id = F04_A2_INSTANCE_ID;
    config.configuration_id = "galaxy";
    check(f04_a2_create(1, &config, &candidate) == F04_SCOPE && !candidate, "incorrect configuration");
    config = configuration();
    const std::array<U, 2> duplicate{123, 123};
    config.crew_identity_ids = duplicate.data();
    check(f04_a2_create(1, &config, &candidate) == F04_SCOPE && !candidate, "duplicate crew identity");
    config = configuration();
    config.maximum = 4;
    check(f04_a2_create(1, &config, &candidate) == F04_CAPACITY && !candidate, "maximum");
    check(f04_a2_guinan_agenda(live.get(), stats(live.get()).revision, 10, 5) == F04_ARGUMENT,
          "invalid agenda");
    check(save(live.get()) == before, "invalid config and agenda are atomic");
}

void vacancies() {
    auto session = a2();
    const auto view = population(session.get());
    check(view.nominal == 1282 && view.crew_aboard == 2 && view.filled == 0 && view.vacant == 1282,
          "existing crew and nominal positions independent");
    F04PopulationStats old{};
    check(f04_population_stats(session.get(), &old) == F04_OK && old.ship_identity == F04_A2_SHIP_ID &&
          old.maximum == 5000 && old.nominal_crew == 1282 && old.present == 2 &&
          old.assigned == 0 && old.nominal_vacancies == 1282, "ABI1 counts");
    F04OrganizationStats org{};
    check(f04_organization_stats(session.get(), handles(session.get()).ship, &org) == F04_OK &&
          org.template_id == F04_A2_PROFILE_CURRENT && org.positions == 1282 && org.vacant == 1282 &&
          org.departments > 0 && org.sections > org.departments, "ABI1 organization projection");

    std::set<std::string_view> names;
    std::set<U> stable;
    std::array<F04A2Position, 37> page{};
    std::array<F04Position, 37> legacy_page{};
    for (U offset = 0; offset < view.nominal;) {
        U written{}, total{}, lw{}, lt{};
        check(f04_a2_positions_page(session.get(), offset, page.data(), page.size(), &written, &total) ==
              F04_OK && written && total == 1282, "A2 position page");
        check(f04_positions_page(session.get(), handles(session.get()).captain, offset,
              legacy_page.data(), legacy_page.size(), &lw, &lt) == F04_OK && written == lw && total == lt,
              "ABI1 position page");
        for (U index = 0; index < written; ++index) {
            const auto& row = page[index];
            check(names.insert(row.position_id).second && stable.insert(row.stable_id).second &&
                  legacy_page[index].id == row.slot && legacy_page[index].stable_id == row.stable_id &&
                  !legacy_page[index].person && !legacy_page[index].qualification,
                  "unique imported post, empty assignment and credentials");
        }
        offset += written;
    }
}

void resident() {
    auto session = a2();
    const auto before = save(session.get());
    auto repeat = a2();
    check(before == save(repeat.get()), "same seed and identity reproduce the same state");
    const auto view = guinan(session.get());
    const auto ref = person(session.get(), F04_A2_GUINAN_ID);
    check(view.person == ref.id && view.present && view.category == F04_A2_GUINAN &&
          view.related_person == 0 && stats(session.get()).commander == 0, "Guinan uniquely retained without authority");
    F04Person record{};
    check(f04_person(session.get(), handles(session.get()).ship, ref.id, &record) == F04_OK &&
          record.rank == 0 && record.category == 2, "civilian record");
    F04Result result{};
    F04Request request{ref, stats(session.get()).revision, F04_BRIDGE, 1, 0, 0, 0, 0, 42};
    check(f04_execute(session.get(), &request, &result) == F04_DENIED, "Guinan cannot command");
    request.actor = person(session.get(), crew_ids[0]);
    request.op = F04_EMBARK;
    request.value = 2;
    check(f04_execute(session.get(), &request, &result) == F04_DENIED, "second resident refused");
    request.op = F04_BOOTSTRAP_TEMPLATE;
    check(f04_execute(session.get(), &request, &result) == F04_DENIED && save(session.get()) == before,
          "no repeat seed and no double resident");
}

void save_legacy_a2(const char* path) {
    auto session=legacy();
    std::ifstream input(path,std::ios::binary);
    const Bytes bytes(std::istreambuf_iterator<char>(input),{});
    check(!bytes.empty() && f04_load(session.get(),bytes.data(),bytes.size())==F04_OK,"open REV-01 A2");
    check(population(session.get()).profile==F04_A2_PROFILE && stats(session.get()).civilians==1 &&
          guinan(session.get(),1).agenda_active && save(session.get())==bytes,"REV-01 semantics and bytes");
}

void agenda() {
    auto session = a2();
    check(f04_a2_guinan_agenda(session.get(), stats(session.get()).revision, 500, 700) == F04_OK,
          "trusted civil reservation");
    tick(session.get(), 600);
    const auto view = guinan(session.get());
    check(view.agenda_active && view.agenda_start == 500 && view.agenda_end == 700 &&
          view.area == F04_A2_COMMON_SERVICES && !population(session.get()).filled,
          "civil activity uses existing logical area and does not assign staff");
    F04A2TenForward service{};
    check(f04_a2_ten_forward(session.get(), &service) == F04_OK &&
          service.resident == view.person && service.fleet_positions_assigned == 0,
          "Guinan's logical Ten Forward responsibility without invented assignments");
    auto before = save(session.get());
    check(f04_a2_guinan_agenda(session.get(), stats(session.get()).revision, 500, 700) == F04_OK &&
          save(session.get()) == before, "idempotent reservation");
    tick(session.get(), 700);
    check(!guinan(session.get()).agenda_active, "exclusive agenda end");
}

void ped() {
    auto session = a2();
    const auto view = population(session.get());
    check(view.ordinary == 1192 && view.defiant_embarkable == 43 && view.defiant_control == 5 &&
          view.infantry == 42 && view.deployed == 0, "PED and Defiant control-room counts");
    F04Auxiliary auxiliary{};
    check(f04_auxiliary(session.get(), person(session.get(), crew_ids[0]), &auxiliary) != F04_OK,
          "no implicit installed auxiliary");
}

void watches() {
    auto session = a2();
    constexpr uint32_t teams[6][3]{{1,2,3}, {6,1,2}, {5,6,1}, {4,5,6}, {3,4,5}, {2,3,4}};
    for (U day = 0; day < 6; ++day)
        for (U phase = 0; phase < 3; ++phase) {
            const U start = 86400 * day + 28800 * (phase + 1);
            F04A2Watch watch{};
            check(f04_a2_watch(session.get(), start, &watch) == F04_OK && watch.start == start &&
                  watch.end == start + 28800 && watch.team == teams[day][phase] &&
                  watch.nominal_stations == 8 && watch.protected_stations == 4 &&
                  watch.covered_stations == 0 && watch.protected_gaps == 4, "nominal watch and effective gaps");
        }
}

void visitors() {
    auto session = a2();
    const auto view = stats(session.get());
    check(view.crew == 2 && view.civilians == 20 && view.passengers == 2, "transient passengers distinct");
    const auto resident_view = guinan(session.get());
    check(resident_view.area == F04_A2_COMMON_SERVICES && !resident_view.related_person,
          "no family or civil community placement");
    F04PopulationConfig config{123, 404, 1, 2, 3, 0};
    F04Session* pointer = nullptr;
    check(f04_create_population(1, "miranda", &config, &pointer) == F04_OK, "generic civilian complement");
    Session old(pointer, &f04_destroy);
    check(stats(old.get()).civilians == 2 && stats(old.get()).passengers == 3, "generic residence retained");
}

#include "rev02_oracles.inc"

void process_save(const char* path) {
    auto session = a2();
    check(f04_a2_guinan_agenda(session.get(), stats(session.get()).revision, 500, 700) == F04_OK,
          "agenda for save");
    tick(session.get(), 600);
    const auto civils=civil_roster(session.get());
    const auto report=civil_watch(session.get(),600);
    F04Ref supporter{handles(session.get()).ship.scope,report.support};
    const F04Ref incumbent{supporter.scope,report.ten_forward};
    hold(session.get(),incumbent,600,700,501,F04_A2_MEDICAL_HOLD);
    civil_relief(session.get(),civils[0].person,supporter.id,600,700,502,F04_A2_TEN_FORWARD,F04_OK);
    const auto bytes = save(session.get());
    std::ofstream file(path, std::ios::binary);
    file.write(reinterpret_cast<const char*>(bytes.data()), static_cast<std::streamsize>(bytes.size()));
    check(bool(file), "write archive");
    tick(session.get(), 3 * 86400);
    const auto future = save(session.get());
    std::ofstream expected(std::string(path) + ".future", std::ios::binary);
    expected.write(reinterpret_cast<const char*>(future.data()), static_cast<std::streamsize>(future.size()));
    check(bool(expected), "write expected continuation");
}

Bytes read(const std::filesystem::path& filename) {
    std::ifstream file(filename, std::ios::binary);
    check(bool(file), "open saved archive");
    return Bytes(std::istreambuf_iterator<char>(file), {});
}

void process_load(const char* path) {
    auto session = legacy();
    const auto bytes = read(path);
    check(f04_load(session.get(), bytes.data(), bytes.size()) == F04_OK && save(session.get()) == bytes,
          "exact cross-process save and random state");
    check(stats(session.get()).now == 600 && guinan(session.get()).agenda_active &&
          population(session.get()).vacant == 1282 && person(session.get(), crew_ids[0]).id == 3,
          "restore clock, identity, agenda and vacancy state");
    check(civil_watch(session.get(),600).support==0 && !civil_watch(session.get(),600).human_gap_mask &&
          civil_roster(session.get()).size()==20,"persisted civil assignment and absence");
    tick(session.get(), 3 * 86400);
    check(save(session.get()) == read(std::string(path) + ".future"), "identical continuation");
}

void corrupt() {
    auto session = a2();
    const auto good = save(session.get());
    auto broken = good;
    broken.back() ^= 1;
    check(f04_load(session.get(), broken.data(), broken.size()) == F04_SAVE && save(session.get()) == good,
          "checksum rejection is atomic");

    // Keep Core serialization valid while tampering with the F04 discriminator.
    auto decoded = CampaignPersistence::deserialize(good);
    check(decoded.status == CampaignArchiveStatus::success && decoded.snapshot, "Core decode");
    bool changed = false;
    for (auto& relation : decoded.snapshot->campaign.relations) {
        const U prefix = UINT64_C(0xF000 + 28) << 48; // TEMPLATE as fixed by ABI1 schema.
        if (relation.source == EntityId{1} && relation.kind.value() == (prefix | F04_A2_PROFILE_CURRENT)) {
            relation.kind = RelationKind{prefix | 5};
            changed = true;
        }
    }
    const auto semantic = CampaignPersistence::serialize(*decoded.snapshot);
    check(changed && semantic.status == CampaignArchiveStatus::success, "checksum-valid discriminator edit");
    check(f04_load(session.get(), semantic.bytes.data(), semantic.bytes.size()) == F04_SAVE &&
          save(session.get()) == good, "semantic rejection is atomic");
}

void history(const char* path) {
    auto session = a2();
    check(f04_a2_guinan_agenda(session.get(), stats(session.get()).revision, 500, 700) == F04_OK, "history agenda");
    tick(session.get(), 600);
    const std::array<uint8_t, 16> key{1,2,3,4,5};
    check(f04_history_migrate(session.get(), path, key.data(), key.size()) == F04_OK, "A2 history migration");
    tick(session.get(), 86000);
    check(f04_history_publish(session.get(), 0) == F04_OK, "A2 history publication");
    auto recovered = legacy();
    check(f04_history_open(recovered.get(), path) == F04_OK &&
          population(recovered.get()).guinan == population(session.get()).guinan &&
          stats(recovered.get()).now == 86000 && guinan(recovered.get()).agenda_end == 700,
          "A2 history recovery");
    tick(recovered.get(), 86400 + 600);
    check(guinan(recovered.get()).agenda_active, "recurring civil agenda after history recovery");
}

#if defined(A2_TEST_F05) || defined(A2_TEST_F06) || defined(A2_TEST_F11)
void composition() {
    auto session = a2();
    const auto crew = person(session.get(), crew_ids[0]);
    const auto civil = person(session.get(), F04_A2_GUINAN_ID);
#if defined(A2_TEST_F05)
    check(f05_bind_player(session.get(), civil, stats(session.get()).revision) == F04_DENIED,
          "F05 does not admit civil resident as player");
    check(f05_bind_player(session.get(), crew, stats(session.get()).revision) == F04_OK,
          "F05 can bind explicit military identity");
#endif
#if defined(A2_TEST_F06)
    F06ProfileView profile{};
    const auto code = f06_installed_profile(session.get(), crew, &profile);
    check(code == F04_ARGUMENT || (code == F04_OK && profile.profile_id == 0),
          "A2 does not install a sensor balance profile");
#endif
#if defined(A2_TEST_F11)
    F11PersonnelView career{};
    check(f11_personnel(session.get(), crew, &career) == F11_UNCOMMISSIONED,
          "population import never commissions an officer");
    check(f11_personnel(session.get(), civil, &career) != F04_OK, "F11 civil boundary");
#endif
    const auto bytes = save(session.get());
    auto restored = legacy();
    check(f04_load(restored.get(), bytes.data(), bytes.size()) == F04_OK &&
          population(restored.get()).nominal == 1282, "conditional schema restores A2");
}
#endif
}

int main(int argc, char** argv) {
    if (argc < 2) return 2;
    const std::string_view test = argv[1];
    try {
        if (test == "T02") selection();
        else if (test == "T03") vacancies();
        else if (test == "T04") { resident(); civil_identity(); }
        else if (test == "T05") { agenda(); civil_cycle(); civil_incidents(); }
        else if (test == "T06") {
            ped();
#ifdef F04_A2_ENABLE_FIXTURES
            deployments();
#else
            production_fence();
#endif
        }
        else if (test == "T07") {
            watches();
#ifdef F04_A2_ENABLE_FIXTURES
            bridge_reliefs();
#endif
        }
        else if (test == "T08") { visitors(); transient_intake(); }
        else if (test == "T09-save" && argc == 3) process_save(argv[2]);
        else if (test == "T09-load" && argc == 3) process_load(argv[2]);
        else if (test == "T10") corrupt();
        else if (test == "T10-rev01" && argc == 3) save_legacy_a2(argv[2]);
#ifdef F04_A2_ENABLE_FIXTURES
        else if (test == "T06-fixture-save" && argc == 3) fixture_save(argv[2]);
#else
        else if (test == "T06-fixture-denied" && argc == 3) fixture_denied(argv[2]);
#endif
        else if (test == "T13" && argc == 3) history(argv[2]);
        else if (test == "T14-F") rejected();
#if defined(A2_TEST_F05) || defined(A2_TEST_F06) || defined(A2_TEST_F11)
        else if (test == "composition") composition();
#endif
        else return 2;
        std::cout << test << " PASS\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << test << ": " << error.what() << '\n';
        return 1;
    }
}
