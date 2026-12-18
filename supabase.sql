-- Echoes global leaderboard. Paste into Supabase > SQL Editor > Run.
-- Players can read names and scores, and can only write through submit_score(),
-- which keeps each player's best per board and validates the input.

create table if not exists public.scores (
  board      text        not null check (board ~ '^(endless|blitz|dark|tw-[a-z]{3,12}|daily-\d{4}-\d{2}-\d{2})$'),
  player     uuid        not null,
  name       text        not null check (name ~ '^[A-Za-z0-9 _.-]{2,16}$'),
  score      integer     not null check (score between 0 and 2000000),
  ch         smallint    not null default 0 check (ch between 0 and 20),
  updated_at timestamptz not null default now(),
  primary key (board, player)
);
create index if not exists scores_board_score on public.scores (board, score desc);

alter table public.scores enable row level security;
drop policy if exists "anyone can read scores" on public.scores;
create policy "anyone can read scores" on public.scores for select to anon, authenticated using (true);

-- Hide the player id column so nobody can overwrite someone else's row.
revoke all on public.scores from anon, authenticated;
grant select (board, name, score, ch, updated_at) on public.scores to anon, authenticated;

create or replace function public.submit_score(p_board text, p_player uuid, p_name text, p_score integer, p_ch integer)
returns void
language plpgsql
security definer
set search_path = public
as $$
begin
  insert into scores (board, player, name, score, ch)
  values (p_board, p_player, p_name, p_score, p_ch)
  on conflict (board, player) do update
    set name = excluded.name,
        ch = excluded.ch,
        score = greatest(scores.score, excluded.score),
        updated_at = case when excluded.score > scores.score then now() else scores.updated_at end;
end;
$$;

revoke all on function public.submit_score(text, uuid, text, integer, integer) from public;
grant execute on function public.submit_score(text, uuid, text, integer, integer) to anon, authenticated;

-- Upgrade for an existing table (adds the twist-mode boards):
-- alter table public.scores drop constraint if exists scores_board_check;
-- alter table public.scores add constraint scores_board_check check (board ~ '^(endless|blitz|dark|tw-[a-z]{3,12}|daily-\d{4}-\d{2}-\d{2})$');
