using CivilRoster=std::array<F04A2CivilProfessional,20>;
CivilRoster civil_roster(F04Session* session) {
    CivilRoster roster{};
    U written{}, total{};
    check(f04_a2_civil_page(session,0,roster.data(),roster.size(),&written,&total)==F04_OK &&
          written==roster.size() && total==written,"20 author-approved professional identities");
    return roster;
}

F04A2CivilWatch civil_watch(F04Session* session,U now) {
    F04A2CivilWatch coverage{};
    check(f04_a2_civil_watch(session,now,&coverage)==F04_OK,"civil watch");
    return coverage;
}

F04Ref scoped(F04Session* session,U id) { return {handles(session).ship.scope,id}; }

void hold(F04Session* session,F04Ref person,U start,U end,U evidence,uint32_t reason) {
    const F04A2Absence input{person,stats(session).revision,start,end,evidence,reason,0};
    check(f04_a2_record_absence(session,&input)==F04_OK,"availability recorded");
}

void civil_relief(F04Session* session,U issuer,U person,U start,U end,U evidence,
                  uint32_t station,uint32_t expected) {
    F04A2Relief input{scoped(session,issuer),scoped(session,person),stats(session).revision,
                     start,end,stats(session).now,evidence,station,0};
    check(f04_a2_civil_relief(session,&input)==expected,"civil relief result");
}

void civil_identity() {
    std::vector<U> ids(1282);
    for (U index=0;index<ids.size();++index) ids[index]=88000+index;
    auto config=configuration();
    config.crew_count=ids.size();
    config.crew_identity_ids=ids.data();
    config.temporary_passengers=0;
    auto session=a2(config);
    const auto roster=civil_roster(session.get());
    std::set<U> identities;
    for (const auto& member : roster) {
        check(member.person && identities.insert(member.identity).second,"civil identities unique");
        F04Person view{};
        check(f04_person(session.get(),handles(session.get()).ship,member.person,&view)==F04_OK &&
              view.category==2 && !view.rank && !view.department,"civil role has no Fleet rank");
    }
    const auto stats_view=stats(session.get());
    check(stats_view.crew==1282 && stats_view.civilians==20 &&
          stats_view.crew+stats_view.civilians==1302 && roster[0].identity==F04_A2_GUINAN_ID &&
          roster[0].person==1285 && roster[1].role==F04_A2_SECOND_BAR_HEAD,"authorized nominal census");
    const auto bytes=save(session.get());
    auto repeated=a2(config);
    check(save(repeated.get())==bytes,"idempotent commissioning population");
    ids[0]=roster[1].identity;
    F04Session* rejected{};
    check(f04_a2_create(1,&config,&rejected)==F04_SCOPE && !rejected &&
          save(session.get())==bytes,"civil ID cannot be imported as military");
    std::cout << "T04 census military=1282 professional=20 nominal=1302\n";
}

void civil_cycle() {
    auto session=a2();
    const auto roster=civil_roster(session.get());
    constexpr U shift=28800;
    std::array<U,6> counts{};
    std::array<std::array<U,42>,6> days{};
    for (U i=0;i<42*3;++i) {
        const U start=shift*(i+1);
        const auto report=civil_watch(session.get(),start);
        const U team=report.team-1;
        check(report.start==start && report.end==start+shift && !report.human_gap_mask &&
              !report.automated_mask && report.ten_forward==roster[2+3*team].person &&
              report.second_bar==roster[3+3*team].person && report.support==roster[4+3*team].person,
              "both bars and the floor support are independently covered");
        ++counts[team];
        days[team][i/3]=i%3+1;
    }
    for (U team=0;team<6;++team) {
        check(counts[team]==21 && counts[team]*8/6==28,"28 hours weekly mean per person");
        for (U n=0;n<42;++n) {
            const U phase=(n+team)%6;
            check(days[team][n]==(phase<3 ? phase+1 : 0),"six offsets and three off phases");
        }
    }
    std::cout << "T05 42 days, 126 watches, weekly human=336 scheduled=504 support=168 per_professional=28\n";
}

