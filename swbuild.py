from pathlib import Path
import win32com.client as w, pythoncom as c
from math import cos,sin,pi,sqrt
import sys,json,os,time
root=Path(__file__).resolve().parent
os.chdir(root)
parts=root/'parcalar'
parts.mkdir(exist_ok=True)
tpl=Path('C:/ProgramData/SOLIDWORKS/SOLIDWORKS 2026/templates')
sw=w.GetActiveObject('SldWorks.Application')
assert sw.Visible
util=sw.GetMathUtility
def vec(a):return w.VARIANT(c.VT_ARRAY|c.VT_R8,list(a))
def ref(t=c.VT_I4):return w.VARIANT(c.VT_BYREF|t,0)
def save(doc,path):
    e,u=ref(),ref()
    ok=doc.Extension.SaveAs(str(path),0,1,w.VARIANT(c.VT_DISPATCH,None),e,u)
    print('saved',path.name,ok,e.value,u.value,flush=True)
    assert ok and e.value==0
def new(kind):return sw.NewDocument(str(next(tpl.glob('*.'+kind))),0,0.,0.)
def plane(d):
    f=d.FirstFeature
    while f and f.GetTypeName2!='RefPlane':f=f.GetNextFeature
    assert f and f.Select2(False,0)
def shape(d,profile,h,z,name,expected):
    d.ClearSelection2(True)
    plane(d)
    sk=d.SketchManager
    sk.InsertSketch(True)
    sk.AddToDB=True
    area=0
    for i,p in enumerate(profile):
        if len(p)==3 and isinstance(p[0],(float,int)):
            x,y,r=p
            assert sk.CreateCircleByRadius(x/1000,y/1000,0.,r/1000)
            a=pi*r*r
        else:
            a=0
            for (x,y),(u,v) in zip(p,p[1:]+p[:1]):
                assert sk.CreateLine(x/1000,y/1000,0.,u/1000,v/1000,0.)
                a+=(x*v-y*u)/2
        area+=abs(a)*(-1 if i else 1)
    sk.AddToDB=False
    sk.InsertSketch(True)
    f=d.FeatureManager.FeatureExtrusion2(True,False,False,0,0,h/1000,0.,False,False,False,False,0.,0.,False,False,False,False,True,True,True,3 if z else 0,abs(z)/1000,z<0)
    assert f,name
    f.Name=name
    expected+=area*h
    return expected
def measure(d,expected):
    bodies=d.GetBodies2(0,False)
    assert len(bodies)==1
    b=bodies[0]
    vol=b.GetMassProperties(1.)[3]*1e9
    box=[]
    for k in range(3):
        for s in (-1.,1.):
            
            ok,*abc=b.GetExtremePoint(*[s if i==k else 0. for i in range(3)],0.,0.,0.)
            assert ok
            box.append(round(abc[k]*1000,5))
    print('CAD',vol,box,flush=True)
    assert abs(vol-expected)<max(.01,abs(expected)*1e-6),(vol,expected)
    return [len(bodies),round(vol,4),box]
def rect(w,h,x=0,y=0):
    return [(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)]
def ring(r,n=6,ang=0,x=0,y=0):return [(x+cos(ang+i*2*pi/n)*r,y+sin(ang+i*2*pi/n)*r) for i in range(n)]
blue='106681'
navy='22364B'
orange='EE7823'
steel='A8B8C0'
dark='343F4C'
red='CA3829'
white='F7F4E8'
brass='D5A857'
spec={}
def part(key,color,*feats):
    spec[key]=(color,feats)
def make(key):
    col,feats=spec[key]
    path=parts/(key+'.sldprt')
    if path.exists():return
    d=new("prtdot")
    expected=0
    log=[]
    for name,h,z,*prof in feats:
        expected=shape(d,prof,h,z,name,expected)
        log.append((name,measure(d,expected)))
    d.MaterialPropertyValues=vec([int(col[i:i+2],16)/255 for i in (0,2,4)]+[.35,.75,.45,.45,0.,0.])
    d.ShowNamedView2('',7)
    d.ViewZoomtofit2
    save(d,path)
    with open('olcumler.jsonl','a',encoding='utf8') as stream:print(json.dumps([key,log]),file=stream)
    sw.CloseDoc(d.GetTitle)
