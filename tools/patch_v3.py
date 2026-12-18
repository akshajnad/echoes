"""One-time patch: shared ad layer (AdSense / CrazyGames / Poki), gameplay events, daily play limit."""
import sys
path = sys.argv[1]
s = open(path).read()

def rep(a, b, count=1):
    global s
    n = s.count(a)
    assert n == count, (a[:80], n)
    s = s.replace(a, b)

# platform + plays config
rep("const ADS={client:'',",
    "const PLATFORM='web';                                  /* 'web' (own site, AdSense) | 'crazygames' | 'poki' — set by tools/build.py */\n"
    "const PLAYS={free:15,perAd:5};                         /* own site only: free plays per day, plays per rewarded ad */\n"
    "const ADS={client:'',")

# ad layer
rep("const adOn=/^ca-pub-\\d{10,20}$/.test(ADS.client);",
    "const adOn=PLATFORM==='web'&&/^ca-pub-\\d{10,20}$/.test(ADS.client);")
rep("/* interstitial between runs: never in the first runs of a session, then every few runs with a minimum gap */\nfunction maybeAd(next){\n",
    "/* portal SDKs */\n"
    "const SDK={cg:null,poki:false,gp:false,adblock:false};\n"
    "function portalInit(){\n"
    "  if(PLATFORM==='crazygames'&&window.CrazyGames&&window.CrazyGames.SDK){window.CrazyGames.SDK.init().then(()=>{SDK.cg=window.CrazyGames.SDK;try{SDK.cg.game.loadingStop()}catch(e){}try{SDK.cg.ad.hasAdblock().then(b=>{SDK.adblock=!!b}).catch(()=>{})}catch(e){}}).catch(()=>{})}\n"
    "  if(PLATFORM==='poki'&&window.PokiSDK){window.PokiSDK.init().then(()=>{SDK.poki=true}).catch(()=>{SDK.poki=false,SDK.adblock=true}).finally(()=>{try{window.PokiSDK.gameLoadingFinished()}catch(e){}})}\n"
    "}\n"
    "function gp(on){if(SDK.gp===on)return;SDK.gp=on;try{if(SDK.cg)on?SDK.cg.game.gameplayStart():SDK.cg.game.gameplayStop();if(SDK.poki)on?window.PokiSDK.gameplayStart():window.PokiSDK.gameplayStop()}catch(e){}}\n"
    "/* rewarded ad on any platform: calls exactly one of grant/fail. Web needs ready AdSense. */\n"
    "function rewardAd(grant,fail){\n"
    "  if(adBusy)return;adBusy=true;let d=false;const end=ok=>{if(d)return;d=true;adBusy=false;adMuted=false;ok?grant():fail()};\n"
    "  if(SDK.cg){SDK.cg.ad.requestAd('rewarded',{adStarted(){adMuted=true},adFinished:()=>end(true),adError:()=>end(false)});return}\n"
    "  if(SDK.poki){adMuted=true;window.PokiSDK.rewardedBreak({size:'small'}).then(ok=>end(!!ok)).catch(()=>end(false));return}\n"
    "  if(adOn&&adReady){let offered=false;setTimeout(()=>{if(!offered)end(false)},3000);\n"
    "    adBreak({type:'reward',name:'reward',beforeAd(){adMuted=true},afterAd(){adMuted=false},beforeReward(show){offered=true;show()},adViewed:()=>end(true),adDismissed:()=>end(false),adBreakDone(){if(!offered)end(false)}});return}\n"
    "  end(false)\n"
    "}\n"
    "const rewardOK=()=>!!(SDK.cg||SDK.poki||(adOn&&adReady))&&!SDK.adblock;\n"
    "/* interstitial between runs. Portals pace ads themselves; on the own site: never in the first runs of a session, then every few runs with a minimum gap */\n"
    "function maybeAd(next){\n"
    "  if(adBusy)return;\n"
    "  if(SDK.cg){adBusy=true;let d=false;const fin=()=>{if(d)return;d=true;adBusy=false;adMuted=false;next()};SDK.cg.ad.requestAd('midgame',{adStarted(){adMuted=true},adFinished:fin,adError:fin});return}\n"
    "  if(SDK.poki){adBusy=true;window.PokiSDK.commercialBreak(()=>{adMuted=true}).then(()=>{adBusy=false;adMuted=false;next()}).catch(()=>{adBusy=false;adMuted=false;next()});return}\n")
rep("adConfig({preloadAdBreaks:'on',sound:muted?'off':'on',onReady:()=>{adReady=true}})}",
    "adConfig({preloadAdBreaks:'on',sound:muted?'off':'on',onReady:()=>{adReady=true;try{hdr()}catch(e){}}})}")

