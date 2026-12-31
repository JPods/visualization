import bpy, math, os, json, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from math import sin,cos,pi
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
OUT=os.path.dirname(os.path.abspath(__file__))
W,H=1400,850
f=1400.0; horizon=569.0; eye=1.7; vp=120.0; bx,by=1256.0,735.0
origin=Vector(((bx-W/2)*eye/(by-horizon), f*eye/(by-horizon),0))
d=Vector(((vp-W/2)/f,1,0)).normalized(); lat=Vector((d.y,-d.x,0)); angle=math.atan2(lat.y,lat.x)
def xyz(x,y,z): return origin+lat*x+d*y+Vector((0,0,z))
def mat(name, color, metal=0, rough=.4):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True; n=m.node_tree.nodes.get('Principled BSDF'); n.inputs['Base Color'].default_value=(*color,1); n.inputs['Metallic'].default_value=metal; n.inputs['Roughness'].default_value=rough; return m
concrete=mat('warm pale concrete',(0.60,.62,.62),.04,.58); steel=mat('powder coated guideway',(.66,.69,.71),.15,.35); inside=mat('shadowed slot',(.075,.083,.09),.15,.6); solar=mat('blue photovoltaic glass',(.018,.075,.15),.52,.26); solar2=mat('blue PV alternate',(.022,.09,.18),.50,.27); solarframe=mat('anodized thin panel trim',(.27,.33,.38),.5,.38); white=mat('pearl white pod',(.9,.91,.91),.18,.27); dark=mat('charcoal lower body',(.075,.093,.12),.28,.31); blue=mat('lapis blue accent',(.012,.25,.65),.22,.27); yellow=mat('gold end accent',(.97,.59,.018),.15,.3); seal=mat('window rubber seal',(.025,.035,.043),.05,.56); glass=mat('reflective blue gray glazing',(.055,.125,.16),.38,.16); shaft=mat('brushed steel shaft',(.25,.29,.32),.74,.28)

def assign(o,m): o.data.materials.append(m); return o

def box(name,x,y,z,sx,sy,sz,m,bevel=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=xyz(x,y,z)); o=bpy.context.object;o.name=name;o.rotation_euler.z=angle;o.dimensions=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);assign(o,m)
 if bevel:
  mod=o.modifiers.new('soft edge','BEVEL');mod.width=bevel;mod.segments=3;mod.affect='EDGES';mod=o.modifiers.new('weighted normals','WEIGHTED_NORMAL')
 return o

def cone(name,x,y,z1,z2,r1,r2,m):
 bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=r1,radius2=r2,depth=z2-z1,location=xyz(x,y,(z1+z2)/2));o=bpy.context.object;o.name=name;assign(o,m)
 for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
 return o

def mesh(name,verts,faces,m):
 me=bpy.data.meshes.new(name);me.from_pydata([xyz(*v) for v in verts],[],faces);me.update();ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob);assign(ob,m);return ob

start,end=-28,420; L=end-start; mid=(end+start)/2
for x in [-1.75,1.75]:
 # independent 0.5 m guideway, 0.2 m continuous bottom opening
 box('Guideway top',x,mid,5.96,.50,L,.08,steel,.008)
 for side in [-1,1]:
  box('Guideway vertical wall',x+side*.21,mid,5.75,.08,L,.36,steel,.005)
  box('Guideway bottom lip',x+side*.175,mid,5.54,.15,L,.08,steel,.003)
 box('Hidden dark interior roof',x,mid,5.89,.34,L,.025,inside)
for s in range(-30,421,30):
 cone('6 m tapered column',0,s,0,6,.4,.25,concrete)
 box('4 m T crossarm',0,s,6.13,4,.24,.26,steel,.025)
# uniform transverse cylindrical canopy, no longitudinal wiggle. 4m span, 0.65m rise.
R=(2**2+.65**2)/(2*.65); base=6.27
# 6 transverse strips x 2 m length panels; tiny seams retain near-contiguous canopy
for ix in range(8):
 x1=-2+4*ix/8; x2=-2+4*(ix+1)/8
 def z(x):return base+math.sqrt(R*R-x*x)-math.sqrt(R*R-4)
 # continuous glazed strip with subtly spaced ribs
 steps=8; verts=[]
 for j in range(steps+1):
  x=x1+(x2-x1)*j/steps;verts.extend([(x,start,z(x)),(x,end,z(x))])
 faces=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(steps)]
 ob=mesh('Transverse curved PV strip',verts,faces,solar if ix%2==0 else solar2); sol=ob.modifiers.new('thin PV shell','SOLIDIFY');sol.thickness=.025
 for p in ob.data.polygons:p.use_smooth=True
for s in range(-28,421,2):
 verts=[]
 for j in range(17):
  x=-2+4*j/16; zz=base+math.sqrt(R*R-x*x)-math.sqrt(R*R-4)+.007;verts.extend([(x,s-.008,zz),(x,s+.008,zz)])
 mesh('Panel module seam',verts,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(16)],solarframe)
for x in [-2,2]:box('Solar canopy slim side molding',x,mid,base,.035,L,.045,solarframe,.005)

