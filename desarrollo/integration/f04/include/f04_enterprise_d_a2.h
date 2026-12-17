#pragma once
#include "f04_bridge.h"

#ifdef __cplusplus
extern "C" {
#endif

enum {
    F04_A2_ABI = 1,
    F04_A2_OPERATIONAL = 1,
    F04_A2_UNDER_CONSTRUCTION = 2,
    F04_A2_PROFILE = 6,
    F04_A2_ORDINARY = 1,
    F04_A2_DEFIANT_EMBARKABLE = 2,
    F04_A2_DEFIANT_CONTROL = 3,
    F04_A2_INFANTRY = 4,
    F04_A2_GUINAN = 7,
    F04_A2_COMMON_SERVICES = 3,
};
#define F04_A2_INSTANCE_ID "uss_enterprise_ncc_1701_d"
#define F04_A2_CONFIGURATION_ID "galaxy_refit_a2"
#define F04_A2_SHIP_ID UINT64_C(0x4e4343313744)
#define F04_A2_GUINAN_ID UINT64_C(0x4775696e616e)

/* Trusted commissioning entry point. An explicit roster imports existing
 * Starfleet identities in caller order, without billets, ranks or credentials.
 * The input is consumed synchronously. A NULL roster with count 0 is valid.
 * Temporary passengers use the generic transient category. */
typedef struct {
    uint32_t size, operational_state;
    const char* instance_id;
    const char* configuration_id;
    uint64_t seed, temporary_passengers, maximum, crew_count;
    const uint64_t* crew_identity_ids;
} F04A2Config;

typedef struct {
    uint64_t profile, ship_identity, guinan, nominal, filled, vacant, crew_aboard,
        ordinary, defiant_embarkable, defiant_control, infantry, deployed;
} F04A2Population;

typedef struct {
    uint64_t slot, stable_id, department_id, section_id;
    uint32_t group, watch_team, critical;
    const char *station_id, *position_id, *name, *rank, *minimum_rank, *division,
        *department, *section, *position, *specialty, *regime, *shift, *watch_window,
        *team_ref, *supervisor_ref, *target_profile, *rest_reference, *source_block,
        *history;
} F04A2Position;

typedef struct {
    uint64_t resident, fleet_positions_assigned;
} F04A2TenForward;

/* Logical civil responsibility. Staffing requires existing AG-02 positions
 * with a verified posting. The result carries no activation or physical status. */
F04_API uint32_t f04_a2_ten_forward(F04Session*, F04A2TenForward*);

typedef struct {
    uint64_t start, end;
    uint32_t team, nominal_stations, protected_stations, covered_stations, protected_gaps;
} F04A2Watch;

/* Nominal cycle and effective gap report. Valid assignments and credentials
 * are prerequisites for coverage. */
F04_API uint32_t f04_a2_watch(F04Session*, uint64_t tick, F04A2Watch*);

/* The strings in a position page remain valid while the bridge is loaded. */
F04_API uint32_t f04_a2_create(uint32_t abi, const F04A2Config*, F04Session**);
F04_API uint32_t f04_a2_population(F04Session*, F04A2Population*);
F04_API uint32_t f04_a2_positions_page(F04Session*, uint64_t offset, F04A2Position*,
                                      uint64_t capacity, uint64_t* written, uint64_t* total);
/* Resolve an explicit imported identity or F04_A2_GUINAN_ID to an in-scope entity. */
F04_API uint32_t f04_a2_person(F04Session*, uint64_t identity, F04Ref*);
/* Trusted civil scheduling input. Daily seconds; (0,0) clears the reservation.
 * Changes never staff Ten Forward or confer a military role. */
F04_API uint32_t f04_a2_guinan_agenda(F04Session*, uint64_t revision, uint64_t start, uint64_t end);

#ifdef __cplusplus
}
#endif
