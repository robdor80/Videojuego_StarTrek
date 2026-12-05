"""Build and capture the localized Basic Chaos Cloth trial in NPC_MetaHuman_LAB."""

import json
import os
from pathlib import Path
import sys
import time
import traceback
import unreal as u

sys.path.insert(0, str(Path(__file__).resolve().parent))
job_file = Path(os.environ['NPC02_CREATOR_JOB']).resolve()
folder = job_file.parent
from convertir_vestuario import require, create_from_template, graph_for, asset_reference, CLOTH_TEMPLATE, CLOTH_CLASS
from convertir_vestuario import evaluate_and_save, build_outfit, build_wardrobe
from validar_creator_npc02 import start

def simulate_pose(body, cloth, output, tag):
    result = {}
    cloth.set_simulate_in_editor(True)
    cloth.set_enable_simulation(True)
    cloth.resume_simulation()
    for label, enable in [('control',False),('colisiones',True)]:
        switch = u.NPC02MeshProbeLibrary.set_simple_cloth_collisions(cloth,enable)
        result[label] = {'switch':switch}
        if label == 'control' and switch != 'enabled=0':
            continue
        cloth.force_next_update_teleport_and_reset()
        yield .75
        for n in range(3):
            path = output / f'{tag}_{label}_{n}.obj'
            status = u.NPC02MeshProbeLibrary.export_cloth_particles(cloth, str(path), bool(os.environ.get('NPC02_CLOTH_PROBE_BIND')))
            result[label][str(n)] = status
            yield .12
    return {'chaos': result}

def create_simulation():
    starter=time.perf_counter()
    editor=u.get_editor_subsystem(u.EditorAssetSubsystem)
    tool=u.get_default_object(u.DataflowAgentToolset)
    nodes=u.DataflowEditorBlueprintLibrary
    dest='/Game/NPC02_RI02/NPC02_BasicChaos'
    female=require(u.load_asset('/Game/MetaHumans/MH_Femenino_Pruebas_01_FullBody'),'cuerpo fuente')
    male=require(u.load_asset('/Game/NPC02_I04_Civil/NPC02_ReferenciaMasculina/MH_NPC02_Masculino_FullBody'),'cuerpo masculino')
    geometry=require(u.load_asset('/Game/NPC02_I01/NPC02_BasicGuiada/SM_NPC02_BasicGuiada_Femenina'),'malla I01')
    male_cloth=require(u.load_asset('/Game/NPC02_I01/NPC02_BasicGuiada/CA_NPC02_BasicGuiada_Masculina'),'talla masculina I01')
    physics=u.load_asset(dest+'/PA_BasicTorsoBrazos') if editor.does_asset_exist(dest+'/PA_BasicTorsoBrazos') else None
    cloth=u.load_asset(dest+'/CA_BasicChaos_Femenina') if editor.does_asset_exist(dest+'/CA_BasicChaos_Femenina') else None
    if not cloth:
        physics=require(u.NPC02MeshProbeLibrary.create_cloth_probe_colliders(female,dest+'/PA_BasicTorsoBrazos'),'PhysicsAsset nativo')
        require(editor.save_loaded_asset(physics,False),'guardado de colisión')
        cloth=create_from_template(tool,CLOTH_CLASS,CLOTH_TEMPLATE,dest,'CA_BasicChaos_Femenina')
        graph=graph_for(cloth)
        fields=[
            ('FChaosClothAssetStaticMeshImportNode_v2','Importar',
             {'StaticMesh':asset_reference(geometry),'bImportSimMesh':'True','bImportRenderMesh':'True'}),
            ('FChaosClothAssetTransferSkinWeightsNode','Skin',
             {'SkeletalMesh':asset_reference(female),'TargetMeshType':'All','RenderMeshSourceType':'SkeletalMesh','TransferMethod':'InpaintWeights'}),
            ('FChaosClothAssetSimulationDefaultConfigNode','Configuracion',{}),
            ('FNPC02AxillaMapNode','MapaAxilas',{}),
            ('FChaosClothAssetSimulationMaxDistanceConfigNode','Distancia',
             {'MaxDistance':'(bIsAnimatable=False,Low=0.0,High=3.0,WeightMap="NPC02Axilla")'}),
            ('FChaosClothAssetSimulationCollisionConfigNode','Contactos',{}),
            ('FChaosClothAssetSetPhysicsAssetNode','ColisionTorso',{'PhysicsAsset':asset_reference(physics)}),
        ]
        for index,(kind,name,properties) in enumerate(fields):
            require(nodes.add_dataflow_node(graph,kind,name,u.Vector2D(-1450+index*205,0)), name)
            for key,value in properties.items():
                require(nodes.set_dataflow_node_property(graph,name,key,value),f'{name}.{key}')
        order=[name for _,name,_ in fields]
        for before,after in zip(order,order[1:]):
            require(nodes.connect_dataflow_nodes(graph,before,'Collection',after,'Collection'),f'{before} → {after}')
        require(nodes.connect_dataflow_nodes(graph,order[-1],'Collection','ClothAssetTerminal','CollectionLods[0]'),'terminal')
        evaluate_and_save(editor,cloth)
    require(physics,'PhysicsAsset previamente guardado')
    report = {
        'source':u.NPC02MeshProbeLibrary.export_cloth_source_weights(cloth,str(folder/'sim-fuente.json')),
        'physics_asset':physics.get_path_name(),
        'female_body_original_physics':str(female.get_editor_property('physics_asset')),
        'max_distance_cm':3,
    }
    (folder/'chaos-conversion.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    outfit=build_outfit(tool,editor,[('Femenina',cloth,female),('Masculina',male_cloth,male)],dest,'NPC02_BasicChaos')
    item=build_wardrobe(editor,outfit,dest,'NPC02_BasicChaos')
    report['outfit']=outfit.get_path_name()
    report['item']=item.get_path_name()
    report['seconds']=round(time.perf_counter()-starter,3)
    (folder/'chaos-conversion.json').write_text(json.dumps(report,indent=2),encoding='utf-8')


def update_arm_colliders():
    editor = u.get_editor_subsystem(u.EditorAssetSubsystem)
    physics = require(u.load_asset('/Game/NPC02_RI02/NPC02_BasicChaos/PA_BasicTorsoBrazos'), 'PhysicsAsset de prueba')
    body = require(u.load_asset('/Game/MetaHumans/MH_Femenino_Pruebas_01_FullBody'), 'cuerpo fuente')
    outcome = u.NPC02MeshProbeLibrary.add_cloth_probe_arm_colliders(physics, body)
    if not outcome.startswith('total='):
        raise RuntimeError(outcome)
    require(editor.save_loaded_asset(physics, False), 'guardado de cápsulas de brazo')
    (folder / 'chaos-brazos.json').write_text(json.dumps({'fit': outcome}, indent=2), encoding='utf-8')


try:
    if not os.environ.get('NPC02_CLOTH_CAPTURE_ONLY'):
        create_simulation()
    if os.environ.get('NPC02_CLOTH_ADD_ARMS'):
        update_arm_colliders()
    start(job_file, pose_hook=simulate_pose)
except Exception:
    error=traceback.format_exc()
    (folder/'chaos-error.txt').write_text(error,encoding='utf-8')
    u.log_error(error)
    u.SystemLibrary.quit_editor()
