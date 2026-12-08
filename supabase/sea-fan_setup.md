# SEA 팬 참여 백엔드 (Supabase)

`sea.html`(4개국어)의 NIGHTERS 팬존 네 가지 기능 중 서버가 필요한 셋은
기존 댓글·조회수와 같은 Supabase 무료 프로젝트(`insight-brief`, `gsyqduysdzoifvyovfsc`)를 쓴다.
스키마 원본은 `supabase/sea-fan_schema.sql`이고, 대시보드 SQL Editor에 그대로 붙여 다시 적용할 수 있다.

| 기능 | 테이블 | 공개 RPC | 비고 |
| --- | --- | --- | --- |
| 사연 우체통 | `sea_stories` | `sea_story_add(...)`, `sea_story_count()` | 접수번호(자동 증가)와 전체 편수만 돌려준다 |
| 다음 곡 투표 | `sea_votes` | `sea_vote(poll, choice, visitor)`, `sea_vote_tally(poll)` | (poll, visitor) 유니크 — 방문자당 1표 |
| NIGHTERS 주민증 | `sea_cards` | `sea_card_issue(...)`, `sea_card_count()` | 발급 번호가 곧 카드의 `No.XXXX` |
| 새벽 2시 편지 | `newsletter_subscribers`(기존) | (테이블 INSERT) | `source_page = 'sea.html'` |

프런트는 `assets/js/sea-fan.js` 하나이고, 네 페이지 모두 같은 파일을 쓴다.
공개키(`sb_publishable_…`)는 이미 `assets/js/app.js`에 있는 공개용 키와 같다.
테이블 직접 접근은 회수했고 `anon`은 위 RPC만 실행할 수 있다.

## 운영

- 사연 읽기(관리자, 대시보드 SQL Editor):

  ```sql
  select no, created_at, nickname, body, lang, status
    from public.sea_stories
   order by no desc
   limit 50;
  ```

- 채택 표시: `update public.sea_stories set status = 'picked' where no = 12;`
- 스팸 정리: `update public.sea_stories set status = 'spam' where no = 12;`
- 투표 집계: `select poll, choice, count(*) from public.sea_votes group by 1, 2 order by 1, 3 desc;`
- **새 투표로 교체할 때**: `assets/js/sea-fan.js`의 `POLL` 값을 새 키로 바꾼다
  (예: `sea-next-2027-01`). 이전 표는 테이블에 그대로 남고 새 투표는 0부터 시작한다.
  후보 문구는 같은 파일 `T.ko.voteOpts` 등 네 언어에 있다.
- 주민증 번호는 지워도 다시 매기지 않는다(identity). 초기화하려면
  `alter table public.sea_cards alter column no restart with 1;`
- 도배 방지: 사연은 IP당 10분 6건, 투표는 IP당 10분 40건, 주민증은 IP당 10분 10건.
- 무료 플랜은 1주일 미사용 시 일시정지된다. 사이트 어딘가에서 이 페이지가 열리면 다시 깨어난다.
