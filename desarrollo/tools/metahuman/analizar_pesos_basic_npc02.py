"""Measure Creator skin weights and propose a local edit for the Basic shirt."""

import json
from pathlib import Path
import sys
import time
from collections import Counter

import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from medir_pose import mesh,tree
from refinar_poses_creator import weld, match_topology, crossings, BARYCENTRIC, contact_samples

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def export(path, data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def render_evidence(path):
    evidence=read(path)
    assert evidence['lod']==0
    names=[r[0] for r in evidence['bones']]
    xyz=np.array([v[:3] for v in evidence['vertices']])
    weights=np.zeros((len(xyz),len(names)))
    for i, v in enumerate(evidence['vertices']):
        start, count, *bone_map=evidence['sections'][v[3]]
        if not start<=i<start+count:
            raise ValueError(f'Vertex {i} outside section {v[3]}.')
        for local, value in zip(v[4::2],v[5::2],strict=True):
            weights[i,bone_map[local]]+=value/evidence['weight_unit']
    if np.max(abs(weights.sum(axis=1)-1)) > 2/evidence['weight_unit']:
        raise ValueError('Effective skin weights do not sum to one.')
    basis=np.asarray(evidence['matrix_samples']).reshape(-1,4,3)
    origin=basis[:,0]
    return xyz,weights,names,origin,basis[:,1:]-origin[:,None]

def body_interpolation(points, body, faces, weights):
    surface=tree(([Vector(v) for v in body],faces))
    result = []
    distances = []
    for p in points:
        q, normal, face, d=surface.find_nearest(Vector(p))
        a,b,c=body[list(faces[face])]
        # Least-squares barycentrics on the selected body triangle.
        uv=np.linalg.lstsq(np.stack((b-a,c-a),axis=1),np.asarray(q)-a,rcond=None)[0]
        coord=np.maximum([1-uv.sum(),*uv],0)
        result.append((coord/coord.sum())@weights[list(faces[face])])
        distances.append(d)
    return np.asarray(result),np.asarray(distances)

def unique_weights(mapping, weights, n):
    total=np.zeros((n,weights.shape[1]))
    np.add.at(total,mapping,weights)
    return total/np.bincount(mapping)[:,None]

def bones_sorted(names,w,limit=6):
    return {names[i]:round(float(w[i]),5) for i in np.argsort(-w)[:limit] if w[i]>0.0001}

def groups(name):
    if 'clavicle' in name or 'scapula' in name or 'pec' in name:
        return 'clavicula'
    if 'upperarm' in name:
        return 'humero'
    if 'spine' in name or 'neck' in name or 'pelvis' in name:
        return 'torso'
    return 'otros'

def geometry(points, faces, surface):
    hits,pairs=crossings(points,faces,surface,count_self=True)
    _, signed=contact_samples(np.asarray(faces)[hits],points,surface)
    return {'faces':len(hits),'pairs':pairs,'max_sample_mm':round(max(0.,-signed.min())*1000,3) if signed.size else 0},hits

def destination_patch(source_edits, collection_to_source, render_to_source, bind_positions):
    """Match localized edits to Creator's target bind positions, welding render seams."""
    by_vertex = {}
    for vertex, position in zip(render_to_source, bind_positions, strict=True):
        if vertex in by_vertex and np.linalg.norm(by_vertex[vertex] - position) > .000003:
            raise ValueError(f'La costura redimensionada no coincide en el vértice {vertex}.')
        by_vertex[vertex] = position
    edits = {}
    for source_edit in source_edits:
        vertex = collection_to_source[source_edit['vertex']]
        weights = source_edit['weights']
        if vertex in edits and edits[vertex]['weights'] != weights:
            raise ValueError(f'Los duplicados de costura tienen pesos diferentes en {vertex}.')
        edits[vertex] = {'position': by_vertex[vertex].tolist(), 'weights': weights}
    return {'edits': list(edits.values())}


def analyze(config):
    """Compare the worn meshes with the body and estimate a bounded redistribution."""
    started = time.perf_counter()
    run = Path(config['output'])
    run.mkdir()
    root = Path(config['capture'])
    reports=read(root/'creator.json')
    if not reports['complete']:
        raise RuntimeError('Captura incompleta.')
    guide_case = config['guided_case']
    original_case = config['original_case']
    folder = root / guide_case
    fit = read(Path(config['cloth_source']))
    first=next(iter(reports['items'][guide_case]['clips']))+'_0'
    reference, weights, names, _, _=render_evidence(folder/f'{first}_cloth_weights.json')
    body, body_weights, body_names, _, _=render_evidence(folder/'reference_body_weights.json')
    body_faces=mesh(folder/f'{first}_body_matrix.obj')[1]
    body_by_name={name.casefold():i for i,name in enumerate(body_names)}
    if not {name.casefold() for name in names}<=body_by_name.keys():
        raise ValueError('Los esqueletos no comparten todos los huesos de la camiseta.')
    body_weights=body_weights[:,[body_by_name[x.casefold()] for x in names]]
    collection=np.asarray([v[:3] for v in fit['vertices']])
    source, collection_to_source=weld(collection,1.e-6)
    if len(source)!=1462:
        source, collection_to_source=weld(collection,1.e-5)
    source_faces=collection_to_source[np.asarray(fit['faces'])]
    ref_faces=mesh(folder/f'{first}_cloth_matrix.obj')[1]
    faces=np.asarray(ref_faces)
    mapping, graph=match_topology(source,source_faces,reference,faces)
    native=np.zeros((len(collection),len(names)))
    for index,v in enumerate(fit['vertices']):
        for bone, weight in zip(v[3::2],v[4::2],strict=True):
            native[index,names.index(fit['bones'][bone][0])]+=weight
    if np.max(abs(native.sum(axis=1)-1))>1.e-4:
        raise ValueError('Invalid source weights.')
    rest=unique_weights(mapping,weights,len(source))
    native_unique=unique_weights(collection_to_source,native,len(source))
    equal_splits=float(np.max(abs(weights-rest[mapping]).sum(axis=1)))
    source_equal_splits=float(np.max(abs(native-native_unique[collection_to_source]).sum(axis=1)))
    outfit_diff=abs(native_unique-rest).sum(axis=1)
    surface_w, bind_gap=body_interpolation(reference,body,body_faces,body_weights)
    below=unique_weights(mapping,surface_w,len(source))

    def mean(group):
        return np.stack([group[sorted(near)].mean(axis=0) for near in graph])
    smooth=mean(rest)
    dist_body=abs(below-rest).sum(axis=1)*.5
    dist_near=abs(smooth-rest).sum(axis=1)*.5
    mask=abs(source[:,0])
    h=source[:,2]
    rough_region=np.clip((mask-.085)/.045,0,1)*np.clip((.310-mask)/.045,0,1)*np.clip((h-1.10)/.11,0,1)
    region=rough_region>.2
    possible=rest + smooth + below
    kinds=np.asarray([groups(name) for name in names])
    targets=[smooth,below]
    for group in ('clavicula','humero','torso'):
        restricted=possible*(kinds==group)[None,:]
        # Keep the target on the relevant shoulder or arm. Nearby torso bones are axial.
        for i,name in enumerate(names):
            if name.endswith('_l'):
                restricted[source[:,0] > .02,i]=0
            if name.endswith('_r'):
                restricted[source[:,0] < -.02,i]=0
        sums=restricted.sum(axis=1)
        target=rest.copy()
        has=sums>1.e-6
        target[has]=restricted[has]/sums[has,None]
        targets.append(target)
    deltas=np.stack(targets,axis=1)-rest[:,None,:]

    frames = {}
    fit_frames = set(config['fit_frames'])
    hits_region=Counter()
    original={}
    for clip, rows in reports['items'][guide_case]['clips'].items():
        for index,row in enumerate(rows):
            tag=f'{clip}_{index}'
            v, w, bone_names, origin, lin=render_evidence(folder/f'{tag}_cloth_weights.json')
            assert bone_names==names and np.array_equal(v,reference) and np.array_equal(w,weights)
            cloth, topology=mesh(folder/f'{tag}_cloth_matrix.obj')
            assert topology==ref_faces
            cloth=np.asarray(cloth)
            bodyverts, bodytris=mesh(folder/f'{tag}_body_matrix.obj')
            skin=tree((bodyverts,[tuple(reversed(t)) for t in bodytris]))
            original_folder=root / original_case
            orig_body=original_folder/f'{tag}_body_matrix.obj'
            if orig_body.read_bytes()!=(folder/f'{tag}_body_matrix.obj').read_bytes():
                raise ValueError(f'{tag}: different body in original and guided.')
            original_verts,original_faces=mesh(original_folder/f'{tag}_cloth_matrix.obj')
            original[tag]=geometry(np.asarray(original_verts),original_faces,skin)[0]
            bonespaces=np.einsum('vi,bic->vbc',reference,lin)+origin[None,:,:]
            direct=np.einsum('vb,vbc->vc',weights,bonespaces)
            error=np.linalg.norm(direct-cloth,axis=1)
            if error.max() > .00008:
                raise ValueError(f'{tag}: skinning differs from probe by {1000*error.max():.4f} mm.')
            geom, hits=geometry(cloth,ref_faces,skin)
            for k in np.unique(mapping[faces[hits]]):
                hits_region[int(k)]+=1
            effects=np.einsum('vgb,vbc->vgc',deltas[mapping],bonespaces)
            frames[tag]={'pose':cloth,'effects':effects,'time':row['seconds'],'skin':skin,
                         'before':geom,'hits':hits,'fit':tag in fit_frames,'skinning_max_error_mm':round(float(error.max()*1000),6)}
    names_of_groups=sorted(set(kinds))

    def geometry_on_vertices(indices):
        indices=list(indices)
        return dict(count=len(indices),body_L1_half_median=round(float(np.median(dist_body[indices])),5),
                    neighbors_L1_half_median=round(float(np.median(dist_near[indices])),5),
                    groups_mean={group:round(float(rest[indices][:,kinds==group].sum(axis=1).mean()),4) for group in names_of_groups},
                    underlying_mean={group:round(float(below[indices][:,kinds==group].sum(axis=1).mean()),4) for group in names_of_groups})

    critical = np.unique(mapping[faces[sorted({i for k in config['critical_frames'] for i in frames[k]['hits']})]])
    edges={(min(a,b),max(a,b)) for a in critical for b in graph[a]}
    lens=[1000*np.linalg.norm(source[a]-source[b]) for a,b in edges]
    incident=sorted(critical,key=lambda i:(hits_region[i],dist_body[i]),reverse=True)[:12]
    protected = set(config['protected_frames'])
    diagnosis = {
        'render_vertices':len(reference),'source_vertices':len(source),'source_cloth_indices':len(collection),
        'render_section_count':len(read(folder/f'{first}_cloth_weights.json')['sections']),
        'source_to_outfit_max_L1':round(float(outfit_diff.max()),6),
        'source_to_outfit_median_L1':round(float(np.median(outfit_diff)),6),
        'max_duplicate_L1':equal_splits,'source_max_duplicate_L1':source_equal_splits,
        'critical_region':geometry_on_vertices(critical),
        'surrounding_region':geometry_on_vertices(np.flatnonzero(region)),
        'nearest_body_distance_mm_median': round(float(1000 * np.median(bind_gap)), 3),
        'critical_edge_length_mm_percentiles':np.percentile(lens,[10,50,90,100]).tolist(),
        'examples':[{'source_index':int(i),'source_position_m':source[i].tolist(),'hit_poses':hits_region[i],
                     'garment':bones_sorted(names,rest[i]),'body':bones_sorted(names,below[i]),
                     'neighbors':bones_sorted(names,smooth[i])} for i in incident],
        'original':original,
        'guided': {
            tag: {**{k: frame[k] for k in ('time', 'before', 'fit', 'skinning_max_error_mm')},
                  'protected': tag in protected,
                  'independent': not frame['fit'] and tag not in protected}
            for tag, frame in frames.items()
        },
    }
    export(run / 'diagnostico.json',diagnosis)
    print(json.dumps({k:v for k,v in diagnosis.items() if k not in ('examples','original','guided')},indent=2),flush=True)

    # The default outfit evaluates a second weight field. Optimize against that
    # measured field, and keep source-like and runtime-equivalent edits separate.
    if equal_splits>.001:
        raise ValueError('Split vertices need separate analysis before authoring a seam-coherent candidate.')

    missing = (fit_frames | protected | set(config['critical_frames'])) - frames.keys()
    if missing:
        raise ValueError(f'No se capturaron las poses {sorted(missing)}.')
    locations = {tag: set(data['hits']) for tag, data in frames.items() if data['fit']}
    term=np.zeros((len(source),len(targets)))
    max_mix=rough_region*.30
    faces_source=mapping[faces]
    for step_index in range(35):
        step=np.zeros_like(term)
        n=np.zeros(len(source))
        for tag,data in frames.items():
            if not data['fit']:
                continue
            moved=data['pose']+np.einsum('vgc,vg->vc',data['effects'],term[mapping])
            if step_index % 7 == 0:
                locations[tag].update(crossings(moved,ref_faces,data['skin']))
            candidates=sorted(locations[tag])
            if not candidates:
                continue
            tri=faces[candidates]
            normals,signed=contact_samples(tri,moved,data['skin'])
            error=np.clip(.0003-signed,0,.03)
            gradient=np.einsum('fqk,fjgk,qj->fqjg',normals,data['effects'][tri],BARYCENTRIC)
            squared=(gradient**2).sum(axis=(2,3))
            scale=np.divide(error,squared,out=np.zeros_like(error),where=squared>1.e-10)
            values=np.einsum('fqjg,fq->fjg',gradient,scale)
            for corner in range(3):
                np.add.at(step,faces_source[candidates,corner],values[:,corner])
                np.add.at(n,faces_source[candidates,corner],((error>0)*BARYCENTRIC[:,corner]).sum(axis=1))
        term=np.maximum(0,term+.40*step/np.maximum(n,10)[:,None]+.17*(mean(term)-term)-.02*term)
        term*=np.minimum(1,max_mix/np.maximum(term.sum(axis=1),1.e-8))[:,None]

    # Local backtracking preserves the two contacts-free I01 idle samples.
    for _ in range(12):
        affected=set()
        for tag in sorted(protected):
            f=frames[tag]
            old=f['pose']
            revised_pos=old+np.einsum('vgc,vg->vc',f['effects'],term[mapping])
            for i in crossings(revised_pos,ref_faces,f['skin']):
                affected.update(faces_source[i])
        if not affected:
            break
        term[list(affected)] *= .45
    ell=rest + np.einsum('vgb,vg->vb',deltas,term)
    delta=ell-rest
    revised=np.maximum(0,rest+delta)
    keep=np.argsort(revised,axis=1)[:,-12:]
    sparse=np.zeros_like(revised)
    np.put_along_axis(sparse,keep,np.take_along_axis(revised,keep,axis=1),axis=1)
    sparse[sparse < .00003] = 0
    sparse/=sparse.sum(axis=1)[:,None]
    changed=np.flatnonzero(abs(sparse-rest).sum(axis=1)>.0005)
    edits=[{'vertex':i,'position':collection[i].tolist(),
            'weights':{names[j]:float(sparse[k,j]) for j in np.flatnonzero(sparse[k])}}
           for i,k in enumerate(collection_to_source) if k in changed]
    export(run / 'parche.json', {'edits': edits})
    export(run / 'parche-destino.json', destination_patch(edits, collection_to_source, mapping, reference))
    preserved = [
        {'vertex': i, 'position': collection[i].tolist(),
         'weights': {names[j]: float(sparse[source_index, j]) for j in np.flatnonzero(sparse[source_index])}}
        for i, source_index in enumerate(collection_to_source)
    ]
    export(run / 'parche_preservado.json', {'edits': preserved})
    prediction = {}
    for tag, data in frames.items():
        moved = data['pose'] + np.einsum('vgc,vg->vc',data['effects'],term[mapping])
        prediction[tag] = geometry(moved,ref_faces,data['skin'])[0]
    export(run / 'prediccion.json', {
        'frames': prediction, 'changed_source_vertices': len(changed), 'edited_collection_vertices': len(edits),
        'max_weight_L1_half': float(abs(sparse-rest).sum(axis=1).max()*.5),
        'max_mix': float(max_mix.max()), 'seconds': time.perf_counter()-started,
    })


if __name__ == '__main__':
    analyze(read(Path(sys.argv[sys.argv.index('--') + 1])))
