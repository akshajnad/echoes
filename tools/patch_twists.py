#!/usr/bin/env python3
"""Twist modes, reworked levels with signature mechanics, daily twist."""
import sys
P='/home/claude/echoes-repo/index.html'
s=open(P).read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit(f'expected {count} got {n}: {old[:90]!r}')
    s=s.replace(old,new)

# ---------------------------------------------------------------- data
rep("""  level:{n:'Level'}
};""",r"""  level:{n:'Level'}
};
const TWISTS={
 spin:{n:'Spin',d:'The board turns or flips every 3 orbs',c:'#7fd8ff'},
 hunted:{n:'Hunted',d:'The Lurker hunts you. Lure it into your ghosts to stun it',c:'#ff6f61'},
 mirror:{n:'Mirror',d:'Every echo comes with a mirrored twin',c:'#cbb8ff'},
 conga:{n:'Conga',d:'Your echoes follow right behind you. Never stop moving',c:'#ff9a3c'},
 squeeze:{n:'Squeeze',d:'The walls close in. Every orb pushes them back',c:'#ff8f7a'},
 warp:{n:'Warp',d:'Edges wrap around and portals link the board',c:'#b388ff'},
 ice:{n:'Ice',d:'Everything slides. Start your turns early',c:'#bfe9ff'},
 comet:{n:'Comet',d:'You can\u2019t stop. Just steer',c:'#ffd23f'},
 catch:{n:'Catch',d:'The orbs swim away from you',c:'#7cf29a'},
 barrage:{n:'Barrage',d:'Puffers fire spikes. Hide behind your ghosts',c:'#ffcf5a'},
 roulette:{n:'Roulette',d:'A new twist every 5 orbs',c:'#ff7fd0'}
};
const RL=['spin','hunted','mirror','squeeze','ice','comet','catch','barrage'];
const DAILY_TW=['spin','hunted','mirror','squeeze','warp','ice','comet','catch','barrage','conga'];
const dailyTw=dayNum>=2?DAILY_TW[hash('tw'+todayKey)%DAILY_TW.length]:null;
for(const k in TWISTS)MODES['tw-'+k]={n:TWISTS[k].n,board:()=>'tw-'+k,tw:k};
function twFlags(k,tw){if(k==='warp'){tw.wrap=1;tw.portals=1}else tw[k]=1}""")

i0=s.index("const LEVELS=[");i1=s.index("];",i0)+2
s=s[:i0]+r"""const LEVELS=[
 {n:'First echo',goal:5,par:12,tip:'Grab the orb. Each one leaves a ghost of the path you took.'},
 {n:'Company',goal:10,par:24,tip:'Ghosts replay your path back and forth, forever.'},
 {n:'The reef',goal:8,par:20,walls:[[180,300,640,50],[180,660,640,50]],tip:'Reefs block your way, so your paths get longer.'},
 {n:'Urchin',goal:8,par:22,sent:[{p:[[120,300],[880,300]],s:220}],start:[500,700],tip:'Urchins patrol a fixed route. Time your crossing.'},
 {n:'Bumper bay',goal:10,par:24,bp:[{x:290,y:330,r:44},{x:710,y:330,r:44},{x:500,y:560,r:54},{x:290,y:790,r:44},{x:710,y:790,r:44}],start:[500,900],tip:'Bumpers bounce you away. Use them to turn fast.'},
 {n:'Short fuse',goal:8,par:20,fuse:4,tip:'Orbs fizzle out. Be quick.'},
 {n:'Currents',goal:10,par:26,bt:[{r:[0,250,1000,120],a:0},{r:[0,640,1000,120],a:Math.PI},{r:[440,370,120,270],a:-Math.PI/2}],start:[500,900],tip:'Currents carry you along. Ride them or fight them.'},
 {n:'Lighthouse',goal:10,par:28,bm:[{x:500,y:540,len:400,s:.8,arms:2,a0:0}],start:[500,890],tip:'The eel\u2019s beams sweep the board. Don\u2019t touch the light.'},
 {n:'Lights out',goal:8,par:24,dark:true,tip:'You only see what\u2019s near you. Watch for their eyes.'},
 {n:'Portals',goal:10,par:28,walls:[[475,0,50,1000]],po:[{a:[240,300],b:[760,760]},{a:[240,760],b:[760,300]}],start:[240,540],tip:'The reef splits the board. Portals are the only way across, and your ghosts use them too.'},
 {n:'Vents',goal:10,par:28,gy:[{x:250,y:300,r:80,per:3.2,off:0},{x:750,y:300,r:80,per:3.2,off:1.6},{x:500,y:560,r:90,per:3.2,off:.8},{x:250,y:800,r:80,per:3.2,off:2.4},{x:750,y:800,r:80,per:3.2,off:.4}],start:[500,900],tip:'Vents bubble, then erupt. Stay clear when they blow.'},
 {n:'Crusher',goal:10,par:28,mv:[{w:260,h:60,p:[[40,300],[700,300]],s:250},{w:260,h:60,p:[[700,660],[40,660]],s:250}],start:[500,500],tip:'Moving reefs shove you around. Don\u2019t get pinned.'},
 {n:'Hall of mirrors',goal:10,par:26,tw:['mirror'],tip:'Every ghost has a mirrored twin.'},
 {n:'Tide gates',goal:10,par:30,walls:[[0,320,380,50],[620,320,380,50],[0,650,380,50],[620,650,380,50]],gt:[{r:[380,320,240,50],per:4,off:0},{r:[380,650,240,50],per:4,off:2}],start:[500,510],tip:'The gates open and close with the tide.'},
 {n:'The Lurker',goal:10,par:30,tw:['hunted'],tip:'Something is hunting you. Lure it into your ghosts to stun it.'},
 {n:'Topsy-turvy',goal:10,par:28,tw:['spin'],tip:'The board turns every 3 orbs. Your controls turn with it.'},
 {n:'Black ice',goal:8,par:26,tw:['ice'],bp:[{x:500,y:560,r:60}],start:[500,880],tip:'It\u2019s slippery. Start turning early.'},
 {n:'Wraparound',goal:10,par:26,tw:['wrap'],sent:[{p:[[90,540],[910,540]],s:280}],start:[500,800],tip:'Leave one side and you come back on the other.'},
 {n:'The squeeze',goal:12,par:32,tw:['squeeze'],tip:'The walls close in. Every orb pushes them back.'},
 {n:'Conga line',goal:12,par:30,tw:['conga'],tip:'Your echoes follow right behind you. Never stop moving.'},
 {n:'Runaway',goal:8,par:28,tw:['catch'],walls:[[460,420,80,240]],tip:'The orb swims away from you. Corner it.'},
 {n:'Comet',goal:10,par:28,tw:['comet'],walls:[[440,480,120,120]],tip:'You can\u2019t stop. Just steer.'},
 {n:'Siege',goal:12,par:32,tw:['barrage'],tip:'Puffers fire spikes at you. Hide behind your ghosts.'},
 {n:'Final echo',goal:15,par:48,tw:['hunted'],bm:[{x:500,y:560,len:290,s:.6,arms:2,a0:Math.PI/2}],gy:[{x:170,y:230,r:70,per:4,off:0},{x:830,y:230,r:70,per:4,off:2},{x:170,y:870,r:70,per:4,off:1},{x:830,y:870,r:70,per:4,off:3}],start:[140,560],tip:'Everything you\u2019ve learned. The eel\u2019s beams stun the Lurker too.'}
];
if(!meta.lv2){const OLD=['First echo','Company','The reef','Corridors','Urchin','Patrol','Short fuse','Lights out','Labyrinth','Rush','Night patrol','Crossroads','The pillar','Fuse reef','Final echo'];const nl={};for(const i in meta.levels){const j=LEVELS.findIndex(L=>L.n===OLD[i]);if(j>=0)nl[j]=meta.levels[i]}meta.levels=nl;meta.lv2=1;save()}"""+s[i1:]

# ---------------------------------------------------------------- characters
rep(""" {n:'Ghost King',c:'#cbb8ff',""",r""" {n:'Puffer',c:'#ffcf5a',req:'Play every twist',ok:m=>Object.keys(m.twp||{}).length>=Object.keys(TWISTS).length,prog:m=>[Object.keys(m.twp||{}).length,Object.keys(TWISTS).length],
  d(k,x,y,r,fx,fy){drawPuffer(k,x,y,r*.82,0,fx,fy)}},
 {n:'Lurker',c:'#2a3a6b',req:'Clear every level',ok:m=>clearedOf(m)>=LEVELS.length,prog:m=>[clearedOf(m),LEVELS.length],
  d(k,x,y,r,fx,fy,t){drawLurker(k,x,y,r*.85,fx<-.2?Math.PI:0,t||0)}},
 {n:'Ghost King',c:'#cbb8ff',""")