void civil_incidents() {
    auto session=a2();
    auto* a=session.get();
    const auto roster=civil_roster(a);
    constexpr U start=28800, end=57600, forever=(U{1}<<48)-1;
    tick(a,start);
    const auto normal=civil_watch(a,start);
    const auto first=scoped(a,normal.ten_forward), second=scoped(a,normal.second_bar);
    hold(a,first,start,forever,101,F04_A2_MEDICAL_HOLD);
    civil_relief(a,roster[0].person,normal.support,start,end,102,F04_A2_TEN_FORWARD,F04_OK);
    const auto n1=civil_watch(a,start);
    check(n1.ten_forward==normal.support && !n1.support && !n1.human_gap_mask,"N-1 floating support");
    hold(a,second,start,end,103,F04_A2_ABSENT);
    auto before=save(a);
    civil_relief(a,roster[1].person,normal.support,start,end,104,F04_A2_SECOND_BAR,F04_OVERLAP);
    civil_relief(a,roster[1].person,roster.back().person,start,end,105,F04_A2_SECOND_BAR,F04_UNAVAILABLE);
    check(save(a)==before,"double duty and automatic rest call-up rejected atomically");
    auto n2=civil_watch(a,start);
    check(n2.human_gap_mask==2 && n2.automated_mask==2 && !n2.second_bar,"N-2 automation records the human gap");
    const auto chief=scoped(a,roster[1].person);
    check(f04_a2_civil_agenda(a,chief,stats(a).revision,start,end)==F04_OK,"second chief agenda");
    civil_relief(a,chief.id,chief.id,start,end,106,F04_A2_SECOND_BAR,F04_OK);
    n2=civil_watch(a,start);
    check(!n2.human_gap_mask && !n2.automated_mask && n2.second_bar==chief.id,"N-2 authorized substitution");
    check(f04_a2_civil_access(a,chief,F04_A2_SECOND_BAR)==F04_OK &&
          f04_a2_civil_access(a,chief,F04_A2_TEN_FORWARD)==F04_DENIED,"local functional access scope");
    hold(a,chief,start,end,108,F04_A2_S22_HOLD);
    check(f04_a2_civil_access(a,chief,F04_A2_SECOND_BAR)==F04_DENIED &&
          civil_watch(a,start).automated_mask==2,"S22 restriction takes precedence");
    auto restored=legacy();
    before=save(a);
    check(f04_load(restored.get(),before.data(),before.size())==F04_OK &&
          civil_watch(restored.get(),start).automated_mask==2,"persistent human deficit");
    tick(a,start+60);
    check(f04_a2_clear_absence(a,first,stats(a).revision,101,109)==F04_OK &&
          civil_watch(a,start+60).ten_forward==first.id &&
          civil_watch(a,start).ten_forward==normal.support,"explicit clearance preserves historical handoff");
    std::cout << "T05 N-1 support; N-2 substitute and automation; S22; persistent absence and clearance\n";
}

void transient_intake() {
    auto session=a2();
    auto* a=session.get();
    const auto original=stats(a);
    for (uint32_t kind : {F04_A2_VISITOR,F04_A2_RESCUED,F04_A2_IN_CUSTODY}) {
        F04Ref transient{};
        check(f04_a2_receive_transient(a,stats(a).revision,kind,900+kind,&transient)==F04_OK &&
              stats(a).passengers==original.passengers+1 && stats(a).civilians==20,"temporary presence");
        check(f04_a2_civil_access(a,transient,F04_A2_TEN_FORWARD)==F04_DENIED &&
              f04_a2_release_transient(a,transient,stats(a).revision,950+kind)==F04_OK &&
              stats(a).passengers==original.passengers,"no local authorization or permanent residence");
    }
    const auto initial_passenger=scoped(a,person(a,F04_A2_GUINAN_ID).id+1);
    check(f04_a2_release_transient(a,initial_passenger,stats(a).revision,987)==F04_OK &&
          stats(a).passengers==original.passengers-1,"initial transient can leave with evidence");
}

#ifndef F04_A2_ENABLE_FIXTURES
void production_fence() {
    auto session=a2();
    auto* a=session.get();
    const auto before=save(a);
    const F04A2Movement request{person(a,crew_ids[0]),stats(a).revision,0,1,1,
                                F04_A2_SEND_DEF,F04_A2_DEFIANT_MISSION};
    check(f04_a2_move(a,&request)==F04_REVIEW && save(a)==before,"no authorized production destination");
}

