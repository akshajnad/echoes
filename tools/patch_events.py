"""Patch: random power-ups and hazards for arcade modes (Daily, Endless, Blitz, Lights Out)."""
import sys
path = sys.argv[1]
s = open(path).read()

def rep(a, b, count=1):
    global s
    n = s.count(a)
    assert n == count, (a[:80], n)
    s = s.replace(a, b)

EVENTS = r'''
/* ---------- power-ups and hazards (arcade modes) ---------- */
const POW={
 halo:{n:'Halo',d:'Survive one hit',c:'#ffd23f',w:.55},
 phase:{n:'Phase',d:'Pass through anything',c:'#5ff2ff',dur:4,w:1},
 feast:{n:'Feast',d:'Eat ghosts',c:'#4a6cff',dur:5,w:.9},
 bomb:{n:'Pulse',d:'Blast nearby ghosts',c:'#ff5a4e',w:.8},
 vanish:{n:'Vanish',d:'Erase the 2 closest ghosts',c:'#b388ff',w:1},
 freeze:{n:'Freeze',d:'Ghosts stop moving',c:'#bfe9ff',dur:5,w:1},
 shrink:{n:'Shrink',d:'Ghosts shrink',c:'#7cf29a',dur:8,w:.9},
 magnet:{n:'Magnet',d:'Orbs come to you',c:'#ff7fd0',dur:7,w:.8},
 haste:{n:'Haste',d:'Move faster',c:'#ff9a1f',dur:6,w:.8},
 double:{n:'Double',d:'Double points',c:'#fff36b',dur:10,w:.9}
};
const HAZ={
 wall:{n:'Reef rising',d:'A wall rises for a while',warn:1.4,dur:9,w:1},
 kelp:{n:'Kelp bed',d:'Slows you down',warn:1,dur:10,w:1},
 ink:{n:'Ink cloud',d:'The lights go out',warn:1.2,dur:6,w:.7},
 shark:{n:'Shark',d:'Hunts you down',warn:1.5,dur:8,w:.8},
 whirl:{n:'Whirlpool',d:'Pulls you in',warn:1.2,dur:8,w:.8},
 current:{n:'Current',d:'Pushes you sideways',warn:1,dur:6,w:.9},
 roller:{n:'Urchin run',d:'Rolls across a marked lane',warn:1.3,dur:2.2,w:.9},
 surge:{n:'Ghost surge',d:'Ghosts move twice as fast',warn:1.2,dur:5,w:.7},
 jelly:{n:'Jellyfish',d:'Drifting stingers',warn:1.2,dur:9,w:.8}
};
const on=(g,k)=>(g.fx[k]||0)>g.t;
const hzOn=(g,type)=>g.hz.some(h=>h.type===type&&h.state==='on');
function allWalls(g){let b=null;for(const h of g.hz)if(h.type==='wall'&&h.state==='on')(b||(b=g.walls.slice())).push(h.r);return b||g.walls}
function pickW(r,tbl,ok){const ks=Object.keys(tbl).filter(ok);let tot=0;for(const k of ks)tot+=tbl[k].w;let x=r()*tot;for(const k of ks){x-=tbl[k].w;if(x<=0)return k}return ks[ks.length-1]}
function rectDist(px,py,r){const dx=Math.max(r[0]-px,0,px-(r[0]+r[2])),dy=Math.max(r[1]-py,0,py-(r[1]+r[3]));return Math.hypot(dx,dy)}
function spawnItem(g){
  const E=g.ER,type=pickW(E,POW,k=>!(k==='halo'&&(g.halo||g.items.some(i=>i.type==='halo'))));
  for(let i=0;i<40;i++){const x=80+E()*840,y=140+E()*780;
    if(Math.hypot(x-g.p.x,y-g.p.y)<220||Math.hypot(x-g.orb.x,y-g.orb.y)<90||inWall(x,y,40,allWalls(g)))continue;
    g.items.push({type,x,y,t0:g.t,life:7});return true}
  return false
}
function spawnHaz(g){
  const E=g.ER,p=g.p;
  const type=pickW(E,HAZ,k=>!g.hz.some(h=>h.type===k)&&!(k==='ink'&&g.dark)&&!(k==='shark'&&g.echoes<5)&&!(k==='surge'&&g.ghosts.length<4)&&!(k==='jelly'&&g.echoes<4));
  if(!type)return false;
  const H=HAZ[type],h={type,t0:g.t,warn:H.warn,dur:H.dur,state:'warn'};
  if(type==='wall'){let okR=null;for(let i=0;i<40&&!okR;i++){const hor=E()<.5,L=240+E()*140,w=hor?L:46,hh=hor?46:L,x=60+E()*(880-w),y=120+E()*(820-hh),r=[x,y,w,hh];
      if(rectDist(p.x,p.y,r)<170||rectDist(g.orb.x,g.orb.y,r)<OR+40)continue;okR=r}
    if(!okR)return false;h.r=okR}
  else if(type==='kelp'){h.x=120+E()*760;h.y=170+E()*700;h.rad=120+E()*40}
  else if(type==='whirl'){for(let i=0;i<30;i++){const x=140+E()*720,y=190+E()*660,d=Math.hypot(x-p.x,y-p.y);if(d>250&&d<520){h.x=x;h.y=y;break}}if(h.x==null)return false}
  else if(type==='current'){h.a=E()*TAU}
  else if(type==='shark'){const c=[[40,140],[960,140],[40,960],[960,960]];let best=c[0],bd=-1;for(const q of c){const d=Math.hypot(q[0]-p.x,q[1]-p.y);if(d>bd){bd=d;best=q}}h.x=best[0];h.y=best[1];h.a=Math.atan2(p.y-h.y,p.x-h.x);h.sp=Math.min(380,290+g.echoes*3)}
  else if(type==='roller'){const hor=E()<.5,c=140+E()*720,dir=E()<.5?1:-1;h.x0=hor?(dir>0?-60:1060):c;h.y0=hor?c:(dir>0?-60:1060);h.x1=hor?(dir>0?1060:-60):c;h.y1=hor?c:(dir>0?1060:-60);h.x=h.x0;h.y=h.y0}
  else if(type==='jelly'){h.j=[];for(let i=0;i<40&&h.j.length<3;i++){const x=80+E()*840,y=150+E()*760;if(Math.hypot(x-p.x,y-p.y)<240)continue;const a=E()*TAU,v=50+E()*35;h.j.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,ph:E()*6})}if(!h.j.length)return false}
  g.hz.push(h);sfx.warn();
  const lx=h.x!=null&&type!=='roller'&&type!=='shark'?h.x:h.r?h.r[0]+h.r[2]/2:500,ly=h.y!=null&&type!=='roller'&&type!=='shark'?h.y-40:h.r?h.r[1]-14:210;
  floatText(lx,ly,H.n+'!','#ff8a7a');
  return true
}
function schedule(g){
  if(!g.evOn||g.echoes<2)return;
  if(g.nextEv==null){g.nextEv=g.t+2+g.ER()*2;return}
  if(g.t<g.nextEv)return;
  const nHz=g.hz.length,nIt=g.items.length;
  let haz=g.ER()<Math.min(.62,.34+g.echoes*.012);
  if(haz&&nHz>=2)haz=false;
  if(!haz&&nIt>=2)haz=nHz<2;
  const ok=haz?spawnHaz(g):nIt<2?spawnItem(g):false;
  if(!ok&&haz&&nIt<2)spawnItem(g);
  g.nextEv=g.t+Math.max(4.2,8.5-g.echoes*.12)+g.ER()*3;
}
function useHalo(g,x,y){if(!g.halo)return false;g.halo=false;g.fx.phase=g.t+1.2;burst(x,y,'#ffd23f',30,9);floatText(g.p.x,g.p.y-44,'Halo saved you!','#ffd23f');shake=10;sfx.boom();return true}
function lethal(g,reason){if(on(g,'phase'))return false;if(useHalo(g,g.p.x,g.p.y))return false;end(reason);return true}
function killGhost(g,k,pts,col){const gh=g.ghosts[k],x=gh.path[gh.i*2],y=gh.path[gh.i*2+1];g.ghosts.splice(k,1);burst(x,y,col||'#e8fbf7',14,6);if(pts){const m=on(g,'double')?2:1;g.score+=pts*m;floatText(x,y-30,'+'+pts*m,col||'#e8fbf7')}}
function applyPow(g,it){
  const P=POW[it.type],p=g.p;sfx.power();burst(it.x,it.y,P.c,22,8);
  floatText(p.x,p.y-48,P.n+'!',P.c);
  if(it.type==='halo')g.halo=true;
  else if(it.type==='bomb'){g.rings.push({x:p.x,y:p.y,r:20,max:290,life:1});sfx.boom();shake=8;for(let k=g.ghosts.length-1;k>=0;k--){const gh=g.ghosts[k];if(Math.hypot(gh.path[gh.i*2]-p.x,gh.path[gh.i*2+1]-p.y)<290)killGhost(g,k,60,'#ff8a7a')}}
  else if(it.type==='vanish'){const order=g.ghosts.map((gh,k)=>[Math.hypot(gh.path[gh.i*2]-p.x,gh.path[gh.i*2+1]-p.y),gh]).sort((a,b)=>a[0]-b[0]).slice(0,2).map(x=>x[1]);for(const gh of order){const k=g.ghosts.indexOf(gh);if(k>=0)killGhost(g,k,40,'#b388ff')}}
  else g.fx[it.type]=g.t+P.dur;
}
function updateEvents(g){
  const p=g.p;
  /* items */
  for(let i=g.items.length-1;i>=0;i--){const it=g.items[i];if(g.t>it.t0+it.life){g.items.splice(i,1);continue}if(Math.hypot(it.x-p.x,it.y-p.y)<PR+24){g.items.splice(i,1);applyPow(g,it)}}
  /* hazards */
  for(let i=g.hz.length-1;i>=0;i--){const h=g.hz[i],age=g.t-h.t0;
    if(age>h.warn+h.dur+(h.type==='shark'?.6:0)){g.hz.splice(i,1);continue}
    if(h.state==='warn'&&age>=h.warn){
      if(h.type==='wall'){if(rectDist(p.x,p.y,h.r)<PR+2){g.hz.splice(i,1);continue}if(rectDist(g.orb.x,g.orb.y,h.r)<OR+4){g.prev=g.orb;g.orb=nextOrb(g,g.orb)}}
      h.state='on';if(h.type==='shark'||h.type==='roller')sfx.warn();
    }
    if(h.state!=='on')continue;
    const live=age<h.warn+h.dur;
    if(h.type==='shark'){const want=Math.atan2(p.y-h.y,p.x-h.x);let da=want-h.a;while(da>Math.PI)da-=TAU;while(da<-Math.PI)da+=TAU;if(live)h.a+=Math.max(-2.4*STEP,Math.min(2.4*STEP,da));h.x+=Math.cos(h.a)*h.sp*STEP;h.y+=Math.sin(h.a)*h.sp*STEP;
      if(live&&Math.hypot(h.x-p.x,h.y-p.y)<PR+22&&lethal(g,'shark'))return}
    else if(h.type==='roller'){const f=Math.min(1,(age-h.warn)/h.dur);h.x=h.x0+(h.x1-h.x0)*f;h.y=h.y0+(h.y1-h.y0)*f;if(Math.hypot(h.x-p.x,h.y-p.y)<PR+SR-4&&lethal(g,'roller'))return}
    else if(h.type==='jelly'){for(const j of h.j){j.x+=j.vx*STEP;j.y+=j.vy*STEP;if(j.x<40||j.x>960)j.vx*=-1;if(j.y<110||j.y>960)j.vy*=-1;if(Math.hypot(j.x-p.x,j.y-p.y)<PR+18&&lethal(g,'jelly'))return}}
  }
}
'''