rep("""const unlocked=m=>CHARS.map(c=>c.ok(m));""",r"""function drawPuffer(k,x,y,r,inf,fx,fy){const R2=r*(1+inf*.3);k.fillStyle='#c98f1f';for(let i=0;i<14;i++){const a=i/14*TAU,l=R2*(1.28+inf*.18);k.beginPath();k.moveTo(x+Math.cos(a-.13)*R2*.9,y+Math.sin(a-.13)*R2*.9);k.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);k.lineTo(x+Math.cos(a+.13)*R2*.9,y+Math.sin(a+.13)*R2*.9);k.fill()}
  k.fillStyle='#ffcf5a';C(k,x,y,R2);k.fillStyle='#fff1c4';E(k,x,y+R2*.35,R2*.62,R2*.45);k.fillStyle='#e0a62a';for(const s of[-1,1])C(k,x+s*R2*.55,y-R2*.55,R2*.12);eyes(k,x,y,fx||0,fy||0,R2,.36,.27);k.fillStyle='#d86a3a';C(k,x+(fx||0)*R2*.2,y+R2*.3,R2*.13)}
function drawLurker(k,x,y,r,a,t){k.save();k.translate(x,y);k.rotate(a);if(Math.cos(a)<0)k.scale(1,-1);
  k.strokeStyle='#3c5294';k.lineWidth=r*.12;k.lineCap='round';k.beginPath();k.moveTo(r*.1,-r*.8);k.quadraticCurveTo(r*.7,-r*1.7,r*1.25,-r*.95);k.stroke();
  k.fillStyle='#ffe06655';C(k,r*1.25,-r*.95,r*.42+Math.sin(t*6)*r*.06);k.fillStyle='#ffe066';C(k,r*1.25,-r*.95,r*.2);
  k.fillStyle='#1b2650';k.beginPath();k.moveTo(-r*.9,0);k.lineTo(-r*1.5,-r*.55);k.lineTo(-r*1.4,r*.55);k.closePath();k.fill();
  k.fillStyle='#2a3a6b';E(k,0,0,r*1.1,r*.9);k.fillStyle='#3c5294';E(k,-r*.15,-r*.3,r*.6,r*.3);
  k.fillStyle='#0b1028';k.beginPath();k.moveTo(r*1.12,-r*.12);k.quadraticCurveTo(r*.3,r*.15,r*1.0,r*.55);k.closePath();k.fill();
  k.fillStyle='#fff';for(let i=0;i<4;i++){const q=i/3;const bx=r*(1.08-q*.5),by=-r*.08+q*r*.2;k.beginPath();k.moveTo(bx,by);k.lineTo(bx-r*.08,by+r*.16);k.lineTo(bx-r*.16,by);k.fill()}
  k.fillStyle='#fff';C(k,r*.42,-r*.38,r*.24);k.fillStyle='#ff5a4e';C(k,r*.48,-r*.38,r*.12);k.restore()}
const unlocked=m=>CHARS.map(c=>c.ok(m));""")

# ---------------------------------------------------------------- sounds
rep("""  eat(){tone(880,.1,'square',.06,1400)},""","""  eat(){tone(880,.1,'square',.06,1400)},
  warp(){tone(300,.25,'sine',.12,900)},
  bump(){tone(220,.12,'triangle',.15,520)},
  fire(){tone(520,.08,'square',.04,260)},
  erupt(){tone(110,.45,'sawtooth',.07,55)},
  pop(){tone(1300,.06,'sine',.08,700)},""")

# ---------------------------------------------------------------- orb placement / walls / blocked
rep("""function nextOrb(g,prev){
  const ws=g.hz?allWalls(g):g.walls;
  for(let pass=0;pass<3;pass++){const md=[270,170,0][pass];
    for(let i=0;i<80;i++){const x=70+R()*860,y=110+R()*820;
      if(Math.hypot(x-prev.x,y-prev.y)<md)continue;
      if(inWall(x,y,OR+14,ws))continue;""","""function blocked(g,x,y){
  if(g.mv)for(const m of g.mv)if(inWall(x,y,OR+16,[m.sw]))return true;
  if(g.gt)for(const q of g.gt)if(inWall(x,y,OR+16,[q.r]))return true;
  if(g.bp)for(const b of g.bp)if(Math.hypot(x-b.x,y-b.y)<b.r+OR+18)return true;
  if(g.gy)for(const v of g.gy)if(Math.hypot(x-v.x,y-v.y)<v.r+OR+12)return true;
  if(g.po)for(const q of g.po)if(Math.hypot(x-q.a.x,y-q.a.y)<74||Math.hypot(x-q.b.x,y-q.b.y)<74)return true;
  if(g.bm)for(const b of g.bm)if(Math.hypot(x-b.x,y-b.y)<70)return true;
  return false
}
function nextOrb(g,prev){
  const ws=g.hz?allWalls(g):g.walls,m=g.sq||0,x0=m+70,xs=W-2*m-140,y0=Math.max(110,m+70),ys=W-m-70-y0;
  for(let pass=0;pass<3;pass++){const md=[270,170,0][pass];
    for(let i=0;i<80;i++){const x=x0+R()*xs,y=y0+R()*ys;
      if(Math.hypot(x-prev.x,y-prev.y)<md)continue;
      if(inWall(x,y,OR+14,ws))continue;
      if(blocked(g,x,y))continue;""")
rep("""function allWalls(g){let b=null;for(const h of g.hz)if(h.type==='wall'&&h.state==='on')(b||(b=g.walls.slice())).push(h.r);return b||g.walls}""",
"""function allWalls(g){let b=null;const add=r=>(b||(b=g.walls.slice())).push(r);for(const h of g.hz)if(h.type==='wall'&&h.state==='on')add(h.r);if(g.mv)for(const m of g.mv)add(m.r);if(g.gt)for(const q of g.gt)if(!q.open)add(q.r);return b||g.walls}""")
rep("""    if(Math.hypot(x-g.p.x,y-g.p.y)<220||Math.hypot(x-g.orb.x,y-g.orb.y)<90||inWall(x,y,40,allWalls(g)))continue;""",
"""    if(Math.hypot(x-g.p.x,y-g.p.y)<220||Math.hypot(x-g.orb.x,y-g.orb.y)<90||inWall(x,y,40,allWalls(g))||blocked(g,x,y)||x<g.sq+60||x>W-g.sq-60||y<g.sq+110||y>W-g.sq-60)continue;""")
rep("""  if(haz&&nHz>=2)haz=false;
  if(!haz&&nIt>=2)haz=nHz<2;""","""  if(g.evOn==='pow'||(haz&&nHz>=2))haz=false;
  if(!haz&&nIt>=2&&g.evOn!=='pow')haz=nHz<2;""")

