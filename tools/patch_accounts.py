#!/usr/bin/env python3
"""Optional accounts on the web build: Supabase Auth (Google), cloud save, account-owned leaderboard entries."""
import sys
P='/home/claude/echoes-repo/index.html'
s=open(P).read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit(f'expected {count} got {n}: {old[:90]!r}')
    s=s.replace(old,new)

# save() also schedules a cloud sync (syncSoon is hoisted; ACC is a var so it is safely undefined this early)
rep("""const save=()=>store.set('meta2',meta);save();""","""const save=()=>{store.set('meta2',meta);syncSoon()};save();""")

# header chip
rep("""<button id="mute" aria-label="Toggle sound">Sound on</button></div>""","""<button id="acct" hidden>Sign in</button><button id="mute" aria-label="Toggle sound">Sound on</button></div>""")
rep("""#mute{min-height:44px;min-width:44px;padding:0 12px;background:#ffffff1a;font-size:14px}""","""#mute,#acct{min-height:44px;min-width:44px;padding:0 12px;background:#ffffff1a;font-size:14px}
#acct{max-width:150px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.gbtn{display:inline-flex;align-items:center;justify-content:center;gap:12px;background:#fff;color:#1f1f1f;border:0;border-radius:999px;min-height:52px;padding:0 26px;font:800 17px Nunito,system-ui,sans-serif;cursor:pointer;box-shadow:0 4px 0 #0003;margin:8px 0}
.gbtn:hover{background:#f2f2f2}.gbtn svg{width:22px;height:22px}
.danger{color:#ff9a8f}""")

rep("""header{width:100%;max-width:820px;display:flex;align-items:center;gap:12px;padding:10px 16px 8px;flex-wrap:wrap}""","""header{width:100%;max-width:820px;display:flex;align-items:center;gap:12px;padding:10px 16px 8px;flex-wrap:wrap;position:relative;z-index:6}""")
rep("""#ov{position:fixed;inset:0;z-index:5;display:grid;place-items:center;padding:16px;""","""#ov{position:fixed;inset:0;z-index:5;display:grid;place-items:center;padding:72px 16px 16px;""")
# signed-in leaderboard submission
rep("""async function lbSubmit(board,score){const r=await timed(""","""async function lbSubmit(board,score){
  if(ACC&&await authOK()){const r=await timed(fetch(`${LB.url}/rest/v1/rpc/submit_score_auth`,{method:'POST',headers:authH({'Content-Type':'application/json'}),body:JSON.stringify({p_board:board,p_name:meta.name,p_score:Math.floor(score),p_ch:meta.ch})}));if(!r.ok)throw new Error(r.status);return}
  const r=await timed(""")