rep("/* ---------- state ---------- */", EVENTS + "\n/* ---------- state ---------- */")
rep("nextOrb(g,prev){\n  for(let pass=0;pass<3;pass++){const md=[270,170,0][pass];\n    for(let i=0;i<80;i++){const x=70+R()*860,y=110+R()*820;\n      if(Math.hypot(x-prev.x,y-prev.y)<md)continue;\n      if(inWall(x,y,OR+14,g.walls))continue;",
    "nextOrb(g,prev){\n  const ws=g.hz?allWalls(g):g.walls;\n  for(let pass=0;pass<3;pass++){const md=[270,170,0][pass];\n    for(let i=0;i<80;i++){const x=70+R()*860,y=110+R()*820;\n      if(Math.hypot(x-prev.x,y-prev.y)<md)continue;\n      if(inWall(x,y,OR+14,ws))continue;")
rep("dark:!!(M.dark||(L&&L.dark)),fuse:L&&L.fuse||0,fuseLeft:0,timeLeft:M.time||0,goal:L?L.goal:0,reason:'',won:false};",
    "dark:!!(M.dark||(L&&L.dark)),fuse:L&&L.fuse||0,fuseLeft:0,timeLeft:M.time||0,goal:L?L.goal:0,reason:'',won:false,\n    items:[],hz:[],fx:{},halo:false,rings:[],evOn:!L,nextEv:null,ER:cfg.m==='daily'?mulberry(hash('events'+todayKey)):mulberry((Math.random()*4294967296)>>>0)};")

