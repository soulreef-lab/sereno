import random, math
R=random.Random(7)
f=lambda v:f"{v:.1f}".rstrip('0').rstrip('.')
def blob(cx,cy,rx,ry,n=10,j=.12,fill='#000',op=None):
    P=[]
    for i in range(n):
        a=2*math.pi*i/n; k=1+R.uniform(-j,j); P.append((cx+rx*k*math.cos(a),cy+ry*k*math.sin(a)))
    d=f"M{f(P[0][0])} {f(P[0][1])}"
    for i in range(n):
        p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        d+=f"C{f(p1[0]+(p2[0]-p0[0])/6)} {f(p1[1]+(p2[1]-p0[1])/6)} {f(p2[0]-(p3[0]-p1[0])/6)} {f(p2[1]-(p3[1]-p1[1])/6)} {f(p2[0])} {f(p2[1])}"
    return f'<path d="{d}Z" fill="{fill}"'+(f' opacity="{op}"' if op else '')+'/>'
def blade(x,y,h,lean,w,fill):
    tx,ty=x+lean,y-h
    return f"M{f(x-w)} {f(y)}Q{f(x-w*.4+lean*.25)} {f(y-h*.55)} {f(tx)} {f(ty)}Q{f(x+w*.9+lean*.25)} {f(y-h*.5)} {f(x+w)} {f(y)}Z"
def grass(x0,x1,yf,n,h0,h1,fill,w=1.1,lean=7):
    d=''.join(blade(x:=R.uniform(x0,x1),yf(x)+R.uniform(0,4),R.uniform(h0,h1),R.uniform(-lean,lean),w,fill) for _ in range(n))
    return f'<path d="{d}" fill="{fill}"/>'
def leafcloud(cx,cy,rx,ry,n,s,fill,op=None):
    d=''
    for _ in range(n):
        a=R.uniform(0,6.283); k=math.sqrt(R.random()); x=cx+rx*k*math.cos(a); y=cy+ry*k*math.sin(a); t=R.uniform(0,3.14); l=s*R.uniform(.7,1.3)
        dx,dy=l*math.cos(t),l*math.sin(t); nx,ny=-dy*.45,dx*.45
        d+=f"M{f(x-dx)} {f(y-dy)}Q{f(x+nx)} {f(y+ny)} {f(x+dx)} {f(y+dy)}Q{f(x-nx)} {f(y-ny)} {f(x-dx)} {f(y-dy)}Z"
    return f'<path d="{d}" fill="{fill}"'+(f' opacity="{op}"' if op else '')+'/>'

o=[]
A=o.append
A('''<defs>
<linearGradient id="pfSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CCBDD"/><stop offset=".5" stop-color="#D3E7E2"/><stop offset=".72" stop-color="#F8EBCB"/></linearGradient>
<radialGradient id="pfSun"><stop offset="0" stop-color="#FFF6D6"/><stop offset=".25" stop-color="#FFEFBE" stop-opacity=".75"/><stop offset="1" stop-color="#FFEFBE" stop-opacity="0"/></radialGradient>
<linearGradient id="pfFar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9C7B4"/><stop offset="1" stop-color="#CFDDBE"/></linearGradient>
<linearGradient id="pfMid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9CF8F"/><stop offset="1" stop-color="#86AE6C"/></linearGradient>
<linearGradient id="pfNear" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8DB567"/><stop offset="1" stop-color="#4C7A4B"/></linearGradient>
<linearGradient id="pfFront" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4F7E4A"/><stop offset="1" stop-color="#2C4F38"/></linearGradient>
<linearGradient id="pfWater" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3EBCF"/><stop offset=".45" stop-color="#A9D0D2"/><stop offset="1" stop-color="#5D9AA3"/></linearGradient>
<linearGradient id="pfTrunk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9A7650"/><stop offset=".5" stop-color="#73543A"/><stop offset="1" stop-color="#4F3A2B"/></linearGradient>
</defs>''')
A('<g id="pf-cielo"><rect width="390" height="430" fill="url(#pfSky)"/><circle cx="92" cy="196" r="120" fill="url(#pfSun)"/><circle cx="92" cy="196" r="21" fill="#FFFBEA"/>')
A('<g fill="#fff" opacity=".55"><path d="M196 104q8-15 25-11 10-17 30-8 17-5 23 9 16-1 18 10z"/><path d="M22 118q6-9 17-7 8-11 20-4 12-2 14 11z" opacity=".75"/></g></g>')
# colline lontane con filare
A('<g id="pf-orizzonte"><path d="M0 236Q60 204 132 222T262 212T390 226V430H0Z" fill="url(#pfFar)"/>')
for x in [168,178,190,199,212,224,233,247]:
    h=R.uniform(9,17); y=224-3*math.sin((x-168)/25)
    A(f'<ellipse cx="{x}" cy="{f(y-h*.45)}" rx="{f(h*.42)}" ry="{f(h*.62)}" fill="#8FB49F"/>')
