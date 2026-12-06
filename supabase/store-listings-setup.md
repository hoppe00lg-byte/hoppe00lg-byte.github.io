# BRIEF STORE 입점 신청 백엔드 (Supabase)

`store.html`의 **판매자 입점 신청 폼**(상품 입점 + 업체 광고·스폰서 문의)이 저장되는 곳입니다.
2026-12-06에 프로젝트 `insight-brief`(`gsyqduysdzoifvyovfsc`)에 적용했습니다.

| 항목 | 값 |
| --- | --- |
| 테이블 | `public.store_listings` (RLS 켜짐, anon·authenticated 권한 회수) |
| 공개 RPC | `submit_store_listing(...)` — 신청 접수(항상 `pending`) |
| 공개 RPC | `list_store_listings(p_limit)` — 승인(`approved`) + 상품(`listing`)만 공개 |
| 스키마 파일 | `supabase/store-listings_schema.sql` |
| 프론트 | `assets/js/store.js` (`window.__STORE__.supabase`) |

## 동작

1. 방문자가 폼을 보내면 `submit_store_listing`이 값을 검증하고 `status='pending'`으로 저장합니다.
   - 브랜드 2~40자, 상품명 2~80자, 카테고리 `ebook|program|audio|marketing|trade`,
     가격 0~100,000,000원, 소개 10~800자, 결제 링크는 `https://`(스폰서 문의는 비워도 됨),
     이메일 형식. 같은 IP 기준 1시간 5건까지.
2. 이메일은 어떤 공개 응답에도 나가지 않습니다(관리자만 조회).
3. 운영자가 승인하면 `status='approved'`가 되고, `list_store_listings`를 통해
   스토어의 **입점 셀러** 영역에 브랜드·상품명·가격·소개·링크만 표시됩니다.

## 운영 (승인·반려)

Supabase 대시보드 → SQL Editor:

```sql
-- 신규 신청 확인
select id, created_at, kind, brand, product_name, category, price_krw, pay_url, email, status
  from public.store_listings
 where status = 'pending'
 order by created_at desc;

-- 승인
update public.store_listings
   set status = 'approved', admin_note = '2026-12-06 확인'
 where id = '...';

-- 반려
update public.store_listings
   set status = 'rejected', admin_note = '결제 링크 접속 불가'
 where id = '...';
```

승인·반려 결과는 신청자가 남긴 이메일로 회신합니다(자동 메일은 아직 없음).

## 확인한 동작 (2026-12-06)

- 상품 입점 신청 → `pending` 반환, 공개 목록에는 안 보임 ✅
- 스폰서 문의(결제 링크 없이) → `pending` 저장 ✅
- 승인 후 공개 목록에 노출(브랜드·상품명·가격·링크) ✅
- 잘못된 값(브랜드 1자·`javascript:` 링크) → 예외로 거부 ✅
- 테스트 행은 확인 후 삭제(현재 0건) ✅