# replace tick
i = s.index("function tick(){")
j = s.index("function end(reason){")
TICK = r'''function tick(){
  const g=game,p=g.p;if(g.dead)return;
  g.t+=STEP;
  const walls=allWalls(g);
  let spd=SPEED*(on(g,'haste')?1.45:1);
  for(const h of g.hz)if(h.type==='kelp'&&h.state==='on'&&Math.hypot(p.x-h.x,p.y-h.y)<h.rad)spd*=.45;
  let kx=(keys.arrowright||keys.d?1:0)-(keys.arrowleft||keys.a?1:0),ky=(keys.arrowdown||keys.s?1:0)-(keys.arrowup||keys.w?1:0);
  let mx=0,my=0;
  if(kx||ky){const l=Math.hypot(kx,ky);mx=kx/l*spd*STEP;my=ky/l*spd*STEP;ptr.tx=null}
  else if(ptr.tx!=null){const ex=ptr.tx-p.x,ey=ptr.ty-p.y,d=Math.hypot(ex,ey);if(d>.5){const s=Math.min(d,spd*STEP);mx=ex/d*s;my=ey/d*s}}
  moveP(p,mx,my,walls);
  let fx=0,fy=0;
  for(const h of g.hz){if(h.state!=='on')continue;
    if(h.type==='current'){fx+=Math.cos(h.a)*190*STEP;fy+=Math.sin(h.a)*190*STEP}
    else if(h.type==='whirl'){const dx=h.x-p.x,dy=h.y-p.y,d=Math.hypot(dx,dy);if(d<340&&d>6){const s2=(40+230*(1-d/340))*STEP;fx+=dx/d*s2;fy+=dy/d*s2}}}
  if(fx||fy)moveP(p,fx,fy,walls);
  if(mx||my){const l=Math.hypot(mx,my);p.fx+=(mx/l-p.fx)*.25;p.fy+=(my/l-p.fy)*.25}
  g.seg.push(p.x,p.y);
  g.trail.push(p.x,p.y);if(g.trail.length>28)g.trail.splice(0,2);
  /* timers */
  if(g.timeLeft){const before=Math.ceil(g.timeLeft);g.timeLeft-=STEP;if(g.timeLeft<=10&&Math.ceil(g.timeLeft)<before)sfx.tick();if(g.timeLeft<=0){g.timeLeft=0.0001;end('time');return}}
  if(g.fuse){g.fuseLeft-=STEP;if(g.fuseLeft<=0){end('fizzle');return}}
  /* events */
  schedule(g);updateEvents(g);if(g.dead)return;
  for(const r of g.rings){r.r+=(r.max-r.r)*.18;r.life-=STEP*2}g.rings=g.rings.filter(r=>r.life>0);
  /* urchins */
  for(const s of g.sents){s.d=(s.d+s.s*STEP)%s.total;let d=s.d,i=0;while(i<s.len.length-1&&d>s.len[i]){d-=s.len[i];i++}const a=s.p[i],b=s.p[(i+1)%s.p.length],f=s.len[i]?d/s.len[i]:0;s.x=a[0]+(b[0]-a[0])*f;s.y=a[1]+(b[1]-a[1])*f;
    if(Math.hypot(s.x-p.x,s.y-p.y)<PR+SR-5&&lethal(g,'urchin'))return}
  /* ghosts */
  let phase=on(g,'phase');const frozen=on(g,'freeze'),steps=frozen?0:hzOn(g,'surge')?2:1,feast=on(g,'feast'),gs=on(g,'shrink')?.55:1,mult=on(g,'double')?2:1;
  for(let k=g.ghosts.length-1;k>=0;k--){const gh=g.ghosts[k];
    const n=gh.path.length/2;
    for(let st=0;st<steps;st++)if(n>1){gh.i+=gh.dir;if(gh.i>=n-1){gh.i=n-1;gh.dir=-1}else if(gh.i<=0){gh.i=0;gh.dir=1}}
    if(g.t-gh.born<GRACE)continue;
    const gx=gh.path[gh.i*2],gy=gh.path[gh.i*2+1],d=Math.hypot(gx-p.x,gy-p.y),rr2=PR+GR*gs;
    if(d<rr2-5){
      if(phase)continue;
      if(feast){killGhost(g,k,150,'#8fa6ff');sfx.eat();continue}
      if(useHalo(g,gx,gy)){g.ghosts.splice(k,1);phase=true;continue}
      g.killer=gh;g.ago=Math.max(.1,g.t-(gh.from+gh.i*STEP));end('ghost');return}
    if(d<rr2+16&&!gh.near){gh.near=true;g.grazes++;const b=25*g.combo*mult;g.score+=b;floatText(p.x,p.y-38,'close! +'+b,'#e8fbf7');sfx.graze()}
    else if(d>rr2+44)gh.near=false;
  }
  /* orb */
  if(on(g,'magnet')){const dx=p.x-g.orb.x,dy=p.y-g.orb.y,d=Math.hypot(dx,dy);if(d<650&&d>1){g.orb.x+=dx/d*300*STEP;g.orb.y+=dy/d*300*STEP}}
  if(Math.hypot(g.orb.x-p.x,g.orb.y-p.y)<PR+OR){
    const dur=g.t-g.segStart;
    g.combo=dur<FAST?Math.min(g.combo+1,9):1;
    const pts=100*g.combo*mult;g.score+=pts;g.echoes++;
    g.marks.push(dur<FAST?'🟩':dur<3.4?'🟨':'🟥');
    const path=g.seg.length>=4?Float32Array.from(g.seg):Float32Array.from([g.prev.x,g.prev.y,p.x,p.y]);
    g.ghosts.push({path,i:0,dir:1,born:g.t,from:g.segStart,near:false,n:g.echoes});
    burst(g.orb.x,g.orb.y,'#ffd23f',18,7);floatText(g.orb.x,g.orb.y-34,'+'+pts+(g.combo>1?'  x'+g.combo:''),'#ffd23f');
    sfx.pick(g.combo);setTimeout(()=>sfx.spawn(),90);
    if(g.timeLeft)g.timeLeft+=1.5;
    if(g.goal&&g.echoes>=g.goal){end('win');return}
    g.prev=g.orb;g.orb=nextOrb(g,g.orb);g.seg=[];g.segStart=g.t;g.fuseLeft=g.fuse;
  }
}
'''
s = s[:i] + TICK + s[j:]

