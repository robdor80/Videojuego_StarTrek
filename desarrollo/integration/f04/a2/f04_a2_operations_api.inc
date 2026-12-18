namespace {
const WorldState& a2_operations(F04Session* session) {
    const auto& world = session->c->world;
    need(a2_current(world),F04_SCOPE);
    return world;
}

const WorldState& a2_edit(F04Session* session,U revision) {
    const auto& world = a2_operations(session);
    need(revision == world.revision(),F04_STALE);
    return world;
}

U a2_scoped_person(F04Session* session,F04Ref handle) {
    need(handle.scope == session->scope && type(session->c->world,handle.id,"person"),F04_SCOPE);
    return handle.id;
}

void a2_commit(F04Session* session,std::unique_ptr<Campaign> candidate,uint32_t error=F04_INTERNAL) {
    need(schema(*candidate),error);
    session->c.swap(candidate);
    session->index_revision = UINT64_MAX;
}

U a2_record(F04Session* session,Campaign& candidate,const char* kind,U start,U end,
            U evidence,U person=0,U issuer=0) {
    const U record = make(candidate,*session->content.catalog(),kind);
    link(candidate,record,SHIP,1);
    if (person) link(candidate,record,PERSON,person);
    if (issuer) link(candidate,record,ISSUER,issuer);
    temporal(candidate,record,start,end);
    set(candidate,record,CAUSE,evidence);
    return record;
}

void a2_new_window(F04Session* session,U start,U end,U evidence) {
    need(start>=session->c->time.now() && start<end && end<=FOREVER && evidence && evidence<=FOREVER);
}

bool a2_relief_overlaps(const WorldState& w,const char* kind,U person,U station,U start,U end) {
    for (U record : all(w,kind))
        if ((ref(w,record,PERSON)==person || val(w,record,VALUE)==station) &&
            overlaps(start,end,val(w,record,START),val(w,record,END))) return true;
    return false;
}
}

uint32_t f04_a2_civil_page(F04Session* session,U offset,F04A2CivilProfessional* out,
                          U capacity,U* written,U* total) {
    if (!written || !total || (!out && capacity)) return F04_ARGUMENT;
    *written = *total = 0;
    return call(session,[&] {
        const auto& world = a2_operations(session);
        need(offset<=a2_civil_count);
        *total = a2_civil_count;
        *written = std::min(capacity,a2_civil_count-offset);
        for (U n=0;n<*written;++n) {
            const U ordinal = offset+n, identity = a2_civil_identity(ordinal);
            const auto team = ordinal<2 ? 0U : uint32_t(1+(ordinal-2)/3);
            const auto role = ordinal<2 ? uint32_t(F04_A2_TEN_FORWARD_HEAD+ordinal) :
                                         uint32_t(1+(ordinal-2)%3);
            out[n]={a2_identity(world,identity),identity,team,role};
        }
        return F04_OK;
    });
}

uint32_t f04_a2_civil_watch(F04Session* session,U tick,F04A2CivilWatch* out) {
    if (!out) return F04_ARGUMENT;
    *out={};
    return call(session,[&] {
        need(tick<=FOREVER-a2_watch);
        *out=a2_civil_coverage(a2_operations(session),tick);
        return F04_OK;
    });
}

uint32_t f04_a2_civil_agenda(F04Session* session,F04Ref chief,U revision,U start,U end) {
    return call(session,[&] {
        const auto& world = a2_edit(session,revision);
        const U person = a2_scoped_person(session,chief);
        need(a2_civil_ordinal(world,person)<2,F04_DENIED);
        need(a2_daily_agenda(start,end));
        if (val(world,person,AGENDA_START)==start && val(world,person,AGENDA_END)==end) return F04_OK;
        const U now=session->c->time.now();
        for (U record : all(world,"a2_civil_relief")) {
            const U first=val(world,record,START), last=val(world,record,END);
            if (ref(world,record,PERSON)!=person || last<=now) continue;
            need(first/a2_day==(last-1)/a2_day && first%a2_day>=start &&
                 last-(first/a2_day)*a2_day<=end,F04_OVERLAP);
        }
        auto candidate=std::make_unique<Campaign>(*session->c);
        set(*candidate,person,AGENDA_START,start);
        set(*candidate,person,AGENDA_END,end);
        a2_commit(session,std::move(candidate),F04_OVERLAP);
        return F04_OK;
    });
}

