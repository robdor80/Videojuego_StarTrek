// The operational ledger uses Core-owned, strictly shaped records. The
// production bridge rejects archives containing synthetic military evidence.
constexpr Field a2_arrived = static_cast<Field>(193);
constexpr Field a2_authority = static_cast<Field>(194);
constexpr Field a2_division = static_cast<Field>(195);

constexpr Field a2_clear_at = static_cast<Field>(199);
constexpr Field a2_clear_evidence = static_cast<Field>(200);
constexpr Field a2_secondary_arrival = static_cast<Field>(201);

bool a2_operation_shape(const WorldState& w, U id, std::set<U>& fields,
                        std::set<U>& required, std::set<U>& refs, std::set<U>& needed) {
    if (type(w,id,"a2_absence")) {
        required = {START,END,STATE,CAUSE,VALUE}; needed = {SHIP,PERSON};
        fields = required; fields.insert({a2_clear_at,a2_clear_evidence}); refs = needed;
        return true;
    } else if (type(w,id,"a2_civil_relief")) {
        fields = {START,END,STATE,CAUSE,VALUE,a2_arrived}; refs = {SHIP,PERSON,ISSUER};
#ifdef F04_A2_ENABLE_FIXTURES
    } else if (type(w,id,"a2_military_fixture")) {
        fields = {START,END,STATE,CAUSE,RANK,QUAL,DEPT,UNTIL,a2_authority,a2_division}; refs = {SHIP,PERSON};
        // A reserve may hold verified qualifications without holding a billet.
        required = fields; needed = refs; refs.insert(SLOT);
        return true;
    } else if (type(w,id,"a2_route")) {
        fields = {START,END,STATE,CAUSE,OP,VALUE}; refs = {SHIP,ISSUER};
    } else if (type(w,id,"a2_bridge_relief")) {
        fields = {START,END,STATE,CAUSE,VALUE,a2_arrived}; refs = {SHIP,PERSON,ISSUER};
    } else if (type(w,id,"a2_critical")) {
        fields = {START,END,STATE,CAUSE,VALUE}; refs = {SHIP,ISSUER};
    } else if (type(w,id,"a2_command_relay")) {
        fields = {START,END,STATE,CAUSE,a2_arrived,a2_secondary_arrival};
        refs = {SHIP,PERSON,ISSUER,TARGET};
#endif
    } else {
        return false;
    }
    required = fields; needed = refs;
    return true;
}

bool a2_blocked(const WorldState& w, U person, U start, U end) {
    for (U record : all(w,"a2_absence"))
        if (ref(w,record,PERSON) == person) {
            const U first=val(w,record,START);
            const U last=has(w,record,a2_clear_at) ? val(w,record,a2_clear_at) : val(w,record,END);
            if (first<last && overlaps(start,end,first,last)) return true;
        }
    return false;
}

U a2_civil_ordinal(const WorldState& w, U person) {
    if (!type(w,person,"person") || val(w,person,CATEGORY) != 2) return a2_civil_count;
    const U identity = val(w,person,a2_person_id);
    if (identity == F04_A2_GUINAN_ID) return 0;
    return a2_reserved_civil(identity) ? identity - a2_civil_base : a2_civil_count;
}

U a2_rostered_civil(const WorldState& w, U tick, U role) {
    return a2_identity(w,a2_civil_identity(2 + (a2_team(tick)-1)*3 + (role-1)));
}

bool a2_civil_relief_valid(const WorldState& w, U issuer, U person, U role, U start, U end,
                           U arrived, bool check_holds) {
    if (role < F04_A2_TEN_FORWARD || role > F04_A2_SECOND_BAR || start >= end ||
        start/a2_watch != (end-1)/a2_watch || arrived > start ||
        a2_civil_ordinal(w,issuer) != role-1 ||
        a2_civil_ordinal(w,person) >= a2_civil_count) return false;
    if (check_holds && (a2_blocked(w,issuer,start,end) || a2_blocked(w,person,start,end) ||
        !a2_blocked(w,a2_rostered_civil(w,start,role),start,end))) return false;
    if (person == a2_rostered_civil(w,start,F04_A2_CIVIL_SUPPORT)) return true;
    if (person != issuer) return false;
    if (!check_holds) return true;
    const U opening = val(w,person,AGENDA_START), closing = val(w,person,AGENDA_END);
    return start/a2_day == (end-1)/a2_day && start%a2_day >= opening &&
           end - (start/a2_day)*a2_day <= closing;
}

