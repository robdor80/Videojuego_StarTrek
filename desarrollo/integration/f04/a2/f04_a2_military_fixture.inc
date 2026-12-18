// Compiled only for the isolated F04 logical verification build.
constexpr std::array<std::string_view,8> a2_stations{
    "commanding_officer","ops","conn","tactical","communications","sensors","science","engineering_aux"
};
constexpr U a2_credential(U id) { return U{1} << id; }
constexpr U a2_fixture_flags = F04_A2_FIXTURE_BRIDGE_ORDERS | F04_A2_FIXTURE_MOVEMENT_ORDERS |
    F04_A2_FIXTURE_MODULE_MANIFEST | F04_A2_FIXTURE_ENGINEERING;
constexpr U a2_fixture_credentials = ((U{1} << 58)-1) & ~((U{1} << 8)-1) &
    ~(U{7} << 45);

const A2Position* a2_slot_spec(const WorldState& w,U slot) {
    if (!slot) return nullptr;
    const auto slots = all(w,"slot");
    const auto index = std::lower_bound(slots.begin(),slots.end(),slot);
    return index != slots.end() && *index == slot ? &a2_positions[index-slots.begin()] : nullptr;
}

U a2_station(const A2Position& position) {
    return std::find(a2_stations.begin(),a2_stations.end(),position.station)-a2_stations.begin();
}

U a2_posting(const WorldState& w,U person) {
    for (U id : all(w,"a2_military_fixture"))
        if (ref(w,id,PERSON) == person) return id;
    return 0;
}

U a2_credentials(const WorldState& w,U posting) {
    return val(w,posting,QUAL) | (val(w,posting,DEPT) << 48);
}

bool a2_fitness(const WorldState& w,U posting,U start,U end) {
    return posting && val(w,posting,START) <= start && end <= val(w,posting,END) &&
           end <= val(w,posting,UNTIL) && !a2_blocked(w,ref(w,posting,PERSON),start,end);
}

bool a2_bridge_qualified(const WorldState& w,U posting,U station,bool temporary) {
    constexpr std::array<U,8> ranks{3,2,1,2,1,1,2,2};
    constexpr std::array<U,8> divisions{0,0,1,2,2,3,3,2};
    constexpr std::array<U,8> qualifications{
        a2_credential(F04_A2_C_COMMAND),
        a2_credential(F04_A2_C_OPS)|a2_credential(F04_A2_C_COMMAND),
        a2_credential(F04_Q_HELM)|a2_credential(F04_A2_C_NAVIGATION),
        a2_credential(F04_Q_TACTICAL)|a2_credential(F04_Q_INTERIOR_SECURITY),
        a2_credential(F04_Q_COMMUNICATIONS),
        a2_credential(F04_A2_C_SENSORS),
        a2_credential(F04_A2_C_SCIENCE)|a2_credential(F04_A2_C_SCIENCE_EXPERIENCE)|
            a2_credential(F04_A2_C_F11_SCIENCE_REVIEW),
        a2_credential(F04_A2_C_ENGINEERING)|a2_credential(F04_A2_C_ENGINEERING_EXPERIENCE)|
            a2_credential(F04_A2_C_F11_ENGINEERING_REVIEW),
    };
    if (!posting || station >= ranks.size()) return false;
    const U granted = a2_credentials(w,posting);
    if (station == 1 && temporary)
        return (granted & a2_credential(F04_A2_C_OPS)) != 0;
    return val(w,posting,RANK) >= ranks[station] &&
           (!divisions[station] || val(w,posting,a2_division) == divisions[station]) &&
           (granted & qualifications[station]) == qualifications[station] &&
           (station != 7 || (val(w,posting,a2_authority)&F04_A2_FIXTURE_ENGINEERING));
}

bool a2_can_order(const WorldState& w,U person,U kind,U start,U end) {
    const U p = a2_posting(w,person);
    return a2_fitness(w,p,start,end) && a2_bridge_qualified(w,p,0,false) &&
           (val(w,p,a2_authority) & kind);
}

bool a2_relay_qualified(const WorldState& w,U ops,U technical,U start) {
    if (ops==technical || !type(w,technical,"person")) return false;
    const U ops_post=a2_posting(w,ops), technical_post=a2_posting(w,technical);
    const auto* ops_slot=a2_slot_spec(w,ref(w,ops_post,SLOT));
    const auto* technical_slot=a2_slot_spec(w,ref(w,technical_post,SLOT));
    const U team=a2_team(start);
    return ops_slot && ops_slot->team==team && a2_station(*ops_slot)==1 &&
           a2_bridge_qualified(w,ops_post,1,false) &&
           a2_bridge_qualified(w,technical_post,1,true) &&
           (!technical_slot || !technical_slot->team ||
            (technical_slot->team==team && a2_station(*technical_slot)>=4));
}

constexpr std::array<U,9> a2_route_mask{0,1,2,3,1,2,3,4,4};
constexpr std::array<U,9> a2_route_target{
    0,F04_A2_DEFIANT_MISSION,F04_A2_INFANTRY_MISSION,F04_A2_DEFIANT_MISSION,
    F04_A2_DEFIANT_DOCKED,F04_A2_ENTERPRISE,F04_A2_ENTERPRISE,F04_A2_SEPARATED_MODULE,
    F04_A2_ENTERPRISE
};