# ---------------------------------------------------------------- twist engine
rep("""/* ---------- state ---------- */""",r"""/* ---------- twists and level mechanics ---------- */
const vIdent=V=>!V||(V.a===0&&V.sx===1);
function vp(x,y){const V=game&&game.view;if(vIdent(V))return[x,y];let a=(x-500)*V.sx,b=y-500;const c=Math.cos(V.a),s2=Math.sin(V.a);return[a*c-b*s2+500,a*s2+b*c+500]}
function unview(g,x,y){const V=g.view;if(vIdent(V))return[x,y];if(Math.abs(V.sx)<.2)return null;const a=x-500,b=y-500,c=Math.cos(V.a),s2=Math.sin(V.a);return[(a*c+b*s2)/V.sx+500,-a*s2+b*c+500]}
function unviewV(g,x,y){const V=g.view;if(vIdent(V))return[x,y];const sg=Math.abs(V.sx)<.2?Math.sign(V.tsx):Math.sign(V.sx),c=Math.cos(V.a),s2=Math.sin(V.a);return[(x*c+y*s2)*sg,-x*s2+y*c]}
function vtext(t,x,y){const V=game&&game.view;if(vIdent(V)){cx.fillText(t,x,y);return}const q=vp(x,y);cx.save();cx.setTransform(scale,0,0,scale,0,0);cx.fillText(t,q[0],q[1]);cx.restore()}
const wdist=(g,ax,ay,bx,by)=>{let dx=Math.abs(ax-bx),dy=Math.abs(ay-by);if(g.tw.wrap){dx=Math.min(dx,W-dx);dy=Math.min(dy,W-dy)}return Math.hypot(dx,dy)};
function wofs(g,x,y,m){const o=[[0,0]];if(!g.tw.wrap)return o;if(x<m)o.push([W,0]);if(x>W-m)o.push([-W,0]);if(y<m)o.push([0,W]);if(y>W-m)o.push([0,-W]);return o}
function banner(g,n,d,dur){g.banner={n,d,t:g.t,dur:dur||2.8}}
function placePortals(g){const E=g.ER,pts=[];for(let i=0;i<400&&pts.length<4;i++){const x=130+E()*740,y=190+E()*700;if(Math.hypot(x-g.p.x,y-g.p.y)<150||Math.hypot(x-g.orb.x,y-g.orb.y)<110)continue;if(pts.some(q=>Math.hypot(q.x-x,q.y-y)<260))continue;pts.push({x,y})}
  if(pts.length<4)return;g.po=[{a:pts[0],b:pts[1],c:'#ff9a3c'},{a:pts[2],b:pts[3],c:'#5ff2ff'}];g.pin=null}
function setTwist(g,k,on){
  if(on){g.tw[k]=1;if(k==='comet'){g.hd=g.t<.1?-Math.PI/2:Math.atan2(g.p.fy,g.p.fx)}if(k==='ice'){g.v.x=0;g.v.y=0}if(k==='barrage'&&!g.pf.length){g.pf=[0,1,2,3].map(e=>({e,u:e===0?.5:.2+g.ER()*.6,dir:g.ER()<.5?1:-1,inf:0,fire:0}));g.nf=g.t+1.6}}
  else{delete g.tw[k];if(k==='barrage'){for(const f of g.pf){const q=pufPos(f);burst(q[0],q[1],'#ffcf5a',10,5)}g.pf=[];for(const z of g.sp)burst(z.x,z.y,'#ffcf5a',5,3);g.sp=[]}if(k==='catch'){g.orb.vx=0;g.orb.vy=0}}
}
function twistOnOrb(g){
  if(g.tw.spin&&g.echoes%3===0){const V=g.view,r=g.ER();if(r<.3)V.ta+=Math.PI/2;else if(r<.6)V.ta-=Math.PI/2;else if(r<.8)V.tsx*=-1;else V.ta+=Math.PI;sfx.warp();floatText(g.p.x,g.p.y-60,r<.6?'Turn!':r<.8?'Flip!':'Upside down!','#7fd8ff')}
  if(g.tw.portals&&!g.L&&g.echoes%6===0&&!g.pin){for(const q of g.po){burst(q.a.x,q.a.y,q.c,10,5);burst(q.b.x,q.b.y,q.c,10,5)}placePortals(g)}
  if(g.rl&&g.echoes%5===0){const old=g.rl;let k=old;for(let i=0;i<9&&k===old;i++)k=RL[(g.ER()*RL.length)|0];setTwist(g,old,false);g.rl=k;setTwist(g,k,true);banner(g,'Twist: '+TWISTS[k].n,TWISTS[k].d,2.4);sfx.power()}
}
function pufPos(f){const u=f.u*W;return f.e===0?[u,26]:f.e===1?[W-26,u]:f.e===2?[u,W-26]:[26,u]}
function stunLurker(g,k,dur,fx,fy){if(k.stun>0)return;k.stun=dur;const d=Math.hypot(fx,fy)||1;k.vx=fx/d*420;k.vy=fy/d*420;burst(k.x,k.y,'#ffe066',14,6);floatText(k.x,k.y-50,'stunned!','#ffe066');sfx.bump()}
function preMove(g){
  /* moving reefs and tide gates, before the player moves */
  const p=g.p;
  for(const m of g.mv){let ph=(g.t*m.s/m.len)%2;ph=ph<1?ph:2-ph;const f=(1-Math.cos(ph*Math.PI))/2;m.r[0]=m.p[0][0]+(m.p[1][0]-m.p[0][0])*f;m.r[1]=m.p[0][1]+(m.p[1][1]-m.p[0][1])*f;
    const w=m.r;if(p.x>w[0]-PR&&p.x<w[0]+w[2]+PR&&p.y>w[1]-PR&&p.y<w[1]+w[3]+PR){const pl=p.x-(w[0]-PR),pr=w[0]+w[2]+PR-p.x,pt=p.y-(w[1]-PR),pb=w[1]+w[3]+PR-p.y,mn=Math.min(pl,pr,pt,pb);
      if(mn===pl)p.x-=pl;else if(mn===pr)p.x+=pr;else if(mn===pt)p.y-=pt;else p.y+=pb;
      if(p.x<PR-2||p.x>W-PR+2||p.y<PR-2||p.y>W-PR+2||inWall(p.x,p.y,PR-4,g.walls)){if(lethal(g,'crush'))return}
      p.x=Math.min(W-PR,Math.max(PR,p.x));p.y=Math.min(W-PR,Math.max(PR,p.y))}}
  for(const q of g.gt){const want=((g.t+q.off)%q.per)<q.per/2;if(!want&&q.open&&inWall(p.x,p.y,PR,[q.r]))continue;if(q.open!==want&&!want)q.shut=g.t;q.open=want}
}
function updateTwists(g){
  const p=g.p,mult=on(g,'double')?2:1,walls=allWalls(g),frozen=on(g,'freeze');
  /* squeeze */
  if(g.tw.squeeze)g.sq=Math.min(330,g.sq+(6+g.echoes*.25)*STEP);else if(g.sq>0)g.sq=Math.max(0,g.sq-80*STEP);
  if(g.sq>0){const m=g.sq;if(g.orb.x<m+OR||g.orb.x>W-m-OR||g.orb.y<m+OR||g.orb.y>W-m-OR){g.prev=g.orb;g.orb=nextOrb(g,g.p)}g.items=g.items.filter(it=>it.x>m&&it.x<W-m&&it.y>m&&it.y<W-m);moveP(p,0,0,walls,g)}
  /* portals */
  if(g.po){if(g.pin&&Math.hypot(p.x-g.pin.x,p.y-g.pin.y)>58)g.pin=null;
    if(!g.pin)outer:for(const q of g.po)for(const[a,b]of[[q.a,q.b],[q.b,q.a]])if(Math.hypot(p.x-a.x,p.y-a.y)<30){p.x=b.x;p.y=b.y;g.pin=b;q.fl=g.t;burst(a.x,a.y,q.c,12,5);burst(b.x,b.y,q.c,14,6);sfx.warp();g.trail.length=0;break outer}}
  /* bumpers */
  for(const b of g.bp){const dx=p.x-b.x,dy=p.y-b.y,d=Math.hypot(dx,dy);if(d<b.r+PR){const nx=d?dx/d:0,ny=d?dy/d:-1;p.x=b.x+nx*(b.r+PR+1);p.y=b.y+ny*(b.r+PR+1);g.kb.x=nx*800;g.kb.y=ny*800;if(g.tw.ice){g.v.x=nx*620;g.v.y=ny*620}if(g.tw.comet)g.hd=Math.atan2(ny,nx);b.hit=g.t;sfx.bump();burst(p.x-nx*PR,p.y-ny*PR,'#ff9ec0',6,4)}}
  /* beams */
  for(const b of g.bm){b.a=b.a0+g.t*b.s;for(let i=0;i<b.arms;i++){const a=b.a+i*TAU/b.arms,e=[b.x+Math.cos(a)*b.len,b.y+Math.sin(a)*b.len];
    if(segDist(p.x,p.y,[b.x,b.y],e)<PR+6&&lethal(g,'beam'))return;
    if(g.lk&&g.lk.w<=0&&segDist(g.lk.x,g.lk.y,[b.x,b.y],e)<30)stunLurker(g,g.lk,2.2,g.lk.x-b.x,g.lk.y-b.y)}}
  /* vents */
  for(const v of g.gy){const cyc=(g.t+v.off)/v.per,ph=cyc%1,n=Math.floor(cyc);v.st=ph<.6?0:ph<.82?1:2;
    if(v.st===2){if(v.n!==n){v.n=n;sfx.erupt();burst(v.x,v.y,'#dff7ff',22,9)}
      if(Math.hypot(p.x-v.x,p.y-v.y)<v.r+PR-8&&lethal(g,'geyser'))return;
      if(g.lk&&g.lk.w<=0&&Math.hypot(g.lk.x-v.x,g.lk.y-v.y)<v.r+20)stunLurker(g,g.lk,2.2,g.lk.x-v.x,g.lk.y-v.y)}}
  /* the Lurker */
  if(g.tw.hunted&&!g.lk&&g.echoes>=1){const c=[[60,160],[940,160],[60,940],[940,940]];let best=c[0],bd=-1;for(const q of c){const d=Math.hypot(q[0]-p.x,q[1]-p.y);if(d>bd){bd=d;best=q}}
    g.lk={x:best[0],y:best[1],a:Math.atan2(p.y-best[1],p.x-best[0]),w:1.3,stun:0,vx:0,vy:0};sfx.warn();floatText(best[0],best[1]-50,'The Lurker!','#ff8a7a')}
  const k=g.lk;
  if(k){
    if(!g.tw.hunted){k.x+=Math.cos(k.a)*-420*STEP;k.y+=Math.sin(k.a)*-420*STEP;if(k.x<-80||k.x>W+80||k.y<-80||k.y>W+80)g.lk=null}
    else if(k.w>0)k.w-=STEP;
    else{
      if(k.stun>0){k.stun-=STEP;k.x+=k.vx*STEP;k.y+=k.vy*STEP;k.vx*=.93;k.vy*=.93}
      else if(!frozen){const want=Math.atan2(p.y-k.y,p.x-k.x);let da=want-k.a;while(da>Math.PI)da-=TAU;while(da<-Math.PI)da+=TAU;k.a+=Math.max(-3.1*STEP,Math.min(3.1*STEP,da));
        const sp=Math.min(450,285+g.echoes*9);k.x+=Math.cos(k.a)*sp*STEP;k.y+=Math.sin(k.a)*sp*STEP}
      k.x=Math.min(W-26,Math.max(26,k.x));k.y=Math.min(W-26,Math.max(26,k.y));
      if(k.stun<=0)for(const gh of g.ghosts){if(g.t-gh.born<GRACE)continue;const gx=gh.path[gh.i*2],gy=gh.path[gh.i*2+1];if(Math.hypot(gx-k.x,gy-k.y)<GR+24){stunLurker(g,k,1.9,k.x-gx,k.y-gy);g.score+=50*mult;break}}
      if(k.stun<=0&&Math.hypot(k.x-p.x,k.y-p.y)<PR+24){if(on(g,'feast')){stunLurker(g,k,3,k.x-p.x,k.y-p.y);g.score+=200*mult;floatText(k.x,k.y-80,'+'+200*mult,'#8fa6ff')}else if(lethal(g,'lurker'))return}
    }
  }
  /* puffers and spikes */
  if(g.pf.length){
    if(g.t>=g.nf){const f=g.pf[(g.ER()*g.pf.length)|0];if(!f.fire)f.fire=g.t;g.nf=g.t+Math.max(.8,2.1-g.echoes*.045)}
    for(const f of g.pf){const lo=f.e===0?.3:.08,hi=f.e===0?.7:.92;if(!frozen)f.u+=f.dir*.05*STEP;if(f.u<lo){f.u=lo;f.dir=1}if(f.u>hi){f.u=hi;f.dir=-1}
      f.inf=f.fire?Math.min(1,(g.t-f.fire)/.55):Math.max(0,f.inf-STEP*4);
      if(f.fire&&g.t-f.fire>=.55){f.fire=0;const q=pufPos(f),base=Math.atan2(p.y-q[1],p.x-q[0]),sp=Math.min(480,330+g.echoes*5),n=g.echoes>=12?3:1;
        for(let i=0;i<n;i++){const a=base+(i-(n-1)/2)*.28;g.sp.push({x:q[0],y:q[1],vx:Math.cos(a)*sp,vy:Math.sin(a)*sp})}sfx.fire()}}}
  for(let i=g.sp.length-1;i>=0;i--){const z=g.sp[i];if(!frozen){z.x+=z.vx*STEP;z.y+=z.vy*STEP}
    if(z.x<-20||z.x>W+20||z.y<-20||z.y>W+20||inWall(z.x,z.y,4,walls)){g.sp.splice(i,1);continue}
    let hit=false;for(const gh of g.ghosts){if(g.t-gh.born<GRACE)continue;if(Math.hypot(gh.path[gh.i*2]-z.x,gh.path[gh.i*2+1]-z.y)<GR+10){hit=true;break}}
    if(hit){g.sp.splice(i,1);burst(z.x,z.y,'#ffcf5a',8,4);sfx.pop();g.score+=10*mult;continue}
    if(Math.hypot(z.x-p.x,z.y-p.y)<PR+7){if(on(g,'phase'))continue;g.sp.splice(i,1);if(lethal(g,'spike'))return}}
  /* runaway orb */
  if(g.tw.catch&&!on(g,'magnet')){const o=g.orb;o.vx=o.vx||0;o.vy=o.vy||0;let ax=0,ay=0;const dx=o.x-p.x,dy=o.y-p.y,d=Math.hypot(dx,dy)||1;
    if(d<430){ax+=dx/d*(1.25-d/430)*2.4;ay+=dy/d*(1.25-d/430)*2.4}
    const m=g.sq+95,mt=Math.max(150,g.sq+95);if(o.x<m)ax+=(m-o.x)/45;if(o.x>W-m)ax-=(o.x-(W-m))/45;if(o.y<mt)ay+=(mt-o.y)/45;if(o.y>W-m)ay-=(o.y-(W-m))/45;
    o.wa=(o.wa||0)+(g.ER()-.5)*.35;ax+=Math.cos(o.wa)*.3;ay+=Math.sin(o.wa)*.3;
    if(!frozen){o.vx=o.vx*.9+ax*40;o.vy=o.vy*.9+ay*40;const v=Math.hypot(o.vx,o.vy),mx=Math.min(390,300+g.echoes*4);if(v>mx){o.vx*=mx/v;o.vy*=mx/v}
      const nx=o.x+o.vx*STEP,ny=o.y+o.vy*STEP;if(!inWall(nx,o.y,OR,walls)&&nx>OR+g.sq&&nx<W-OR-g.sq)o.x=nx;else o.vx*=-.5;if(!inWall(o.x,ny,OR,walls)&&ny>Math.max(OR+60,OR+g.sq)&&ny<W-OR-g.sq)o.y=ny;else o.vy*=-.5}}
}

/* ---------- state ---------- */""")

