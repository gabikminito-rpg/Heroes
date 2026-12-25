-- World Pixel Heroes: base de datos para Ranking, Amigos y ranking de la Tienda celestial.
-- Cómo usarlo: Supabase > SQL Editor > pegar todo > Run. Se puede correr más de una vez.
-- Además hay que prender Authentication > Sign In / Providers > Anonymous sign-ins.
-- En index.html van SB_URL (la dirección del proyecto) y SB_KEY (la clave pública, NUNCA la secreta).

create table if not exists public.players(
  id uuid primary key references auth.users(id) on delete cascade,
  code text not null unique check(code ~ '^[0-9]{6,12}$'),
  name text not null default 'Comandante' check(char_length(name) between 1 and 14),
  hero text check(hero is null or hero ~ '^[a-z0-9_]{1,24}$'),
  power bigint not null default 0 check(power>=0), stage int not null default 1 check(stage between 1 and 100000),
  tower int not null default 0 check(tower>=0), gold int not null default 0 check(gold>=0),
  cores int not null default 0 check(cores>=0), horde int not null default 0 check(horde>=0),
  updated_at timestamptz not null default now());
create table if not exists public.friends(
  a uuid not null references public.players(id) on delete cascade,
  b uuid not null references public.players(id) on delete cascade, primary key(a,b), check(a<>b));

-- eventos con ranking: las plumas solo cuentan entre starts_at y ends_at
create table if not exists public.events(id text primary key, starts_at timestamptz not null, ends_at timestamptz not null);
insert into public.events values('mary1','2026-12-24 00:00-08','2027-01-15 00:00-08')
  on conflict(id) do update set starts_at=excluded.starts_at, ends_at=excluded.ends_at;
create table if not exists public.event_scores(
  event text not null references public.events(id), uid uuid not null default auth.uid() references public.players(id) on delete cascade,
  plumas int not null check(plumas between 1 and 100000), updated_at timestamptz not null default now(), primary key(event,uid));
create index if not exists event_scores_top on public.event_scores(event, plumas desc, updated_at);

-- reglas: la hora la pone el servidor, las plumas nunca bajan y no pueden subir más rápido de lo que se puede invocar
create or replace function public.event_scores_guard() returns trigger language plpgsql security definer set search_path='' as $$
declare ev public.events;
begin
  select * into ev from public.events where id=new.event;
  if not found or now()<ev.starts_at or now()>=ev.ends_at then raise exception 'evento cerrado'; end if;
  if tg_op='INSERT' and new.plumas>3000 and not exists(select 1 from public.event_scores where event=new.event and uid=new.uid) then raise exception 'demasiadas plumas'; end if;
  if tg_op='UPDATE' then
    if new.event<>old.event or new.uid<>old.uid then raise exception 'no permitido'; end if;
    if new.plumas<=old.plumas then return old; end if;
    if new.plumas-old.plumas>600+10*extract(epoch from now()-old.updated_at) then raise exception 'demasiadas plumas'; end if;
  end if;
  new.updated_at:=now(); return new;
end $$;
drop trigger if exists event_scores_guard on public.event_scores;
create trigger event_scores_guard before insert or update on public.event_scores for each row execute function public.event_scores_guard();

-- mi lugar en un evento y si ya cerró
create or replace function public.event_rank(ev text) returns table(lugar bigint, plumas int, cerrado boolean)
language sql stable security definer set search_path='' as $$
  select 1+(select count(*) from public.event_scores o where o.event=ev and (o.plumas>m.plumas or o.plumas=m.plumas and (o.updated_at,o.uid)<(m.updated_at,m.uid))),
         m.plumas, now()>=e.ends_at
  from public.event_scores m join public.events e on e.id=m.event where m.event=ev and m.uid=auth.uid() $$;

create or replace function public.add_friend(fcode text) returns void language plpgsql security definer set search_path='' as $$
declare me uuid:=auth.uid(); f uuid;
begin
  if me is null then raise exception 'sin sesion'; end if;
  select id into f from public.players where code=fcode;
  if f is null then raise exception 'codigo'; end if;
  if f=me then raise exception 'propio'; end if;
  if (select count(*) from public.friends where a=me)>=50 or (select count(*) from public.friends where a=f)>=50 then raise exception 'lleno'; end if;
  insert into public.friends values(me,f),(f,me) on conflict do nothing;
end $$;
create or replace function public.remove_friend(fid uuid) returns void language sql security definer set search_path='' as $$
  delete from public.friends where (a=auth.uid() and b=fid) or (a=fid and b=auth.uid()) $$;

-- permisos: todos pueden ver el ranking, cada quien solo escribe lo suyo
alter table public.players enable row level security; alter table public.friends enable row level security;
alter table public.events enable row level security; alter table public.event_scores enable row level security;
drop policy if exists ver on public.players; create policy ver on public.players for select to authenticated using(true);
drop policy if exists crear on public.players; create policy crear on public.players for insert to authenticated with check(id=auth.uid());
drop policy if exists cambiar on public.players; create policy cambiar on public.players for update to authenticated using(id=auth.uid()) with check(id=auth.uid());
drop policy if exists ver on public.friends; create policy ver on public.friends for select to authenticated using(a=auth.uid());
drop policy if exists ver on public.events; create policy ver on public.events for select to authenticated using(true);
drop policy if exists ver on public.event_scores; create policy ver on public.event_scores for select to authenticated using(true);
drop policy if exists crear on public.event_scores; create policy crear on public.event_scores for insert to authenticated with check(uid=auth.uid());
drop policy if exists cambiar on public.event_scores; create policy cambiar on public.event_scores for update to authenticated using(uid=auth.uid()) with check(uid=auth.uid());
revoke all on public.players, public.friends, public.events, public.event_scores from anon, authenticated;
grant select, insert, update on public.players, public.event_scores to authenticated;
grant select on public.friends, public.events to authenticated;
revoke execute on function public.event_rank(text), public.add_friend(text), public.remove_friend(uuid), public.event_scores_guard() from public, anon;
grant execute on function public.event_rank(text), public.add_friend(text), public.remove_friend(uuid) to authenticated;
