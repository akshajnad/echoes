-- Echoes accounts: cloud saves + account-owned leaderboard entries.
-- Run once in the Supabase SQL editor, after supabase.sql. Safe to re-run.

-- 1. One save per signed-in player (progress JSON, written by the game).
create table if not exists public.saves (
  user_id    uuid        primary key references auth.users(id) on delete cascade,
  data       jsonb       not null default '{}'::jsonb check (pg_column_size(data) < 65536),
  updated_at timestamptz not null default now()
);
alter table public.saves enable row level security;
drop policy if exists "saves: read own"   on public.saves;
drop policy if exists "saves: insert own" on public.saves;
drop policy if exists "saves: update own" on public.saves;
drop policy if exists "saves: delete own" on public.saves;
create policy "saves: read own"   on public.saves for select to authenticated using (auth.uid() = user_id);
create policy "saves: insert own" on public.saves for insert to authenticated with check (auth.uid() = user_id);
create policy "saves: update own" on public.saves for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
create policy "saves: delete own" on public.saves for delete to authenticated using (auth.uid() = user_id);
revoke all on public.saves from anon;
grant select, insert, update, delete on public.saves to authenticated;

-- 2. Signed-in score submission: the player id is the account id, never sent by the client.
create or replace function public.submit_score_auth(p_board text, p_name text, p_score integer, p_ch integer)
returns void language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  insert into scores (board, player, name, score, ch)
  values (p_board, auth.uid(), p_name, p_score, p_ch)
  on conflict (board, player) do update
    set name = excluded.name, ch = excluded.ch,
        score = greatest(scores.score, excluded.score),
        updated_at = case when excluded.score > scores.score then now() else scores.updated_at end;
end; $$;

-- 3. On first sign-in, move this device's anonymous entries onto the account (keeping the best of each board).
create or replace function public.claim_scores(p_old uuid)
returns integer language plpgsql security definer set search_path = public as $$
declare n integer;
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  if p_old is null or p_old = auth.uid() then return 0; end if;
  insert into scores (board, player, name, score, ch, updated_at)
    select board, auth.uid(), name, score, ch, updated_at from scores where player = p_old
  on conflict (board, player) do update
    set score = greatest(scores.score, excluded.score),
        updated_at = case when excluded.score > scores.score then excluded.updated_at else scores.updated_at end;
  delete from scores where player = p_old;
  get diagnostics n = row_count;
  return n;
end; $$;

-- 4. Rename every leaderboard entry of the account.
create or replace function public.set_my_name(p_name text)
returns void language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  update scores set name = p_name where player = auth.uid();
end; $$;

-- 5. Delete the account, its save and its leaderboard entries.
create or replace function public.delete_my_account()
returns void language plpgsql security definer set search_path = public, auth as $$
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  delete from public.scores where player = auth.uid();
  delete from auth.users where id = auth.uid();
end; $$;

revoke all on function public.submit_score_auth(text, text, integer, integer) from public, anon;
revoke all on function public.claim_scores(uuid)                              from public, anon;
revoke all on function public.set_my_name(text)                               from public, anon;
revoke all on function public.delete_my_account()                             from public, anon;
grant execute on function public.submit_score_auth(text, text, integer, integer) to authenticated;
grant execute on function public.claim_scores(uuid)                              to authenticated;
grant execute on function public.set_my_name(text)                               to authenticated;
grant execute on function public.delete_my_account()                             to authenticated;