F04A2CivilWatch a2_civil_coverage(const WorldState& w, U tick) {
    F04A2CivilWatch result{};
    result.start = tick - tick%a2_watch;
    result.end = result.start + a2_watch;
    result.team = a2_team(tick);
    std::array<U*,3> outputs{&result.ten_forward,&result.second_bar,&result.support};
    for (U n=0; n<outputs.size(); ++n) {
        const U person = a2_rostered_civil(w,tick,n+1);
        if (!a2_blocked(w,person,tick,tick+1)) *outputs[n] = person;
    }
    for (U record : all(w,"a2_civil_relief")) {
        if (!window(w,record,tick)) continue;
        const U role = val(w,record,VALUE), person = ref(w,record,PERSON);
        if (*outputs[role-1] || a2_blocked(w,person,tick,tick+1) ||
            a2_blocked(w,ref(w,record,ISSUER),tick,tick+1)) continue;
        if (result.support == person) result.support = 0;
        *outputs[role-1] = person;
    }
    if (!result.ten_forward) result.human_gap_mask |= 1;
    if (!result.second_bar) result.human_gap_mask |= 2;
    result.automated_mask = result.human_gap_mask; // logical automated service mode
    return result;
}

#ifdef F04_A2_ENABLE_FIXTURES
#include "f04_a2_military_fixture.inc"
#else
bool a2_is_deployed(const WorldState&, U, U) { return false; }
#endif

U a2_slot_occupant(const WorldState& w,U slot) {
#ifdef F04_A2_ENABLE_FIXTURES
    for (U posting : all(w,"a2_military_fixture"))
        if (ref(w,posting,SLOT)==slot) return ref(w,posting,PERSON);
#else
    (void)w;
    (void)slot;
#endif
    return 0;
}

bool a2_operations_schema(const WorldState& w, U now) {
    std::set<std::pair<U,U>> holds;
    for (U id : all(w,"a2_absence")) {
        const U person=ref(w,id,PERSON), evidence=val(w,id,CAUSE);
        const bool cleared=has(w,id,a2_clear_at);
        if (!holds.emplace(person,evidence).second ||
            cleared!=has(w,id,a2_clear_evidence) ||
            (cleared && (!val(w,id,a2_clear_evidence) || val(w,id,a2_clear_evidence)==evidence ||
                        val(w,id,a2_clear_at)>now || val(w,id,a2_clear_at)>=val(w,id,END)))) return false;
        const U reason = val(w,id,VALUE);
        if (val(w,id,STATE) != ACTIVE || !val(w,id,CAUSE) || reason < F04_A2_ABSENT ||
            reason > F04_A2_AGENDA_CONFLICT || val(w,ref(w,id,PERSON),CATEGORY) == 3) return false;
    }
    std::map<U,std::vector<std::pair<U,U>>> assignments;
    for (U id : all(w,"a2_civil_relief")) {
        const U start = val(w,id,START), end = val(w,id,END), person = ref(w,id,PERSON);
        const U role = val(w,id,VALUE);
        if (val(w,id,STATE) != ACTIVE || !val(w,id,CAUSE) ||
            !a2_civil_relief_valid(w,ref(w,id,ISSUER),person,role,start,end,val(w,id,a2_arrived),false))
            return false;
        assignments[person].emplace_back(start,end);
        assignments[FOREVER-role].emplace_back(start,end);
    }
    for (auto& [key,intervals] : assignments) {
        std::sort(intervals.begin(),intervals.end());
        for (size_t i=1;i<intervals.size();++i)
            if (intervals[i-1].second > intervals[i].first) return false;
    }
#ifdef F04_A2_ENABLE_FIXTURES
    return a2_fixture_schema(w,now);
#else
    (void)now;
    return true;
#endif
}

F04A2BridgeCoverage a2_bridge_at(const WorldState& w, U tick) {
    F04A2BridgeCoverage out{};
    out.watch_start = tick - tick%a2_watch;
    out.watch_end = out.watch_start + a2_watch;
    out.team = a2_team(tick);
    out.protected_mask = 0x0f;
    out.gap_mask = 0xff;
#ifdef F04_A2_ENABLE_FIXTURES
    a2_fixture_bridge_at(w,tick,out);
#else
    (void)w;
#endif
    out.restricted_mask = out.protected_mask & out.gap_mask;
    return out;
}

U a2_effective_commander(const WorldState& w,U tick) {
    return a2_current(w) ? a2_bridge_at(w,tick).commander : commander(w,tick);
}

void a2_watch_coverage(const WorldState& w, U tick, F04A2Watch& out) {
    const auto bridge = a2_bridge_at(w,tick);
    out.covered_stations = 8 - std::popcount(bridge.gap_mask);
    out.protected_gaps = std::popcount(bridge.restricted_mask);
    out.protected_stations = std::popcount(bridge.protected_mask);
}