# daily plays (own site, only while rewarded ads can actually serve)
rep("function newGame(cfg){\n  audio();lastCfg=cfg;",
    "const playsOn=()=>PLATFORM==='web'&&adOn&&adReady;\n"
    "function plays(){const k=keyOf(new Date());if(!meta.plays||meta.plays.day!==k)meta.plays={day:k,left:PLAYS.free};return meta.plays}\n"
    "function showOutOfPlays(cfg){\n"
    "  mode='menu';game=null;cv.classList.remove('hide');gp(false);\n"
    "  const t=new Date(),m=new Date(t.getFullYear(),t.getMonth(),t.getDate()+1),mins=Math.ceil((m-t)/6e4),left=Math.floor(mins/60)+'h '+(mins%60)+'m';\n"
    "  show(`<div class=\"card\"><h2>Out of plays for today</h2><p>You get ${PLAYS.free} free plays a day. They refill at midnight, in ${left}.</p>\n"
    "  <div class=\"row\"><button class=\"pri\" id=\"bMore\">\\u{1F3AC} Watch an ad for +${PLAYS.perAd} plays</button><button class=\"out\" id=\"bBack\">Back to menu</button></div><div class=\"note\" id=\"cp\"></div></div>`,'nop');\n"
    "  $('bBack').onclick=showMenu;\n"
    "  $('bMore').onclick=()=>{$('bMore').disabled=true;$('cp').textContent='Loading ad…';\n"
    "    const give=msg=>{plays().left+=PLAYS.perAd;save();hdr();$('cp').textContent=msg;const b=$('bMore');b.disabled=false;b.className='pri';b.textContent='Play';b.onclick=()=>newGame(cfg)};\n"
    "    rewardAd(()=>give(`+${PLAYS.perAd} plays added`),()=>give(`No ad available right now, so here are ${PLAYS.perAd} plays on us`))};\n"
    "}\n"
    "function newGame(cfg){\n"
    "  if(playsOn()){const P=plays();if(P.left<=0){showOutOfPlays(cfg);return}P.left--;save();hdr()}\n"
    "  audio();lastCfg=cfg;")
rep("  mode='play';paused=false;ov.hidden=true;cv.classList.toggle('hide',ptr.type==='mouse');",
    "  mode='play';paused=false;ov.hidden=true;cv.classList.toggle('hide',ptr.type==='mouse');gp(true);")

# gameplay events on end / pause / resume / menu
rep("function end(reason){\n  const g=game;g.dead=true;g.reason=reason;",
    "function end(reason){\n  const g=game;g.dead=true;g.reason=reason;gp(false);")
rep("function pause(){if(mode==='play'&&game&&!game.dead&&!paused){paused=true;",
    "function pause(){if(mode==='play'&&game&&!game.dead&&!paused){paused=true;gp(false);")
rep("function resume(){paused=false;ov.hidden=true}",
    "function resume(){paused=false;ov.hidden=true;gp(true)}")

# header: plays counter
rep("<span>Stars <b id=\"hStars\">0</b></span>",
    "<span id=\"hPlays\" hidden>Plays <b id=\"hPlaysN\">0</b></span><span>Stars <b id=\"hStars\">0</b></span>")
rep("function hdr(){$('hStars').textContent=starsOf(meta);$('hStreak').textContent=meta.streak}",
    "function hdr(){$('hStars').textContent=starsOf(meta);$('hStreak').textContent=meta.streak;const on=playsOn();$('hPlays').hidden=!on;if(on)$('hPlaysN').textContent=plays().left}")

# leaderboard button only where a board can work
rep("<button class=\"out\" id=\"mLb\">Leaderboard</button></div>",
    "${online()||PLATFORM==='web'?'<button class=\"out\" id=\"mLb\">Leaderboard</button>':''}</div>")
rep("$('mLb').onclick=()=>showBoard('daily');",
    "if($('mLb'))$('mLb').onclick=()=>showBoard('daily');")

# rewarded on game over: generic, offered at most every 3rd run, never on an active gameplay screen
rep("  <button class=\"out\" id=\"bRw\" hidden style=\"margin-top:4px\">Watch an ad to double this run\\u2019s ${g.echoes} echoes toward unlocks</button>",
    "  <button class=\"out\" id=\"bRw\" hidden style=\"margin-top:4px\">\\u{1F3AC} Watch an ad to double this run\\u2019s ${g.echoes} echoes toward unlocks</button>")
i = s.index("  if(adOn&&adReady&&g.echoes>=3&&!g.rewarded){")
j = s.index("  $('bAgain').focus({preventScroll:true});", i)
s = s[:i] + (
    "  if(rewardOK()&&g.echoes>=3&&!g.rewarded&&sessionRuns-lastOffer>=3){\n"
    "    lastOffer=sessionRuns;const b=$('bRw');b.hidden=false;\n"
    "    b.onclick=()=>{if(adBusy)return;b.disabled=true;$('cp').textContent='Loading ad…';\n"
    "      rewardAd(()=>{g.rewarded=true;const before=unlocked(meta);meta.total+=g.echoes;save();const after=unlocked(meta);const nu=CHARS.filter((c,i)=>after[i]&&!before[i]);b.hidden=true;$('cp').textContent=`+${g.echoes} echoes added`+(nu.length?` · unlocked ${nu.map(c=>c.n).join(', ')}!`:'')},\n"
    "               ()=>{b.hidden=true;$('cp').textContent='No ad available right now, so no bonus this time'})};\n"
    "  }\n") + s[j:]
rep("let adReady=false,adBusy=false,adMuted=false,adLast=0,adLastRun=0,sessionRuns=0;",
    "let adReady=false,adBusy=false,adMuted=false,adLast=0,adLastRun=0,sessionRuns=0,lastOffer=-9;")
# button guards while an ad runs
rep("  $('bAgain').onclick=()=>maybeAd(", "  $('bAgain').onclick=()=>!adBusy&&maybeAd(")

# boot
rep("resize();setMute();hdr();showMenu();requestAnimationFrame(frame);",
    "resize();setMute();hdr();showMenu();portalInit();requestAnimationFrame(frame);")

open(path, 'w').write(s)
print('patched', path)
