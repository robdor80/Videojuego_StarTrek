// White-box tests of the same HOST-owned F04 session that owns the Core campaign.
#include <cctype>
#include <fstream>
#ifdef _WIN32
#define NOMINMAX
#define NOGDI
#include <windows.h>
#include <psapi.h>
#elif defined(__linux__)
#include <sys/resource.h>
#endif

namespace {
namespace fs = std::filesystem;
using Session = std::unique_ptr<F04Session, decltype(&f04_destroy)>;
using Bytes = std::vector<std::uint8_t>;

void check(bool condition, std::string_view message) {
    if (!condition) throw std::runtime_error(std::string(message));
}

Session session() {
    F04Session* result = nullptr;
    check(f04_create(1, "miranda", &result) == F04_OK, "create F04 campaign");
    return Session(result, f04_destroy);
}

void seed(F04Session& session) {
    const auto result = call(&session, [&] {
        auto next = std::make_unique<Campaign>(*session.c);
        if (!f06::install(*next, *session.content.catalog())) return F04_OK;
        need(schema(*next), F04_INTERNAL);
        session.c.swap(next);
        return F04_OK;
    });
    check(result == F04_OK, "install B11 graph in existing campaign");
}

Bytes save(F04Session& session) {
    U size = 0;
    check(f04_save(&session, nullptr, 0, &size) == F04_CAPACITY, "measure archive");
    Bytes bytes(static_cast<std::size_t>(size));
    check(f04_save(&session, bytes.data(), bytes.size(), &size) == F04_OK, "save archive");
    return bytes;
}

void load(F04Session& session, const Bytes& bytes) {
    check(f04_load(&session, bytes.data(), bytes.size()) == F04_OK, "restore archive");
}

void advance(F04Session& session, U target) {
    U processed = 0;
    check(f04_advance(&session, target, 4096, &processed) == F04_OK && session.c->time.now() == target,
          "advance Core campaign clock");
}

U root(const WorldState& world) {
    const auto roots = all(world, "b11_root");
    check(roots.size() == 1, "exactly one private root");
    return roots.front();
}

void kinematics(const Campaign& campaign, U tick) {
    const U base = root(campaign.world);
    for (const auto& sample : f06::f06_data::checkpoints) {
        if (sample.tick != tick) continue;
        const auto result = f06::kinematics(campaign, EntityId{base + sample.ship});
        check(result.metres == sample.position && result.delta_metres == sample.delta &&
              result.seconds == sample.interval, "native position and velocity agree with reference");
    }
}

void conservation(const WorldState& world) {
    std::map<EntityId, std::int64_t> cargo;
    U population = 0;
    for (const auto id : all(world, "b11_cargo")) {
        const EntityId lot{id};
        const auto stock = f06::linked(world, lot, "stock");
        check(stock.is_valid() && f06::linked(world, lot, "destination").is_valid(), "cargo references");
        cargo[stock] += f06::integer(world, lot, "mass_kg");
    }
    std::int64_t loaded = 0;
    for (const auto id : all(world, "b11_stock")) {
        const EntityId stock{id};
        check(f06::integer(world, stock, "initial_mass_kg") ==
              f06::integer(world, stock, "mass_kg") + cargo[stock], "per-source stock conservation");
        loaded += cargo[stock];
    }
    for (const auto id : all(world, "b11_ship")) {
        const auto group = world.population_of(EntityId{id});
        check(group && !group->latent, "Core materialized entire group");
        population += group->total;
    }
    check(population == all(world, "b11_person").size() && loaded == 15000, "population/cargo totals");
}

std::optional<U> peak_resident_bytes() {
#ifdef _WIN32
    PROCESS_MEMORY_COUNTERS memory{};
    if (GetProcessMemoryInfo(GetCurrentProcess(), &memory, sizeof(memory))) return memory.PeakWorkingSetSize;
#elif defined(__linux__)
    rusage usage{};
    if (getrusage(RUSAGE_SELF,&usage) == 0 && usage.ru_maxrss > 0) return static_cast<U>(usage.ru_maxrss) * 1024;
#endif
    return std::nullopt;
}

void materialization() {
    auto first = session();
    const auto start = std::chrono::steady_clock::now();
    seed(*first);
    const auto duration = std::chrono::duration_cast<std::chrono::milliseconds>(
        std::chrono::steady_clock::now() - start).count();
    const auto bytes = save(*first);
    auto second = session();
    seed(*second);
    check(save(*second) == bytes, "deterministic bootstrap bytes");
    seed(*first);
    check(save(*first) == bytes, "idempotent installation");

    const auto& world = first->c->world;
    check(all(world, "b11_star").size() == 1 && !all(world, "b11_planet").empty() &&
          !all(world, "b11_moon").empty(), "celestial materialization");
    for (U moon : all(world, "b11_moon"))
        check(type(world, world.container_of(EntityId{moon}).container.value(), "b11_planet"), "moon parent");
    std::set<std::string_view> identities, registries;
    std::set<std::int64_t> transponders;
    std::map<std::string_view, unsigned> operators;
    for (U ship : all(world, "b11_ship")) {
        const EntityId id{ship};
        ++operators[f06::text(world, id, "operator")];
        registries.insert(f06::text(world, id, "registration.registry"));
        transponders.insert(f06::integer(world, id, "registration.transponder.hardware_id"));
        const auto design = f06::linked(world, id, "design");
        check(f06::integer(world, design, "geometry.envelope_m.0") > 0, "design has geometry");
    }
    check(operators == std::map<std::string_view,unsigned>{{"independent_civilian",2},
          {"qa_unknown",1},{"romulan_military",1}} && registries.size() == 4 && transponders.size() == 4,
          "individual military, civilian and experimental vessels");
    for (const EntityId id : projected_ids(world))
        if (f06::is_private(world,id))
            check(identities.insert(f06::text(world,id,"identity_key")).second, "unique generated identity");
    conservation(world);
    std::cout << "B11 native records=" << f06::record_count << " people=" << all(world,"b11_person").size()
              << " compartments=" << all(world,"b11_compartment").size()
              << " modules=" << all(world,"b11_module").size() << " events=" << all(world,"b11_event").size()
              << " archive_bytes=" << bytes.size() << " bootstrap_ms=" << duration;
    if (const auto peak = peak_resident_bytes()) std::cout << " peak_resident_bytes=" << *peak;
    std::cout << " fingerprint="
              << f06::f06_data::fingerprint << " reference=" << f06::f06_data::oracle << '\n';
}

void replay() {
    auto direct = session();
    auto staged = session();
    seed(*direct);
    seed(*staged);
    std::set<U> ticks;
    for (const auto& position : f06::f06_data::checkpoints) ticks.insert(position.tick);
    const auto start = std::chrono::steady_clock::now();
    for (U tick : ticks) {
        advance(*staged,tick);
        kinematics(*staged->c,tick);
        conservation(staged->c->world);
    }
    advance(*direct,*ticks.rbegin());
    check(save(*staged) == save(*direct), "chunked and direct evolution have identical native bytes");
    const auto bytes = save(*staged);
    advance(*staged,*ticks.rbegin());
    check(save(*staged) == bytes, "same tick neither repeats events nor alters revision");
    const auto duration = std::chrono::duration_cast<std::chrono::milliseconds>(
        std::chrono::steady_clock::now() - start).count();
    std::cout << "B11 replay checkpoints=" << ticks.size() << " duration_ms=" << duration << '\n';
}

Bytes file_bytes(const fs::path& path) {
    std::ifstream input(path, std::ios::binary);
    check(input.is_open(), "open fixture file");
    return Bytes(std::istreambuf_iterator<char>(input), {});
}

void persistence(const fs::path& fixtures) {
    auto original = session();
    seed(*original);
    advance(*original,319);
    const auto mid = save(*original);
    auto restored = session();
    load(*restored,mid);
    check(save(*restored) == mid, "stable saved identity and facts");
    advance(*original,541);
    advance(*restored,541);
    check(save(*restored) == save(*original), "resume does not reroll or duplicate events");

    auto corrupt = *original->c;
    const EntityId id{all(corrupt.world,"b11_person").front()};
    const auto relation = corrupt.world.relations_from(id).front();
    check(corrupt.world.remove_relation(relation) == RelationChange::applied, "make semantic corruption");
    const auto archive = CampaignPersistence::serialize(
        CampaignPersistence::capture(corrupt.world,corrupt.random,corrupt.time));
    check(archive.status == CampaignArchiveStatus::success, "Core can encode structurally valid tamper");
    const auto before = save(*restored);
    check(f04_load(restored.get(),archive.bytes.data(),archive.bytes.size()) == F04_SAVE &&
          save(*restored) == before, "invalid B11 state rejected atomically");

    for (const auto& name : {"schema1.hex","schema2.hex"}) {
        const auto raw = file_bytes(fixtures / name);
        std::string hex;
        for (const auto byte : raw)
            if (!std::isspace(static_cast<unsigned char>(byte))) hex += static_cast<char>(byte);
        check(hex.size() % 2 == 0, "historical hex length");
        Bytes data;
        for (std::size_t i = 0; i < hex.size(); i += 2)
            data.push_back(static_cast<std::uint8_t>(std::stoul(hex.substr(i,2),nullptr,16)));
        load(*restored,data);
        check(all(restored->c->world,"b11_root").empty(), "legacy archive remains without generated sector");
        advance(*restored,1);
        load(*original,save(*restored));
        check(all(original->c->world,"b11_root").empty(), "legacy roundtrip does not install world");
    }
}

void history(const fs::path& output) {
    auto first = session();
    auto directory = output;
    directory += std::to_string(std::chrono::steady_clock::now().time_since_epoch().count());
    HistoryCampaignId id{};
    id[0] = 4;
    const auto write = [&](F04Session& source, const fs::path& target) {
        const auto path = target.u8string();
        check(f04_history_snapshot(&source,reinterpret_cast<const char*>(path.c_str()),id.data(),id.size())
                  == F04_OK, "HOST history checkpoint");
    };
    const auto open = [&](F04Session& target, const fs::path& source) {
        const auto path = source.u8string();
        check(f04_history_open(&target,reinterpret_cast<const char*>(path.c_str())) == F04_OK,
              "open history checkpoint");
    };
    fs::create_directories(directory);
    write(*first,directory / "legacy");
    auto legacy = session();
    open(*legacy,directory / "legacy");
    check(all(legacy->c->world,"b11_root").empty(), "legacy history does not install B11");
    seed(*first);
    advance(*first,300);
    write(*first,directory / "mid");
    auto second = session();
    open(*second,directory / "mid");
    const auto capture = [](const F04Session& session) {
        const auto result = CampaignPersistence::serialize(
            CampaignPersistence::capture(session.c->world,session.c->random,session.c->time));
        check(result.status == CampaignArchiveStatus::success, "canonical history state");
        return result.bytes;
    };
    check(capture(*second) == capture(*first), "segmented checkpoint roundtrip");
    advance(*first,600);
    advance(*second,600);
    write(*second,directory / "final");
    auto third = session();
    open(*third,directory / "final");
    check(capture(*third) == capture(*first), "segmented continuation and publication");
    conservation(third->c->world);
}

void privacy() {
    F04Session* handle = nullptr;
    const F04PopulationConfig population{65001,404,9,0,0,9};
    const trek::host::NavalBootstrap bootstrap{"bajor",trek::host::chart_data::publication,
        {{0,true,true,{"deep_space_9"},{"bajor_deep_space_9_local"}}}};
    check(trek::host::nav_bridge::create("miranda",population,bootstrap,&handle) == F04_OK,
          "create the native H09 chart and origin");
    Session live(handle,f04_destroy);
    F04Stats initial{}, after_seed{};
    check(f04_stats(live.get(),&initial) == F04_OK, "read original F04 counts");
    seed(*live);
    check(f04_stats(live.get(),&after_seed) == F04_OK && initial.entities == after_seed.entities &&
          initial.crew == after_seed.crew && initial.events == after_seed.events, "F04 counts exclude B11");
    const auto before = save(*live);
    F04Handles handles{};
    check(f04_handles(live.get(),&handles) == F04_OK, "resolve F04 handles");
    const auto& world = live->c->world;
    const EntityId hidden{all(world,"b11_person").front()};
    F04Person person{};
    check(f04_person(live.get(),handles.captain,hidden.value(),&person) != F04_OK, "crew facade denies hidden person");
    trek::host::NavigationView nav;
    check(trek::host::nav_bridge::read(live.get(),handles.captain,nav) == F04_OK &&
          nav.location && nav.location->id == "bajor" && nav.places.size() == 2 && nav.edges.size() == 1,
          "H09 projection retains exactly the authorized chart");
    check(!Visibility::project(world,EntityId{handles.captain.id}).knows(hidden), "Core grants were not authored");
    for (unsigned i = 0; i < 8; ++i) kinematics(*live->c,0);
    check(save(*live) == before, "private or public queries leave all campaign bytes unchanged");

    auto corrupted = *live->c;
    check(corrupted.world.learn_fact(EntityId{handles.captain.id},{hidden}) == KnowledgeChange::applied,
          "construct illegal private knowledge");
    const auto archive = CampaignPersistence::serialize(
        CampaignPersistence::capture(corrupted.world,corrupted.random,corrupted.time));
    check(archive.status == CampaignArchiveStatus::success, "Core accepts a privileged generic fact");
    check(f04_load(live.get(),archive.bytes.data(),archive.bytes.size()) == F04_SAVE &&
          save(*live) == before, "restore rejects publication of private truth");
}

void units() {
    using namespace trek::f06;
    check(celsius(Quantity<Unit::kelvin>::known(273.15)).value() == 0.0, "known Celsius zero");
    check(metric_text(*celsius(Quantity<Unit::kelvin>::known(292)).value(),2,"°C") == "18,85 °C",
          "Celsius display precision");
    check(delta_celsius(Quantity<Unit::delta_kelvin>::known(-2.5)).value() == -2.5, "delta conversion");
    check(kilopascal(Quantity<Unit::bar>::known(1)).value() == 100.0 &&
          kilometres(Quantity<Unit::au>::known(1)).value() == 149597870.7 &&
          kilometres_per_hour(Quantity<Unit::metre_per_second>::known(1)).value() == 3.6 &&
          kilometres_per_second(Quantity<Unit::metre_per_second>::known(-1)).value() == -0.001 &&
          tonnes(Quantity<Unit::kilogram>::known(15000)).value() == 15.0, "metric factors and signs");
    for (const auto state : {Availability::unknown,Availability::absent,Availability::unobservable}) {
        const auto projected = kilopascal(Quantity<Unit::bar>::missing(state));
        check(!projected.value() && projected.status() == state, "absence is not zero");
    }
    auto live = session();
    seed(*live);
    const auto& world = live->c->world;
    const EntityId star{all(world,"b11_star").front()};
    const EntityId moon{all(world,"b11_moon").front()};
    const auto stellar_kelvin = f06::measurement<Unit::kelvin>(world,star,"ground_truth.properties.effective_temperature_k");
    check(stellar_kelvin.value() && *stellar_kelvin.value() > 273.15 &&
          celsius(stellar_kelvin).value() == *stellar_kelvin.value() - 273.15, "native stellar temperature");
    check(f06::measurement<Unit::kelvin>(world,moon,"ground_truth.properties.surface_temperature_k").status()
              == Availability::unknown, "unmodelled lunar temperature");
    bool no_surface = false, no_pressure = false;
    for (U planet : all(world,"b11_planet")) {
        const auto pressure = kilopascal(f06::measurement<Unit::bar>(
            world,EntityId{planet},"ground_truth.properties.atmosphere.surface_pressure_bar"));
        no_surface |= pressure.status() == Availability::absent && !pressure.value();
        no_pressure |= pressure.status() == Availability::known && pressure.value() == 0.0;
    }
    check(no_surface && no_pressure, "native no-surface pressure differs from vacuum");
    check(metric_text(1040,0,"m") == "1 040 m" && metric_text(-0.001,2,"kPa") == "0,00 kPa",
          "Spanish grouping and signed zero");
}

void process(bool write, const fs::path& folder) {
    auto live = session();
    const auto path = folder.parent_path() / "process.f04";
    if (write) {
        seed(*live);
        advance(*live,319);
        const auto bytes = save(*live);
        std::ofstream output(path,std::ios::binary);
        output.write(reinterpret_cast<const char*>(bytes.data()),static_cast<std::streamsize>(bytes.size()));
        check(output.good(), "write cross-process test archive");
    } else {
        const auto bytes = file_bytes(path);
        load(*live,bytes);
        check(save(*live) == bytes && live->c->time.now() == 319, "new process keeps saved state");
        advance(*live,541);
        auto uninterrupted = session();
        seed(*uninterrupted);
        advance(*uninterrupted,541);
        check(save(*live) == save(*uninterrupted), "cross-process determinism");
    }
}
} // namespace

int main(int argc, char** argv) {
    try {
        check(argc == 4,"test case, scratch path and historical fixtures are required");
        const std::string_view test = argv[1];
        if (test == "materialization") materialization();
        else if (test == "replay") replay();
        else if (test == "persistence") persistence(argv[3]);
        else if (test == "history") history(argv[2]);
        else if (test == "privacy") privacy();
        else if (test == "units") units();
        else if (test == "process_save" || test == "process_load") process(test == "process_save",argv[2]);
        else check(false,"unknown B11 test");
        return 0;
    } catch (const Denial& error) {
        std::cerr << "F04 status " << error.code << '\n';
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
    }
    return 1;
}
