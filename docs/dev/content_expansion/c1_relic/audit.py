from pathlib import Path
import sys,re,json,math,hashlib
from collections import deque
from PIL import Image
O=Path(__file__).resolve().parent; R=O.parents[3]
sys.path[:0]=[str(O.parent/'jh_m1'),str(O.parent/'jh_f3/地编')]
from build_s2_candidate import node_map,decode
from protect_layout import polygon_keys
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
inputs={};scenes={};targets=[]
def source(rel):
 p=R/rel;inputs[rel]=sha(p);return p
for name in ('overworld','scene_qingfengyi','scene_cave','scene_heifengzhai','scene_ferry_locked','scene_shixi'):
 s=source(f'scenes/maps/{name}.tscn').read_text(encoding='utf-8');n=node_map(s)
 ext={i:p for p,i in re.findall(r'^\[ext_resource .*?path="res://([^"]+)".*?id="([^"]+)"',s,re.M)}
 blocked=set();layers={};ground=set(decode(n['Ground'][1]))
 for layer in ('Ground','Decor','Conditional'):
  if layer not in n:continue
  b=n[layer][1];ts=ext[re.search(r'tile_set = ExtResource\("([^"]+)"',b)[1]];keys=polygon_keys(source(ts).read_text())['blocked'];cells=decode(b)
  blocked.update(c for c,v in cells.items() if v in keys);layers[layer]=[ts,len(cells)]
 if 'Conditional' in n:assert set(decode(n['Conditional'][1]))<=ground
 bind=json.loads(source(re.search(r'metadata/\w+_visual_manifest = "res://([^"]+)"',s)[1]).read_text(encoding='utf-8'))
 if 'scenes' in bind:bind=next(x for x in bind['scenes'] if x['scene_id']==name)
 def pos(k):return tuple(map(int,re.search(r'position = Vector2\((-?\d+), (-?\d+)\)',n[k][1]).groups()))
 fg=[]
 for part in bind['foreground']:
  k=part['node_path'];b=n[k][1];tex=ext[re.search(r'texture = ExtResource\("([^"]+)"',b)[1]]
  assert tex==part['texture_path'][6:] and list(pos(k))==part['origin_px'];fg.append((k,pos(k),Image.open(source(tex)).convert('RGBA').getchannel('A')))
 cam=n['Camera'][1];size=[int(re.search('limit_'+x+r' = (\d+)',cam)[1]) for x in ['right','bottom']];zoom=re.search(r'zoom = Vector2\(([\d.]+)',cam)
 scenes[name]=dict(canvas=size,zoom=2 if name=='overworld' else float(zoom[1]) if zoom else 1,layers=layers,walk=len(ground-blocked),foreground_count=len(fg))
 def cover(pt):
  x,y=pt;hits={}
  for k,(u,v),im in fg:
   if u>=x+16 or v>=y+8 or u+im.width<=x-16 or v+im.height<=y-41:continue
   count=sum(im.crop((x-16-u,y-41-v,x+16-u,y+8-v)).histogram()[1:]);
   if count:hits[k]=count
  return hits
 def check(start,k,r,offset=(0,0)):
  a=pos(start);m=pos(k);b=(m[0]+offset[0],m[1]+offset[1]);assert math.dist(m,b)<=r
  grid=lambda p:(p[0]//32,p[1]//32);c=grid(a);end=grid(b);walk=ground-blocked
  assert c in walk and end in walk,(name,k,c,end)
  q=deque([c]);prev={c:None}
  while q:
   x,y=q.popleft()
   for d in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
    if d in walk and d not in prev:prev[d]=(x,y);q.append(d)
  assert end in prev,(name,k);p=end;route=[]
  while p is not None:route.append((32*p[0]+16,32*p[1]+16));p=prev[p]
  route=[a]+route[::-1]+[b];clear=999
  for (x,y),(u,v) in zip(route,route[1:]):
   for t in range(33):
    X=x+(u-x)*t/32;Y=y+(v-y)*t/32-6;gx,gy=int(X//32),int(Y//32)
    for i in range(gx-1,gx+2):
     for j in range(gy-1,gy+2):
      if (i,j) in blocked:clear=min(clear,math.hypot(max(i*32-X,0,X-i*32-32),max(j*32-Y,0,Y-j*32-32)))
  assert clear>=9.8,(name,k,clear)
  targets.append(dict(scene=name,origin=start,marker=k,marker_px=m,foot_px=b,threshold=r,distance=math.dist(m,b),grid_steps=len(route)-3,route=route,foreground_body_overlap=cover(b),foreground_marker_overlap=cover(m),sampled_clearance_capped_32=min(32,round(clear,3))))
  print(name,k,b,len(route)-3,cover(b))
 spawn='Characters/player_spawn'
 if name=='overworld':
  town='Markers/Return_scene_qingfengyi';cart='Markers/Observe_ob_luoyanpo_cart_01'
  check('Markers/Node_n_qingfengyi',cart,40,(0,-16));check(town,cart,40,(0,-16))
  for j in ('02','03'):check(town,cart[:-2]+j,40)
  for dest in ('shixi','cave','heifengzhai','qingfengyi'):check(cart,'Markers/Portal_scene_'+dest,26)
  check('Markers/Return_scene_shixi','Markers/Portal_scene_shixi',26)
  scenes[name]['locked_portal']=pos('Markers/Portal_scene_ferry_locked')
 if name=='scene_qingfengyi':check(spawn,'Characters/npc_slot_02',30);check('Characters/npc_slot_02','Markers/Exit_scene_qingfengyi',28)
 if name=='scene_cave':
  for k,r in [('cave_01/Exit_scene_cave',28),('cave_02/Trigger_trig_dig',30),('cave_01/Observe_r34_rescue_catch',40)]:check(spawn,'Markers/'+k,r)
 if name=='scene_heifengzhai':
  for k in ('hf1_cell/Event_ev_shen_rescue','hf1_cell/Event_ev_cell_heal','hf1_gate/Exit_scene_heifengzhai'):check(spawn,'Markers/'+k,28 if 'Exit' in k else 40)
 if name=='scene_shixi':check(spawn,'Markers/mz_06/Trigger_trig_shixi_reward',30);check('Markers/mz_06/Trigger_trig_shixi_reward','Markers/mz_01/Exit_scene_shixi',28)
 if name=='scene_ferry_locked':assert 'Markers/Observe_ob_dukou_pile_04/pile' in n;check(spawn,'Markers/Observe_ob_dukou_pile_04',40,(0,32))
for f in ('data/tables/flavor_point.csv','data/tables/map_entrance.csv','data/tables/npc_def.csv','src/world/OverworldController.cs','src/world/OverworldMapEntrances.cs','src/world/OverworldRelic.cs','src/world/LocalMapController.cs','src/world/TriggerPoint.cs','src/world/WalkGrid.cs','src/core/WorldMapService.cs'):source(f)
for k,h in inputs.items():assert sha(R/k)==h
(O/'spatial_audit.json').write_text(json.dumps(dict(schema=2,inputs_sha256=inputs,scenes=scenes,targets=targets),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