def pinholes(ys):return [(x,y,21) for x in (-732.5,732.5) for y in ys]
part('01-dikme',blue,('Ayar-delikli-lama',30,-15,rect(165,2150,0,1075),*[(0,y,21) for y in [*range(270,1231,120),1870]]))
ident=(1,0,0,0,1,0,0,0,1)
back=(-1,0,0,0,1,0,0,0,-1)
up=(1,0,0,0,0,-1,0,1,0)
side=(0,0,-1,0,1,0,1,0,0)
left=(0,0,1,0,1,0,-1,0,0)
def vstr(a):return w.VARIANT(c.VT_ARRAY|c.VT_BSTR,a)
places=[]
def put(k,x,y,z,rot=ident):places.append((k,x,y,z,rot))
def assemble():
    d=new('asmdot');d._FlagAsMethod('AddComponents3')
    for group in dict.fromkeys(i[0][:2] for i in places):
        entries=[i for i in places if i[0][:2]==group]
        files=[str(parts/(k+'.sldprt')) for k,*_ in entries]
        trans=[[*r,x/1000,y/1000,z/1000,1.,0.,0.,0.] for k,x,y,z,r in entries]
        added=d.AddComponents3(vstr(files),vec(sum(trans,[])),vstr(['']*len(files)))
        assert len(added)==len(entries)
        print(group,len(added),flush=True)
        for comp,t in zip(added,trans):
            actual=comp.Transform2.ArrayData
            assert all(abs(a-b)<1e-7 for a,b in zip(actual,t)),(actual,t)
        d.ShowNamedView2('',7)
        d.ViewZoomtofit2
        d.GraphicsRedraw2
    d.ClearSelection2(True)
    for comp in d.GetComponents(False):
        assert comp.Select4(True,w.VARIANT(c.VT_DISPATCH,None),False)
    d._FlagAsMethod('FixComponent');d.FixComponent()
    d.ClearSelection2(True)
    d.ForceRebuild3(False)
    d.ViewZoomtofit2
    save(d,root/'gazi-pres-r1.sldasm')

part('01-ayak',navy,('Ankraj-tabani',25,0,[(-105,-500),(105,-500),(125,-480),(125,480),(105,500),(-105,500),(-125,480),(-125,-480)],*[(x,y,13) for x in (-76,76) for y in (-448,448)]))
part('01-payanda',blue,('Ucgen-destek',18,-9,[(0,0),(224,0),(224,20),(20,220),(0,220)]))
part('01-travers',blue,('Kapali-profil',1300,-650,rect(66,110),rect(46,90)))
part('01-kusak',blue,('Yan-bag',330,-165,rect(165,125)))
part('02-ipn-380',blue,('Pim-yatakli-govde',13.7,67.65,rect(1800,339),*pinholes([0])),('Ust-baslik',149,0,rect(1800,20.5,0,179.75)),('Alt-baslik',149,0,rect(1800,20.5,0,-179.75)))
part('03-upn-400',orange,('Pim-yatakli-govde',14,0,rect(1800,364),*pinholes([-120,0,120])),('Ust-baslik',110,0,rect(1800,18,0,191)),('Alt-baslik',110,0,rect(1800,18,0,-191)))
part('03-pabuc',dark,('Kose-kirikli-pabuc',50,0,[(-140,-285),(-125,-300),(125,-300),(140,-285),(140,285),(125,300),(-125,300),(-140,285)]))
for x in (-732.5,732.5):
    put('01-ayak',x,-25,0,up)
    put('01-kusak',x,62.5,0)
    put('01-kusak',x,1740,0)
    for s in (-1,1):
        put('01-dikme',x,0,s*180)
        put('01-payanda',x,0,s*195,left if s>0 else side)
for s in (-1,1):
    put('01-travers',0,55,157*s,side)
    put('02-ipn-380',0,1870,195*s,ident if s>0 else back)
    put('03-upn-400',0,750,195*s,ident if s>0 else back)
    put('03-pabuc',220*s,950,0,up)


part('04-alt-pim',steel,('Tabla-mili',480,-240,(0,0,21)))
part('04-ust-pim',steel,('Baslik-mili',610,-305,(0,0,21)))
part('04-ara-burc',navy,('Denge-burcu',67.65,0,(0,0,48),(0,0,21)))
part('04-pul',steel,('Genis-pul',7,0,(0,0,41),(0,0,21)))
part('04-tutucu',dark,('Alti-kose',22,0,ring(34),(0,0,21)))
for x in (-732.5,732.5):
    for y in (630,750,870,1870):
        top=y==1870
        put('04-ust-pim' if top else '04-alt-pim',x,y,0)
        for s,r in [(1,ident),(-1,back)]:
            if top:put('04-ara-burc',x,y,s*195,r)
            z=276.35 if top else 209
            put('04-pul',x,y,s*z,r)
            put('04-tutucu',x,y,s*(z+7),r)
