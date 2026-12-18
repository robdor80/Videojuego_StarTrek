"""Add the A2 profile to a build-local F04 translation unit."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = "desarrollo/integration/f04/src/f04_bridge.cpp"
MANIFEST = ROOT / "desarrollo/integration/f04/tests/fixtures/history_reference_v2.json"


def patch(source: Path) -> str:
    baseline = (ROOT / BASE).read_bytes().replace(b"\r\n", b"\n")
    expected = json.loads(MANIFEST.read_bytes())["contract_files"][BASE]
    if hashlib.sha256(baseline).hexdigest() != expected:
        raise ValueError("Frozen F04 baseline differs from its history oracle")
    bridge = source.read_text(encoding="utf-8")

    def replace(anchor, replacement):
        nonlocal bridge
        if bridge.count(anchor) != 1:
            raise ValueError(f"Missing or ambiguous A2 composition anchor: {anchor[:100]}")
        bridge = bridge.replace(anchor, replacement, 1)

    def before(anchor, addition):
        replace(anchor, addition + anchor)

    def after(anchor, addition):
        replace(anchor, anchor + addition)

    before('#include "f04_templates.h"', '#include "f04_enterprise_d_a2.h"\n#include "f04_enterprise_d_a2_operations.h"\n#include <bit>\n')
    after('#include "f04_organization.inc"\n', '#include "f04_a2_state.inc"\n')

    before(' for(const char* t:class_ids)', ''' for(const char* t:{"a2_absence","a2_civil_relief","a2_military_fixture","a2_route","a2_bridge_relief","a2_critical"})
  defs.emplace_back(ResourceDefinition{*DefinitionId::parse(std::string("trek.f04:")+t),*ResourceKind::parse("structural")});
#ifdef F04_A2_ENABLE_FIXTURES
 defs.emplace_back(ResourceDefinition{*DefinitionId::parse("trek.f04:a2_command_relay"),*ResourceKind::parse("structural")});
#endif
''')
    before('  else if(type(w,id,"function") && org)', '''  else if(a2_current(w) && a2_operation_shape(w,id,allowed,required,ar,rr)) {}
''')

    # Share the shape validator and conditional F05/F06/F11 schemas. Extend
    # only those records whose active template selects the canonical profile.
    before(' const bool org=organization(w),general=', ' const bool a2=a2_world(w);\n')
    before('   if(val(w,1,TEMPLATE)==5) {allowed.insert', '''   if(a2)allowed.insert({a2_person_id,AGENDA_START,AGENDA_END});
   if(a2_current(w))allowed.insert({a2_transient_kind,a2_intake,a2_release});
''')
    before('  else if(type(w,id,"slot")) { allowed=', '''  else if(a2 && type(w,id,"slot")) {
   allowed={DEPT,STABLE_ID,ORDINAL};required=allowed;ar={SHIP,SECTION};rr=ar;
  }
''')
    replace('if(type(w,id,"slot") && (val(w,id,QUAL)<1',
            'if(!a2 && type(w,id,"slot") && (val(w,id,QUAL)<1')
    replace('if(!spec || val(w,1,NOMINAL_CREW)!=spec->crew || val(w,1,NOMINAL_RESIDENTS)!=spec->residents)',
            'if(!a2 && (!spec || val(w,1,NOMINAL_CREW)!=spec->crew || val(w,1,NOMINAL_RESIDENTS)!=spec->residents))')
    replace('return organization_schema(w) && roster_schema(w) && valhalla_schema(w)',
            'return (a2 ? a2_schema(w,c.time.now()) : organization_schema(w)) && roster_schema(w) && valhalla_schema(w)')

    before(' U index_revision=UINT64_MAX;', ''' explicit F04Session(const F04A2Config& config) {
  need(content.succeeded(),F04_INTERNAL);
  a2_initialize(*c,*content.catalog(),config);
  need(schema(*c),F04_INTERNAL);
 }
''')
    before('  auto next=std::make_unique<Campaign>(*s->c);uint32_t code=F04_OK;',
           '''  // Legacy mutation intents do not provide the A2 credential/assignment evidence.
  need(!a2_world(s->c->world),F04_DENIED);
''')
    before('const char* f04_core_sha()', '''namespace {
bool a2_read_principal(F04Session* session,F04Ref principal) {
 return principal.scope==session->scope && (principal.id==0 || principal.id==1 || observer(session,principal));
}
}
''')
    replace('need(observer(s,who),F04_DENIED);\n  need(type(s->c->world,p,"person")',
            'need(a2_world(s->c->world)?a2_read_principal(s,who):observer(s,who),F04_DENIED);\n  need(type(s->c->world,p,"person")')
    replace('out->captain=h(commander(s->c->world,s->c->time.now()))',
            'out->captain=h(a2_effective_commander(s->c->world,s->c->time.now()))')
    replace('out->commander=commander(c.world,c.time.now())',
            'out->commander=a2_effective_commander(c.world,c.time.now())')
    replace('if(k==1)++out->crew;', 'if(k==1)out->crew+=!a2_is_deployed(c.world,p,c.time.now());')
    replace('if(!absent)++out->present;', '''if(!absent && !a2_is_deployed(w,p,s->c->time.now()) &&
       (!a2_current(w) || !a2_blocked(w,p,s->c->time.now(),s->c->time.now()+1)))++out->present;''')
    replace('  out->nominal_vacancies=out->nominal_crew>out->assigned?',
            '''  if(a2_world(w)) {
   out->assigned=0;
   for(U slot:all(w,"slot"))out->assigned+=a2_slot_occupant(w,slot)!=0;
  }
  out->nominal_vacancies=out->nominal_crew>out->assigned?''')
    before(' if(!out)return F04_ARGUMENT;*out={};const auto* definition=trek_templates::find(id);',
           ''' if(id==F04_A2_PROFILE_CURRENT || id==F04_A2_PROFILE) {
  if(!out)return F04_ARGUMENT;
  *out={id,a2_nominal,id==F04_A2_PROFILE_CURRENT ? a2_civil_count : 1,0,"galaxy",F04_A2_CONFIGURATION_ID,"",""};
  return F04_OK;
 }
''')
    before(' if(!count || (!out && capacity))return F04_ARGUMENT;*count=0;const auto* definition=trek_templates::profile(id);',
           ''' if(id==F04_A2_PROFILE_CURRENT || id==F04_A2_PROFILE)return a2_template_sections(out,capacity,count);
''')
    # Allow the scoped ship handle for the read-only organization pages,
    # even with an empty manifest. It never authenticates an order or player.
    replace('  need(observer(s,who),F04_DENIED);const auto& w=s->c->world;need(organization(w));\n  auto slots=',
            '''  const auto& w=s->c->world;
  need(a2_world(w)?a2_read_principal(s,who):observer(s,who),F04_DENIED);need(organization(w));
  auto slots=''')
    replace('need(observer(s,who),F04_DENIED);const auto& w=s->c->world;const U tick=s->c->time.now();need(organization(w));',
            '''const auto& w=s->c->world;const U tick=s->c->time.now();
  need(a2_world(w)?a2_read_principal(s,who):observer(s,who),F04_DENIED);need(organization(w));''')
    before('  const auto stations=organization_services(w);\n  out->continuous_required=',
           '  if(a2_world(w)){out->continuous_required=a2_critical_stations();return F04_OK;}\n')

    # The certified legacy query implementations stay in place. The former
    # public resident symbol now dispatches by the persisted profile.
    replace('#include "f04_valhalla_queries.inc"', '''#define f04_residents_page f04_legacy_residents_page
#include "f04_valhalla_queries.inc"
#undef f04_residents_page
#include "f04_a2_api.inc"''')
    replace('#include "f04_roster_queries.inc"', '''#define organization_services a2_compatible_organization_services
#include "f04_roster_queries.inc"
#undef organization_services''')
    return bridge


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    output = patch(args.source)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(output, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