# ---------------------------------------------------------------- newGame
rep("""  const st=L&&L.start?L.start:[500,540];""","""  const st=L&&L.start?L.start:[500,540];
  const tw={},twk=M.tw||(cfg.m==='daily'?dailyTw:null);
  if(twk&&twk!=='roulette')twFlags(twk,tw);if(L&&L.tw)for(const k of L.tw)twFlags(k,tw);if(L&&L.po)tw.portals=1;
  if(M.tw)meta.lastTw=M.tw;""")
rep("""    items:[],hz:[],fx:{},halo:false,rings:[],evOn:!L,nextEv:null,""","""    items:[],hz:[],fx:{},halo:false,rings:[],evOn:L?false:twk?'pow':true,nextEv:null,
    tw,view:{a:0,sx:1,ta:0,tsx:1},v:{x:0,y:0},hd:-Math.PI/2,kb:{x:0,y:0},sq:0,lk:null,pf:[],sp:[],nf:0,po:null,pin:null,hist:null,hn:0,banner:null,rl:null,tgx:null,tgy:null,
    mv:(L&&L.mv||[]).map(m=>{const xs=[m.p[0][0],m.p[1][0]],ys=[m.p[0][1],m.p[1][1]];return{p:m.p,s:m.s,w:m.w,h:m.h,len:Math.hypot(xs[1]-xs[0],ys[1]-ys[0])||1,r:[xs[0],ys[0],m.w,m.h],sw:[Math.min(...xs),Math.min(...ys),Math.abs(xs[1]-xs[0])+m.w,Math.abs(ys[1]-ys[0])+m.h]}}),
    gt:(L&&L.gt||[]).map(q=>({r:q.r,per:q.per,off:q.off,open:true,shut:-9})),bm:(L&&L.bm||[]).map(b=>Object.assign({a:b.a0},b)),gy:(L&&L.gy||[]).map(v=>Object.assign({st:0,n:-1},v)),bp:(L&&L.bp||[]).map(b=>Object.assign({hit:-9},b)),bt:L&&L.bt||[],""")
rep("""  game.orb=nextOrb(game,game.prev);game.fuseLeft=game.fuse;""","""  const g0=game;
  if(L&&L.po)g0.po=L.po.map((q,i)=>({a:{x:q.a[0],y:q.a[1]},b:{x:q.b[0],y:q.b[1]},c:['#ff9a3c','#5ff2ff'][i%2]}));
  if(tw.conga)g0.hist=new Float32Array(2*60*60*5);
  game.orb=nextOrb(game,game.prev);game.fuseLeft=game.fuse;
  if(tw.portals&&!g0.po)placePortals(g0);
  if(twk==='roulette'){g0.rl=RL[(g0.ER()*RL.length)|0];setTwist(g0,g0.rl,true)}
  for(const k of['barrage','comet'])if(tw[k])setTwist(g0,k,true);
  if(L)banner(g0,'Level '+(cfg.l+1)+': '+L.n,L.tip||'',3.2);
  else if(twk)banner(g0,(cfg.m==='daily'?'Today\u2019s twist: ':'')+TWISTS[twk].n,g0.rl?'First up: '+TWISTS[g0.rl].n:TWISTS[twk].d,3);""")

# ---------------------------------------------------------------- input (screen coords)
rep("""ptr.active=true;ptr.fx=w.x;ptr.fy=w.y;ptr.sx=game?game.p.x:500;ptr.sy=game?game.p.y:500;""","""ptr.active=true;ptr.fx=w.x;ptr.fy=w.y;const q0=game?vp(game.p.x,game.p.y):[500,500];ptr.sx=q0[0];ptr.sy=q0[1];""")

# ---------------------------------------------------------------- movement
rep("""function moveP(p,dx,dy,walls){
  p.x=Math.min(W-PR,Math.max(PR,p.x+dx));
  for(const w of walls)if(p.x>w[0]-PR&&p.x<w[0]+w[2]+PR&&p.y>w[1]-PR&&p.y<w[1]+w[3]+PR)p.x=dx>0?w[0]-PR:w[0]+w[2]+PR;
  p.y=Math.min(W-PR,Math.max(PR,p.y+dy));
  for(const w of walls)if(p.x>w[0]-PR&&p.x<w[0]+w[2]+PR&&p.y>w[1]-PR&&p.y<w[1]+w[3]+PR)p.y=dy>0?w[1]-PR:w[1]+w[3]+PR;
}""","""function moveP(p,dx,dy,walls,g){
  const m=g?g.sq:0,lo=PR+m,hi=W-PR-m,wr=g&&g.tw.wrap;let hit=0;
  p.x+=dx;if(wr){if(p.x<0)p.x+=W;else if(p.x>=W)p.x-=W}else if(p.x<lo){p.x=lo;hit|=1}else if(p.x>hi){p.x=hi;hit|=1}
  for(const w of walls)if(p.x>w[0]-PR&&p.x<w[0]+w[2]+PR&&p.y>w[1]-PR&&p.y<w[1]+w[3]+PR){p.x=dx>0?w[0]-PR:w[0]+w[2]+PR;hit|=1}
  p.y+=dy;if(wr){if(p.y<0)p.y+=W;else if(p.y>=W)p.y-=W}else if(p.y<lo){p.y=lo;hit|=2}else if(p.y>hi){p.y=hi;hit|=2}
  for(const w of walls)if(p.x>w[0]-PR&&p.x<w[0]+w[2]+PR&&p.y>w[1]-PR&&p.y<w[1]+w[3]+PR){p.y=dy>0?w[1]-PR:w[1]+w[3]+PR;hit|=2}
  return hit
}""")
rep("""  g.t+=STEP;
  const walls=allWalls(g);""","""  g.t+=STEP;
  {const V=g.view;V.a+=(V.ta-V.a)*.15;V.sx+=(V.tsx-V.sx)*.15;if(Math.abs(V.ta-V.a)<.002)V.a=V.ta;if(Math.abs(V.tsx-V.sx)<.004)V.sx=V.tsx}
  preMove(g);if(g.dead)return;
  const walls=allWalls(g);""")
