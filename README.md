# Echoes

Grab the orbs. Every orb spawns a ghost that replays the path you just took, forever. Touch your past and it's over.

One self-contained `index.html`: no build step, no dependencies.

- **Modes:** Daily (same orbs and a twist of the day for everyone), Endless, Blitz (45 s, +1.5 s per orb), Lights Out
- **Twists:** 11 rule-changing modes: Spin, Hunted, Mirror, Conga, Squeeze, Warp, Ice, Comet, Catch, Barrage, Roulette
- **Levels:** 24 levels, each built around one mechanic (bumpers, currents, eel beams, portals, vents, crushers, tide gates, the Lurker and every twist); 1 to 3 stars by par time
- **Characters:** 11, unlocked by achievements across modes
- **Global leaderboard:** Supabase, per mode plus a board per day

## Turn on the leaderboard

1. Create a free project at supabase.com.
2. SQL Editor → paste `supabase.sql` → Run.
3. Project Settings → API: copy the Project URL and the publishable (anon) key. Both are meant to be public.
4. In `index.html`, fill in `const LB={url:'',key:''};`.

## Turn on ads (Google AdSense H5 Games Ads)

1. Sign up at adsense.google.com and add the site.
2. Put your publisher id in `index.html`: `const ADS={client:'ca-pub-…', …}`.
3. Add an `ads.txt` with the line AdSense gives you at the root of the domain (for a github.io site that's the `akshajnad.github.io` repo; with a custom domain, in this repo).
4. Apply for H5 Games Ads (beta) in AdSense so the between-run and rewarded formats serve.

Ad rules in the code: no ads in a session's first 2 runs, then at most one every 3rd run and 120 s apart, only at the game-over screen. An optional "watch an ad" doubles a run's echoes toward character unlocks; it never touches leaderboard scores. Add `?adtest` to the URL to load Google's test ads. If an ad blocker stops the ad script, the game runs normally.

## Known limits

Scores are submitted by the browser, so a determined cheater can post a fake score. Inputs are validated, and each player keeps only their best per board. The next step is server-side replay checks: runs are deterministic, so the server can re-simulate a run from its inputs.

## Portal builds (CrazyGames, Poki)

`python3 tools/build.py` writes `portals/crazygames/` and `portals/poki/` plus zips in `dist/`. Cover art is in `dist/art/`.

- Both use the portal's own SDK for ads (midgame/commercial break between runs, optional rewarded "double echoes"), fire gameplay start/stop events, embed their fonts, and have no outgoing links.
- The daily play limit exists only on the own site: both portals require rewarded ads to be optional and the game to stay fully playable with an ad blocker.
- Poki blocks outside requests, so its build has no global leaderboard.

## Daily play limit (own site, off)

Off by default (`PLAYS.on=false`): gating play behind rewarded ads risks AdSense policy. When on: 15 free plays a day, +5 per rewarded ad, refilled at local midnight, active only once AdSense ads are actually serving.

## AdSense content rules

AdSense rejects ads on screens without publisher content, and a canvas game alone counts as one. So the own-site `index.html` keeps a written guide (how to play, modes, twists, levels, characters, tips, FAQ, about) in plain HTML below the game, between `<!--site-content-->` markers. `tools/build.py` strips that block for portal builds. Keep it up to date when modes, levels or characters change. The between-run ad never plays on the way back to a menu.