U a2_party(const WorldState& w,U posting) {
    const auto* slot = a2_slot_spec(w,ref(w,posting,SLOT));
    if (slot && slot->group == F04_A2_DEFIANT_EMBARKABLE) return 1;
    if (slot && slot->group == F04_A2_INFANTRY) return 2;
    return (val(w,posting,a2_authority)&F04_A2_FIXTURE_MODULE_MANIFEST) ? 4 : 0;
}

U a2_location_at(const WorldState& w,U person,U tick) {
    const U posting = a2_posting(w,person);
    const auto* slot = a2_slot_spec(w,ref(w,posting,SLOT));
    if (slot && slot->group == F04_A2_DEFIANT_CONTROL) return F04_A2_CONTROL_ROOM;
    const U party = a2_party(w,posting);
    U location = party==1 ? F04_A2_DEFIANT_DOCKED : F04_A2_ENTERPRISE;
    for (U record : all(w,"a2_route")) {
        const U op = val(w,record,OP);
        if (!(a2_route_mask[op] & party) || tick < val(w,record,START)) continue;
        if (tick < val(w,record,END)) return F04_A2_IN_TRANSIT;
        if (op == F04_A2_SEND_JOINT) location = F04_A2_DEFIANT_MISSION;
        else if (op == F04_A2_RETURN_JOINT)
            location = party==1 ? F04_A2_DEFIANT_DOCKED : F04_A2_ENTERPRISE;
        else location = a2_route_target[op];
    }
    return location;
}

bool a2_is_deployed(const WorldState& w,U person,U tick) {
    const U location = a2_location_at(w,person,tick);
    return location >= F04_A2_DEFIANT_MISSION;
}

bool a2_route_manifest(const WorldState& w,U op,U start,U end) {
    const U mask = a2_route_mask[op];
    U def = 0, inf = 0, module = 0;
    for (U posting : all(w,"a2_military_fixture")) {
        const U party = a2_party(w,posting);
        if (!(party & mask)) continue;
        if (!a2_fitness(w,posting,start,end)) return false;
        def += party==1;
        inf += party==2;
        module += party==4;
    }
    return (!(mask&1) || def==43) && (!(mask&2) || inf==42) &&
           (!(mask&4) || (module && module<=1282));
}

void a2_fixture_bridge_at(const WorldState& w,U tick,F04A2BridgeCoverage& view) {
    for (U id : all(w,"a2_critical"))
        if (window(w,id,tick)) view.protected_mask |= val(w,id,VALUE);
    for (U posting : all(w,"a2_military_fixture")) {
        if (!a2_fitness(w,posting,tick,tick+1)) continue;
        const auto* slot = a2_slot_spec(w,ref(w,posting,SLOT));
        if (!slot || slot->team != view.team) continue;
        const U station = a2_station(*slot), person = ref(w,posting,PERSON);
        if (a2_bridge_qualified(w,posting,station,false) && !a2_is_deployed(w,person,tick) &&
            (station != 0 || (val(w,posting,a2_authority)&F04_A2_FIXTURE_BRIDGE_ORDERS)))
            view.occupants[station] = person;
    }
    for (U record : all(w,"a2_bridge_relief")) {
        if (!window(w,record,tick)) continue;
        const U station = val(w,record,VALUE), person = ref(w,record,PERSON);
        if (view.occupants[station] || !a2_fitness(w,a2_posting(w,person),tick,tick+1) ||
            a2_is_deployed(w,person,tick) ||
            std::find(std::begin(view.occupants),std::end(view.occupants),person) !=
                std::end(view.occupants)) continue;
        view.occupants[station] = person;
    }
    for (U record : all(w,"a2_command_relay")) {
        if (!window(w,record,tick) || view.occupants[0]) continue;
        const U ops=ref(w,record,PERSON), technical=ref(w,record,TARGET);
        if (view.occupants[1]!=ops || !a2_fitness(w,a2_posting(w,technical),tick,tick+1) ||
            a2_is_deployed(w,technical,tick)) continue;
        auto* donor=std::find(std::begin(view.occupants),std::end(view.occupants),technical);
        if (donor!=std::end(view.occupants)) {
            const U station=donor-view.occupants;
            if (view.protected_mask&(1U<<station)) continue;
            *donor=0;
        }
        view.occupants[0]=ops;
        view.occupants[1]=technical;
    }
    for (U i=0;i<8;++i) if (view.occupants[i]) view.gap_mask &= ~(1U<<i);
    view.commander = view.occupants[0];
}

