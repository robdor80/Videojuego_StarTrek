#include "f04_bridge.h"

#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <memory>
#include <vector>

#if defined(__linux__)
#include <dlfcn.h>
#endif

int main(int argc, char** argv) {
    if (argc != 3) return 2;
#if defined(__linux__)
    Dl_info loaded{};
    if (!dladdr(reinterpret_cast<const void*>(&f04_load), &loaded) ||
        !std::filesystem::equivalent(loaded.dli_fname, argv[2])) return 3;
#endif
    std::ifstream file(argv[1], std::ios::binary);
    if (!file) return 4;
    const std::vector<uint8_t> bytes(std::istreambuf_iterator<char>(file), {});
    F04Session* instance = nullptr;
    if (f04_create(1, "miranda", &instance) != F04_OK) return 5;
    std::unique_ptr<F04Session, decltype(&f04_destroy)> session(instance, &f04_destroy);
    if (f04_load(instance, bytes.data(), bytes.size()) != F04_OK) return 6;
    F04Handles handles{};
    F04PopulationStats population{};
    F04Resident resident{};
    F04Position position{};
    std::uint64_t written{}, total{};
    if (f04_handles(instance, &handles) != F04_OK ||
        f04_population_stats(instance, &population) != F04_OK ||
        population.nominal_crew != 1282 || population.residents != 1 || population.assigned != 0 ||
        f04_residents_page(instance, handles.captain, 0, &resident, 1, &written, &total) != F04_OK ||
        written != 1 || total != 1 || !resident.person || !resident.agenda_active ||
        f04_positions_page(instance, handles.captain, 1281, &position, 1, &written, &total) != F04_OK ||
        written != 1 || total != 1282 || position.person) return 7;
    std::cout << "T14-E PASS: ABI1 load, population, resident and position pages\n";
    return 0;
}
