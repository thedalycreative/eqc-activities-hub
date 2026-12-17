-- EQC Activities Hub: the tables in the Supabase project "master-general".
-- Already applied there as the migration "eqc_hub_live_data". To set up a fresh project,
-- run this once in Supabase Dashboard → SQL Editor.
-- Trivia Live uses the separate project "trivia": see supabase-trivia-schema.sql.

create table public.activity_items (
  activity text not null check (activity ~ '^[A-Za-z0-9-]{1,40}$'),
  item_id text not null check (length(item_id) between 1 and 120),
  payload jsonb not null default '{}'::jsonb check (pg_column_size(payload) < 1000000),
  created_at timestamptz not null default now(),
  primary key (activity, item_id)
);
comment on table public.activity_items is 'EQC hub: noticeboard cards (emoji, truths, note), Name Picker (picker), Prompt Battle rounds (battle-CODE) and Yearbook Wall tiles (yearbook).';

create table public.game_sessions (
  code text primary key check (code ~ '^[A-Z0-9]{4}$'),
  game text not null check (game in ('battle')),
  status text not null default 'lobby' check (status in ('lobby', 'started', 'ended')),
  created_at timestamptz not null default now()
);
comment on table public.game_sessions is 'EQC hub: Prompt Battle games, one row per 4-letter join code.';

create table public.game_players (
  id text not null check (length(id) between 1 and 80),
  session_code text not null references public.game_sessions(code) on delete cascade,
  name text not null check (length(name) between 1 and 40),
  picks integer not null default 0,
  joined_at timestamptz not null default now(),
  primary key (session_code, id)
);
comment on table public.game_players is 'EQC hub: students who joined a Prompt Battle from their phones.';

alter table public.activity_items enable row level security;
alter table public.game_sessions enable row level security;
alter table public.game_players enable row level security;

-- No student logins: anyone with the page can read and post, like a classroom whiteboard.
-- Trainer-only buttons are guarded by the PIN in the page.
create policy "read items" on public.activity_items for select to anon, authenticated using (true);
create policy "add items" on public.activity_items for insert to anon, authenticated with check (true);
create policy "change items" on public.activity_items for update to anon, authenticated using (true) with check (true);
create policy "remove items" on public.activity_items for delete to anon, authenticated using (true);

create policy "read sessions" on public.game_sessions for select to anon, authenticated using (true);
create policy "add sessions" on public.game_sessions for insert to anon, authenticated with check (true);
create policy "change sessions" on public.game_sessions for update to anon, authenticated using (true) with check (true);

create policy "read players" on public.game_players for select to anon, authenticated using (true);
create policy "add players" on public.game_players for insert to anon, authenticated with check (true);
create policy "change players" on public.game_players for update to anon, authenticated using (true) with check (true);

-- Live updates for the big screen and the phones
alter publication supabase_realtime add table public.activity_items, public.game_sessions, public.game_players;