A('<path d="M0 262Q88 236 186 252T390 240V430H0Z" fill="url(#pfMid)"/></g>')
# prato
near=lambda x:292-13*math.sin((x+30)/75)
A('<g id="pf-prato"><path d="M0 '+f(near(0))+''.join(f'L{x} {f(near(x))}' for x in range(10,391,10))+'V430H0Z" fill="url(#pfNear)"/>')
A('<path d="M214 252Q236 262 206 276Q170 292 196 312Q232 336 176 366Q146 384 138 430H236Q226 386 250 362Q280 330 236 308Q212 294 236 279Q256 264 222 252Z" fill="url(#pfWater)"/>')
A('<g stroke="#fff" stroke-linecap="round" fill="none" opacity=".6"><path d="M204 318q12-4 24 1M188 352q15-5 32 0M164 392q16-6 38-1" stroke-width="1.8"/><path d="M204 290q8-3 15 0" stroke-width="1.2"/></g>')
A(grass(0,172,near,44,5,12,'#7DA85B',.8,4)); A(grass(252,390,near,30,5,12,'#7DA85B',.8,4)); A('</g>')
# crescita: germoglio, alberello, albero giovane
def sapling(x,y,s,i):
    g=f'<g id="pf-crescita-{i}">'
    if i==1:
        g+=f'<ellipse cx="{x}" cy="{y+1}" rx="9" ry="2.6" fill="#6B5138" opacity=".75"/><path d="M{x} {y}q-1-8 1-15" stroke="#5B8C3E" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M{x+1} {y-14}q-13 2-14-9 12-1 14 9z" fill="#8DC05A"/><path d="M{x+1} {y-14}q1-13 14-12 0 11-14 12z" fill="#A9D46C"/>'
    if i==2:
        g+=f'<ellipse cx="{x+5}" cy="{y+1}" rx="14" ry="3" fill="#3E6A3E" opacity=".35"/><path d="M{x} {y}q-2-18 1-36M{x} {y-15}l-8-9M{x} {y-21}l8-9" stroke="#7C5C3D" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        g+=blob(x-8,y-29,9,8,8,.14,'#6FA34F')+blob(x+9,y-34,9,8,8,.14,'#629747')+blob(x,y-43,11,11,9,.12,'#82B75C')+leafcloud(x-1,y-43,7,8,12,1.9,'#B4D97E')
    if i==3:
        g+=f'<ellipse cx="{x+9}" cy="{y+1}" rx="26" ry="4" fill="#3E6A3E" opacity=".35"/><path d="M{x-3} {y+1}Q{x-1} {y-24} {x-2} {y-46}L{x+3} {y-46}Q{x+2} {y-24} {x+5} {y+1}Z" fill="url(#pfTrunk)"/><path d="M{x} {y-28}l-13-14M{x+1} {y-33}l13-13" stroke="#73543A" stroke-width="2.6" stroke-linecap="round"/>'
        for a in [(-16,-50,16,13,'#4F8443'),(17,-53,16,13,'#467A3E'),(0,-46,18,12,'#467A3E'),(-9,-65,17,15,'#5F974C'),(10,-69,15,14,'#578E48'),(-3,-79,13,11,'#78AD58')]: g+=blob(x+a[0],y+a[1],a[2],a[3],10,.1,a[4])
        g+=leafcloud(x-5,y-71,13,13,30,2.2,'#A3CE70')+leafcloud(x+10,y-53,13,8,16,2.1,'#376B36')
    return g+'</g>'
