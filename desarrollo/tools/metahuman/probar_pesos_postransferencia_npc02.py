"""Capture a stock-graph identity control or a localized Basic post-transfer edit."""

import json
import os
from pathlib import Path
import runpy
import sys
import traceback
import unreal as u

tools = Path(__file__).resolve().parent
sys.path.insert(0, str(tools))
from convertir_vestuario import require

job_file = Path(os.environ['NPC02_CREATOR_JOB']).resolve()
folder = job_file.parent
job = json.loads(job_file.read_text(encoding="utf-8-sig"))
destination = job['character'].rsplit('/',1)[0]
report = {}
try:
    editor = u.get_editor_subsystem(u.EditorAssetSubsystem)
    tool = u.get_default_object(u.DataflowAgentToolset)
    graph = require(editor.duplicate_asset('/ChaosOutfitAsset/ResizeOutfitTemplate',
                                           destination+'/DF_BasicPostTransfer'),'copia del grafo nativo')
    patch = (folder/'parche-destino.json').read_text(encoding="utf-8") if job.get('input_patch') else ''
    result = u.NPC02MeshProbeLibrary.insert_post_transfer_probe(graph,patch)
    if not result.startswith('output_connections='):
        raise RuntimeError(result)
    report['post_transfer']=result
    contents=json.loads(tool.call_method('GetGraphStructure',(graph,)))
    report['connections']=[r for r in contents['connections'] if 'NPC02_PostTransfer' in (r['fromNode'],r['toNode'])]
    assert {e['toNode'] for e in report['connections']} == {'NPC02_PostTransfer','DeleteElement','Branch_StripSimMesh'}
    assert any(e['fromNode']=='Branch_TransferSkinWeights' and e['toNode']=='NPC02_PostTransfer' for e in report['connections'])
    require(editor.save_loaded_asset(graph,False),'guardado del grafo')
    rig = require(editor.duplicate_asset('/Game/NPC02_I05_Movimiento/MH_NPC02_RigPrueba',job['character']),'copia del MetaHuman')
    pipeline = rig.internal_collection.get_editor_property('pipeline').get_editor_property('editor_pipeline')
    status=u.NPC02MeshProbeLibrary.set_diagnostic_resize_graph(pipeline,graph)
    if status != graph.get_path_name():
        raise RuntimeError(status)
    require(editor.save_loaded_asset(rig,False),'guardado del MetaHuman de control')
    report['graph']=status
    report['rig']=rig.get_path_name()
    (folder/(job['output']+'-grafo.json')).write_text(json.dumps(report,indent=2),encoding="utf-8")
    runpy.run_path(str(tools/'validar_creator_npc02.py'),run_name='__main__')
except Exception:
    report['error']=traceback.format_exc()
    (folder/(job['output']+'-grafo.json')).write_text(json.dumps(report,indent=2),encoding="utf-8")
    u.log_error(report['error'])
    u.SystemLibrary.quit_editor()