# the account module, right after the leaderboard helpers
rep("""const BAD=['fuck',""",r"""/* ---------- accounts (web build only): Supabase Auth with Google, cloud save ---------- */
const AUTH_ON=PLATFORM==='web'&&online();
var ACC=AUTH_ON?store.get('auth',null):null,SYNC={t:0,busy:false,last:0,err:'',dirty:false},authNote='';
function claims(t){try{return JSON.parse(decodeURIComponent(escape(atob(t.split('.')[1].replace(/-/g,'+').replace(/_/g,'/')))))}catch(e){return{}}}
function authH(extra){return Object.assign({apikey:LB.key,Authorization:'Bearer '+ACC.at},extra||{})}
function setAuth(j){const c=claims(j.access_token),u=j.user||{};ACC={at:j.access_token,rt:j.refresh_token,exp:Date.now()+((+j.expires_in||3600)-60)*1000,uid:u.id||c.sub,email:u.email||c.email||(ACC&&ACC.email)||''};store.set('auth',ACC)}
function dropAuth(){ACC=null;store.set('auth',null);try{hdr()}catch(e){}}
async function authOK(){if(!ACC)return false;if(Date.now()<ACC.exp)return true;
  try{const r=await timed(fetch(`${LB.url}/auth/v1/token?grant_type=refresh_token`,{method:'POST',headers:{apikey:LB.key,'Content-Type':'application/json'},body:JSON.stringify({refresh_token:ACC.rt})}));
    if(r.status===400||r.status===401||r.status===403){dropAuth();authNote='You were signed out. Sign in again to keep syncing.';return false}
    if(!r.ok)return false;setAuth(await r.json());return true}catch(e){return false}}
function authReturn(){try{const u=new URL(PUBLIC_URL);if(u.origin===location.origin)return PUBLIC_URL}catch(e){}return location.href.split('#')[0].split('?')[0]}
function signInGoogle(){location.href=`${LB.url}/auth/v1/authorize?provider=google&redirect_to=${encodeURIComponent(authReturn())}`}
async function rpcAuth(fn,body){if(!await authOK())throw new Error('signed out');const r=await timed(fetch(`${LB.url}/rest/v1/rpc/${fn}`,{method:'POST',headers:authH({'Content-Type':'application/json'}),body:JSON.stringify(body||{})}));if(!r.ok)throw new Error(r.status);return r.status===204?null:r.json().catch(()=>null)}
const MAXK=['total','runs','bestRun','bestGrazes','darkBest','bestStreak','lv2'];
function mergeMeta(a,b){
  const m=JSON.parse(JSON.stringify(a));if(!b||typeof b!=='object')return m;
  for(const k of MAXK)m[k]=Math.max(+a[k]||0,+b[k]||0);
  for(const k of['bests','dailyBest','levels']){m[k]=Object.assign({},a[k]);for(const i in b[k]||{})m[k][i]=Math.max(+m[k][i]||0,+b[k][i]||0)}
  m.twp=Object.assign({},b.twp||{},a.twp||{});
  if((b.lastDay||'')>(a.lastDay||'')){m.lastDay=b.lastDay;m.streak=+b.streak||0}else if(b.lastDay===a.lastDay)m.streak=Math.max(+a.streak||0,+b.streak||0);
  if(b.name&&nameOk(b.name)&&(+b.nameAt||0)>=(+a.nameAt||0)){m.name=b.name;m.nameAt=+b.nameAt||0}
  if(!a.ch&&b.ch>0)m.ch=b.ch;
  if(!m.lastTw&&b.lastTw)m.lastTw=b.lastTw;
  if(b.plays&&a.plays&&b.plays.day===a.plays.day)m.plays={day:a.plays.day,left:Math.min(+a.plays.left,+b.plays.left)};
  else if(b.plays&&(!a.plays||b.plays.day>a.plays.day))m.plays=b.plays;
  return m}
function cloudData(){const d=Object.assign({},meta);delete d.pid;return d}
async function syncNow(){
  if(!ACC||SYNC.busy)return;SYNC.busy=true;
  try{
    if(!await authOK())throw new Error('signed out');
    const r=await timed(fetch(`${LB.url}/rest/v1/saves?select=data&user_id=eq.${ACC.uid}`,{headers:authH()}));if(!r.ok)throw new Error(r.status);
    const rows=await r.json(),m=mergeMeta(meta,rows[0]&&rows[0].data);
    for(const k in m)if(k!=='pid')meta[k]=m[k];
    if(!CHARS[meta.ch]||!CHARS[meta.ch].ok(meta))meta.ch=0;
    store.set('meta2',meta);SYNC.dirty=false;
    const w=await timed(fetch(`${LB.url}/rest/v1/saves`,{method:'POST',headers:authH({'Content-Type':'application/json',Prefer:'resolution=merge-duplicates,return=minimal'}),body:JSON.stringify({user_id:ACC.uid,data:cloudData(),updated_at:new Date().toISOString()})}));
    if(!w.ok)throw new Error(w.status);
    SYNC.last=Date.now();SYNC.err='';
  }catch(e){SYNC.err=String(e&&e.message||e);SYNC.dirty=true}
  finally{SYNC.busy=false;try{hdr();if($('syncSt'))$('syncSt').textContent=syncText()}catch(e){}}
}
function syncSoon(){if(!ACC)return;SYNC.dirty=true;clearTimeout(SYNC.t);SYNC.t=setTimeout(syncNow,4000)}
function syncText(){if(SYNC.busy)return'Syncing…';if(SYNC.err&&SYNC.err!=='signed out')return'Couldn\u2019t sync just now. It will retry after your next run.';if(!SYNC.last)return'Not synced yet';const s=Math.round((Date.now()-SYNC.last)/1000);return'Progress synced '+(s<60?'just now':s<3600?Math.round(s/60)+' min ago':'earlier')}
document.addEventListener('visibilitychange',()=>{if(document.hidden&&ACC&&SYNC.dirty&&Date.now()<ACC.exp){try{fetch(`${LB.url}/rest/v1/saves`,{method:'POST',keepalive:true,headers:authH({'Content-Type':'application/json',Prefer:'resolution=merge-duplicates,return=minimal'}),body:JSON.stringify({user_id:ACC.uid,data:cloudData(),updated_at:new Date().toISOString()})});SYNC.dirty=false}catch(e){}}});
/* coming back from Google: Supabase puts the session in the URL fragment */
if(AUTH_ON&&/(access_token|error_description)=/.test(location.hash)){
  const q=new URLSearchParams(location.hash.slice(1));
  if(q.get('access_token')&&q.get('refresh_token')){setAuth({access_token:q.get('access_token'),refresh_token:q.get('refresh_token'),expires_in:q.get('expires_in')});authNote='new'}
  else authNote='Sign-in didn\u2019t finish: '+(q.get('error_description')||'unknown error').replace(/\+/g,' ');
  try{history.replaceState(null,'',location.pathname+location.search)}catch(e){}
}
async function afterSignIn(){
  try{await rpcAuth('claim_scores',{p_old:meta.pid})}catch(e){}
  await syncNow();
  if(meta.name)try{await rpcAuth('set_my_name',{p_name:meta.name})}catch(e){}
}
const GLOGO='<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.6 5.4 2.7 13.3l7.9 6.1C12.5 13.6 17.8 9.5 24 9.5z"/><path fill="#4285F4" d="M46.1 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.4c-.5 2.9-2.2 5.3-4.6 6.9l7.4 5.7c4.3-4 6.9-9.9 6.9-17.1z"/><path fill="#FBBC05" d="M10.5 28.6c-.5-1.4-.8-3-.8-4.6s.3-3.2.8-4.6l-7.9-6.1C1 16.6 0 20.2 0 24s1 7.4 2.7 10.7l7.8-6.1z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.4-5.7c-2.1 1.4-4.8 2.3-8.5 2.3-6.2 0-11.5-4.1-13.4-9.8l-7.8 6.1C6.6 42.6 14.6 48 24 48z"/></svg>';
function showAccount(back){
  back=typeof back==='function'?back:showMenu;
  if(!ACC){
    show(`<div class="card"><h2>Save your progress</h2><p>Sign in to keep your characters, stars, streak and best scores on every device, and to keep your name on the global leaderboard.</p>
    <button class="gbtn" id="bG">${GLOGO}Continue with Google</button>
    <p class="sub">Optional. We store your email address and your game progress, nothing else. <button class="lnk" id="bPriv" type="button">Privacy</button></p>
    <div class="note" id="aNote">${authNote&&authNote!=='new'?esc(authNote):''}</div>
    <div class="row"><button class="out" id="bBack">Back</button></div></div>`,'account');
    $('bG').onclick=()=>{$('bG').disabled=true;$('aNote').textContent='Opening Google…';signInGoogle()};
  }else{
    show(`<div class="card"><h2>Your account</h2><p class="sub">Signed in as <b>${esc(ACC.email||'your Google account')}</b></p>
    <div class="sub" style="margin-top:10px">Leaderboard name</div>
    <form class="namebox" id="nf"><input id="nm" maxlength="16" value="${esc(meta.name)}" placeholder="Your name" autocomplete="nickname" aria-label="Leaderboard name"><button class="sec" type="submit">Save</button></form>
    <div class="note" id="nmNote"></div>
    <div class="sub" id="syncSt">${syncText()}</div>
    <div class="row"><button class="sec" id="bSync">Sync now</button><button class="out" id="bOut">Sign out</button></div>
    <div class="row"><button class="lnk danger" id="bDel" type="button">Delete account</button> · <button class="lnk" id="bPriv" type="button">Privacy</button></div>
    <div class="row"><button class="pri" id="bBack">Back</button></div></div>`,'account');
    $('nf').onsubmit=e=>{e.preventDefault();const v=$('nm').value.trim();if(!nameOk(v)){$('nmNote').textContent='2 to 16 letters, numbers, spaces, _ . or -';return}
      meta.name=v;meta.nameAt=Date.now();save();hdr();$('nmNote').textContent='Saving…';rpcAuth('set_my_name',{p_name:v}).then(()=>{$('nmNote').textContent='Saved. Your leaderboard entries use the new name.'},()=>{$('nmNote').textContent='Saved here. It will show on the board after your next run.'})};
    $('bSync').onclick=()=>{$('syncSt').textContent='Syncing…';syncNow()};
    $('bOut').onclick=async()=>{$('bOut').disabled=true;if(SYNC.dirty)await syncNow();const a=ACC;dropAuth();if(a)fetch(`${LB.url}/auth/v1/logout`,{method:'POST',headers:{apikey:LB.key,Authorization:'Bearer '+a.at}}).catch(()=>{});authNote='';showAccount(back)};
    let armed=false;$('bDel').onclick=async()=>{
      if(!armed){armed=true;$('bDel').textContent='Tap again to delete your account, cloud save and leaderboard entries for good';return}
      $('bDel').disabled=true;$('nmNote').textContent='Deleting…';
      try{await rpcAuth('delete_my_account');dropAuth();authNote='Your account was deleted. Progress on this device is still here.';showAccount(back)}catch(e){$('nmNote').textContent='Couldn\u2019t delete right now. Try again in a moment.';$('bDel').disabled=false}};
  }
  $('bPriv').onclick=()=>showPrivacy(()=>showAccount(back));$('bBack').onclick=back;
}
const BAD=['fuck',""")

