#pragma once
#include "f04_enterprise_d_a2.h"

#ifdef __cplusplus
extern "C" {
#endif

enum {
    F04_A2_RESTORATION_PROFESSIONAL = 8,
    F04_A2_TEN_FORWARD = 1, F04_A2_SECOND_BAR = 2, F04_A2_CIVIL_SUPPORT = 3,
    F04_A2_TEN_FORWARD_HEAD = 4, F04_A2_SECOND_BAR_HEAD = 5,
    F04_A2_ABSENT = 1, F04_A2_MEDICAL_HOLD = 2, F04_A2_SECURITY_HOLD = 3,
    F04_A2_S22_HOLD = 4, F04_A2_AGENDA_CONFLICT = 5,
    F04_A2_VISITOR = 1, F04_A2_RESCUED = 2, F04_A2_IN_CUSTODY = 3,
    F04_A2_ENTERPRISE = 1, F04_A2_CONTROL_ROOM = 2, F04_A2_DEFIANT_DOCKED = 3,
    F04_A2_DEFIANT_MISSION = 4, F04_A2_INFANTRY_MISSION = 5,
    F04_A2_SEPARATED_MODULE = 6, F04_A2_IN_TRANSIT = 7,
    F04_A2_SEND_DEF = 1, F04_A2_SEND_INF = 2, F04_A2_SEND_JOINT = 3,
    F04_A2_RETURN_DEF = 4, F04_A2_RETURN_INF = 5, F04_A2_RETURN_JOINT = 6,
    F04_A2_SEPARATE = 7, F04_A2_REUNITE = 8,
    F04_A2_ENSIGN = 1, F04_A2_LIEUTENANT = 2, F04_A2_LIEUTENANT_COMMANDER = 3,
    F04_A2_COMMANDER_RANK = 4, F04_A2_CAPTAIN_RANK = 5,
    F04_A2_DIV_COMMAND = 1, F04_A2_DIV_OPERATIONS = 2, F04_A2_DIV_SCIENCES = 3,
    F04_A2_FIXTURE_BRIDGE_ORDERS = 1, F04_A2_FIXTURE_MOVEMENT_ORDERS = 2,
    F04_A2_FIXTURE_MODULE_MANIFEST = 4, F04_A2_FIXTURE_ENGINEERING = 8
};

/* Stable catalogue indices for STL. Numeric values below 48 use the existing
 * F04 qualification vocabulary. Records issued by the fixture path are scoped
 * to that build and never provide institutional evidence. */
enum F04A2Credential {
    F04_A2_C_COMMAND = 48, F04_A2_C_OPS, F04_A2_C_NAVIGATION, F04_A2_C_SENSORS,
    F04_A2_C_SCIENCE, F04_A2_C_ENGINEERING, F04_A2_C_SCIENCE_EXPERIENCE,
    F04_A2_C_ENGINEERING_EXPERIENCE, F04_A2_C_F11_SCIENCE_REVIEW,
    F04_A2_C_F11_ENGINEERING_REVIEW
};

typedef struct {
    uint64_t person, identity;
    uint32_t team, role;
} F04A2CivilProfessional;

typedef struct {
    uint64_t start, end, ten_forward, second_bar, support;
    uint32_t team, human_gap_mask, automated_mask;
} F04A2CivilWatch;

typedef struct {
    F04Ref person;
    uint64_t revision, start, end, evidence;
    uint32_t reason, reserved;
} F04A2Absence;

typedef struct {
    F04Ref issuer, substitute;
    uint64_t revision, start, end, arrived, evidence;
    uint32_t station, reserved;
} F04A2Relief;

typedef struct {
    uint64_t watch_start, watch_end, occupants[8], commander;
    uint32_t team, protected_mask, gap_mask, restricted_mask;
} F04A2BridgeCoverage;

typedef struct {
    F04Ref issuer;
    uint64_t revision, depart, arrive, order;
    uint32_t operation, destination;
} F04A2Movement;

/* The roster is immutable. Daily agendas are only editable for each chief,
 * through the trusted civil scheduler or the pre-existing Guinan entry point. */
F04_API uint32_t f04_a2_civil_page(F04Session*, uint64_t offset, F04A2CivilProfessional*,
                                  uint64_t capacity, uint64_t* written, uint64_t* total);
F04_API uint32_t f04_a2_civil_watch(F04Session*, uint64_t tick, F04A2CivilWatch*);
F04_API uint32_t f04_a2_civil_agenda(F04Session*, F04Ref chief, uint64_t revision,
                                    uint64_t start, uint64_t end);
/* Trusted time/availability input. Medical, security and S22 holds take
 * precedence over civil assignments. The service layer cannot clear them. */
F04_API uint32_t f04_a2_record_absence(F04Session*, const F04A2Absence*);
/* The originating trusted integration supplies independent clearance evidence. */
F04_API uint32_t f04_a2_clear_absence(F04Session*, F04Ref, uint64_t revision,
                                     uint64_t absence_evidence, uint64_t clearance_evidence);
/* Local staff permissions; physical doors and security workflows are external. */
F04_API uint32_t f04_a2_civil_access(F04Session*, F04Ref, uint32_t station);
/* Trusted temporary intake and departure. Evidence describes the originating
 * visitor/rescue/custody authorization. A departure uses the returned ref. */
F04_API uint32_t f04_a2_receive_transient(F04Session*, uint64_t revision, uint32_t kind,
                                          uint64_t evidence, F04Ref* out);
F04_API uint32_t f04_a2_release_transient(F04Session*, F04Ref, uint64_t revision, uint64_t evidence);
F04_API uint32_t f04_a2_civil_relief(F04Session*, const F04A2Relief*);
F04_API uint32_t f04_a2_move(F04Session*, const F04A2Movement*);
F04_API uint32_t f04_a2_location(F04Session*, F04Ref, uint32_t* location);
F04_API uint32_t f04_a2_bridge_coverage(F04Session*, uint64_t tick, F04A2BridgeCoverage*);

#ifdef F04_A2_ENABLE_FIXTURES
typedef struct {
    F04Ref person;
    uint64_t revision, slot, valid_from, valid_until, credentials, evidence;
    uint32_t rank, division, authority, reserved;
} F04A2FixturePosting;

typedef struct {
    F04Ref issuer, ops, technical_relief;
    uint64_t revision, start, end, ops_arrived, technical_arrived, evidence;
} F04A2FixtureCommandRelay;

F04_API uint32_t f04_a2_fixture_post(F04Session*, const F04A2FixturePosting*);
F04_API uint32_t f04_a2_fixture_revoke(F04Session*, F04Ref, uint64_t revision, uint64_t evidence);
F04_API uint32_t f04_a2_fixture_relief(F04Session*, const F04A2Relief*);
F04_API uint32_t f04_a2_fixture_command_relay(F04Session*, const F04A2FixtureCommandRelay*);
F04_API uint32_t f04_a2_fixture_critical(F04Session*, F04Ref, uint64_t revision,
                                        uint64_t start, uint64_t end, uint32_t mask, uint64_t evidence);
#endif

#ifdef __cplusplus
}
#endif
