-- Trivia Live: the tables in the Supabase project "trivia".
-- For reference only. They were already there (migration "triviyass_games"), and the hub's
-- Trivia was written to fit them: game type 'quiz', activities named quiz-CODE, names up to 24
-- characters. Trivia never deletes anything, so there are no delete policies.

create table public.activity_items (
  activity text not null check (activity ~ '^quiz-[A-Z0-9]{4}$'),
  item_id text not null check (length(item_id) <= 120),
  payload jsonb not null default '{}'::jsonb check (pg_column_size(payload) < 200000),
  created_at timestamptz not null default now(),
  primary key (activity, item_id)
);

create table public.game_sessions (
  code text primary key check (code ~ '^[A-Z0-9]{4}$'),
  game text not null check (game = 'quiz'),
  status text not null default 'lobby' check (status in ('lobby', 'started', 'ended')),
  created_at timestamptz not null default now()
);

create table public.game_players (
  id text not null check (length(id) <= 80),
  session_code text not null references public.game_sessions(code) on delete cascade,
  name text not null check (length(name) between 1 and 24),
  picks integer not null default 0,
  joined_at timestamptz not null default now(),
  primary key (session_code, id)
);

alter table public.activity_items enable row level security;
alter table public.game_sessions enable row level security;
alter table public.game_players enable row level security;

create policy "read items" on public.activity_items for select to anon, authenticated using (true);
create policy "add items" on public.activity_items for insert to anon, authenticated with check (true);
create policy "change items" on public.activity_items for update to anon, authenticated using (true) with check (true);
create policy "read sessions" on public.game_sessions for select to anon, authenticated using (true);
create policy "add sessions" on public.game_sessions for insert to anon, authenticated with check (true);
create policy "change sessions" on public.game_sessions for update to anon, authenticated using (true) with check (true);
create policy "read players" on public.game_players for select to anon, authenticated using (true);
create policy "add players" on public.game_players for insert to anon, authenticated with check (true);
create policy "change players" on public.game_players for update to anon, authenticated using (true) with check (true);

alter publication supabase_realtime add table public.activity_items, public.game_sessions, public.game_players;