# Exterior-styled pods. Separate pieces, no bogies visible.
def pod(x,s,accent,reverse=False):
 # 2.60 x 1.55 x 1.60 m exterior: z 3.54 to 5.14
 z0=3.54
 box('Pod rounded lower hull',x,s,z0+.18,1.46,2.43,.36,dark,.16)
 box('Pod pearl shoulder',x,s,z0+.43,1.55,2.60,.36,white,.16)
 box('Pod cabin core',x,s,z0+.88,1.50,2.54,.99,white,.17)
 box('Pod roof cap',x,s,z0+1.45,1.54,2.60,.30,white,.145)
 # wraparound two facing rows: side glass 2 bays, with visible central mullion; end glass.
 for side in [-1,1]:
  px=x+side*.753
  box('Pod side accent surround',px,s,z0+.91,.075,2.25,.92,accent,.035)
  for a in [-.53,.53]:
   box('Pod side window rubber',px+side*.032,s+a,z0+.93,.06,1.01,.76,seal,.029)
   box('Pod side glass',px+side*.063,s+a,z0+.93,.035,.92,.68,glass,.017)
  box('Pod glazing center stile',px+side*.06,s,z0+.93,.045,.055,.74,seal,.01)
 for side in [-1,1]:
  yy=s+side*1.25
  c=yellow if (side==1)^reverse else blue
  box('Pod end accent surround',x,yy,z0+.94,1.23,.075,.97,c,.035)
  box('Pod end window rubber',x,yy+side*.035,z0+.94,1.13,.055,.79,seal,.025)
  box('Pod end window',x,yy+side*.062,z0+.94,1.04,.033,.70,glass,.015)
 for sy in [-.72,.72]:
  cone('slender vertical suspension shaft',x,s+sy,5.13,5.65,.026,.026,shaft)
 # subtle small white logos on exterior optional, not needed at range
pods=[(-1.75,6,blue),(1.75,16,blue),(-1.75,37,blue),(1.75,61,blue),(-1.75,80,blue),(1.75,115,blue),(-1.75,135,blue),(1.75,178,blue),(-1.75,195,blue),(1.75,255,blue)]
for x,s,c in pods:pod(x,s,c,x>0)

# camera pinhole calibration on approved median. Level camera; shifted vertical framing.
bpy.ops.object.camera_add(location=(0,0,eye));cam=bpy.context.object;cam.name='Plano background calibrated camera';cam.rotation_euler=Vector((0,1,0)).to_track_quat('-Z','Y').to_euler();cam.data.lens=f*36/W;cam.data.sensor_width=36;cam.data.sensor_fit='HORIZONTAL';cam.data.shift_y=(horizon-H/2)/W;cam.data.clip_end=1100
sc=bpy.context.scene;sc.camera=cam;sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.resolution_percentage=100
bpy.context.view_layer.update()
def pix(p):q=world_to_camera_view(sc,cam,p);return [round(q.x*W,2),round((1-q.y)*H,2)]
print('BASE',pix(xyz(0,0,0)),'TOP',pix(xyz(0,0,6)),'NEXT',pix(xyz(0,30,0)),'VP',pix(xyz(0,100000,0)))
# Correct the vertical shift if Blender camera convention differs.
if abs(pix(xyz(0,0,0))[1]-by)>3:
 cam.data.shift_y*=-1;bpy.context.view_layer.update();print('CORRECTED',pix(xyz(0,0,0)),pix(xyz(0,0,6)))
# directional daylight matching background (light from upper-left foreground)
world=bpy.data.worlds.new('Daylight');sc.world=world;world.use_nodes=True;bg=world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.57,.70,1,1);bg.inputs[1].default_value=.52
bpy.ops.object.light_add(type='SUN',location=(-10,-8,14)); l=bpy.context.object;l.name='Sun from upper left';l.rotation_euler=Vector((.65,.28,-1)).to_track_quat('-Z','Y').to_euler();l.data.energy=2.6;l.data.angle=.05
# shadow catcher leaves the original synthetic streetscape intact.
bpy.ops.mesh.primitive_plane_add(size=1600,location=(0,100,-.012));plane=bpy.context.object;plane.name='Ground shadow catcher';plane.is_shadow_catcher=True
sc.render.engine='CYCLES';sc.cycles.samples=32;sc.cycles.use_denoising=False;sc.cycles.max_bounces=5;sc.cycles.transparent_max_bounces=4
sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='AgX';sc.render.filepath=os.path.join(OUT,'Plano_infrastructure.png')
params=dict(source='v0.1.1 synthetic background and approved median alignment; no survey',width=W,height=H,estimated_eye_height_m=eye,focal_length_px=f,horizon_y_px=horizon,route_vanishing_x_px=vp,nearest_column_base_px=[bx,by],column_height_m=6,column_spacing_m=30,guideway_offset_m=1.75,guideway_section_m=[.5,.5],continuous_slot_m=.2,solar_width_m=4,solar_arc_rise_m=.65,projected_column_bases=[pix(xyz(0,s,0)) for s in [0,30,60,90]],projected_near_top=pix(xyz(0,0,6)))
json.dump(params,open(os.path.join(OUT,'Plano_camera.json'),'w'),indent=2)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'Plano_6m.blend'))
bpy.ops.render.render(write_still=True)