void fixture_denied(const char* path) {
    auto session=a2();
    std::ifstream input(path,std::ios::binary);
    const Bytes fixture(std::istreambuf_iterator<char>(input),{});
    const auto before=save(session.get());
    check(!fixture.empty() &&
          f04_load(session.get(),fixture.data(),fixture.size())==F04_SAVE &&
          save(session.get())==before,"production bridge refuses synthetic military evidence atomically");
}
#endif

#ifdef F04_A2_ENABLE_FIXTURES
constexpr U day=86400;
constexpr U max_time=(U{1}<<48)-1;
constexpr U credential(U id) { return U{1}<<id; }

std::vector<F04A2Position> positions(F04Session* session) {
    std::vector<F04A2Position> result(1282);
    U written{}, total{};
    check(f04_a2_positions_page(session,0,result.data(),result.size(),&written,&total)==F04_OK &&
          written==total && total==1282,"load immutable billets");
    return result;
}

void posting(F04Session* session,F04Ref who,U slot,uint32_t rank,uint32_t division,
             U credentials,uint32_t authority,uint32_t expected=F04_OK) {
    const F04A2FixturePosting input{who,stats(session).revision,slot,stats(session).now,max_time,
                                    credentials,who.id,rank,division,authority,0};
    check(f04_a2_fixture_post(session,&input)==expected,"synthetic posting result");
}

void fixture_save(const char* path) {
    auto session=a2();
    posting(session.get(),person(session.get(),crew_ids[0]),0,F04_A2_ENSIGN,F04_A2_DIV_COMMAND,0,0);
    const auto bytes=save(session.get());
    std::ofstream file(path,std::ios::binary);
    file.write(reinterpret_cast<const char*>(bytes.data()),static_cast<std::streamsize>(bytes.size()));
    check(bool(file),"write synthetic military fixture archive");
}

uint32_t location(F04Session* session,U id) {
    uint32_t result{};
    check(f04_a2_location(session,scoped(session,id),&result)==F04_OK,"logical location");
    return result;
}