A(sapling(126,291,1,3)); A(sapling(72,304,1,2)); A(sapling(28,312,1,1))
# quercia farnia
ox,oy=318,322
A('<g id="pf-quercia" data-specie="Quercia Farnia"><ellipse cx="334" cy="324" rx="66" ry="8" fill="#2F5A38" opacity=".35"/>')
A('<path d="M296 326Q307 318 308 292Q309 258 304 236L286 206L292 202L311 226L313 190L321 190L322 224L344 198L350 203L329 238Q327 268 331 296Q334 318 348 326Q336 324 328 327Q320 322 312 327Q304 323 296 326Z" fill="url(#pfTrunk)"/><path d="M313 300q2-28 0-52M321 310q1-24 0-44M309 316q3-8 3-16" stroke="#3F2E22" stroke-width="1.2" fill="none" opacity=".5" stroke-linecap="round"/>')
for a in [(270,196,30,23,'#2F5F3A'),(366,194,32,25,'#295634'),(318,206,44,20,'#295634'),(292,172,36,28,'#39703F'),(348,166,38,30,'#33683B'),(318,146,38,28,'#417B45')]: A(blob(*a[:4],12,.09,a[4]))
for a in [(264,188,21,15,'#4F8A49'),(286,160,27,19,'#5A964D'),(316,134,27,18,'#68A454'),(344,156,23,17,'#4F8A49'),(364,184,19,13,'#437D43')]: A(blob(*a[:4],11,.12,a[4]))
A(leafcloud(286,164,23,20,46,3,'#8FC163')); A(leafcloud(316,135,21,12,34,2.9,'#B3D97B')); A(leafcloud(346,180,32,22,46,3,'#21492D',.75)); A(leafcloud(265,190,15,10,20,2.7,'#A0CC6C'))
A('</g>')
# primo piano
fr=lambda x:372-9*math.sin((x-40)/62)+(x-195)**2/9000*-1
A('<g id="pf-primo-piano">')
A(grass(0,390,fr,120,14,32,'#5D8F4C',1.4,9))
A('<path d="M0 '+f(fr(0))+''.join(f'L{x} {f(fr(x))}' for x in range(10,391,10))+'V430H0Z" fill="url(#pfFront)"/>')
A(grass(0,390,lambda x:fr(x)+16,110,14,28,'#3F6E42',1.4,9)); A('</g>')
# muschio su sasso
A('<g id="pf-muschio" data-specie="Muschio dei Prati"><path d="M262 392Q260 366 286 360Q318 354 326 376Q330 388 328 394Z" fill="#8C8F84"/><path d="M290 394Q296 372 326 376Q330 388 328 394Z" fill="#6C7068"/>')
A('<path d="M260 380Q261 362 286 356Q312 351 323 368Q317 375 309 370Q303 381 294 373Q286 384 277 374Q270 386 260 380Z" fill="#7FAE45"/>'); A(leafcloud(288,365,22,6,46,1.5,'#B5D66C')); A('</g>')
# tarassaco
def dand(x,y,h,l,r):
    tx,ty=x+l,y-h
    g=f'<path d="M{x} {y}Q{f(x+l*.1)} {f(y-h*.6)} {tx} {ty}" stroke="#86B45A" stroke-width="2" fill="none"/>'
    for k,(c,n) in enumerate([('#E5A50A',20),('#F5C21B',16),('#FFDD55',11)]):
        rr=r*(1-.3*k); d=''.join(f"M{f(tx)} {f(ty)}L{f(tx+rr*math.cos(t))} {f(ty+rr*.82*math.sin(t))}" for t in [2*math.pi*i/n+k*.2 for i in range(n)])
        g+=f'<path d="{d}" stroke="{c}" stroke-width="{f(2.5-.3*k)}" stroke-linecap="round"/>'
    return g
A('<g id="pf-tarassaco" data-specie="Tarassaco Comune">'); A(dand(236,398,42,-4,9)+dand(254,402,28,5,7.5)+dand(214,402,24,-6,7))
bx,by=366,336
A(f'<path d="M358 400Q360 366 {bx} {by}" stroke="#86B45A" stroke-width="2" fill="none"/>')
d=''.join(f"M{bx} {by}L{f(bx+13*math.cos(t))} {f(by+13*math.sin(t))}" for t in [6.283*i/22 for i in range(22)])
A(f'<circle cx="{bx}" cy="{by}" r="14" fill="#fff" opacity=".28"/><path d="{d}" stroke="#fff" stroke-width=".8" opacity=".85"/>'+''.join(f'<circle cx="{f(bx+13.4*math.cos(6.283*i/22))}" cy="{f(by+13.4*math.sin(6.283*i/22))}" r="1.5" fill="#fff"/>' for i in range(22))+f'<circle cx="{bx}" cy="{by}" r="2.6" fill="#8A6B43"/></g>')
# papaveri
def poppy(x,y,h,l,s,rot=0):
    tx,ty=x+l,y-h
    return (f'<path d="M{x} {y}Q{f(x-l*.3)} {f(y-h*.55)} {tx} {ty}" stroke="#7FA850" stroke-width="2" fill="none"/><g transform="translate({tx} {ty}) rotate({rot}) scale({s})">'
    '<path d="M-2 3C-22 4-24-17-11-19C-3-21 1-13 0 2Z" fill="#B91F1C"/><path d="M2 3C22 4 24-17 11-19C3-21-1-13 0 2Z" fill="#C92A22"/><path d="M0 5C-17 8-21-8-13-11C-5-13-1-5 0 0C1-5 5-13 13-11C21-8 17 8 0 5Z" fill="#E5402F"/><path d="M-13-10C-8-12-3-7-2-2M13-10C8-12 3-7 2-2" stroke="#F4796A" stroke-width="1.2" fill="none" stroke-linecap="round"/><ellipse cy="-3" rx="4.4" ry="3.6" fill="#2A1D22"/><path d="M-6-6l2 2M6-6l-2 2M-3-9l1 3M3-9l-1 3" stroke="#2A1D22" stroke-width="1.2" stroke-linecap="round"/></g>')