rep("""  let mx=0,my=0;
  if(kx||ky){const l=Math.hypot(kx,ky);mx=kx/l*spd*STEP;my=ky/l*spd*STEP;ptr.tx=null}
  else if(ptr.tx!=null){const ex=ptr.tx-p.x,ey=ptr.ty-p.y,d=Math.hypot(ex,ey);if(d>.5){const s=Math.min(d,spd*STEP);mx=ex/d*s;my=ey/d*s}}
  moveP(p,mx,my,walls);""","""  let mx=0,my=0,dx=0,dy=0,dist=0;
  if(kx||ky){const l=Math.hypot(kx,ky),w=unviewV(g,kx/l,ky/l);dx=w[0];dy=w[1];dist=Infinity;ptr.tx=null}
  else if(ptr.tx!=null){const tg=unview(g,ptr.tx,ptr.ty);if(tg){g.tgx=tg[0];g.tgy=tg[1]}
    if(g.tgx!=null){let ex=g.tgx-p.x,ey=g.tgy-p.y;if(g.tw.wrap){if(ex>W/2)ex-=W;else if(ex<-W/2)ex+=W;if(ey>W/2)ey-=W;else if(ey<-W/2)ey+=W}const d=Math.hypot(ex,ey);if(d>.5){dx=ex/d;dy=ey/d;dist=d}}}
  else g.tgx=null;
  if(g.tw.comet){
    if((dx||dy)&&dist>28){const want=Math.atan2(dy,dx);let da=want-g.hd;while(da>Math.PI)da-=TAU;while(da<-Math.PI)da+=TAU;g.hd+=Math.max(-4.6*STEP,Math.min(4.6*STEP,da))}
    const s=spd*.8*STEP;mx=Math.cos(g.hd)*s;my=Math.sin(g.hd)*s;
  }else if(g.tw.ice){
    const des=dist===Infinity?spd:Math.min(spd,dist*5),k=(dx||dy)?.04:.012;g.v.x+=(dx*des-g.v.x)*k;g.v.y+=(dy*des-g.v.y)*k;mx=g.v.x*STEP;my=g.v.y*STEP;
  }else if(dx||dy){const s=Math.min(dist,spd*STEP);mx=dx*s;my=dy*s}
  const ox=mx,oy=my;mx+=g.kb.x*STEP;my+=g.kb.y*STEP;g.kb.x*=.9;g.kb.y*=.9;
  const hit=moveP(p,mx,my,walls,g);
  if(hit){if(g.tw.comet){if(hit&1)g.hd=Math.PI-g.hd;if(hit&2)g.hd=-g.hd}if(g.tw.ice){if(hit&1)g.v.x*=-.6;if(hit&2)g.v.y*=-.6}if(hit&1)g.kb.x*=-.5;if(hit&2)g.kb.y*=-.5}
  mx=ox;my=oy;""")
rep("""  if(fx||fy)moveP(p,fx,fy,walls);""","""  for(const b of g.bt)if(p.x>b.r[0]&&p.x<b.r[0]+b.r[2]&&p.y>b.r[1]&&p.y<b.r[1]+b.r[3]){fx+=Math.cos(b.a)*250*STEP;fy+=Math.sin(b.a)*250*STEP}
  if(fx||fy)moveP(p,fx,fy,walls,g);
  if(g.hist){if(g.hn*2+2>g.hist.length){const h=g.hist.length/2;g.hist.copyWithin(0,h);g.hn-=h/2}g.hist[g.hn*2]=p.x;g.hist[g.hn*2+1]=p.y;g.hn++}""")
rep("""  schedule(g);updateEvents(g);if(g.dead)return;""","""  schedule(g);updateEvents(g);if(g.dead)return;
  updateTwists(g);if(g.dead)return;""")
rep("""    for(let st=0;st<steps;st++)if(n>1){gh.i+=gh.dir;if(gh.i>=n-1){gh.i=n-1;gh.dir=-1}else if(gh.i<=0){gh.i=0;gh.dir=1}}""",
"""    if(gh.conga){if(frozen)gh.lag++;gh.i=Math.max(0,g.hn-1-gh.lag)}
    else for(let st=0;st<steps;st++)if(n>1){gh.i+=gh.dir;if(gh.i>=n-1){gh.i=n-1;gh.dir=-1}else if(gh.i<=0){gh.i=0;gh.dir=1}}""")
rep("""const gx=gh.path[gh.i*2],gy=gh.path[gh.i*2+1],d=Math.hypot(gx-p.x,gy-p.y),rr2=PR+GR*gs;""","""const gx=gh.path[gh.i*2],gy=gh.path[gh.i*2+1],d=wdist(g,gx,gy,p.x,p.y),rr2=PR+GR*gs;""")
rep("""g.killer=gh;g.ago=Math.max(.1,g.t-(gh.from+gh.i*STEP));end('ghost');return}""","""g.killer=gh;g.ago=gh.conga?gh.lag*STEP:Math.max(.1,g.t-(gh.from+gh.i*STEP));end('ghost');return}""")
rep("""    g.ghosts.push({path,i:0,dir:1,born:g.t,from:g.segStart,near:false,n:g.echoes});""","""    if(g.tw.conga){const lag=g.ghosts.reduce((m2,gh)=>Math.max(m2,gh.lag||0),0)+26;g.ghosts.push({path:g.hist,i:Math.max(0,g.hn-1-lag),dir:1,lag,conga:1,born:g.t,from:g.t,near:false,n:g.echoes})}
    else{g.ghosts.push({path,i:0,dir:1,born:g.t,from:g.segStart,near:false,n:g.echoes});
      if(g.tw.mirror){const m2=Float32Array.from(path);for(let q=0;q<m2.length;q+=2)m2[q]=W-m2[q];g.ghosts.push({path:m2,i:0,dir:1,born:g.t,from:g.segStart,near:false,n:g.echoes+.5,twin:1})}}
    if(g.sq)g.sq=Math.max(0,g.sq-45);""")
rep("""    g.prev=g.orb;g.orb=nextOrb(g,g.orb);g.seg=[];g.segStart=g.t;g.fuseLeft=g.fuse;
  }""","""    g.prev=g.orb;g.orb=nextOrb(g,g.orb);g.seg=[];g.segStart=g.t;g.fuseLeft=g.fuse;
    twistOnOrb(g);
  }""")
rep("""  if(Math.hypot(g.orb.x-p.x,g.orb.y-p.y)<PR+OR){""","""  if(wdist(g,g.orb.x,g.orb.y,p.x,p.y)<PR+OR){""")

# ---------------------------------------------------------------- end / stats
rep("""    if(m==='dark')meta.darkBest=Math.max(meta.darkBest,g.echoes);""","""    if(m==='dark')meta.darkBest=Math.max(meta.darkBest,g.echoes);
    if(MODES[m].tw)(meta.twp||(meta.twp={}))[MODES[m].tw]=1;""")
rep("""const REASON={shark:()=>'Eaten by a shark',""","""const REASON={lurker:()=>'The Lurker got you',spike:()=>'Spiked by a puffer',beam:()=>'Zapped by the eel',geyser:()=>'Caught in an eruption',crush:()=>'Crushed by the reef',shark:()=>'Eaten by a shark',""")
rep("""ghost:g=>`Caught by yourself<br>from ${g.ago.toFixed(1)}s ago`""","""ghost:g=>g.killer&&g.killer.twin?'Caught by your mirror twin':g.killer&&g.killer.conga?`You ran into your own conga line<br>${g.ago.toFixed(1)}s behind you`:`Caught by yourself<br>from ${g.ago.toFixed(1)}s ago`""")

# ---------------------------------------------------------------- menus
rep("""  <button class="pri wide" id="mDaily">Daily #${dayNum}${db?' · best '+db.toLocaleString():''}</button>""",
"""  <button class="pri wide" id="mDaily">Daily #${dayNum}${dailyTw?' · '+TWISTS[dailyTw].n:''}${db?' · best '+db.toLocaleString():''}</button>""")
rep("""   <button class="sec mode" id="mLv">Levels<small>${starsOf(meta)} / ${LEVELS.length*3} stars</small></button>
  </div>""","""   <button class="sec mode" id="mLv">Levels<small>${starsOf(meta)} / ${LEVELS.length*3} stars</small></button>
  </div>
  <button class="sec mode wide twm" id="mTw">Twists<small>${Object.keys(TWISTS).length} strange new ways to play</small></button>""")