void deployments() {
    constexpr std::array<std::string_view,5> room_ids{
        "DEF-PCM-S-C1","DEF-PCM-S-C2","DEF-PCM-S-C3","DEF-PCM-S-C4","DEF-PCM-S-J"
    };
    std::vector<U> identities(92);
    for (U i=0;i<identities.size();++i) identities[i]=97000+i;
    auto config=configuration();
    config.crew_count=identities.size();
    config.crew_identity_ids=identities.data();
    auto session=a2(config);
    auto* a=session.get();
    const auto manifest=positions(a);
    const auto commander=person(a,identities[0]);
    posting(a,commander,0,F04_A2_LIEUTENANT_COMMANDER,F04_A2_DIV_COMMAND,
            credential(F04_A2_C_COMMAND),F04_A2_FIXTURE_MOVEMENT_ORDERS);
    auto move=[&](uint32_t op,uint32_t destination,U order,uint32_t expected=F04_OK,F04Ref issuer={}) {
        const auto current=stats(a);
        const auto before=expected==F04_OK ? Bytes{} : save(a);
        const F04A2Movement input{issuer.id?issuer:commander,current.revision,current.now,current.now+3,
                                  order,op,destination};
        check(f04_a2_move(a,&input)==expected,"deployment result");
        if (expected!=F04_OK) check(save(a)==before,"rejected maneuver leaves identical archive");
    };
    move(F04_A2_SEND_DEF,F04_A2_DEFIANT_MISSION,1,F04_CAPACITY);
    std::vector<U> def, room, inf;
    size_t index=1;
    U room_slot{};
    for (const auto& slot : manifest) {
        if (slot.group==F04_A2_ORDINARY) continue;
        const auto subject=person(a,identities[index++]);
        posting(a,subject,slot.slot,F04_A2_ENSIGN,F04_A2_DIV_OPERATIONS,0,0);
        if (slot.group==F04_A2_DEFIANT_EMBARKABLE) def.push_back(subject.id);
        else if (slot.group==F04_A2_INFANTRY) inf.push_back(subject.id);
        else {
            check(std::find(room_ids.begin(),room_ids.end(),slot.position_id)!=room_ids.end(),
                  "exact DEF control-room billet");
            room.push_back(subject.id);
            room_slot=slot.slot;
        }
    }
    const auto module=person(a,identities.back());
    posting(a,module,room_slot,F04_A2_ENSIGN,F04_A2_DIV_OPERATIONS,0,0,F04_ARGUMENT);
    auto ordinary=std::find_if(manifest.begin(),manifest.end(),[](const auto& slot) {
        return slot.group==F04_A2_ORDINARY && !slot.watch_team;
    });
    posting(a,module,ordinary->slot,F04_A2_ENSIGN,F04_A2_DIV_OPERATIONS,0,F04_A2_FIXTURE_MODULE_MANIFEST);
    check(def.size()==43 && room.size()==5 && inf.size()==42,"independent source groups");
    move(F04_A2_SEND_DEF,F04_A2_CONTROL_ROOM,2,F04_SCOPE);
    move(F04_A2_SEND_DEF,F04_A2_DEFIANT_MISSION,2,F04_DENIED,scoped(a,room.front()));
    move(F04_A2_SEND_DEF,F04_A2_DEFIANT_MISSION,3);
    move(F04_A2_SEND_DEF,F04_A2_DEFIANT_MISSION,4,F04_OVERLAP);
    check(location(a,def.front())==F04_A2_IN_TRANSIT && population(a).deployed==43,"transit population");
    tick(a,3);
    for (U id : def) check(location(a,id)==F04_A2_DEFIANT_MISSION,"43 DEF deployed");
    for (U id : room) check(location(a,id)==F04_A2_CONTROL_ROOM,"all five remain in Enterprise");
    for (U id : inf) check(location(a,id)==F04_A2_ENTERPRISE,"INF not automatically deployed");
    auto restored=legacy();
    auto bytes=save(a);
    check(f04_load(restored.get(),bytes.data(),bytes.size())==F04_OK &&
          location(restored.get(),def.back())==F04_A2_DEFIANT_MISSION && save(restored.get())==bytes,
          "deployment survives process-independent reconstruction");
    move(F04_A2_SEND_INF,F04_A2_INFANTRY_MISSION,5);
    tick(a,6);
    for (U id : inf) check(location(a,id)==F04_A2_INFANTRY_MISSION,"42 independently deployed INF");
    move(F04_A2_RETURN_JOINT,F04_A2_ENTERPRISE,6,F04_OVERLAP);
    move(F04_A2_RETURN_DEF,F04_A2_DEFIANT_DOCKED,7);
    move(F04_A2_RETURN_INF,F04_A2_ENTERPRISE,8);
    tick(a,9);
    check(population(a).deployed==0,"separate returns");
    move(F04_A2_SEND_JOINT,F04_A2_DEFIANT_MISSION,9);
    tick(a,12);
    check(location(a,inf.front())==F04_A2_DEFIANT_MISSION && population(a).deployed==85,"joint order");
    move(F04_A2_RETURN_JOINT,F04_A2_ENTERPRISE,10);
    tick(a,15);
    check(location(a,def.front())==F04_A2_DEFIANT_DOCKED &&
          location(a,inf.front())==F04_A2_ENTERPRISE,"joint recovery");
    move(F04_A2_SEPARATE,F04_A2_SEPARATED_MODULE,11);
    tick(a,18);
    check(location(a,module.id)==F04_A2_SEPARATED_MODULE &&
          location(a,room.front())==F04_A2_CONTROL_ROOM,"isolated module manifest and separation");
    move(F04_A2_REUNITE,F04_A2_ENTERPRISE,12);
    tick(a,21);
    check(location(a,module.id)==F04_A2_ENTERPRISE && population(a).deployed==0 &&
          population(a).crew_aboard==92 && population(a).nominal==1282,"reunited identities and census");
    std::cout << "T06 fixture DEF=43 control=5 INF=42 joint=85, both returns, module separation/reunion\n";
}

F04A2BridgeCoverage bridge(F04Session* s,U time) {
    F04A2BridgeCoverage result{};
    check(f04_a2_bridge_coverage(s,time,&result)==F04_OK,"bridge coverage");
    return result;
}