A('<g id="pf-papaveri" data-specie="Papavero Rosso">')
A('<path d="M26 408Q18 384 30 362M30 362q-1-9-7-11" stroke="#7FA850" stroke-width="2" fill="none"/><ellipse cx="21" cy="355" rx="4.4" ry="6.6" transform="rotate(28 21 355)" fill="#6C9444"/>')
A(poppy(16,410,44,-6,.72,-12)+poppy(74,410,74,-4,1.02,-6)+poppy(48,412,50,-2,.86,8)+poppy(98,410,44,10,.74,14)); A('</g>')
# riccio
A('<g id="pf-riccio" data-specie="Riccio Europeo" transform="translate(160 399)"><ellipse cx="1" cy="1.5" rx="32" ry="4" fill="#1D3A28" opacity=".5"/>')
A('<path d="M-14-3q-2 5-6 5h9zM8-3q-1 5-5 5h10zM18-3q0 4-3 5h8z" fill="#6B4A35"/><path d="M-27-4Q-32-33 0-35Q21-35 26-16Q31-12 39-9Q42-7 38-5Q28-1 14-1H-18Q-25-1-27-4Z" fill="#5A4233"/>')
sp1=sp2=''
for k in range(96):
    t=R.uniform(math.pi*1.0,math.pi*1.93); q=R.uniform(.35,1); x=-2+25*q*math.cos(t); y=-6+27*q*math.sin(t); a=t-.35+R.uniform(-.2,.2); L=R.uniform(6,9)
    s=f"M{f(x)} {f(y)}L{f(x+L*math.cos(a))} {f(y+L*math.sin(a))}"
    if k%2: sp1+=s
    else: sp2+=s
A(f'<path d="{sp1}" stroke="#3B2A21" stroke-width="1.4" stroke-linecap="round"/><path d="{sp2}" stroke="#C9AB84" stroke-width="1.1" stroke-linecap="round"/>')
A('<path d="M14-1Q9-14 17-22Q25-21 28-15Q33-12 39-9Q42-7 38-5Q28-1 14-1Z" fill="#D9BC94"/><ellipse cx="17" cy="-19" rx="3.6" ry="4.2" fill="#A37D58"/><ellipse cx="17.4" cy="-18.6" rx="2" ry="2.5" fill="#D9A98A"/><circle cx="26.5" cy="-12.6" r="1.9" fill="#1C1512"/><circle cx="27.1" cy="-13.2" r=".6" fill="#fff"/><circle cx="39.6" cy="-7.6" r="2.3" fill="#1C1512"/><path d="M36-5q-4 1.5-7 .6" stroke="#8A6546" stroke-width=".9" fill="none" stroke-linecap="round"/></g>')
A(grass(118,206,lambda x:411,22,7,15,'#4B7B47',1.3,6))
A('<g id="pf-erba-davanti">'); A(grass(-4,116,lambda x:424,60,14,34,'#3A693F',1.5,9)); A(grass(206,392,lambda x:424,84,14,32,'#3A693F',1.5,9)); A(grass(0,390,lambda x:432,90,10,22,'#2C5336',1.6,8)); A('</g>')
# macaone
import json
A('<g id="pf-farfalla" data-specie="Macaone" transform="translate(176 232) rotate(-18) scale(.82) translate(-32 -34)">'+json.load(open('/home/claude/w/disegni.json'))['p5']+'</g>')
svg='<svg id="apertura-scena" viewBox="0 0 390 430" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Pianura Fertile: un germoglio, un alberello e una quercia adulta accanto a un ruscello, con papaveri, tarassaco, un riccio e una farfalla macaone">'+''.join(o)+'</svg>'
open('/home/claude/w/scene.svg.html','w').write(svg); print(len(svg))
