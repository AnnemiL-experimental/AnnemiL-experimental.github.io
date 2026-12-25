"""Li 42, painted stroke by stroke from their own photo (2023-04-10_0632_2.jpg). Writes assets/issues/dog.svg and tail.svg.
The photo has to be a BMP: sips -s format bmp photo.jpg --out dog.bmp; python3 dog.py dog.bmp"""
import struct, math, random, sys
d=open(sys.argv[1],'rb').read(); off=struct.unpack('<I',d[10:14])[0]; W,H=struct.unpack('<ii',d[18:26]); bpp=struct.unpack('<H',d[28:30])[0]//8
flip=H>0; H=abs(H); row=(W*bpp+3)//4*4
def px(x,y):
    x=max(0,min(W-1,int(x)));y=max(0,min(H-1,int(y)))
    o=off+(H-1-y if flip else y)*row+x*bpp; return d[o+2],d[o+1],d[o]
print(W,H,bpp,file=sys.stderr)
BODY=[(196,88),(240,74),(296,72),(350,86),(396,112),(440,140),(486,172),(480,205),(462,225),(470,262),(520,296),(556,360),(600,420),(650,480),(690,560),(716,640),(738,710),(742,800),(730,858),(690,880),(640,905),(560,925),(520,918),(500,900),(480,935),(455,957),(410,957),(374,935),(376,908),(410,890),(425,860),(405,868),(370,880),(350,872),(330,872),(290,876),(264,862),(266,840),(290,828),(262,790),(236,745),(222,700),(190,660),(172,600),(158,530),(150,450),(140,380),(150,338),(150,300),(148,262),(140,240),(140,205),(150,182),(172,172),(188,140)]
def inside(x,y,P=BODY):
    c=False
    for i in range(len(P)):
        a,b=P[i],P[i-1]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
# which way the coat lies: guide points (x, y, dx, dy)
DIR=[(200,100,-.6,.9),(300,85,1,-.1),(380,120,1,.5),(330,190,.8,.6),(240,170,-.5,.5),(190,240,.1,1),(260,230,.7,.5),(430,170,.8,.7),(440,260,.2,1),(400,290,-.1,1),(170,380,-.35,1),(250,380,0,1),(330,360,.2,1),(180,520,-.2,1),(260,560,-.05,1),(330,600,.05,1),(250,720,.1,1),(340,780,0,1),(420,480,.35,1),(480,350,.8,.8),(540,420,.6,1),(600,520,.5,1),(660,620,.35,1),(700,740,.2,1),(620,740,-.1,1),(560,800,-.1,1),(520,720,.05,1),(450,700,.1,1),(450,860,-.05,1),(420,930,-.7,.3),(300,850,-.8,.3),(650,860,.1,1),(580,900,-.1,1)]
def way(x,y):
    u=v=0
    for a,b,c,e in DIR:
        w=1/((x-a)**2+(y-b)**2+300)**1.3; u+=c*w; v+=e*w
    return math.atan2(v,u)
def tone(c):
    r,g,b=[v/255 for v in c]
    L=.3*r+.59*g+.11*b
    k=min(2.6,(L**.62)*1.34/max(L,.02))       # lift the dim room
    out=[r*k,g*k,b*k]; m=sum(out)/3
    out=[m+(v-m)*1.22 for v in out]
    out=[out[0]*1.05,out[1]*1.0,out[2]*.86]
    return [max(0,min(1,v)) for v in out]
def hexs(c,q=17): return '#%02x%02x%02x'%tuple(int(round(v*255/q)*q) for v in c)
def avg(x,y,r):
    p=[px(x+i,y+j) for i in (-r,0,r) for j in (-r,0,r)]; return [sum(q[k] for q in p)/9 for k in range(3)]
R=random.Random(42); out=[]
def layer(n,ln,wd,box=None,op=1,test=inside,r=3,tight=0):
    x0,y0,x1,y1=box or (120,60,760,970); rows=[]; k=0
    while k<n:
        x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        if not test(x,y): continue
        k+=1; a=way(x,y)+R.gauss(0,.13); l=ln*R.uniform(.6,1.35); w=wd*R.uniform(.6,1.3); c=tone(avg(x,y,r)); b=R.gauss(0,.16)*l
        j=R.gauss(0,.025); c=[max(0,min(1,v+j)) for v in c]
        dx,dy=math.cos(a)*l,math.sin(a)*l
        if tight and not all(inside(x+dx*t+p,y+dy*t+q) for t in (-.55,.55) for p,q in ((-tight,0),(tight,0),(0,-tight),(0,tight))): k-=.97; continue
        rows.append((y,hexs(c),round(w),f'M{x-dx/2:.0f} {y-dy/2:.0f}q{dx/2-dy/l*b:.0f} {dy/2+dx/l*b:.0f} {dx:.0f} {dy:.0f}'))
    rows.sort(key=lambda t:int(t[0]/36)); last=None
    for y,c,w,p in rows:
        key=(c,w)
        if key==last: out[-1][2].append(p)
        else: out.append([c,w,[p]]); last=key
