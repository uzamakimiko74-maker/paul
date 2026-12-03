import bpy, math, json, random, os
from mathutils import Vector
D='/home/user/paul/video/hanuman/'
TL=json.load(open(D+'timeline.json'));L=TL['lines'];FPS=30;TEST=os.environ.get('TEST')
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
s.render.resolution_x,s.render.resolution_y=(270,480) if TEST else (1080,1920)
s.render.engine='BLENDER_WORKBENCH';s.render.fps=FPS;s.frame_start=1;s.frame_end=int(TL['total']*FPS)
sh=s.display.shading;sh.light='STUDIO';sh.color_type='OBJECT';sh.show_shadows=False;sh.show_cavity=False
sh.show_object_outline=True;sh.object_outline_color=(0,0,0);s.display.render_aa='5'
s.world=bpy.data.worlds.new('w');s.view_settings.view_transform='Standard'
def box(loc,size,col,parent=None):
    col=col[0] if isinstance(col[0],tuple) else col
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.scale=size;o.color=(*col,1)
    if parent:o.parent=parent
    return o
def char(hair,coat,skin=(.95,.75,.6),tail=False):
    r=bpy.data.objects.new('c',None);s.collection.objects.link(r)
    P=lambda l,z,c:box(l,z,c,r);K=(0,0,0)
    P((-.3,0,.35),(.4,.45,.7),coat);P((.3,0,.35),(.4,.45,.7),coat)
    P((0,0,1.3),(1.3,.8,1.2),coat);P((0,0,2.4),(1,1,1),skin);P((0,0,3.0),(1.1,1.1,.35),hair)
    P((-.62,0,2.45),(.25,.3,.5),hair);P((.62,0,2.45),(.25,.3,.5),hair)
    if tail:
        for j in range(6):P((0,.6+.25*j,.8+.35*j),(.3,.3,.45),coat)
    eyes=[P((x,-.52,2.5),(.14,.05,.26),K) for x in(-.25,.25)];brows=[P((x,-.52,2.85),(.3,.05,.07),K) for x in(-.25,.25)]
    scar=P((.3,-.52,1.8),(.28,.05,.07),(.95,.95,.85))
    return r,eyes,brows,P((0,-.52,2.1),(.4,.05,.08),K),scar
def expr(c,e):
    r,eyes,brows,mo,_=c;a=0;bz=2.85;ez=.26
    if e=='ok':mo.scale=(.4,.05,.08);mo.location.z=2.1
    elif e=='shock':mo.scale=(.2,.05,.3);mo.location.z=2.0;bz=3.0;ez=.5
    else:mo.scale=(.35,.05,.07);mo.location.z=1.95;a=.45
    brows[0].rotation_euler.y=-a;brows[1].rotation_euler.y=a
    for b in brows:b.location.z=bz
    for e_ in eyes:e_.scale.z=ez
hero=char((.08,.05,.05),(1,.55,.05),(.85,.35,.2),True)
indra=char((.9,.9,.95),(.95,.95,1),(.95,.8,.65));indra[0].scale=(1.7,1.7,1.7);indra[0].location=(-16,-25,25);expr(indra,'shock')
vayu=char((.7,.9,1),(.55,.75,.95),(.8,.9,1));vayu[0].scale=(2.2,2.2,2.2);vayu[0].location=(16,-6,15)
for c in(indra,vayu):
    c[4].location.z=-50
for x,h in((-28,2.2),(28,2.4),(-42,3)): pass
tint=[];rnd=random.Random(5)
def T(o,cs):tint.append((o,cs));return o
GR=[(.45,.6,.25),(.32,.36,.34),(.04,.06,.1)];MT=[(.7,.42,.25),(.4,.4,.45),(.07,.07,.2)];CL=[(1,1,1),(.5,.52,.58),(.1,.12,.25)]
T(box((0,-20,-4),(400,400,4),GR[0]),GR);T(box((0,0,3),(14,14,10),(.5,.4,.25)),[(.55,.45,.25),(.35,.33,.3),(.06,.06,.12)])
for x,y,sz in((-34,-10,22),(34,-14,26),(-50,-50,30),(50,-60,34),(-30,30,20),(30,34,24),(0,50,40)):
    for lv in range(4):T(box((x,y,-2+lv*sz*.22+sz*.11),(sz*(1-lv*.22),sz*(1-lv*.22),sz*.22),MT),MT)
for cx,cy,cz in((-30,-40,18),(25,-48,26),(-22,-60,36),(32,10,30),(-35,12,24),(15,-30,40)):
    for dx in(-3,0,3):T(box((cx+dx,cy,cz+(dx==0)*1),(5,3.5,2.5),CL),CL)