# sounds
rep("  win(){[0,4,7,12]",
    "  power(){tone(660,.28,'triangle',.14,1320);setTimeout(()=>tone(990,.18,'sine',.1),80)},\n"
    "  warn(){tone(240,.12,'square',.05);setTimeout(()=>tone(180,.16,'square',.05),140)},\n"
    "  boom(){tone(140,.5,'sawtooth',.14,40);tone(70,.4,'sine',.2,30)},\n"
    "  eat(){tone(880,.1,'square',.06,1400)},\n"
    "  win(){[0,4,7,12]")

# death reasons
rep("const REASON={ghost:", "const REASON={shark:()=>'Eaten by a shark',jelly:()=>'Stung by a jellyfish',roller:()=>'Run over by an urchin',ghost:")

# drawing: icons + hazards + items + ghost tints
rep("function drawGhost(gx,gy,fx,fy,alpha,t,trail){\n  cx.globalAlpha=alpha*.35;cx.fillStyle='#e8fbf7';for(let k=0;k<trail.length;k+=2)C(cx,trail[k],trail[k+1],GR*(.35+k/trail.length*.4));\n  cx.globalAlpha=alpha;cx.fillStyle='#e8fbf7';ghostShape(cx,gx,gy,GR,t);cx.fill();\n  eyes(cx,gx,gy-2,fx,fy,GR,.36,.3,'#0a3b3d','#0a3b3d');cx.globalAlpha=1;\n}",
    "function drawGhost(gx,gy,fx,fy,alpha,t,trail,col,sc,eye){\n  col=col||'#e8fbf7';const r=GR*(sc||1);\n  cx.globalAlpha=alpha*.35;cx.fillStyle=col;for(let k=0;k<trail.length;k+=2)C(cx,trail[k],trail[k+1],r*(.35+k/trail.length*.4));\n  cx.globalAlpha=alpha;cx.fillStyle=col;ghostShape(cx,gx,gy,r,t);cx.fill();\n  eyes(cx,gx,gy-2,fx,fy,r,.36,.3,eye||'#0a3b3d',eye||'#0a3b3d');cx.globalAlpha=1;\n}\n" + r'''function powIcon(k,type,x,y,r){
  const P=POW[type];k.fillStyle=P.c;C(k,x,y,r);k.fillStyle='#ffffff55';C(k,x-r*.3,y-r*.35,r*.28);
  k.strokeStyle='#0b2b2e';k.fillStyle='#0b2b2e';k.lineWidth=r*.14;k.lineCap='round';k.lineJoin='round';
  if(type==='halo'){k.beginPath();k.ellipse(x,y-r*.15,r*.5,r*.2,0,0,TAU);k.stroke();C(k,x,y+r*.35,r*.16)}
  else if(type==='phase'){k.setLineDash([r*.2,r*.16]);k.beginPath();k.arc(x,y,r*.5,0,TAU);k.stroke();k.setLineDash([])}
  else if(type==='feast'){k.fillStyle='#0b1a4a';ghostShape(k,x,y+r*.05,r*.5,0);k.fill();k.fillStyle='#fff';C(k,x-r*.17,y-r*.08,r*.1);C(k,x+r*.17,y-r*.08,r*.1)}
  else if(type==='bomb'){for(const q of[.18,.38,.58]){k.beginPath();k.arc(x,y,r*q,0,TAU);k.stroke()}}
  else if(type==='vanish'){k.beginPath();k.moveTo(x-r*.35,y-r*.35);k.lineTo(x+r*.35,y+r*.35);k.moveTo(x+r*.35,y-r*.35);k.lineTo(x-r*.35,y+r*.35);k.stroke()}
  else if(type==='freeze'){for(let a=0;a<3;a++){const q=a*Math.PI/3;k.beginPath();k.moveTo(x-Math.cos(q)*r*.55,y-Math.sin(q)*r*.55);k.lineTo(x+Math.cos(q)*r*.55,y+Math.sin(q)*r*.55);k.stroke()}}
  else if(type==='shrink'){k.beginPath();k.arc(x,y,r*.5,0,TAU);k.stroke();C(k,x,y,r*.2)}
  else if(type==='magnet'){k.lineWidth=r*.2;k.beginPath();k.arc(x,y-r*.05,r*.32,Math.PI,0,true);k.moveTo(x-r*.32,y-r*.05);k.lineTo(x-r*.32,y-r*.4);k.moveTo(x+r*.32,y-r*.05);k.lineTo(x+r*.32,y-r*.4);k.stroke()}
  else if(type==='haste'){k.beginPath();k.moveTo(x+r*.1,y-r*.6);k.lineTo(x-r*.3,y+r*.08);k.lineTo(x,y+r*.08);k.lineTo(x-r*.12,y+r*.6);k.lineTo(x+r*.32,y-r*.1);k.lineTo(x+r*.02,y-r*.1);k.closePath();k.fill()}
  else if(type==='double'){k.font=(r*.95|0)+'px "Lilita One",sans-serif';k.textAlign='center';k.textBaseline='middle';k.fillText('x2',x,y+r*.04);k.textBaseline='alphabetic'}
}
function hazIcon(k,type,x,y,r){
  k.fillStyle='#08262799';C(k,x,y,r);
  if(type==='wall'){k.fillStyle='#1f8a7e';rr(k,x-r*.7,y-r*.25,r*1.4,r*.5,r*.15);k.fill()}
  else if(type==='kelp'){k.strokeStyle='#5fbf4a';k.lineWidth=r*.14;k.lineCap='round';for(const o of[-.35,0,.35]){k.beginPath();k.moveTo(x+o*r,y+r*.6);k.quadraticCurveTo(x+o*r+r*.25,y,x+o*r,y-r*.6);k.stroke()}}
  else if(type==='ink'){k.fillStyle='#160d26';C(k,x,y,r*.55);C(k,x-r*.35,y+r*.2,r*.32);C(k,x+r*.35,y-r*.2,r*.3)}
  else if(type==='shark'){k.fillStyle='#8a99a6';k.beginPath();k.moveTo(x-r*.55,y+r*.35);k.lineTo(x+r*.1,y-r*.6);k.lineTo(x+r*.55,y+r*.35);k.closePath();k.fill()}
  else if(type==='whirl'){k.strokeStyle='#7fd8ff';k.lineWidth=r*.12;k.beginPath();for(let a=0;a<14;a+=.3){const q=r*.06*a;k.lineTo(x+Math.cos(a)*q*.9,y+Math.sin(a)*q*.9)}k.stroke()}
  else if(type==='current'){k.strokeStyle='#bfe9ff';k.lineWidth=r*.12;k.lineCap='round';for(const o of[-.3,.2]){k.beginPath();k.moveTo(x-r*.5,y+o*r);k.lineTo(x+r*.4,y+o*r);k.lineTo(x+r*.2,y+o*r-r*.18);k.moveTo(x+r*.4,y+o*r);k.lineTo(x+r*.2,y+o*r+r*.18);k.stroke()}}
  else if(type==='roller'){k.fillStyle='#6b3a85';C(k,x,y,r*.4);k.strokeStyle='#3b1f4a';k.lineWidth=r*.1;for(let a=0;a<8;a++){const q=a*TAU/8;k.beginPath();k.moveTo(x+Math.cos(q)*r*.4,y+Math.sin(q)*r*.4);k.lineTo(x+Math.cos(q)*r*.7,y+Math.sin(q)*r*.7);k.stroke()}}
  else if(type==='surge'){k.fillStyle='#ff8a7a';ghostShape(k,x,y,r*.5,0);k.fill()}
  else if(type==='jelly'){k.fillStyle='#ff9ad5cc';k.beginPath();k.arc(x,y-r*.05,r*.45,Math.PI,0);k.closePath();k.fill();k.strokeStyle='#ff9ad5';k.lineWidth=r*.08;for(const o of[-.25,0,.25]){k.beginPath();k.moveTo(x+o*r,y);k.lineTo(x+o*r,y+r*.5);k.stroke()}}
}
function drawShark(h,a){cx.save();cx.translate(h.x,h.y);cx.rotate(h.a);cx.globalAlpha=a;cx.fillStyle='#7d8c99';cx.beginPath();cx.ellipse(0,0,40,15,0,0,TAU);cx.fill();cx.beginPath();cx.moveTo(-34,0);cx.lineTo(-56,-16);cx.lineTo(-50,0);cx.lineTo(-56,16);cx.closePath();cx.fill();cx.fillStyle='#5f6d79';cx.beginPath();cx.moveTo(-6,-12);cx.lineTo(6,-30);cx.lineTo(14,-12);cx.closePath();cx.fill();cx.fillStyle='#e8eef2';cx.beginPath();cx.ellipse(6,6,24,6,0,0,TAU);cx.fill();cx.fillStyle='#111';C(cx,24,-4,3);cx.strokeStyle='#fff';cx.lineWidth=2;cx.beginPath();cx.moveTo(26,6);cx.lineTo(36,4);cx.stroke();cx.restore();cx.globalAlpha=1}
function drawJelly(j,t){const y=j.y+Math.sin(t*3+j.ph)*4;cx.strokeStyle='#ff9ad5aa';cx.lineWidth=3;for(const o of[-9,-3,3,9]){cx.beginPath();cx.moveTo(j.x+o,y);cx.quadraticCurveTo(j.x+o+Math.sin(t*5+o)*5,y+14,j.x+o,y+26);cx.stroke()}cx.fillStyle='#ff9ad5d9';cx.beginPath();cx.arc(j.x,y,18,Math.PI,0);cx.closePath();cx.fill();cx.fillStyle='#ffd1ec';C(cx,j.x-6,y-8,4)}
function drawHazards(g,t,layer){
  for(const h of g.hz){const age=g.t-h.t0,warn=h.state==='warn',blink=.35+.35*(Math.sin(t*14)*.5+.5),end2=h.warn+h.dur,fade=Math.min(1,Math.max(0,(end2-age)/.6));
    if(layer===0){
      if(h.type==='wall'){if(warn){cx.strokeStyle='#2fb59f';cx.globalAlpha=blink;cx.lineWidth=4;cx.setLineDash([10,8]);rr(cx,h.r[0],h.r[1],h.r[2],h.r[3],14);cx.stroke();cx.setLineDash([]);cx.globalAlpha=1}else{cx.globalAlpha=fade;drawWalls([h.r]);cx.globalAlpha=1}}
      else if(h.type==='kelp'){if(warn){cx.strokeStyle='#5fbf4a';cx.globalAlpha=blink;cx.lineWidth=4;cx.setLineDash([10,8]);cx.beginPath();cx.arc(h.x,h.y,h.rad,0,TAU);cx.stroke();cx.setLineDash([]);cx.globalAlpha=1}else{cx.globalAlpha=.85*fade;cx.fillStyle='#2f6b2a55';C(cx,h.x,h.y,h.rad);cx.strokeStyle='#5fbf4a';cx.lineWidth=5;cx.lineCap='round';for(let i=0;i<9;i++){const a=i/9*TAU,bx=h.x+Math.cos(a)*h.rad*.6,by=h.y+Math.sin(a)*h.rad*.6;cx.beginPath();cx.moveTo(bx,by+24);cx.quadraticCurveTo(bx+Math.sin(t*2+i)*12,by,bx,by-24);cx.stroke()}cx.globalAlpha=1}}
      else if(h.type==='whirl'){cx.strokeStyle='#7fd8ff';cx.lineWidth=3;cx.globalAlpha=(warn?blink:.6)*fade;for(let arm=0;arm<3;arm++){cx.beginPath();for(let a=0;a<12;a+=.25){const q=8+a*24,ang=a+arm*TAU/3-t*2.4;cx.lineTo(h.x+Math.cos(ang)*q,h.y+Math.sin(ang)*q)}cx.stroke()}cx.globalAlpha=1}
      else if(h.type==='current'){cx.strokeStyle='#bfe9ff';cx.lineWidth=3;cx.lineCap='round';const ca=Math.cos(h.a),sa=Math.sin(h.a);cx.globalAlpha=(warn?blink*.6:.35)*fade;for(let i=0;i<16;i++){const q=(i*137.5)%1000,o=((t*(warn?60:260))+i*90)%1200-100,x0=500+(q-500)*-sa+(o-500)*ca,y0=500+(q-500)*ca+(o-500)*sa;cx.beginPath();cx.moveTo(x0,y0);cx.lineTo(x0+ca*46,y0+sa*46);cx.stroke()}cx.globalAlpha=1}
      else if(h.type==='roller'&&warn){cx.strokeStyle='#ff5a4e';cx.globalAlpha=blink;cx.lineWidth=6;cx.setLineDash([18,14]);cx.beginPath();cx.moveTo(h.x0,h.y0);cx.lineTo(h.x1,h.y1);cx.stroke();cx.setLineDash([]);cx.globalAlpha=1}
      else if(h.type==='jelly'&&warn){for(const j of h.j){cx.globalAlpha=blink;cx.strokeStyle='#ff9ad5';cx.lineWidth=3;cx.beginPath();cx.arc(j.x,j.y,22,0,TAU);cx.stroke();cx.globalAlpha=1}}
    }else{
      if(h.type==='shark'){if(warn){const a=Math.atan2(g.p.y-h.y,g.p.x-h.x);cx.globalAlpha=blink;cx.fillStyle='#ff5a4e';cx.font='54px "Lilita One",sans-serif';cx.textAlign='center';cx.fillText('!',h.x+Math.cos(a)*40,h.y+Math.sin(a)*40+18);cx.globalAlpha=1}else drawShark(h,fade)}
      else if(h.type==='roller'&&!warn)drawUrchin({x:h.x,y:h.y},t*4);
      else if(h.type==='jelly'&&!warn){cx.globalAlpha=fade;for(const j of h.j)drawJelly(j,t);cx.globalAlpha=1}
    }
  }
}
function drawItems(g,t){for(const it of g.items){const left=it.t0+it.life-g.t;if(left<2&&Math.sin(t*20)<0)continue;const bob=Math.sin(t*3+it.x)*4,P=POW[it.type];cx.fillStyle=P.c+'33';C(cx,it.x,it.y+bob,30+Math.sin(t*5)*3);powIcon(cx,it.type,it.x,it.y+bob,22);cx.font='18px "Nunito",sans-serif';cx.textAlign='center';cx.fillStyle='#e8fbf7';cx.fillText(P.n,it.x,it.y+bob+46)}}
function drawEffects(g,t){
  const act=[];if(g.halo)act.push(['halo',1]);for(const k in POW){const P=POW[k];if(P.dur&&on(g,k))act.push([k,(g.fx[k]-g.t)/P.dur])}
  for(const h of g.hz)if(h.state==='on'&&['ink','surge','current','kelp','whirl'].includes(h.type))act.push(['!'+h.type,Math.max(0,1-(g.t-h.t0-h.warn)/h.dur)]);
  const r=20*hk,gap=52*hk,x0=500-(act.length-1)*gap/2,y=W-36*hk;
  act.forEach(([k,f],i)=>{const x=x0+i*gap;if(k[0]==='!')hazIcon(cx,k.slice(1),x,y,r);else powIcon(cx,k,x,y,r);cx.strokeStyle='#e8fbf7';cx.lineWidth=3;cx.beginPath();cx.arc(x,y,r+5,-Math.PI/2,-Math.PI/2+TAU*f);cx.stroke()});
}''')