uint32_t f04_a2_record_absence(F04Session* session,const F04A2Absence* input) {
    if (!input) return F04_ARGUMENT;
    return call(session,[&] {
        const auto& world = a2_edit(session,input->revision);
        const U person = a2_scoped_person(session,input->person);
        a2_new_window(session,input->start,input->end,input->evidence);
        need(!input->reserved && input->reason>=F04_A2_ABSENT && input->reason<=F04_A2_AGENDA_CONFLICT);
        need(val(world,person,CATEGORY)!=3,F04_DENIED);
        for (U id : all(world,"a2_absence")) {
            if (ref(world,id,PERSON)!=person || val(world,id,CAUSE)!=input->evidence) continue;
            need(val(world,id,START)==input->start && val(world,id,END)==input->end &&
                 val(world,id,VALUE)==input->reason,F04_OVERLAP);
            return F04_OK;
        }
        auto candidate=std::make_unique<Campaign>(*session->c);
        const U id=a2_record(session,*candidate,"a2_absence",input->start,input->end,input->evidence,person);
        set(*candidate,id,VALUE,input->reason);
        a2_commit(session,std::move(candidate));
        return F04_OK;
    });
}

uint32_t f04_a2_clear_absence(F04Session* session,F04Ref handle,U revision,
                              U absence_evidence,U clearance_evidence) {
    return call(session,[&] {
        const auto& world=a2_edit(session,revision);
        const U person=a2_scoped_person(session,handle), now=session->c->time.now();
        need(absence_evidence && clearance_evidence && clearance_evidence<=FOREVER &&
             clearance_evidence!=absence_evidence);
        for (U id : all(world,"a2_absence")) {
            if (ref(world,id,PERSON)!=person || val(world,id,CAUSE)!=absence_evidence) continue;
            if (val(world,id,a2_clear_evidence)==clearance_evidence) return F04_OK;
            need(!has(world,id,a2_clear_at) && now<val(world,id,END),F04_EXPIRED);
            auto candidate=std::make_unique<Campaign>(*session->c);
            set(*candidate,id,a2_clear_at,now);
            set(*candidate,id,a2_clear_evidence,clearance_evidence);
            a2_commit(session,std::move(candidate));
            return F04_OK;
        }
        return F04_SCOPE;
    });
}

uint32_t f04_a2_civil_relief(F04Session* session,const F04A2Relief* input) {
    if (!input) return F04_ARGUMENT;
    return call(session,[&] {
        const auto& world = a2_edit(session,input->revision);
        const U issuer=a2_scoped_person(session,input->issuer), person=a2_scoped_person(session,input->substitute);
        a2_new_window(session,input->start,input->end,input->evidence);
        need(!input->reserved && input->arrived<=session->c->time.now());
        need(a2_civil_relief_valid(world,issuer,person,input->station,input->start,input->end,
                                   input->arrived,true),F04_UNAVAILABLE);
        need(!a2_relief_overlaps(world,"a2_civil_relief",person,input->station,input->start,input->end),F04_OVERLAP);
        auto candidate=std::make_unique<Campaign>(*session->c);
        const U id=a2_record(session,*candidate,"a2_civil_relief",input->start,input->end,input->evidence,person,issuer);
        set(*candidate,id,VALUE,input->station);
        set(*candidate,id,a2_arrived,input->arrived);
        a2_commit(session,std::move(candidate));
        return F04_OK;
    });
}