void bridge_reliefs() {
    constexpr U start=28800, end=57600;
    std::vector<U> identities(16);
    for (U i=0;i<identities.size();++i) identities[i]=96000+i;
    auto config=configuration();
    config.crew_count=identities.size();
    config.crew_identity_ids=identities.data();
    auto session=a2(config);
    auto* a=session.get();
    std::array<F04Ref,16> people{};
    for (size_t i=0;i<people.size();++i) people[i]=person(a,identities[i]);
    constexpr std::array<U,8> credentials{
        credential(F04_A2_C_COMMAND),credential(F04_A2_C_OPS)|credential(F04_A2_C_COMMAND),
        credential(F04_Q_HELM)|credential(F04_A2_C_NAVIGATION),
        credential(F04_Q_TACTICAL)|credential(F04_Q_INTERIOR_SECURITY),credential(F04_Q_COMMUNICATIONS),
        credential(F04_A2_C_SENSORS),credential(F04_A2_C_SCIENCE)|credential(F04_A2_C_SCIENCE_EXPERIENCE)|
          credential(F04_A2_C_F11_SCIENCE_REVIEW),credential(F04_A2_C_ENGINEERING)|
          credential(F04_A2_C_ENGINEERING_EXPERIENCE)|credential(F04_A2_C_F11_ENGINEERING_REVIEW)
    };
    constexpr std::array<uint32_t,8> ranks{3,2,1,2,1,1,2,2}, divisions{1,2,1,2,2,3,3,2};
    const auto manifest=positions(a);
    for (size_t i=0;i<8;++i) {
        const auto id="BR-T1-0"+std::to_string(i+1);
        auto slot=std::find_if(manifest.begin(),manifest.end(),[&](const auto& p) { return p.position_id==id; });
        check(slot!=manifest.end() && slot->critical==(i<4),"AG-02 exact stations and criticality");
        const auto authority=i==0 ? F04_A2_FIXTURE_BRIDGE_ORDERS : i==7 ? F04_A2_FIXTURE_ENGINEERING : 0;
        posting(a,people[i],slot->slot,ranks[i],divisions[i],credentials[i],authority);
    }
    posting(a,people[8],0,4,1,credentials[0],F04_A2_FIXTURE_BRIDGE_ORDERS);
    posting(a,people[9],0,1,3,credentials[5],0);
    posting(a,people[10],0,2,2,credential(F04_A2_C_OPS),0);
    posting(a,people[11],0,5,1,0,0);
    posting(a,people[12],0,1,2,credentials[4],0);
    posting(a,people[13],0,1,1,credentials[2],0);
    posting(a,people[14],0,1,1,credentials[2],0);
    const auto off_watch=std::find_if(manifest.begin(),manifest.end(),[](const auto& slot) {
        return std::string_view(slot.position_id)=="BR-T4-03";
    });
    check(off_watch!=manifest.end(),"T4 CONN belongs to a resting team");
    posting(a,people[15],off_watch->slot,1,1,credentials[2],0);
    tick(a,start);
    auto view=bridge(a,start);
    std::cout << "T07 initial team=" << view.team << " gap_mask=" << view.gap_mask
              << " commander=" << view.commander << " ABI1_commander=" << stats(a).commander << '\n';
    check(view.gap_mask==0 && view.commander==people[0].id &&
          stats(a).commander==people[0].id,"all eight mapped, one active commander");
    for (size_t i=0;i<8;++i) check(view.occupants[i]==people[i].id,"station mapping");
    {
        auto relay_session=legacy();
        const auto snapshot=save(a);
        auto* relay=relay_session.get();
        check(f04_load(relay,snapshot.data(),snapshot.size())==F04_OK,"restore relay roster");
        F04A2FixtureCommandRelay command{scoped(relay,people[8].id),scoped(relay,people[1].id),
            scoped(relay,people[10].id),stats(relay).revision,start,start+4,start,start,8101};
        check(f04_a2_fixture_command_relay(relay,&command)==F04_OVERLAP && save(relay)==snapshot,
              "occupied command prevents simultaneous relay");
        hold(relay,scoped(relay,people[0].id),start,start+4,8102,F04_A2_ABSENT);
        command.revision=stats(relay).revision;
        command.technical_relief=scoped(relay,people[9].id);
        const auto before=save(relay);
        check(f04_a2_fixture_command_relay(relay,&command)==F04_QUALIFICATION && save(relay)==before,
              "no partial handoff with an unqualified OPS reserve");
        command.technical_relief=scoped(relay,people[10].id);
        check(f04_a2_fixture_command_relay(relay,&command)==F04_OK,"coordinated temporary command order");
        const auto temporary=bridge(relay,start);
        check(temporary.commander==people[1].id && temporary.occupants[1]==people[10].id &&
              temporary.gap_mask==0,"OPS assumes command and technical coverage keeps four posts protected");
        const auto persisted=save(relay);
        check(f04_load(relay,persisted.data(),persisted.size())==F04_OK &&
              bridge(relay,start).commander==people[1].id,"coordinated relay is persistent");
        tick(relay,start+4);
        check(bridge(relay,start+4).commander==people[0].id &&
              bridge(relay,start+4).occupants[1]==people[1].id,"command returns at the effective handoff");
    }
    hold(a,people[0],start,start+10,1001,F04_A2_ABSENT);
    hold(a,people[1],start,end,1002,F04_A2_MEDICAL_HOLD);
    hold(a,people[2],start,max_time,1003,F04_A2_MEDICAL_HOLD);
    hold(a,people[13],start,end,1004,F04_A2_AGENDA_CONFLICT);
    auto relief=[&](size_t substitute,uint32_t station,U until,U proof,uint32_t expected) {
        const auto current=stats(a);
        const auto before=expected==F04_OK ? Bytes{} : save(a);
        const F04A2Relief request{people[8],people[substitute],current.revision,current.now,
                                  until,current.now,proof,station,0};
        check(f04_a2_fixture_relief(a,&request)==expected,"bridge relief decision");
        if (expected!=F04_OK) check(save(a)==before,"rejected relief is atomic");
    };
    relief(11,0,start+10,2001,F04_QUALIFICATION);  // rank alone
    relief(8,0,start+10,2002,F04_OK);              // explicit authority and handoff
    relief(10,1,end,2003,F04_OK);                  // OPS technical relief
    relief(9,2,end,2004,F04_QUALIFICATION);
    relief(13,2,end,2005,F04_UNAVAILABLE);         // schedule conflict
    relief(15,2,end,2012,F04_OVERLAP);             // scheduled rest stays intact
    check(f04_a2_fixture_revoke(a,people[14],stats(a).revision,2006)==F04_OK,"credential revocation");
    relief(14,2,end,2007,F04_UNAVAILABLE);
    relief(2,2,end,2008,F04_UNAVAILABLE);          // actual post holder on continuing medical leave
    view=bridge(a,start);
    check(view.commander==people[8].id && view.occupants[1]==people[10].id &&
          view.restricted_mask==4,"technical OPS does not gain command; CONN remains a real gap");
    check(f04_a2_fixture_critical(a,people[8],stats(a).revision,start,end,16,2009)==F04_OK,
          "context elevates communications");
    hold(a,people[4],start,end,2010,F04_A2_ABSENT);
    check(bridge(a,start).restricted_mask==(4|16),"contextual gap recorded");
    relief(12,4,end,2011,F04_OK);
    auto restored=legacy();
    const auto bytes=save(a);
    check(f04_load(restored.get(),bytes.data(),bytes.size())==F04_OK &&
          bridge(restored.get(),start).restricted_mask==4 && bridge(restored.get(),start).commander==people[8].id &&
          save(restored.get())==bytes,"reliefs and credentials survive restoration");
    tick(a,start+10);
    check(bridge(a,start+10).commander==people[0].id &&
          bridge(a,start+10).occupants[1]==people[10].id,"short handoff ends, extended OPS coverage continues");
    tick(a,6*day+start);
    check(!bridge(a,6*day+start).occupants[2] && bridge(a,6*day+start).restricted_mask==4,
          "long medical leave reappears only on the next nominal watch");
    std::cout << "T07 fixture eight stations; coordinated OPS/command relay, revocation, agenda, critical gaps, persistence\n";
}
#endif