part('05-kopru',navy,('Hidrolik-konsol',40,0,rect(1290,670),(0,0,140)))
part('05-kovan',steel,('Silindir-gomlegi',500,0,(0,0,140),(0,0,112)))
part('05-ust-kapak',blue,('Kapak',54,0,(0,0,165)),('Tepe',22,54,(0,0,127)))
part('05-destek',blue,('Koc-mesnedi',50,0,rect(414,670),(0,0,140)))
part('05-alt-flans',navy,('Flans',54,0,(0,0,170),(0,0,47.5)),('Kilavuz',28,-28,(0,0,92),(0,0,47.5)))
part('05-piston',dark,('Piston-basi',58,0,(0,0,112)))
part('05-mil',steel,('Krom-mil',580,0,(0,0,47.5)))
part('05-koc',dark,('Baski-pabucu',27,0,(0,0,76)),('Bilezik',16,27,(0,0,60)))
part('05-kapak-civatasi',steel,('Siluet-M10',7,0,ring(10)),('Rondela',3,7,(0,0,12)))
for k,y in [('kopru',2060),('kovan',1600),('ust-kapak',2100),('destek',1630),('alt-flans',1546),('piston',2040),('mil',1460),('koc',1417)]:put('05-'+k,0,y,0,up)
for x,z in ring(137,8):put('05-kapak-civatasi',x,1536,z,up)
part('06-depo',navy,('Yag-deposu',400,0,[(-175,-155),(-155,-175),(155,-175),(175,-155),(175,155),(155,175),(-155,175),(-175,155)]))
part('06-kapak',steel,('Kapama-plakasi',12,0,rect(365,365)))
part('06-nefeslik',dark,('Doldurma-bogazi',25,0,(0,0,28)),('Tapa',25,25,(0,0,43)))
part('06-gosterge',steel,('Seviye-govde',16,0,rect(45,230)))
part('06-yag',brass,('Seviye-cami',5,0,rect(21,178)))
put('06-depo',-432,2100,0,up)
put('06-kapak',-432,2500,0,up)
put('06-nefeslik',-467,2512,50,up)
put('06-gosterge',-520,2290,175)
put('06-yag',-520,2290,191)
part('07-pompa',dark,('Taban-flansi',24,0,(0,0,166)),('Radyal-pompa',110,24,ring(141,10)),('Kaplin',38,134,(0,0,101)),('Motor-flansi',20,172,(0,0,162)))
fins=[]
for i in range(32):
    for a,r in [(-.5,123),(-.17,123),(-.17,144),(.17,144),(.17,123)]:
        th=(i+a)*pi/16
        fins.append((r*cos(th),r*sin(th)))
part('07-motor',blue,('Alt-yatak',32,0,(0,0,138)),('Sogutma-kanatlari',272,32,fins),('Ust-yatak',27,304,(0,0,129)))
part('07-fan',navy,('Fan-muhafazasi',62,0,(0,0,145)),('Izgara',15,62,(0,0,123),*[(x,y,7) for x,y in ring(102,24)+ring(77,16)+ring(52,12)+ring(26,7)]))
part('07-klemens',dark,('Klemens-kutusu',90,0,rect(138,130)),('Kapak',11,90,rect(145,137)))
put('07-pompa',420,2100,0,up)
put('07-motor',420,2292,0,up)
put('07-fan',420,2623,0,up)
put('07-klemens',420,2450,144*cos(.17*pi/16))

part('08-manometre',dark,('Gosterge-ayagi',58,0,(0,0,58)),('Cerceve',35,58,(0,0,108)))
part('08-kadran',white,('Skala',6,0,(0,0,96)))
part('08-ibre',red,('Basinç-ibresi',5,0,[(-7,-3),(0,-11),(10,-4),(8,6),(-49,53),(-8,0)]))
part('08-cizgi',navy,('Taksimat',3,0,rect(4,14)))
put('08-manometre',0,1870,276.35)
put('08-kadran',0,1870,369.35)
put('08-ibre',0,1870,375.35)
for i in range(-10,11):
    a=i*pi/15
    put('08-cizgi',-81*sin(a),1870+81*cos(a),375.35,(cos(a),sin(a),0,-sin(a),cos(a),0,0,0,1))
part('08-valf',navy,('Kumanda-blogu',96,0,rect(126,140)),('Mafsal',42,96,(0,0,37)))
part('08-kol',steel,('Yonetim-kolu',14,0,[(-15,7),(-3,-16),(195,-132),(206,-113),(7,12)]))
part('08-tutamak',red,('Polimer-kavrama',32,0,[(165,-101),(203,-79),(231,-100),(233,-137),(195,-163),(162,-146)]))
put('08-valf',403,1870,276.35)
put('08-kol',403,1870,414.35)
put('08-tutamak',403,1870,428.35)
part('09-dirsek',brass,('Dirsek',36,-18,rect(36,36)))
for x,y in [(-380,2156),(399,2156),(441,2212),(0,2212)]:put('09-dirsek',x,y,230)
def line(name,axis,x,y,z,length,r=11):
    part('09-'+name,dark,('Hat',length,0,(0,0,r)))
    put('09-'+name,x,y,z,axis)
line('depo-agzi',ident,-380,2156,175,37,14)
line('emis',side,-362,2156,230,743,14)
line('basinc',side,18,2212,230,405)
pump_z=141*cos(pi/10)
part('09-rakor',steel,('Boru',212-pump_z,0,(0,0,14)))
for x,y in [(399,2156),(441,2212)]:put('09-rakor',x,y,pump_z)
put('09-dirsek',0,2212,0)
line('silindir',ident,0,2212,18,194)
line('kapak',up,0,2176,0,18)
if __name__=='__main__':
    for k in spec:make(k)
    print(len(spec),len(places))
    assemble()
