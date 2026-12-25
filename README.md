# Echoes

Grab the orbs. Every orb spawns a ghost that replays the path you just took, forever. Touch your past and it's over.

One self-contained `index.html`: no build step, no dependencies.

- **Modes:** Daily (same orbs and a twist of the day for everyone), Endless, Blitz (45 s, +1.5 s per orb), Lights Out
- **Twists:** 11 rule-changing modes: Spin, Hunted, Mirror, Conga, Squeeze, Warp, Ice, Comet, Catch, Barrage, Roulette
- **Levels:** 24 levels, each built around one mechanic (bumpers, currents, eel beams, portals, vents, crushers, tide gates, the Lurker and every twist); 1 to 3 stars by par time
- **Characters:** 11, unlocked by achievements across modes
- **Settings:** pointer visibility, power-up and hazard rates, ghost time limit. Changed rules apply to Endless, Blitz and Twists only; those runs aren't ranked and don't count toward bests or unlocks (`SETTINGS`, `rulesFor` in `index.html`)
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

## Daily play limit (own site)

`PLAYS.on` in `index.html`. When on: 15 free plays a day, refilled at local midnight. Out of plays, the player chooses: an optional rewarded ad for +5 (if no ad fills, they get the 5 anyway), Echoes Pro, or waiting for midnight. Own site only (portals never hit it); Pro accounts never do. The ad option shows only when AdSense ads are actually serving; without ads (not approved yet, ad blocker) the choices are Pro or waiting.

## Echoes Pro (Stripe, own site)

A one-time purchase that gives a signed-in account unlimited plays and no ads (the ad script is not even loaded). Off until `PRO.link` is set in `index.html`. GitHub Pages is static, so payment goes through a Stripe Payment Link and a Supabase Edge Function records it:

1. Supabase SQL Editor → paste `supabase_pro.sql` → Run.
2. Stripe Dashboard → Product catalog → add product "Echoes Pro", one-time price (e.g. $2.99). Then Payment Links → create one for it. Under "After payment" choose "Don't show confirmation page" and redirect to `https://akshajnad.github.io/echoes/?pro=1`.
3. Deploy the webhook: `supabase functions deploy stripe-webhook --no-verify-jwt` (code in `supabase/functions/stripe-webhook/`).
4. Stripe → Developers → Webhooks → add endpoint `https://<project>.supabase.co/functions/v1/stripe-webhook` with events `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `charge.refunded`. Copy its signing secret.
5. Supabase → Edge Functions → Secrets: add `STRIPE_WEBHOOK_SECRET=whsec_…` and optionally `STRIPE_PAYMENT_LINK=plink_…` (makes only that link grant Pro). No Stripe API key is needed.
6. In `index.html`, set `const PRO={link:'https://buy.stripe.com/…',price:'$2.99'};`.

How it works: the game opens the Payment Link with `client_reference_id` set to the player's Supabase account id. The webhook checks Stripe's signature and writes a row to `public.pro`; a full refund deletes it. The game reads its own row (RLS: read own, no client writes) after sign-in and when coming back with `?pro=1`. Buying needs a Google sign-in so Pro follows the account across devices. Test it first with Stripe test-mode keys and a test Payment Link.

## AdSense content rules

AdSense rejects ads on screens without publisher content, and a canvas game alone counts as one. So the own-site `index.html` keeps a written guide (how to play, modes, twists, levels, characters, tips, FAQ, about) in plain HTML below the game, between `<!--site-content-->` markers. `tools/build.py` strips that block for portal builds. Keep it up to date when modes, levels or characters change. The between-run ad never plays on the way back to a menu.