rep("""  $('mLv').onclick=showLevels;""","""  $('mLv').onclick=showLevels;$('mTw').onclick=showTwists;""")
rep("""const icoCache={};
function icoOf(kind,type){const key=kind+type;if(!icoCache[key]){const c=document.createElement('canvas');c.width=c.height=80;const k=c.getContext('2d');(kind==='p'?powIcon:hazIcon)(k,type,40,40,30);icoCache[key]=c.toDataURL()}return icoCache[key]}""",
r"""const icoCache={};
function icoOf(kind,type){const key=kind+type;if(!icoCache[key]){const c=document.createElement('canvas');c.width=c.height=80;const k=c.getContext('2d');(kind==='p'?powIcon:kind==='t'?twIcon:hazIcon)(k,type,40,40,30);icoCache[key]=c.toDataURL()}return icoCache[key]}
function twIcon(k,type,x,y,r){
  const T=TWISTS[type];k.fillStyle=T.c;C(k,x,y,r);k.fillStyle='#ffffff40';C(k,x-r*.3,y-r*.35,r*.26);
  const D='#0b2b2e';k.strokeStyle=D;k.fillStyle=D;k.lineWidth=r*.13;k.lineCap='round';k.lineJoin='round';
  const arrow=(x1,y1,a)=>{k.beginPath();k.moveTo(x1,y1);k.lineTo(x1-Math.cos(a-.6)*r*.22,y1-Math.sin(a-.6)*r*.22);k.moveTo(x1,y1);k.lineTo(x1-Math.cos(a+.6)*r*.22,y1-Math.sin(a+.6)*r*.22);k.stroke()};
  if(type==='spin'){for(const o of[0,Math.PI]){k.beginPath();k.arc(x,y,r*.48,o+.3,o+2.5);k.stroke();const e=o+2.5;arrow(x+Math.cos(e)*r*.48,y+Math.sin(e)*r*.48,e+Math.PI/2)}}
  else if(type==='hunted'){drawLurker(k,x-r*.05,y+r*.12,r*.42,0,0)}
  else if(type==='mirror'){k.setLineDash([r*.12,r*.1]);k.lineWidth=r*.07;k.beginPath();k.moveTo(x,y-r*.6);k.lineTo(x,y+r*.6);k.stroke();k.setLineDash([]);ghostShape(k,x-r*.36,y,r*.26,0);k.fill();k.globalAlpha=.55;ghostShape(k,x+r*.36,y,r*.26,0);k.fill();k.globalAlpha=1}
  else if(type==='conga'){[[-.42,.17],[0,.21],[.42,.25]].forEach(([o,s2],i)=>{k.globalAlpha=.45+i*.27;ghostShape(k,x+o*r,y+r*.05,r*s2,0);k.fill()});k.globalAlpha=1}
  else if(type==='squeeze'){k.lineWidth=r*.1;k.strokeRect(x-r*.22,y-r*.22,r*.44,r*.44);for(const a of[0,Math.PI/2,Math.PI,-Math.PI/2]){const c=Math.cos(a),s2=Math.sin(a);k.beginPath();k.moveTo(x+c*r*.72,y+s2*r*.72);k.lineTo(x+c*r*.38,y+s2*r*.38);k.stroke();arrow(x+c*r*.38,y+s2*r*.38,a+Math.PI)}}
  else if(type==='warp'){k.lineWidth=r*.12;k.beginPath();k.ellipse(x-r*.3,y,r*.18,r*.36,0,0,TAU);k.stroke();k.beginPath();k.ellipse(x+r*.3,y,r*.18,r*.36,0,0,TAU);k.stroke();C(k,x,y,r*.08)}
  else if(type==='ice'){for(let a=0;a<3;a++){const q=a*Math.PI/3+Math.PI/6;k.beginPath();k.moveTo(x-Math.cos(q)*r*.55,y-Math.sin(q)*r*.55);k.lineTo(x+Math.cos(q)*r*.55,y+Math.sin(q)*r*.55);k.stroke()}C(k,x,y,r*.12)}
  else if(type==='comet'){k.lineWidth=r*.1;for(const o of[-.22,0,.22]){k.beginPath();k.moveTo(x-r*.6,y+r*.35+o*r);k.lineTo(x-r*.05,y+o*r*.4);k.stroke()}C(k,x+r*.18,y-r*.12,r*.28)}
  else if(type==='catch'){k.fillStyle='#ffd23f';C(k,x+r*.08,y,r*.36);k.fillStyle=D;k.beginPath();k.moveTo(x-r*.22,y);k.lineTo(x-r*.62,y-r*.26);k.lineTo(x-r*.62,y+r*.26);k.closePath();k.fill();C(k,x+r*.2,y-r*.08,r*.07);k.lineWidth=r*.07;for(const o of[-.4,.4]){k.beginPath();k.moveTo(x+r*.56,y+o*r);k.lineTo(x+r*.72,y+o*r*1.1);k.stroke()}}
  else if(type==='barrage'){drawPuffer(k,x,y+r*.04,r*.36,0,1,0)}
  else if(type==='roulette'){k.lineWidth=r*.1;k.beginPath();k.arc(x,y,r*.55,0,TAU);k.stroke();for(let i=0;i<6;i++){const a=i*TAU/6;k.beginPath();k.moveTo(x,y);k.lineTo(x+Math.cos(a)*r*.55,y+Math.sin(a)*r*.55);k.stroke()}C(k,x,y,r*.14);k.beginPath();k.moveTo(x,y-r*.62);k.lineTo(x-r*.13,y-r*.86);k.lineTo(x+r*.13,y-r*.86);k.closePath();k.fill()}
}
function showTwists(){
  const b=meta.bests;
  show(`<div class="card"><h2>Twists</h2><p class="sub">Same game, new rules. Power-ups still show up, and every twist has its own leaderboard.</p><div class="fgg">${Object.keys(TWISTS).map(k=>`<button class="fg twb" data-k="${k}"><img src="${icoOf('t',k)}" alt=""><div><b>${TWISTS[k].n}${b['tw-'+k]?` <span class="bst">best ${b['tw-'+k].toLocaleString()}</span>`:''}</b><small>${TWISTS[k].d}</small></div></button>`).join('')}</div><div class="row"><button class="pri" id="bBack">Back</button></div></div>`,'twists');
  ov.querySelectorAll('.twb').forEach(x=>x.onclick=()=>newGame({m:'tw-'+x.dataset.k}));$('bBack').onclick=showMenu;
}""")
rep("""  show(`<div class="card"><h2>Field guide</h2><p class="sub">In Daily, Endless, Blitz and Lights Out, power-ups and hazards start showing up once you have 2 echoes. Hazards flash a warning before they hit.</p>""",
"""  show(`<div class="card"><h2>Field guide</h2><p class="sub">Power-ups and hazards start showing up once you have 2 echoes in Endless, Blitz and Lights Out. Hazards flash a warning before they hit. Daily and Twist runs get power-ups only, since the twist is the hazard.</p>""")
# levels screen: show the tip of the next level
rep("""<div class="sub" id="lvName">Level ${open+1}: ${LEVELS[open].n}</div>""","""<div class="sub" id="lvName"><b>Level ${open+1}: ${LEVELS[open].n}</b><br>${LEVELS[open].tip||''}</div>""")
# leaderboard twist tab
rep("""const BOARDS=[['daily','Today'],['endless','Endless'],['blitz','Blitz'],['dark','Lights Out']];
function showBoard(tab){
  show(`<div class="card"><h2>Leaderboard</h2><div class="tabs">${BOARDS.map(([k,n])=>`<button data-k="${k}" aria-pressed="${k===tab}">${n}</button>`).join('')}</div><ol class="lb" id="lbList">""",
"""const BOARDS=[['daily','Today'],['endless','Endless'],['blitz','Blitz'],['dark','Lights Out'],['tw','Twists']];
function showBoard(tab,tk){
  tk=tk||meta.lastTw||'spin';const key=tab==='tw'?'tw-'+tk:tab;
  show(`<div class="card"><h2>Leaderboard</h2><div class="tabs">${BOARDS.map(([k,n])=>`<button data-k="${k}" aria-pressed="${k===tab}">${n}</button>`).join('')}</div>${tab==='tw'?`<div class="tabs sm">${Object.keys(TWISTS).map(k=>`<button data-t="${k}" aria-pressed="${k===tk}">${TWISTS[k].n}</button>`).join('')}</div>`:''}<ol class="lb" id="lbList">""")