uint32_t f04_a2_civil_access(F04Session* session,F04Ref handle,uint32_t station) {
    return call(session,[&] {
        const auto& world=a2_operations(session);
        const U person=a2_scoped_person(session,handle), now=session->c->time.now();
        need(station==F04_A2_TEN_FORWARD || station==F04_A2_SECOND_BAR);
        const U ordinal=a2_civil_ordinal(world,person);
        need(ordinal<a2_civil_count && !a2_blocked(world,person,now,now+1),F04_DENIED);
        const auto watch=a2_civil_coverage(world,now);
        const U active=station==F04_A2_TEN_FORWARD ? watch.ten_forward : watch.second_bar;
        const U day_tick=now%a2_day;
        const bool chief=ordinal==station-1 && day_tick>=val(world,person,AGENDA_START) &&
                         day_tick<val(world,person,AGENDA_END);
        need(active==person || watch.support==person || chief,F04_DENIED);
        return F04_OK;
    });
}

uint32_t f04_a2_receive_transient(F04Session* session,U revision,uint32_t kind,U evidence,F04Ref* out) {
    if (!out) return F04_ARGUMENT;
    *out={};
    return call(session,[&] {
        const auto& world=a2_edit(session,revision);
        need(kind>=F04_A2_VISITOR && kind<=F04_A2_IN_CUSTODY && evidence && evidence<=FOREVER);
        U aboard=0;
        for (U person : all(world,"person")) aboard+=member(world,person);
        const U maximum=val(world,1,MAXIMUM);
        need(aboard<8192 && (!maximum || aboard<maximum),F04_CAPACITY);
        auto candidate=std::make_unique<Campaign>(*session->c);
        const U person=make(*candidate,*session->content.catalog(),"person");
        link(*candidate,person,SHIP,1);
        set(*candidate,person,MEMBER,1);
        set(*candidate,person,CATEGORY,3);
        for (Field field : {RANK,DEPT,QUAL,UNTIL}) set(*candidate,person,field,0);
        set(*candidate,person,a2_transient_kind,kind);
        set(*candidate,person,a2_intake,evidence);
        action(*candidate,person,PlaceEntityAction{EntityId{person},EntityId{1}});
        a2_commit(session,std::move(candidate));
        *out={session->scope,person};
        return F04_OK;
    });
}

uint32_t f04_a2_release_transient(F04Session* session,F04Ref handle,U revision,U evidence) {
    return call(session,[&] {
        const auto& world=a2_edit(session,revision);
        const U person=a2_scoped_person(session,handle);
        need(evidence && evidence<=FOREVER);
        need(member(world,person) && val(world,person,CATEGORY)==3,F04_DENIED);
        auto candidate=std::make_unique<Campaign>(*session->c);
        set(*candidate,person,MEMBER,0);
        set(*candidate,person,a2_release,evidence);
        action(*candidate,person,RemoveContainmentAction{EntityId{person}});
        a2_commit(session,std::move(candidate));
        return F04_OK;
    });
}

uint32_t f04_a2_bridge_coverage(F04Session* session,U tick,F04A2BridgeCoverage* out) {
    if (!out) return F04_ARGUMENT;
    *out={};
    return call(session,[&] {
        need(tick<=FOREVER-a2_watch);
        *out=a2_bridge_at(a2_operations(session),tick);
        return F04_OK;
    });
}

uint32_t f04_a2_location(F04Session* session,F04Ref handle,uint32_t* out) {
    if (!out) return F04_ARGUMENT;
    *out=0;
    return call(session,[&] {
        const auto& world=a2_operations(session);
        const U person=a2_scoped_person(session,handle);
        need(member(world,person),F04_SCOPE);
#ifdef F04_A2_ENABLE_FIXTURES
        *out=uint32_t(a2_location_at(world,person,session->c->time.now()));
#else
        *out=F04_A2_ENTERPRISE;
#endif
        return F04_OK;
    });
}

