// Private implementation of the additive ABI and ABI1 read projections.
namespace {
uint32_t a2_residents_page(F04Session* session, F04Ref principal, U offset,
                            F04Resident* out, U capacity, U* written, U* total) {
    need(a2_read_principal(session, principal), F04_DENIED);
    need(offset <= 1);
    *total = 1;
    if (offset == 1 || !capacity) return F04_OK;
    const auto& campaign = *session->c;
    const auto& world = campaign.world;
    const U person = a2_identity(world, F04_A2_GUINAN_ID);
    const U start = val(world, person, AGENDA_START), end = val(world, person, AGENDA_END);
    const U tick = campaign.time.now() % a2_day;
    *out = {person, F04_A2_GUINAN, F04_A2_GUINAN_ID, F04_A2_COMMON_SERVICES, 0,
            end ? U(F04_A2_GUINAN) : 0, start, end, 1, uint32_t(start <= tick && tick < end)};
    *written = 1;
    return F04_OK;
}
}

uint32_t f04_residents_page(F04Session* session, F04Ref principal, U offset,
                            F04Resident* out, U capacity, U* written, U* total) {
    if (!written || !total || (!out && capacity)) return F04_ARGUMENT;
    *written = *total = 0;
    return call(session, [&] {
        if (a2_world(session->c->world))
            return a2_residents_page(session, principal, offset, out, capacity, written, total);
        return f04_legacy_residents_page(session, principal, offset, out, capacity, written, total);
    });
}

uint32_t f04_a2_create(uint32_t abi, const F04A2Config* config, F04Session** out) {
    if (!out) return F04_ARGUMENT;
    *out = nullptr;
    if (abi != F04_A2_ABI || !config) return F04_ARGUMENT;
    try {
        auto candidate = std::make_unique<F04Session>(*config);
        *out = candidate.release();
        return F04_OK;
    } catch (const Denial& error) {
        return error.code;
    } catch (...) {
        return F04_INTERNAL;
    }
}

uint32_t f04_a2_population(F04Session* session, F04A2Population* out) {
    if (!out) return F04_ARGUMENT;
    *out = {};
    return call(session, [&] {
        const auto& world = session->c->world;
        need(a2_world(world), F04_SCOPE);
        out->profile = val(world, 1, TEMPLATE);
        out->ship_identity = val(world, 1, SHIP_ID);
        out->guinan = a2_identity(world, F04_A2_GUINAN_ID);
        out->nominal = val(world, 1, NOMINAL_CREW);
        for (U person : all(world, "person"))
            if (member(world, person) && val(world, person, CATEGORY) == 1) ++out->crew_aboard;
        for (U slot : all(world, "slot"))
            if (ref(world, slot, PERSON)) ++out->filled;
        out->vacant = out->nominal - out->filled;
        for (const auto& spec : a2_positions) {
            switch (spec.group) {
            case F04_A2_ORDINARY: ++out->ordinary; break;
            case F04_A2_DEFIANT_EMBARKABLE: ++out->defiant_embarkable; break;
            case F04_A2_DEFIANT_CONTROL: ++out->defiant_control; break;
            case F04_A2_INFANTRY: ++out->infantry; break;
            }
        }
        return F04_OK;
    });
}

uint32_t f04_a2_positions_page(F04Session* session, U offset, F04A2Position* out,
                                 U capacity, U* written, U* total) {
    if (!written || !total || (!out && capacity)) return F04_ARGUMENT;
    *written = *total = 0;
    return call(session, [&] {
        const auto& world = session->c->world;
        need(a2_world(world), F04_SCOPE);
        const auto slots = all(world, "slot");
        need(offset <= slots.size());
        *total = slots.size();
        *written = std::min(capacity, *total - offset);
        for (U index = 0; index < *written; ++index) {
            const size_t row = static_cast<size_t>(offset + index);
            const auto& spec = a2_positions[row];
            out[index] = {slots[row], spec.stable, spec.department, spec.section, spec.group,
                          spec.team, spec.critical, spec.station, spec.id, spec.name, spec.rank,
                          spec.minimum, spec.division, spec.department_name, spec.service,
                          spec.position, spec.specialty, spec.regime, spec.shift, spec.watch_window,
                          spec.team_ref, spec.supervisor, spec.target_profile, spec.rest, spec.source,
                          spec.history};
        }
        return F04_OK;
    });
}

uint32_t f04_a2_person(F04Session* session, U identity, F04Ref* out) {
    if (!out) return F04_ARGUMENT;
    *out = {};
    return call(session, [&] {
        const auto& world = session->c->world;
        need(a2_world(world), F04_SCOPE);
        const U person = a2_identity(world, identity);
        need(person, F04_SCOPE);
        *out = {session->scope, person};
        return F04_OK;
    });
}

uint32_t f04_a2_guinan_agenda(F04Session* session, U revision, U start, U end) {
    return call(session, [&] {
        const auto& current = session->c->world;
        need(a2_world(current), F04_SCOPE);
        need(revision == current.revision(), F04_STALE);
        need(a2_daily_agenda(start, end));
        const U person = a2_identity(current, F04_A2_GUINAN_ID);
        if (val(current, person, AGENDA_START) == start && val(current, person, AGENDA_END) == end)
            return F04_OK;
        auto candidate = std::make_unique<Campaign>(*session->c);
        set(*candidate, person, AGENDA_START, start);
        set(*candidate, person, AGENDA_END, end);
        need(schema(*candidate), F04_INTERNAL);
        session->c.swap(candidate);
        return F04_OK;
    });
}

uint32_t f04_a2_ten_forward(F04Session* session, F04A2TenForward* out) {
    if (!out) return F04_ARGUMENT;
    *out = {};
    return call(session, [&] {
        const auto& world = session->c->world;
        need(a2_world(world), F04_SCOPE);
        out->resident = a2_identity(world, F04_A2_GUINAN_ID);
        // AG-02 supplies no approved Ten Forward posting. Do not select
        // arbitrary enlisted personnel or open a second civilian position.
        return F04_OK;
    });
}

uint32_t f04_a2_watch(F04Session* session, U tick, F04A2Watch* out) {
    if (!out) return F04_ARGUMENT;
    *out = {};
    return call(session, [&] {
        need(a2_world(session->c->world), F04_SCOPE);
        need(tick <= FOREVER - a2_watch);
        const U civil_day = tick / a2_day;
        const U civil_window = (tick % a2_day) / a2_watch;
        const U operational_day_mod = (civil_day + (civil_window ? 0 : 5)) % 6;
        const U phase = (civil_window + 2) % 3;
        out->start = tick - tick % a2_watch;
        out->end = out->start + a2_watch;
        out->team = static_cast<uint32_t>(1 + (phase + 6 - operational_day_mod) % 6);
        for (const auto& position : a2_positions) {
            if (position.team != out->team) continue;
            ++out->nominal_stations;
            if (position.critical) ++out->protected_stations;
        }
        out->protected_gaps = out->protected_stations;
        return F04_OK;
    });
}