bool a2_fixture_schema(const WorldState& w,U now) {
    std::set<U> people,slots;
    for (U id : all(w,"a2_military_fixture")) {
        const U person = ref(w,id,PERSON), slot = ref(w,id,SLOT);
        const U rank = val(w,id,RANK), division = val(w,id,a2_division), flags = val(w,id,a2_authority);
        if (val(w,id,STATE) != ACTIVE || !val(w,id,CAUSE) || val(w,person,CATEGORY) != 1 ||
            !people.insert(person).second || (slot && !slots.insert(slot).second) ||
            rank < F04_A2_ENSIGN || rank > F04_A2_CAPTAIN_RANK ||
            division < F04_A2_DIV_COMMAND || division > F04_A2_DIV_SCIENCES ||
            (flags & ~a2_fixture_flags) || (a2_credentials(w,id)&~a2_fixture_credentials) ||
            val(w,id,DEPT) >= (U{1}<<10) || val(w,id,UNTIL) > val(w,id,END)) return false;
        if (flags & F04_A2_FIXTURE_MODULE_MANIFEST) {
            const auto* spec = a2_slot_spec(w,slot);
            if (!spec || spec->team || spec->group != F04_A2_ORDINARY) return false;
        }
    }

    std::set<U> orders;
    std::array<U,3> arrival{};
    std::array<U,3> away_since{};
    // Each party is a distinct stream. Reject impossible arrivals, duplicate
    // orders, missing manifests and a return that does not match departure.
    for (U id : all(w,"a2_route")) {
        const U op = val(w,id,OP), start = val(w,id,START), end = val(w,id,END);
        if (!op || op >= a2_route_mask.size() || val(w,id,STATE) != ACTIVE || start > now ||
            !val(w,id,CAUSE) || !orders.insert(val(w,id,CAUSE)).second ||
            val(w,id,VALUE) != a2_route_target[op]) return false;
        const U authority = a2_posting(w,ref(w,id,ISSUER));
        if (!a2_bridge_qualified(w,authority,0,false) ||
            !(val(w,authority,a2_authority)&F04_A2_FIXTURE_MOVEMENT_ORDERS)) return false;
        const bool outbound = op <= F04_A2_SEND_JOINT || op == F04_A2_SEPARATE;
        for (U i=0;i<3;++i) if (a2_route_mask[op]&(U{1}<<i)) {
            if (start < arrival[i] || outbound == (away_since[i]!=0)) return false;
            if (!outbound && ((op == F04_A2_RETURN_JOINT) != (away_since[i] == F04_A2_SEND_JOINT)))
                return false;
            U count=0;
            for (U posting : all(w,"a2_military_fixture"))
                if (a2_party(w,posting)==(U{1}<<i)) {
                    if (posting >= id || val(w,posting,START)>start || val(w,posting,END)<end)
                        return false;
                    ++count;
                }
            if ((i==0 && count!=43) || (i==1 && count!=42) || (i==2 && !count)) return false;
            arrival[i]=end;
            away_since[i]=outbound ? op : 0;
        }
    }
    for (U id : all(w,"a2_critical")) {
        const U posting = a2_posting(w,ref(w,id,ISSUER)), mask = val(w,id,VALUE);
        if (val(w,id,STATE)!=ACTIVE || !val(w,id,CAUSE) || !mask || (mask&~0xf0ULL) ||
            !a2_bridge_qualified(w,posting,0,false) ||
            !(val(w,posting,a2_authority)&F04_A2_FIXTURE_BRIDGE_ORDERS)) return false;
    }

    std::map<U,std::vector<std::pair<U,U>>> assignments;
    for (U id : all(w,"a2_bridge_relief")) {
        const U person = ref(w,id,PERSON), station = val(w,id,VALUE), start = val(w,id,START),
                end = val(w,id,END), issuer = a2_posting(w,ref(w,id,ISSUER));
        if (val(w,id,STATE)!=ACTIVE || !val(w,id,CAUSE) || val(w,id,a2_arrived)>start ||
            start/a2_watch!=(end-1)/a2_watch ||
            !a2_bridge_qualified(w,a2_posting(w,person),station,true) ||
            !a2_bridge_qualified(w,issuer,0,false) ||
            !(val(w,issuer,a2_authority)&F04_A2_FIXTURE_BRIDGE_ORDERS)) return false;
        assignments[person].emplace_back(start,end);
        assignments[FOREVER-station].emplace_back(start,end);
    }
    for (U id : all(w,"a2_command_relay")) {
        const U start=val(w,id,START), end=val(w,id,END), ops=ref(w,id,PERSON),
                technical=ref(w,id,TARGET), issuer=a2_posting(w,ref(w,id,ISSUER));
        if (val(w,id,STATE)!=ACTIVE || !val(w,id,CAUSE) || val(w,id,a2_arrived)>start ||
            val(w,id,a2_secondary_arrival)>start || start/a2_watch!=(end-1)/a2_watch ||
            !a2_relay_qualified(w,ops,technical,start) || !a2_bridge_qualified(w,issuer,0,false) ||
            !(val(w,issuer,a2_authority)&F04_A2_FIXTURE_BRIDGE_ORDERS)) return false;
        for (U participant : {ops,technical,FOREVER,FOREVER-1})
            assignments[participant].emplace_back(start,end);
    }
    for (auto& [key,intervals] : assignments) {
        std::sort(intervals.begin(),intervals.end());
        for (size_t i=1;i<intervals.size();++i)
            if (intervals[i-1].second > intervals[i].first) return false;
    }
    return true;
}