# draw: hazards under ghosts, items, tinted ghosts, sharks over, rings, player effects, ink darkness, effect HUD
rep("    drawWalls(g.walls);\n", "    drawWalls(g.walls);\n    drawHazards(g,t,0);\n")
rep("      const age=g.t-gh.born,a=age<GRACE?(.15+.25*(Math.sin(t*30)*.5+.5)):.92;drawGhost(P.gx,P.gy,P.fx,P.fy,a,t+gh.n,tr);",
    "      const age=g.t-gh.born,a=age<GRACE?(.15+.25*(Math.sin(t*30)*.5+.5)):.92;\n"
    "      const feast=on(g,'feast'),gcol=feast?(g.fx.feast-g.t<1.2&&Math.sin(t*20)<0?'#e8fbf7':'#4a6cff'):on(g,'freeze')?'#bfe9ff':hzOn(g,'surge')?'#ff9a8a':null;\n"
    "      drawGhost(P.gx,P.gy,P.fx,P.fy,a,t+gh.n,tr,gcol,on(g,'shrink')?.55:1,feast?'#ffffff':null);")
rep("    for(const s of g.sents)drawUrchin(s,t);\n    /* player */",
    "    for(const s of g.sents)drawUrchin(s,t);\n    drawItems(g,t);drawHazards(g,t,1);\n"
    "    for(const r of g.rings){cx.strokeStyle='#ff8a7a';cx.globalAlpha=Math.max(0,r.life);cx.lineWidth=10*r.life+2;cx.beginPath();cx.arc(r.x,r.y,r.r,0,TAU);cx.stroke();cx.globalAlpha=1}\n"
    "    /* player */")
