-- =========================================================
-- INSIGHT BRIEF — BRIEF STORE 입점 신청 (Supabase / Postgres)
-- 크리에이터가 자기 결제 링크(크몽·스마트스토어·Payhip·Gumroad 등)와
-- 상품을 신청하면 'pending'으로 쌓이고, 관리자가 승인한 것만 공개된다.
-- 공개 API(anon)는 아래 RPC 두 개로만 접근한다.
--   submit_store_listing(...)  — 신청 접수 (pending 고정)
--   list_store_listings(...)   — 승인(approved)된 입점 상품만 공개
-- 이메일 원문은 어떤 공개 응답에도 나가지 않는다.
-- =========================================================

create extension if not exists pgcrypto with schema extensions;

create table if not exists public.store_listings (
  id            uuid primary key default gen_random_uuid(),
  created_at    timestamptz not null default now(),
  brand         text        not null,          -- 공개 표시명(브랜드·닉네임)
  product_name  text        not null,
  kind          text        not null default 'listing', -- listing(상품 입점) | sponsor(업체 광고·스폰서 문의)
  category      text        not null,          -- ebook | program | design | marketing | trade | docs
  price_krw     integer     not null default 0,
  summary       text        not null,
  pay_url       text,                          -- 외부 결제 링크(https). sponsor 문의는 없을 수 있음
  email         text        not null,          -- 비공개(관리자만 조회)
  status        text        not null default 'pending', -- pending | approved | rejected
  admin_note    text,
  source        text        default 'store.html',
  ip_hash       text,
  constraint store_listings_kind_chk    check (kind in ('listing','sponsor')),
  constraint store_listings_brand_len   check (char_length(brand) between 2 and 40),
  constraint store_listings_product_len check (char_length(product_name) between 2 and 80),
  constraint store_listings_cat_chk     check (category in ('ebook','program','design','marketing','trade','docs')),
  constraint store_listings_price_chk   check (price_krw between 0 and 100000000),
  constraint store_listings_summary_len check (char_length(summary) between 10 and 800),
  constraint store_listings_url_chk     check ((kind = 'sponsor' and pay_url is null)
                                               or (pay_url ~* '^https://' and char_length(pay_url) <= 500)),
  constraint store_listings_email_len   check (char_length(email) between 5 and 254),
  constraint store_listings_status_chk  check (status in ('pending','approved','rejected'))
);

create index if not exists store_listings_status_created_idx
  on public.store_listings (status, created_at desc);
create index if not exists store_listings_ip_created_idx
  on public.store_listings (ip_hash, created_at desc);

-- 테이블 직접 접근 완전 차단: RLS + 권한 회수. 오직 아래 RPC로만 쓴다.
alter table public.store_listings enable row level security;
revoke all on table public.store_listings from anon, authenticated;

-- ---------------------------------------------------------
-- 신청 접수 (공개)
-- ---------------------------------------------------------
create or replace function public.submit_store_listing(
  p_brand    text,
  p_product  text,
  p_category text,
  p_price    integer,
  p_summary  text,
  p_url      text,
  p_email    text,
  p_ip       text default null,
  p_kind     text default 'listing'
)
returns table (listing_id uuid, listing_status text)
language plpgsql
security definer
set search_path = public, extensions
as $$
declare
  v_brand   text := btrim(regexp_replace(coalesce(p_brand, ''),   '<[^>]*>', '', 'g'));
  v_product text := btrim(regexp_replace(coalesce(p_product, ''), '<[^>]*>', '', 'g'));
  v_summary text := btrim(regexp_replace(coalesce(p_summary, ''), '<[^>]*>', '', 'g'));
  v_url     text := btrim(coalesce(p_url, ''));
  v_email   text := lower(btrim(coalesce(p_email, '')));
  v_cat     text := lower(btrim(coalesce(p_category, '')));
  v_kind    text := lower(btrim(coalesce(p_kind, 'listing')));
  v_iphash  text;
  v_recent  integer;
  v_id      uuid;
begin
  if char_length(v_brand) not between 2 and 40 then
    raise exception 'invalid_brand';
  end if;
  if char_length(v_product) not between 2 and 80 then
    raise exception 'invalid_product';
  end if;
  if v_kind not in ('listing','sponsor') then
    raise exception 'invalid_kind';
  end if;
  if v_cat not in ('ebook','program','design','marketing','trade','docs') then
    raise exception 'invalid_category';
  end if;
  if coalesce(p_price, -1) < 0 or coalesce(p_price, 0) > 100000000 then
    raise exception 'invalid_price';
  end if;
  if char_length(v_summary) not between 10 and 800 then
    raise exception 'invalid_summary';
  end if;
  if v_kind = 'listing' then
    if v_url !~* '^https://' or char_length(v_url) > 500 then
      raise exception 'invalid_url';
    end if;
  elsif v_url = '' then
    v_url := null;
  elsif v_url !~* '^https://' or char_length(v_url) > 500 then
    raise exception 'invalid_url';
  end if;
  if v_email !~* '^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$' or char_length(v_email) > 254 then
    raise exception 'invalid_email';
  end if;

  if p_ip is not null and char_length(btrim(p_ip)) between 7 and 45 then
    v_iphash := encode(digest(btrim(p_ip), 'sha256'), 'hex');
    select count(*) into v_recent
      from public.store_listings
     where ip_hash = v_iphash
       and created_at > now() - interval '1 hour';
    if v_recent >= 5 then
      raise exception 'rate_limited';
    end if;
  end if;

  insert into public.store_listings (kind, brand, product_name, category, price_krw, summary, pay_url, email, ip_hash)
  values (v_kind, v_brand, v_product, v_cat, coalesce(p_price, 0), v_summary, v_url, v_email, v_iphash)
  returning store_listings.id into v_id;

  return query select v_id, 'pending'::text;
end;
$$;

revoke all on function public.submit_store_listing(text, text, text, integer, text, text, text, text, text) from public;
grant execute on function public.submit_store_listing(text, text, text, integer, text, text, text, text, text) to anon, authenticated;

-- ---------------------------------------------------------
-- 승인된 입점 상품 목록 (공개)
-- ---------------------------------------------------------
create or replace function public.list_store_listings(p_limit integer default 60)
returns table (
  brand        text,
  product_name text,
  category     text,
  price_krw    integer,
  summary      text,
  pay_url      text,
  created_at   timestamptz
)
language sql
security definer
set search_path = public, extensions
stable
as $$
  select l.brand, l.product_name, l.category, l.price_krw, l.summary, l.pay_url, l.created_at
    from public.store_listings l
   where l.status = 'approved'
     and l.kind = 'listing'
   order by l.created_at desc
   limit least(greatest(coalesce(p_limit, 60), 1), 100);
$$;

revoke all on function public.list_store_listings(integer) from public;
grant execute on function public.list_store_listings(integer) to anon, authenticated;