T(box((-16,-25,23),(10,6,2),CL),CL);T(box((16,-6,14),(10,6,2),CL),CL)
SUN=Vector((0,-70,45))
bpy.ops.mesh.primitive_uv_sphere_add(radius=7,location=SUN);sun=bpy.context.object;sun.color=(1,.5,.03,1)
rays=[box((0,0,0),(1,.4,4.5),(1,.8,.2)) for _ in range(14)]
wind=[box((0,0,0),(.3,.3,.3),(.75,.92,1)) for _ in range(28)]
bolt=[box((0,0,-300),(.7,.7,3),(1,.95,.2)) for _ in range(6)]
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.lens=26;cam.data.clip_end=500
PRE={'aerial':('G',(-45,62,40),(45,62,40),(0,0,0)),'wide':('G',(0,60,22),(0,42,16),(0,0,0)),
'hc':('H',(1.5,-4,2.4),(.5,-3,2.4),(0,0,2.3)),'hw':('H',(9,-15,4),(5,-12,3),(0,0,1.5)),
'below':('H',(2,-6,-4),(0,-5,-3),(0,0,3)),'ots':('H',(.8,6,3.8),(.8,5,3.4),(0,-22,6)),
'sunc':('S',(0,30,-6),(0,16,-5),(0,0,0)),'sunl':('S',(-14,22,-8),(8,20,-4),(0,0,0)),
'indra':('I',(6,-15,2),(3,-11,3),(0,0,1.5)),'bolt':('I',(2,18,6),(0,12,10),(0,-14,-4)),
'vayu':('V',(0,-14,3),(0,-10,3),(0,0,2))}
SH=[[('aerial',1),('sunc',1),('hw',1),('sunl',1)],
[('hc',1),('vayu',1),('hw',1),('below',1)],
[('sunc',1),('hc',1),('ots',1),('hw',1),('below',1.3)],
[('below',1),('aerial',1),('ots',1),('sunl',1),('hc',1),('vayu',1)],
[('sunc',1),('hc',1),('sunl',1),('wide',1.5)],
[('indra',1),('bolt',1),('hc',1),('below',1),('wide',1)],
[('vayu',1.2),('hw',1),('aerial',1),('hc',1)],
[('indra',1),('hc',1),('sunc',1.4),('aerial',1.2),('hc',3.2)]]
HE=['ok','ok','ok','ok','shock','sad','sad','ok']
VM=[0,0,0,0,0,1,.5,1,0]
lerp=lambda a,b,u:a+(b-a)*u
def c3(cs,m):
    a,b,u=(cs[0],cs[1],m*2) if m<.5 else (cs[1],cs[2],m*2-1)
    return tuple(lerp(x,y,u) for x,y in zip(a,b))
BG=[(.97,.66,.3),(.33,.36,.4),(.01,.01,.08)]
def lv(a,b,u):return Vector(a)*(1-u)+Vector(b)*u
def upd(sc,*a):
    t=(sc.frame_current-1)/FPS;i=len(L)-1
    for j,l in enumerate(L):
        if t<l['end']:i=j;break
    l=L[i];u=min(1,max(0,(t-l['start'])/(l['end']-l['start'])))
    m=lerp(VM[i],VM[i+1],u);s.world.color=c3(BG,m)
    for o,cs in tint:o.color=(*c3(cs,m),1)
    sw=[w for _,w in SH[i]];tot=sum(sw);p=u*tot;acc=0;idx=0
    for idx,w in enumerate(sw):
        if p<acc+w or idx==len(sw)-1:break
        acc+=w
    v=min(1,(p-acc)/sw[idx]);name=SH[i][idx][0]
    hp=Vector((0,0,8));rx=0
    if i==2 and u>.5:hp=lv((0,0,8),(0,-6,20),(u-.5)/.5)
    elif i==3:hp=lv((0,-6,20),(0,-58,42),u)
    elif i==4:hp=Vector((0,-58,42))+Vector((math.sin(t*40)*.15,0,0))
    elif i==5:hp=lv((0,-58,42),(0,-4,8.6),u);rx=u*4*math.pi
    elif i==6:hp=Vector((0,0,9.2));rx=math.pi/2
    elif i==7:rx=lerp(math.pi/2,0,min(1,u/.35));hp=Vector((0,0,lerp(9.2,8,min(1,u/.35))))
    hero[0].location=hp;hero[0].rotation_euler.x=rx;hero[0].scale=(.85,.85,.85);expr(hero,HE[i])
    hero[4].location.z=1.8 if (i==7 and idx==len(sw)-1) else -50
    sc_=1.0 if i<4 else (max(.001,1-min(1,u*2)) if i==4 else (.001 if i<7 else max(.001,min(1,u/.6))))
    sun.scale=(sc_,sc_,sc_);sun.location=SUN
    for k,r in enumerate(rays):
        ang=k/14*2*math.pi+t*.4;r.location=SUN+Vector((11*sc_*math.cos(ang),0,11*sc_*math.sin(ang)));r.rotation_euler.y=-ang;r.scale=(1,.4,4.5*sc_)
    if i==5 and u<.55:
        ip=Vector(indra[0].location)+Vector((0,0,3));q=u/.55;tgt=Vector(hero[0].location)
        for k,b in enumerate(bolt):b.location=ip+(tgt-ip)*(k/5)+Vector((1.6*(k%2*2-1),0,0))
    else:
        for b in bolt:b.location=(0,0,-300)
    wc=None if i in(4,5) else (Vector((16,-6,19)) if i==6 else hp+Vector((0,0,1.5)))
    tt=2.0 if i==6 else t
    for k,w in enumerate(wind):
        if wc is None:w.location=(0,0,-300);continue
        a_=k/28*2*math.pi+tt*3;rr=7+.8*(k%3)
        w.location=wc+Vector((rr*math.cos(a_),rr*math.sin(a_)*.6,(k%7-3)*.5))
    A={'G':Vector((0,-10,10)),'H':hp,'S':SUN,'I':Vector(indra[0].location)+Vector((0,0,2)),'V':Vector((16,-6,19))}
    n,o0,o1,lk=PRE[name];An=A[n];cp=An+Vector(o0)*(1-v)+Vector(o1)*v;cam.location=cp
    cam.rotation_euler=(An+Vector(lk)-cp).to_track_quat('-Z','Y').to_euler()
bpy.app.handlers.frame_change_pre.append(upd)
if TEST:
    for f in[int(x) for x in os.environ.get('FR','20').split(',')]:
        s.frame_set(f);s.render.filepath=D+f't{f:04d}.png';bpy.ops.render.render(write_still=True)
else:
    s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264'
    s.render.ffmpeg.constant_rate_factor='HIGH';s.render.filepath=D+'raw.mp4';bpy.ops.render.render(animation=True)