rep("""  ov.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>showBoard(b.dataset.k));$('bBack').onclick=showMenu;
  const board=MODES[tab].board(),mine=tab==='daily'?meta.dailyBest[todayKey]||0:meta.bests[tab]||0;""",
"""  ov.querySelectorAll('.tabs button[data-k]').forEach(b=>b.onclick=()=>showBoard(b.dataset.k));ov.querySelectorAll('.tabs button[data-t]').forEach(b=>b.onclick=()=>showBoard('tw',b.dataset.t));$('bBack').onclick=showMenu;
  const board=MODES[key].board(),mine=tab==='daily'?meta.dailyBest[todayKey]||0:meta.bests[key]||0;""")
rep(""".fg small{font-size:13px;opacity:.8;line-height:1.3;display:block}""",""".fg small{font-size:13px;opacity:.8;line-height:1.3;display:block}
.twb{text-align:left;width:100%;color:inherit;font:inherit;min-height:66px;cursor:pointer;border:0}
.twb:hover,.twb:focus-visible{background:#ffffff22}
.bst{color:var(--sun);font-size:12.5px;font-weight:700;margin-left:4px}
.twm{margin-bottom:10px}
.tabs.sm{margin-top:-4px}.tabs.sm button{min-height:32px;font-size:12.5px;padding:0 10px}""")

# ---------------------------------------------------------------- drawing
rep("""function drawItems(g,t){""",r"""function drawEls0(g,t){
  for(const b of g.bt){const r=b.r;cx.fillStyle='#bfe9ff10';cx.fillRect(r[0],r[1],r[2],r[3]);cx.save();cx.beginPath();cx.rect(r[0],r[1],r[2],r[3]);cx.clip();
    const ca=Math.cos(b.a),sa=Math.sin(b.a),mx=r[0]+r[2]/2,my=r[1]+r[3]/2,len=Math.abs(ca)*r[2]+Math.abs(sa)*r[3],wid=Math.abs(sa)*r[2]+Math.abs(ca)*r[3],o=(t*130)%70;
    cx.strokeStyle='#bfe9ff';cx.globalAlpha=.32;cx.lineWidth=6;cx.lineCap='round';cx.lineJoin='round';
    for(let s2=-len/2-70;s2<len/2+70;s2+=70)for(const q of[-.25,.25]){const px=mx+ca*(s2+o)-sa*q*wid,py=my+sa*(s2+o)+ca*q*wid;cx.beginPath();cx.moveTo(px-ca*14-sa*16,py-sa*14+ca*16);cx.lineTo(px,py);cx.lineTo(px-ca*14+sa*16,py-sa*14-ca*16);cx.stroke()}
    cx.restore();cx.globalAlpha=1}
  for(const q of g.gt){const r=q.r,cyc=(g.t+q.off)%q.per,soon=cyc>q.per/2-.7&&cyc<q.per/2;
    if(q.open){cx.strokeStyle='#ffd23f';cx.globalAlpha=soon&&Math.sin(t*20)>0?.9:.35;cx.lineWidth=4;cx.setLineDash([12,10]);rr(cx,r[0]+3,r[1]+3,r[2]-6,r[3]-6,10);cx.stroke();cx.setLineDash([]);cx.globalAlpha=1}
    else{cx.fillStyle='#0d2a2c';rr(cx,r[0]+3,r[1]+6,r[2],r[3],12);cx.fill();cx.fillStyle='#2a6f8a';rr(cx,r[0],r[1],r[2],r[3],12);cx.fill();cx.fillStyle='#ffd23f';for(let x=r[0]+22;x<r[0]+r[2]-10;x+=34)cx.fillRect(x,r[1]+8,8,r[3]-16)}}
  for(const m of g.mv){cx.strokeStyle='#1f8a7e55';cx.lineWidth=4;cx.setLineDash([8,12]);cx.strokeRect(m.sw[0]+6,m.sw[1]+6,m.sw[2]-12,m.sw[3]-12);cx.setLineDash([]);drawWalls([m.r]);
    const dir=(g.t*m.s/m.len)%2<1?1:-1,ax=(m.p[1][0]-m.p[0][0])*dir,ay=(m.p[1][1]-m.p[0][1])*dir,l=Math.hypot(ax,ay)||1,cxm=m.r[0]+m.r[2]/2,cym=m.r[1]+m.r[3]/2;
    cx.strokeStyle='#e8fbf7aa';cx.lineWidth=5;cx.lineCap='round';for(const o of[-22,8]){const px=cxm+ax/l*o,py=cym+ay/l*o;cx.beginPath();cx.moveTo(px-ax/l*12-ay/l*12,py-ay/l*12+ax/l*12);cx.lineTo(px,py);cx.lineTo(px-ax/l*12+ay/l*12,py-ay/l*12-ax/l*12);cx.stroke()}}
  for(const v of g.gy){cx.fillStyle='#0b2224';E(cx,v.x,v.y,v.r*.42,v.r*.3);cx.strokeStyle='#5d7a8c';cx.lineWidth=5;cx.beginPath();cx.ellipse(v.x,v.y,v.r*.42,v.r*.3,0,0,TAU);cx.stroke();
    if(v.st===1){cx.strokeStyle='#dff7ff';cx.globalAlpha=.4+.4*(Math.sin(t*18)*.5+.5);cx.lineWidth=4;cx.setLineDash([10,8]);cx.beginPath();cx.arc(v.x,v.y,v.r,0,TAU);cx.stroke();cx.setLineDash([]);cx.globalAlpha=1;
      cx.fillStyle='#dff7ffaa';for(let i=0;i<7;i++){const q=(t*1.4+i/7)%1,a=i*2.4;C(cx,v.x+Math.cos(a)*v.r*.5*(1-q),v.y+Math.sin(a)*v.r*.35-q*40,3+4*q)}}
    else if(v.st===0){cx.fillStyle='#dff7ff55';for(let i=0;i<3;i++){const q=(t*.8+i/3)%1;C(cx,v.x+(i-1)*12,v.y-q*26,2+3*q)}}}
  if(g.po)for(const q of g.po)for(const e of[q.a,q.b]){const fl=g.t-(q.fl||-9)<.4;cx.fillStyle=q.c+'2a';C(cx,e.x,e.y,38+(fl?10:0));cx.strokeStyle=q.c;cx.lineWidth=6;cx.lineCap='round';for(let i=0;i<3;i++){const a=t*3+i*TAU/3;cx.beginPath();cx.arc(e.x,e.y,30,a,a+1.4);cx.stroke()}cx.fillStyle=q.c;for(let i=0;i<5;i++){const a=-t*2+i*TAU/5,rr2=8+((t*20+i*7)%14);C(cx,e.x+Math.cos(a)*rr2,e.y+Math.sin(a)*rr2,2.5)}}
  for(const b of g.bp){const h=Math.max(0,1-(g.t-b.hit)*5),r=b.r*(1+h*.12);cx.fillStyle='#0d2a2c';C(cx,b.x+2,b.y+6,r);cx.fillStyle='#ff7fa8';C(cx,b.x,b.y,r);cx.fillStyle='#ffb3cb';C(cx,b.x,b.y,r*.62);cx.fillStyle=h>0?'#fff':'#ff7fa8';C(cx,b.x,b.y,r*.3);cx.strokeStyle='#ffe0ea';cx.lineWidth=3;cx.beginPath();cx.arc(b.x,b.y,r*.82,-2.4,-1.2);cx.stroke()}
  if(g.tw.wrap){cx.strokeStyle='#b388ff55';cx.lineWidth=6;cx.setLineDash([18,14]);cx.lineDashOffset=-t*30;cx.strokeRect(3,3,W-6,W-6);cx.setLineDash([]);cx.lineDashOffset=0}
}
function drawEls1(g,t){
  for(const v of g.gy)if(v.st===2){const ph=((g.t+v.off)/v.per)%1,f=(ph-.82)/.18;cx.globalAlpha=.85-f*.4;cx.fillStyle='#dff7ff';C(cx,v.x,v.y,v.r*(.9+Math.sin(t*30)*.04));cx.fillStyle='#7fd8ff';C(cx,v.x,v.y,v.r*.55);cx.globalAlpha=1}
  for(const b of g.bm){cx.lineCap='round';for(let i=0;i<b.arms;i++){const a=b.a+i*TAU/b.arms,ex=b.x+Math.cos(a)*b.len,ey=b.y+Math.sin(a)*b.len;
      cx.strokeStyle='#5ff2ff33';cx.lineWidth=26;cx.beginPath();cx.moveTo(b.x,b.y);cx.lineTo(ex,ey);cx.stroke();
      cx.strokeStyle='#bff9ff';cx.lineWidth=7;cx.beginPath();cx.moveTo(b.x,b.y);for(let s2=30;s2<=b.len;s2+=30){const j=(s2%60?1:-1)*5*Math.sin(t*25+s2);cx.lineTo(b.x+Math.cos(a)*s2-Math.sin(a)*j,b.y+Math.sin(a)*s2+Math.cos(a)*j)}cx.stroke();
      cx.fillStyle='#fff';C(cx,ex,ey,7)}
    cx.fillStyle='#16384f';C(cx,b.x,b.y,30);cx.fillStyle='#2b6a8f';C(cx,b.x,b.y,22);eyes(cx,b.x,b.y,0,0,22,.36,.3,'#5ff2ff','#0b1a2a')}
  for(const z of g.sp){cx.fillStyle='#c98f1f';for(let i=0;i<8;i++){const a=i/8*TAU+t*8;cx.beginPath();cx.moveTo(z.x+Math.cos(a-.4)*6,z.y+Math.sin(a-.4)*6);cx.lineTo(z.x+Math.cos(a)*13,z.y+Math.sin(a)*13);cx.lineTo(z.x+Math.cos(a+.4)*6,z.y+Math.sin(a+.4)*6);cx.fill()}cx.fillStyle='#ffcf5a';C(cx,z.x,z.y,7)}
  for(const f of g.pf){const q=pufPos(f),a=Math.atan2(g.p.y-q[1],g.p.x-q[0]);drawPuffer(cx,q[0],q[1],20,f.inf,Math.cos(a),Math.sin(a))}
  const k=g.lk;if(k){if(k.w>0){const bl=.4+.6*(Math.sin(t*16)*.5+.5);cx.globalAlpha=.35*bl;drawLurker(cx,k.x,k.y,30,k.a,t);cx.globalAlpha=bl;cx.fillStyle='#ff5a4e';cx.font='60px "Lilita One",sans-serif';cx.textAlign='center';cx.fillText('!',k.x,k.y-40);cx.globalAlpha=1}
    else{if(k.stun>0)cx.globalAlpha=.65;drawLurker(cx,k.x,k.y,30,k.a,t);cx.globalAlpha=1;if(k.stun>0){cx.fillStyle='#ffe066';for(let i=0;i<3;i++){const a=t*6+i*TAU/3;C(cx,k.x+Math.cos(a)*34,k.y-40+Math.sin(a)*9,5)}}}}
  if(g.sq>.5){const m=g.sq;cx.fillStyle='#021416e0';cx.fillRect(0,0,W,m);cx.fillRect(0,W-m,W,m);cx.fillRect(0,m,m,W-2*m);cx.fillRect(W-m,m,m,W-2*m);
    cx.strokeStyle='#ff8f7a';cx.lineWidth=6;cx.globalAlpha=.7+.3*Math.sin(t*6);rr(cx,m,m,W-2*m,W-2*m,12);cx.stroke();cx.globalAlpha=1}
}
function drawBanner(g){const b=g.banner;if(!b)return;const e=g.t-b.t;if(e>b.dur)return;const a=Math.max(0,Math.min(1,e*5,(b.dur-e)*2.5));
  cx.globalAlpha=a;cx.textAlign='center';cx.font=(46*hk|0)+'px "Lilita One",sans-serif';const tw0=cx.measureText(b.n).width;
  cx.font=(23*hk|0)+'px "Nunito",sans-serif';const words=b.d.split(' '),lines=[];let cur='';for(const w2 of words){const t2=cur?cur+' '+w2:w2;if(cx.measureText(t2).width>720&&cur){lines.push(cur);cur=w2}else cur=t2}if(cur)lines.push(cur);
  const wd=Math.min(900,Math.max(tw0,...lines.map(l=>cx.measureText(l).width))+80),h=(70+lines.length*30)*hk,y0=200;
  cx.fillStyle='#03191ad9';rr(cx,500-wd/2,y0,wd,h,22);cx.fill();
  cx.fillStyle='#ffd23f';cx.font=(46*hk|0)+'px "Lilita One",sans-serif';cx.fillText(b.n,500,y0+52*hk);
  cx.fillStyle='#e8fbf7';cx.font=(23*hk|0)+'px "Nunito",sans-serif';lines.forEach((l,i)=>cx.fillText(l,500,y0+(88+i*30)*hk));cx.globalAlpha=1}
function drawItems(g,t){""")
rep("""cx.fillText(P.n,it.x,it.y+bob+46)}}""","""vtext(P.n,it.x,it.y+bob+46)}}""")
rep("""  cx.setTransform(scale,0,0,scale,sx*scale,sy*scale);
  drawBg();""","""  const base=()=>cx.setTransform(scale,0,0,scale,sx*scale,sy*scale);
  const applyView=()=>{base();const V=game&&game.view;if(!vIdent(V)){cx.translate(500,500);cx.rotate(V.a);cx.scale(V.sx,1);cx.translate(-500,-500)}};
  base();if(game&&!vIdent(game.view)){cx.fillStyle='#04201f';cx.fillRect(0,0,W,W)}applyView();
  drawBg();""")
