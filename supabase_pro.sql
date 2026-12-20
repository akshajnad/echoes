-- Echoes Pro: one row per account that bought Pro through Stripe.
-- Run once in the Supabase SQL editor, after supabase_accounts.sql. Safe to re-run.
-- Rows are written only by the stripe-webhook Edge Function (service role); players can only read their own.

create table if not exists public.pro (
  user_id        uuid        primary key references auth.users(id) on delete cascade,
  session_id     text        unique,
  payment_intent text,
  created_at     timestamptz not null default now()
);
create index if not exists pro_payment_intent on public.pro (payment_intent);
alter table public.pro enable row level security;
drop policy if exists "pro: read own" on public.pro;
create policy "pro: read own" on public.pro for select to authenticated using (auth.uid() = user_id);
revoke all on public.pro from anon, authenticated;
grant select on public.pro to authenticated;