# header chip state + click
rep("""function hdr(){$('hStars').textContent=starsOf(meta);""","""function hdr(){const ab=$('acct');if(ab){ab.hidden=!AUTH_ON;ab.textContent=ACC?(meta.name||'Account'):'Sign in';ab.title=ACC?'Account: '+(ACC.email||''):'Sign in to save your progress'}$('hStars').textContent=starsOf(meta);""")
rep("""$('mute').onclick=()=>{""","""$('acct').onclick=()=>{if(mode==='play')return;showAccount(view==='over'?showOver:showMenu)};
$('mute').onclick=()=>{""")

# menu: a gentle prompt under the modes while signed out
rep("""  <button class="sec mode wide twm" id="mTw">Twists<small>${Object.keys(TWISTS).length} strange new ways to play</small></button>""",
"""  <button class="sec mode wide twm" id="mTw">Twists<small>${Object.keys(TWISTS).length} strange new ways to play</small></button>
  ${AUTH_ON&&!ACC?'<div class="sub"><button class="lnk" id="mAcc" type="button">Sign in</button> to save your progress on every device</div>':''}""")
rep("""$('mLv').onclick=showLevels;$('mTw').onclick=showTwists;""","""$('mLv').onclick=showLevels;$('mTw').onclick=showTwists;if($('mAcc'))$('mAcc').onclick=()=>showAccount(showMenu);""")