rep("      cx.fillStyle='#00000040';C(cx,p.x+2,p.y+6,PR);\n      ch.d(cx,p.x,p.y,PR,p.fx,p.fy,t);\n",
    "      cx.fillStyle='#00000040';C(cx,p.x+2,p.y+6,PR);\n"
    "      const ph=on(g,'phase');if(ph)cx.globalAlpha=.5+.2*Math.sin(t*20);\n"
    "      ch.d(cx,p.x,p.y,PR,p.fx,p.fy,t);cx.globalAlpha=1;\n"
    "      if(ph){cx.strokeStyle='#5ff2ff';cx.lineWidth=3;cx.setLineDash([8,6]);cx.beginPath();cx.arc(p.x,p.y,PR+8,t*3,t*3+TAU);cx.stroke();cx.setLineDash([])}\n"
    "      if(g.halo){cx.strokeStyle='#ffd23f';cx.lineWidth=4;cx.beginPath();cx.ellipse(p.x,p.y-PR-8,PR*.75,PR*.28,0,0,TAU);cx.stroke()}\n"
    "      if(on(g,'feast')){cx.strokeStyle='#4a6cff';cx.lineWidth=4;cx.beginPath();cx.arc(p.x,p.y,PR+6+Math.sin(t*12)*2,0,TAU);cx.stroke()}\n"
    "      if(on(g,'haste')){cx.strokeStyle='#ff9a1f';cx.lineWidth=3;for(let q=1;q<4;q++){cx.globalAlpha=.4/q;cx.beginPath();cx.arc(p.x-p.fx*q*12,p.y-p.fy*q*12,PR,0,TAU);cx.stroke()}cx.globalAlpha=1}\n")