uint32_t f04_a2_move(F04Session* session,const F04A2Movement* input) {
    if (!input) return F04_ARGUMENT;
    return call(session,[&] {
        const auto& world=a2_edit(session,input->revision);
        const U issuer=a2_scoped_person(session,input->issuer);
        a2_new_window(session,input->depart,input->arrive,input->order);
        need(input->depart==session->c->time.now());
#ifdef F04_A2_ENABLE_FIXTURES
        const U op=input->operation;
        need(op && op<a2_route_mask.size() && input->destination==a2_route_target[op],F04_SCOPE);
        need(a2_can_order(world,issuer,F04_A2_FIXTURE_MOVEMENT_ORDERS,input->depart,input->arrive),F04_DENIED);
        need(a2_route_manifest(world,op,input->depart,input->arrive),F04_CAPACITY);
        auto candidate=std::make_unique<Campaign>(*session->c);
        const U id=a2_record(session,*candidate,"a2_route",input->depart,input->arrive,input->order,0,issuer);
        set(*candidate,id,OP,op);
        set(*candidate,id,VALUE,input->destination);
        a2_commit(session,std::move(candidate),F04_OVERLAP);
        return F04_OK;
#else
        (void)world;
        (void)issuer;
        // The navigation catalogue supplies no authorized A2 military route.
        return F04_REVIEW;
#endif
    });
}

#ifdef F04_A2_ENABLE_FIXTURES
uint32_t f04_a2_fixture_post(F04Session* session,const F04A2FixturePosting* input) {
    if (!input) return F04_ARGUMENT;
    return call(session,[&] {
        const auto& world=a2_edit(session,input->revision);
        const U person=a2_scoped_person(session,input->person);
        a2_new_window(session,input->valid_from,input->valid_until,input->evidence);
        need(!input->reserved && val(world,person,CATEGORY)==1,F04_DENIED);
        need(!a2_posting(world,person),F04_OVERLAP);
        need(!input->slot || a2_slot_spec(world,input->slot),F04_SCOPE);
        auto candidate=std::make_unique<Campaign>(*session->c);
        const U id=a2_record(session,*candidate,"a2_military_fixture",input->valid_from,input->valid_until,
                             input->evidence,person);
        if (input->slot) link(*candidate,id,SLOT,input->slot);
        set(*candidate,id,RANK,input->rank);
        set(*candidate,id,a2_division,input->division);
        set(*candidate,id,a2_authority,input->authority);
        set(*candidate,id,QUAL,input->credentials&FOREVER);
        set(*candidate,id,DEPT,input->credentials>>48);
        set(*candidate,id,UNTIL,input->valid_until);
        a2_commit(session,std::move(candidate),F04_ARGUMENT);
        return F04_OK;
    });
}

uint32_t f04_a2_fixture_revoke(F04Session* session,F04Ref handle,U revision,U evidence) {
    return call(session,[&] {
        const auto& world=a2_edit(session,revision);
        const U person=a2_scoped_person(session,handle), posting=a2_posting(world,person);
        const U now=session->c->time.now();
        need(evidence && evidence<=FOREVER);
        need(posting && now<val(world,posting,UNTIL),F04_REVOKED);
        auto candidate=std::make_unique<Campaign>(*session->c);
        set(*candidate,posting,UNTIL,now);
        const U absence=a2_record(session,*candidate,"a2_absence",now,FOREVER,evidence,person);
        set(*candidate,absence,VALUE,F04_A2_SECURITY_HOLD);
        a2_commit(session,std::move(candidate));
        return F04_OK;
    });
}

uint32_t f04_a2_fixture_relief(F04Session* session,const F04A2Relief* input) {
    if (!input) return F04_ARGUMENT;
    return call(session,[&] {
        const auto& world=a2_edit(session,input->revision);
        const U issuer=a2_scoped_person(session,input->issuer), person=a2_scoped_person(session,input->substitute);
        const U start=input->start,end=input->end,station=input->station;
        a2_new_window(session,start,end,input->evidence);
        need(!input->reserved && station<8 && start/a2_watch==(end-1)/a2_watch &&
             input->arrived<=session->c->time.now());
        need(a2_can_order(world,issuer,F04_A2_FIXTURE_BRIDGE_ORDERS,start,end),F04_DENIED);
        const U posting=a2_posting(world,person);
        need(a2_bridge_qualified(world,posting,station,true),F04_QUALIFICATION);
        need(a2_fitness(world,posting,start,end) && !a2_is_deployed(world,person,start) &&
             !a2_is_deployed(world,person,end-1),F04_UNAVAILABLE);
        const auto* billet=a2_slot_spec(world,ref(world,posting,SLOT));
        // A scheduled bridge holder cannot be drawn off another console or rest.
        need(!billet || !billet->team,F04_OVERLAP);
        const auto bridge=a2_bridge_at(world,start);
        need(!bridge.occupants[station],F04_OVERLAP);
        need(!a2_relief_overlaps(world,"a2_bridge_relief",person,station,start,end),F04_OVERLAP);
        auto candidate=std::make_unique<Campaign>(*session->c);
        const U id=a2_record(session,*candidate,"a2_bridge_relief",start,end,input->evidence,person,issuer);
        set(*candidate,id,VALUE,station);
        set(*candidate,id,a2_arrived,input->arrived);
        a2_commit(session,std::move(candidate));
        return F04_OK;
    });
}

