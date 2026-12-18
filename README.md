# Echoes

Grab the orbs. Every orb spawns a ghost that replays the path you just took, forever. Touch your past and it's over.

One self-contained `index.html`: no build step, no dependencies.

- **Modes:** Daily (same orbs for everyone each day), Endless, Blitz (45 s, +1.5 s per orb), Lights Out
- **Levels:** 15 levels with reefs, urchins, fuses and darkness; 1 to 3 stars by par time
- **Characters:** 9, unlocked by achievements across modes
- **Global leaderboard:** Supabase, per mode plus a board per day

## Turn on the leaderboard

1. Create a free project at supabase.com.
2. SQL Editor → paste `supabase.sql` → Run.
3. Project Settings → API: copy the Project URL and the publishable (anon) key. Both are meant to be public.
4. In `index.html`, fill in `const LB={url:'',key:''};`.

## Known limits

Scores are submitted by the browser, so a determined cheater can post a fake score. Inputs are validated, and each player keeps only their best per board. The next step is server-side replay checks: runs are deterministic, so the server can re-simulate a run from its inputs.