rep("""    drawWalls(g.walls);
    drawHazards(g,t,0);""","""    drawEls0(g,t);
    drawWalls(g.walls);
    drawHazards(g,t,0);""")
rep("""    cx.fillStyle='#fff6c9';C(cx,g.orb.x-6,g.orb.y-7,OR*.35);""","""    cx.fillStyle='#fff6c9';C(cx,g.orb.x-6,g.orb.y-7,OR*.35);
    if(g.tw.catch){const o=g.orb,va=Math.atan2(o.vy||0,o.vx||1),wg=Math.sin(t*22)*.35;cx.fillStyle='#e0a62a';for(const s2 of[-1,1]){const a=va+Math.PI+s2*(.55+wg);cx.beginPath();cx.moveTo(o.x+Math.cos(va+Math.PI)*OR*.7,o.y+Math.sin(va+Math.PI)*OR*.7);cx.lineTo(o.x+Math.cos(a)*OR*1.6,o.y+Math.sin(a)*OR*1.6);cx.lineTo(o.x+Math.cos(va+Math.PI)*OR*1.1,o.y+Math.sin(va+Math.PI)*OR*1.1);cx.closePath();cx.fill()}
      const la=Math.atan2(g.p.y-o.y,g.p.x-o.x);cx.fillStyle='#fff';C(cx,o.x-7,o.y-4,6);C(cx,o.x+7,o.y-4,6);cx.fillStyle='#14202a';C(cx,o.x-7+Math.cos(la)*2.5,o.y-4+Math.sin(la)*2.5,3);C(cx,o.x+7+Math.cos(la)*2.5,o.y-4+Math.sin(la)*2.5,3)}""")
rep("""      drawGhost(P.gx,P.gy,P.fx,P.fy,a,t+gh.n,tr,gcol,on(g,'shrink')?.55:1,feast?'#ffffff':null);""","""      for(const[ox,oy]of wofs(g,P.gx,P.gy,GR+6)){const tr2=ox||oy?[]:tr;drawGhost(P.gx+ox,P.gy+oy,P.fx,P.fy,a,t+gh.n,tr2,gcol||(gh.twin?'#d9c8ff':gh.conga?'#ffd9b0':null),on(g,'shrink')?.55:1,feast?'#ffffff':null)}""")
rep("""    drawItems(g,t);drawHazards(g,t,1);""","""    drawItems(g,t);drawHazards(g,t,1);drawEls1(g,t);""")
rep("""      ch.d(cx,p.x,p.y,PR,p.fx,p.fy,t);cx.globalAlpha=1;""","""      for(const[ox,oy]of wofs(g,p.x,p.y,PR+6))ch.d(cx,p.x+ox,p.y+oy,PR,p.fx,p.fy,t);cx.globalAlpha=1;""")
rep("""      if(g.echoes===0)cx.fillText('grab the orb',g.orb.x,g.orb.y-OR-24);""","""      if(g.echoes===0)vtext('grab the orb',g.orb.x,g.orb.y-OR-24);""")
rep("""    /* hud */""","""    base();
    /* hud */""")
rep("""      cx.textAlign='right';cx.globalAlpha=.6;cx.fillText(MODES[g.cfg.m].n,W-28,g.combo>1?96*hk:52*hk);cx.globalAlpha=1}""","""      cx.textAlign='right';cx.globalAlpha=.6;cx.fillText(MODES[g.cfg.m].n+(g.rl?' · '+TWISTS[g.rl].n:g.cfg.m==='daily'&&dailyTw?' · '+TWISTS[dailyTw].n:''),W-28,g.combo>1?96*hk:52*hk);cx.globalAlpha=1}""")
rep("""    if(g.timeLeft){const s=Math.ceil(g.timeLeft);""","""    if(!g.dead)drawBanner(g);
    if(g.timeLeft){const s=Math.ceil(g.timeLeft);""")
rep("""  for(let i=parts.length-1;i>=0;i--){const q=parts[i];""","""  applyView();
  for(let i=parts.length-1;i>=0;i--){const q=parts[i];""")
rep("""  cx.textAlign='center';cx.font='28px "Lilita One",sans-serif';
  for(let i=floats.length-1;i>=0;i--){const f=floats[i];f.y-=dt*50;f.life-=dt*1.3;if(f.life<=0){floats.splice(i,1);continue}cx.globalAlpha=Math.min(1,f.life*1.5);cx.fillStyle=f.c;cx.fillText(f.t,f.x,f.y)}""",
"""  base();cx.textAlign='center';cx.font='28px "Lilita One",sans-serif';
  for(let i=floats.length-1;i>=0;i--){const f=floats[i];f.y-=dt*50;f.life-=dt*1.3;if(f.life<=0){floats.splice(i,1);continue}cx.globalAlpha=Math.min(1,f.life*1.5);cx.fillStyle=f.c;const q=vp(f.x,f.y);cx.fillText(f.t,q[0],q[1])}""")

open(P,'w').write(s)
print('ok',len(s))