uint32_t f04_a2_fixture_critical(F04Session* session,F04Ref handle,U revision,U start,U end,
                                 uint32_t mask,U evidence) {
    return call(session,[&] {
        const auto& world=a2_edit(session,revision);
        const U issuer=a2_scoped_person(session,handle);
        a2_new_window(session,start,end,evidence);
        need(mask && !(mask&~0xf0U));
        need(a2_can_order(world,issuer,F04_A2_FIXTURE_BRIDGE_ORDERS,start,end),F04_DENIED);
        auto candidate=std::make_unique<Campaign>(*session->c);
        const U id=a2_record(session,*candidate,"a2_critical",start,end,evidence,0,issuer);
        set(*candidate,id,VALUE,mask);
        a2_commit(session,std::move(candidate));
        return F04_OK;
    });
}

uint32_t f04_a2_fixture_command_relay(F04Session* session,const F04A2FixtureCommandRelay* input) {
    if (!input) return F04_ARGUMENT;
    return call(session,[&] {
        const auto& world=a2_edit(session,input->revision);
        const U issuer=a2_scoped_person(session,input->issuer), ops=a2_scoped_person(session,input->ops),
                technical=a2_scoped_person(session,input->technical_relief);
        const U start=input->start, end=input->end, now=session->c->time.now();
        a2_new_window(session,start,end,input->evidence);
        need(start/a2_watch==(end-1)/a2_watch && input->ops_arrived<=now &&
             input->technical_arrived<=now);
        need(a2_can_order(world,issuer,F04_A2_FIXTURE_BRIDGE_ORDERS,start,end),F04_DENIED);
        need(a2_relay_qualified(world,ops,technical,start),F04_QUALIFICATION);
        need(a2_fitness(world,a2_posting(world,ops),start,end) &&
             a2_fitness(world,a2_posting(world,technical),start,end) &&
             !a2_is_deployed(world,technical,start) && !a2_is_deployed(world,technical,end-1),
             F04_UNAVAILABLE);
        const auto bridge=a2_bridge_at(world,start);
        need(!bridge.occupants[0] && bridge.occupants[1]==ops,F04_OVERLAP);
        const auto* donor=std::find(std::begin(bridge.occupants),std::end(bridge.occupants),technical);
        if (donor!=std::end(bridge.occupants)) {
            const U station=donor-bridge.occupants;
            need(!(bridge.protected_mask&(1U<<station)),F04_SAFETY);
            for (U id : all(world,"a2_critical"))
                if ((val(world,id,VALUE)&(1U<<station)) &&
                    overlaps(start,end,val(world,id,START),val(world,id,END))) throw Denial{F04_SAFETY};
        }
        auto candidate=std::make_unique<Campaign>(*session->c);
        const U id=a2_record(session,*candidate,"a2_command_relay",start,end,input->evidence,ops,issuer);
        link(*candidate,id,TARGET,technical);
        set(*candidate,id,a2_arrived,input->ops_arrived);
        set(*candidate,id,a2_secondary_arrival,input->technical_arrived);
        a2_commit(session,std::move(candidate),F04_OVERLAP);
        return F04_OK;
    });
}
#endif