layer(560,60,24,r=7,tight=12); layer(1100,42,11,r=4,tight=5); layer(1700,32,5.5,r=2,tight=1)
# soft fringe on the outline, coloured from just inside it
for i in range(len(BODY)):
    (ax,ay),(bx,by)=BODY[i-1],BODY[i]; L=math.hypot(bx-ax,by-ay)
    for j in range(int(L/5)):
        t=R.random(); x,y=ax+(bx-ax)*t,ay+(by-ay)*t; nx,ny=(by-ay)/L,-(bx-ax)/L
        if inside(x+nx*6,y+ny*6): nx,ny=-nx,-ny
        ix,iy=x-nx*20,y-ny*20
        if not inside(ix,iy) or (y<345 and x<230): continue
        a=way(ix,iy)+R.gauss(0,.2); l=R.uniform(16,34); c=tone(avg(ix,iy,3)); out.append([hexs(c),R.choice((3,4,5)),[f'M{x-nx*6-math.cos(a)*l*.5:.0f} {y-ny*6-math.sin(a)*l*.5:.0f}l{math.cos(a)*l:.0f} {math.sin(a)*l:.0f}']])
HEAD=lambda x,y: inside(x,y) and x<480 and y<330 and not(145<x<315 and y>236)
layer(1500,17,4.2,(135,66,490,330),test=HEAD,r=1)
paths=''.join(f'<path d="{"".join(p)}" stroke="{c}" stroke-width="{w}"/>' for c,w,p in out)
face=('<path d="M150 238Q190 262 224 262Q262 268 306 246Q318 262 304 282Q276 306 236 318Q204 336 186 326Q150 300 150 238Z" fill="#4a2420"/>'
 '<path d="M236 262Q270 262 300 250Q306 262 292 272Q266 284 246 286Z" fill="#c4736f"/><path d="M262 262L272 284L280 260ZM288 254L292 268L299 251Z" fill="#fff6e6"/>'
 '<path d="M152 262Q148 292 150 318Q158 342 186 339Q212 334 219 306Q228 286 234 270Q196 250 152 262Z" fill="#ee93a8"/><path d="M190 266Q190 300 180 326" stroke="#cf6a86" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M160 276Q158 298 162 314" stroke="#ffc6d2" stroke-width="6" fill="none" stroke-linecap="round"/>'
 '<path d="M141 196Q142 176 168 174Q196 174 201 196Q201 214 184 224Q160 230 146 216Q140 208 141 196Z" fill="#5a332d"/><path d="M152 186Q166 178 184 184" stroke="#a87a70" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M150 208Q156 200 163 208M180 210Q188 200 194 206" stroke="#2a1512" stroke-width="5" stroke-linecap="round" fill="none"/>'
 '<path d="M264 150Q272 130 292 131Q310 134 313 152Q298 166 282 164Q270 160 264 150Z" fill="#2a1512"/><path d="M302 139Q311 145 312 153Q306 158 301 159Q306 149 302 139Z" fill="#f6ece0"/><circle cx="288" cy="148" r="11" fill="#5b2f17"/><circle cx="288" cy="148" r="6.5" fill="#160a07"/><circle cx="284" cy="143" r="3.8" fill="#fff"/>'
 '<path d="M190 116Q197 112 200 122Q199 134 192 138Q186 130 190 116Z" fill="#2a1512"/>')
# the tail: a plume, base at 0,0, lying to the right
T=[]; r2=random.Random(4)
for n,l,w,cols in ((90,74,17,['#9c5a22','#b56e2e','#c98540']),(150,56,8,['#b56e2e','#d99a52','#e9b974','#f3d7a4']),(150,40,4,['#f3d7a4','#e9b974','#8a4c1b','#fbe9c8'])):
    for _ in range(n):
        t=r2.random(); x=t*270; spine=-46*math.sin(t*2.6); hw=(16+62*math.sin(min(1,t*1.12)*math.pi)**.8)
        s=r2.uniform(-.55,1); y=spine+s*hw*.75; a=math.radians(-18+t*50)+s*.75; L=l*r2.uniform(.6,1.2)*(.6+.5*t)
        T.append((t,f'<path d="M{x:.0f} {y:.0f}q{math.cos(a-.2)*L/2:.0f} {math.sin(a-.2)*L/2:.0f} {math.cos(a)*L:.0f} {math.sin(a)*L:.0f}" stroke="{r2.choice(cols)}" stroke-width="{w}"/>'))
tail=''.join(p for _,p in T)
poly='M'+'L'.join(f'{x} {y}' for x,y in BODY)+'Z'
D=str(__import__('pathlib').Path(__file__).resolve().parents[2]/'assets'/'issues')+'/'
body=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="110 50 670 930"><path d="{poly}" fill="#c98a4c" stroke="#c98a4c" stroke-width="2" stroke-linejoin="round"/><g fill="none" stroke-linecap="round">{paths}</g>{face}</svg>'
open(D+'dog.svg','w').write(body)
open(D+'tail.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -170 400 300"><g fill="none" stroke-linecap="round">{tail}</g></svg>')
print(len(body),len(tail),file=sys.stderr)