# game over: nudge after a few runs
rep("""  <div class="note" id="cp"></div></div>`,'over');""","""  ${AUTH_ON&&!ACC&&meta.runs>=3?'<div class="sub" style="margin-top:6px"><button class="lnk" id="bAcc" type="button">Sign in</button> to keep this progress on every device</div>':''}
  <div class="note" id="cp"></div></div>`,'over');
  if($('bAcc'))$('bAcc').onclick=()=>showAccount(showOver);""")

# privacy screen
rep("""  show(`<div class="card" style="text-align:left"><h2 style="text-align:center">Privacy &amp; terms</h2>
  <p><b>Your data.</b> ${save}</p>${lb}""","""  const ac=AUTH_ON?'<p><b>Accounts.</b> Signing in is optional. If you sign in with Google, Google shares your email address and account ID with our database host Supabase, and your game progress is stored with your account so it syncs across devices. You can delete your account, cloud save and leaderboard entries at any time from the account screen.</p>':'';
  show(`<div class="card" style="text-align:left"><h2 style="text-align:center">Privacy &amp; terms</h2>
  <p><b>Your data.</b> ${save}</p>${ac}${lb}""")

# boot: finish a sign-in, or refresh the cloud save
rep("""resize();setMute();""","""resize();setMute();
if(ACC){(authNote==='new'?afterSignIn():syncNow()).then(()=>{try{hdr();if(mode==='menu'&&view==='menu')showMenu()}catch(e){}if(authNote==='new'){authNote='';if(mode==='menu')showAccount(showMenu)}})}
else if(authNote&&AUTH_ON){setTimeout(()=>{if(mode==='menu')showAccount(showMenu)},300)}""")

open(P,'w').write(s)
print('ok',len(s))