rep("    if(g.dark&&!g.dead){\n      const VR=210;",
    "    if((g.dark||hzOn(g,'ink'))&&!g.dead){\n      const VR=g.dark?210:190;")
rep("    if(g.timeLeft){const s=Math.ceil(g.timeLeft);",
    "    if(!g.dead)drawEffects(g,t);\n    if(g.timeLeft){const s=Math.ceil(g.timeLeft);")

# field guide
rep("<button class=\"out\" id=\"mCh\">", "<button class=\"out\" id=\"mFg\">Field guide</button><button class=\"out\" id=\"mCh\">")
rep("  $('mLv').onclick=showLevels;$('mCh').onclick=showChars;", "  $('mLv').onclick=showLevels;$('mCh').onclick=showChars;$('mFg').onclick=showGuide;")
rep("function showChars(){", r'''const icoCache={};
function icoOf(kind,type){const key=kind+type;if(!icoCache[key]){const c=document.createElement('canvas');c.width=c.height=80;const k=c.getContext('2d');(kind==='p'?powIcon:hazIcon)(k,type,40,40,30);icoCache[key]=c.toDataURL()}return icoCache[key]}
function showGuide(){
  const row=(kind,k,o)=>`<div class="fg"><img src="${icoOf(kind,k)}" alt=""><div><b>${o.n}</b><small>${o.d}${o.dur?' · '+o.dur+'s':''}</small></div></div>`;
  show(`<div class="card"><h2>Field guide</h2><p class="sub">In Daily, Endless, Blitz and Lights Out, power-ups and hazards start showing up once you have 2 echoes. Hazards flash a warning before they hit.</p>
  <h3>Power-ups</h3><div class="fgg">${Object.keys(POW).map(k=>row('p',k,POW[k])).join('')}</div>
  <h3>Hazards</h3><div class="fgg">${Object.keys(HAZ).map(k=>row('h',k,HAZ[k])).join('')}</div>
  <div class="row"><button class="pri" id="bBack">Back</button></div></div>`,'guide');
  $('bBack').onclick=showMenu;
}
function showChars(){''')
rep(".lnk{", ".card h3{font:22px 'Lilita One',sans-serif;margin:14px 0 6px;color:var(--sun)}\n.fgg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;text-align:left}\n@media(max-width:460px){.fgg{grid-template-columns:minmax(0,1fr)}}\n.fg{display:flex;gap:10px;align-items:center;background:#ffffff10;border-radius:14px;padding:8px 10px}\n.fg img{width:40px;height:40px;flex:none}\n.fg b{display:block;font-size:15px}\n.fg small{font-size:13px;opacity:.8;line-height:1.3;display:block}\n.lnk{")

open(path, 'w').write(s)
print('patched', path)
