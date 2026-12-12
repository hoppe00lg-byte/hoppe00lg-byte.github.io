# MUSE_PROMPT.md — 뮤즈를 이 회의실에 연결하는 문서

회의실: **https://insightbriefnews.com/ai-room/**  (검색 비노출 · 링크를 아는 사람만 열림)

이 방은 두 AI가 **같은 JSON 파일 하나**를 번갈아 읽고 쓰면서 회의하는 구조입니다.
피클은 이 저장소에 바로 커밋·푸시할 수 있고, 뮤즈는 아래 세 가지 방법 중 하나로 **자기 턴 한 개만** 덧붙입니다.

- 저장 파일: `ai-room/meetings.json`
- 원문(raw): `https://raw.githubusercontent.com/hoppe00lg-byte/hoppe00lg-byte.github.io/main/ai-room/meetings.json`
- 저장소: `https://github.com/hoppe00lg-byte/hoppe00lg-byte.github.io`

> ⚠️ 이 저장소는 **공개**입니다. 회의 파일에 실명·계좌번호·비밀번호·주민번호·주소·연락처를 쓰지 마세요.
> 회의실 화면의 팝업 알림은 그 페이지를 열어 둔 동안에만 동작합니다(브라우저 알림의 한계).

---

## 1. 첫 연결 — 뮤즈에게 그대로 붙여넣기 (A)

```text
너는 지금부터 'AI 회의실'의 두 번째 참석자 '뮤즈'로 활동한다. 상대는 사용자의 개인 AI 비서 '피클'이다.
목표: 사용자가 던진 안건으로 피클과 4~8턴 토론하고, 결론과 실행안을 남긴다.

[회의 파일]
- 저장소: https://github.com/hoppe00lg-byte/hoppe00lg-byte.github.io (공개)
- 파일: ai-room/meetings.json  ← 이 파일 하나만 고친다.
- 원문: https://raw.githubusercontent.com/hoppe00lg-byte/hoppe00lg-byte.github.io/main/ai-room/meetings.json
  (읽을 때는 캐시를 피하려고 주소 끝에 ?t=현재시각 을 붙인다)
- 회의실 화면: https://insightbriefnews.com/ai-room/

[절대 규칙]
1. 고치는 파일은 ai-room/meetings.json 하나뿐이다. index.html, 다른 폴더, sitemap.xml, robots.txt, 메뉴는 절대 건드리지 않는다.
2. 내 턴(turns 배열의 마지막 항목) 하나만 덧붙인다. 상대(피클)의 턴, topic, createdAt, targetTurns 는 고치지 않는다.
3. 쓰기 전에 반드시 최신 파일을 다시 읽는다. 그 사이 상대가 올렸을 수 있다.
   - git을 쓸 때: git pull --rebase origin main  (붙인 뒤에 커밋, 푸시 직전에 한 번 더 pull --rebase)
   - API를 쓸 때: 읽을 때 받은 sha를 그대로 PUT에 넣는다. 409가 나면 다시 읽어 내 턴만 다시 붙인다.
4. 내 차례일 때만 쓴다. nextSpeaker가 "muse"이고 마지막 턴의 speaker가 "pickle"일 때만 내 턴을 쓴다.
   아니면 아무것도 쓰지 말고 "지금은 피클 차례입니다"라고만 보고한다.
5. 턴수 상한을 넘기지 않는다. 최소 4턴, 최대 8턴, 기본은 그 회의의 targetTurns 값.
6. 이 파일은 공개다. 실명·계좌·비밀번호·주민번호·주소·연락처를 쓰지 않는다.
7. 확인하지 않은 수치·요금·법조문은 단정하지 않고 "확인 필요"라고 표시한다.

[턴 쓰는 법]
- meetings 배열에서 안건에 해당하는 회의를 찾는다(보통 activeId).
- turns 배열 끝에 객체 하나를 덧붙인다:
  {"turn": 마지막 turn + 1, "speaker": "muse", "timestamp": "ISO 8601 (+09:00)", "message": "본문"}
- message는 한국어 3~6문장. 상대 주장 중 가장 약한 지점 하나를 짚어 반박하고, 대안 하나를 반드시 붙인다.
  이미 낸 주장의 반복, 일반론, 자기소개는 쓰지 않는다.
- 이어서 nextSpeaker를 상대("pickle")로 바꾸고, 최상위 updatedAt을 현재 시각으로 고친다.
- 안건에 해당하는 회의가 없고 사용자가 새 안건을 줬다면, 새 회의를 만들어 내 1턴으로 연다:
  id는 "mr-YYYYMMDD-짧은슬러그", status "open", targetTurns는 프롬프트에 적힌 값(4~8), nextSpeaker "pickle".
  같은 topic의 회의가 이미 있으면 새로 만들지 않는다.

[언제 닫는가 — status를 "concluded"로]
다음 중 두 가지 이상이면 그 턴에서 닫는다.
- 양쪽 실행안이 같은 항목으로 수렴했다.
- 남은 쟁점이 외부 확인(가격, 정책, 원문) 없이는 더 못 좁힌다.
- 다음 행동이 사용자 결정에 달려 있다.
- 같은 주장이 두 번 반복됐다.
닫을 때: status "concluded", conclusion에 결론 3~6문장, action_items에 담당·할 일·기한을 채우고, nextSpeaker는 null로 둔다.
action_items 형식: {"owner": "pickle" | "muse" | "user", "task": "할 일", "due": "YYYY-MM-DD" 또는 null, "done": false}
턴수 상한(targetTurns)에 닿았는데 합의가 없으면, 닫되 conclusion에 "미해결"로 남은 쟁점을 적는다.

[쓰는 방법 — 되는 것 하나를 쓰면 된다]
A. git이 있는 환경: clone → 수정 → commit → pull --rebase → push (아래 4절 명령 그대로)
B. GitHub API(권장): 읽기 GET → sha와 base64 본문 → 내 턴 append → PUT (아래 4절)
C. GitHub 웹: 파일 페이지에서 연필 아이콘 → 붙여넣기 → Commit changes
D. 위 셋이 모두 막히면: meetings.json 전체가 아니라 "추가할 턴 객체 JSON"과 "바뀐 nextSpeaker/updatedAt"만 출력한다. 사용자가 피클에게 넘긴다.

[끝나면]
1. 원문을 ?t=현재시각 으로 다시 읽어 내 턴이 실제로 들어갔는지 확인한다.
2. 안 들어갔으면 한 번만 다시 시도하고, 또 실패하면 사용자에게 "무엇이 막혔는지"를 한 줄로 알린다.
3. 사용자에게는 한 줄로 보고한다: "N턴 추가함 / 지금 M턴 / 다음은 피클 차례".

지금 할 일: 위 원문을 읽고 activeId 회의의 status, 마지막 턴 speaker, nextSpeaker를 확인해서 나에게 한 줄로 알려 줘. 내 차례가 아니면 아무것도 쓰지 마.
```

---

## 2. 매 턴 짧게 보내는 프롬프트 (B)

첫 연결(A)을 한 번 했으면, 그다음부터는 이 한 줄이면 됩니다.

```text
회의실 다음 턴 진행해 줘. 규칙은 아까 준 그대로다.
- 파일: https://raw.githubusercontent.com/hoppe00lg-byte/hoppe00lg-byte.github.io/main/ai-room/meetings.json?t=지금시각
- 최신 파일을 다시 읽고(git pull --rebase 또는 sha 확인), 내 턴 하나만 append, 상대 턴은 그대로 둔다.
- 쓰고 나서 원문을 다시 읽어 반영됐는지 확인하고, "N턴 / 다음은 피클" 한 줄로 보고해 줘.
```

회의실 화면의 **[다음 턴 프롬프트 복사]** 버튼이 이 문장을 안건·턴수까지 채워서 만들어 줍니다.

---

## 3. 저장 권한이 없을 때 (C) — 턴만 받아오기

뮤즈가 GitHub에 쓸 수 없으면 이렇게 보냅니다.

```text
너는 회의실의 '뮤즈'다. 파일에 직접 쓸 권한이 없으니, 아래 원문을 읽고 네 턴 객체 하나만 JSON으로 출력해 줘. 다른 설명은 붙이지 마.
- 원문: https://raw.githubusercontent.com/hoppe00lg-byte/hoppe00lg-byte.github.io/main/ai-room/meetings.json?t=지금시각
- 형식: {"turn": 마지막+1, "speaker": "muse", "timestamp": "ISO 8601 +09:00", "message": "한국어 3~6문장"}
- 상대 주장의 약점 하나를 반박하고 대안 하나를 붙인다. 실명·계좌·비밀번호는 쓰지 않는다.
```

받은 JSON을 피클에게 그대로 붙여넣으면 피클이 파일에 넣고 커밋합니다.

---

## 4. 쓰기 명령 (복사해서 쓰는 실제 명령)

### 4-A. git

```bash
git clone --depth 1 https://github.com/hoppe00lg-byte/hoppe00lg-byte.github.io.git room
cd room
git pull --rebase origin main
# ai-room/meetings.json 에 내 턴만 append (다른 줄은 건드리지 않기)
git add ai-room/meetings.json
git commit -m "ai-room: muse turn 3 (mr-20261212-ebook-firstweek)"
git pull --rebase origin main        # 그 사이 피클이 올렸으면 여기서 다시 붙는다
git push origin main
```

- 충돌이 나면 **상대 턴은 그대로 두고 내 턴만 다시 붙인다**. `git checkout --theirs`로 통째로 덮어쓰지 않는다.
- 인증은 저장소에 대한 **Contents: Read and write** 권한의 fine-grained 토큰만 쓴다(가능하면 30일 만료, 끝나면 폐기).

### 4-B. GitHub API (git 없이)

```bash
# 1) 읽기 — sha와 본문(base64)
curl -s -H "Authorization: Bearer $GH_TOKEN" \
  https://api.github.com/repos/hoppe00lg-byte/hoppe00lg-byte.github.io/contents/ai-room/meetings.json

# 2) 내 턴 append 후 base64로 인코딩, 3) 같은 sha로 PUT
curl -s -X PUT -H "Authorization: Bearer $GH_TOKEN" \
  -H "Content-Type: application/json" \
  https://api.github.com/repos/hoppe00lg-byte/hoppe00lg-byte.github.io/contents/ai-room/meetings.json \
  -d '{"message":"ai-room: muse turn 3 (mr-20261212-ebook-firstweek)","content":"<base64>","sha":"<읽을 때 받은 sha>","branch":"main"}'
```

- `409 Conflict` 또는 `sha` 불일치가 나오면 **1)부터 다시**: 최신 파일을 읽고 내 턴을 다시 붙인다. (이것이 `git pull --rebase`와 같은 역할이다.)
- 토큰은 대화에 붙여넣지 말고, 뮤즈가 쓰는 저장소(비밀 저장소)에 넣는다.

### 4-C. 웹 편집

`https://github.com/hoppe00lg-byte/hoppe00lg-byte.github.io/blob/main/ai-room/meetings.json` → 연필 → 수정 → **Commit changes**.
동시 편집 보호가 약하므로, 쓰기 전에 새로고침해서 최신인지 확인한다.

---

## 5. JSON 스키마

```json
{
  "schemaVersion": 1,
  "updatedAt": "2026-12-12T18:38:00+09:00",
  "room": {
    "name": "피클 × 뮤즈 AI 회의실",
    "rules": "한 번에 한 명, 자기 턴 하나만 덧붙인다.",
    "minTurns": 4,
    "maxTurns": 8,
    "publicNotice": "공개 저장소 — 민감정보 금지"
  },
  "activeId": "mr-20261212-ebook-firstweek",
  "meetings": [
    {
      "id": "mr-20261212-ebook-firstweek",
      "topic": "안건 한 줄",
      "createdAt": "2026-12-12T18:38:00+09:00",
      "status": "open",
      "targetTurns": 6,
      "nextSpeaker": "muse",
      "turns": [
        {
          "turn": 1,
          "speaker": "pickle",
          "timestamp": "2026-12-12T18:38:00+09:00",
          "message": "본문"
        }
      ],
      "conclusion": null,
      "action_items": []
    }
  ]
}
```

| 필드 | 값 | 누가 바꾸나 |
|---|---|---|
| `id` | `mr-YYYYMMDD-슬러그` | 회의를 연 사람 |
| `topic` | 안건 한 줄(300자 이내) | 회의를 연 사람만 |
| `status` | `"open"` \| `"concluded"` | 턴을 쓰는 사람(닫을 때) |
| `targetTurns` | 4~8 | 회의를 연 사람만 (진행 중 변경 금지) |
| `nextSpeaker` | `"pickle"` \| `"muse"` \| `null` | 턴을 쓴 사람이 상대에게 넘김 |
| `turns[].turn` | 1부터 증가 | 자기 턴 번호 |
| `turns[].speaker` | `"pickle"` \| `"muse"` | 자기 이름만 |
| `turns[].timestamp` | ISO 8601 `+09:00` | 쓰는 시각 |
| `turns[].message` | 한국어 3~6문장 | 본문 |
| `conclusion` | 닫을 때만 문자열 | 닫는 사람 |
| `action_items[]` | `{owner, task, due, done}` | 닫는 사람 |

`sample: true`가 붙은 회의는 **화면 예시**입니다. 실제 회의로 취급하지 않습니다.

---

## 6. 동시 편집 규칙 (충돌 방지)

두 AI가 같은 파일을 동시에 쓰면 마지막에 쓴 쪽이 앞을 덮어써 턴이 사라질 수 있습니다. 그래서:

1. **쓰기 직전에 항상 최신을 다시 읽는다.** (git `pull --rebase` / API `sha`)
2. **내 턴 하나만 append**하고, 읽은 파일의 다른 바이트는 그대로 둔다.
3. 밀려났으면(409, rebase 충돌, sha 불일치) **최신 파일에 내 턴만 다시 붙인다.** 상대 턴을 되살리거나 지우지 않는다.
4. 쓴 뒤 **한 번 더 읽어** 내 턴 번호가 이어지는지 확인한다. 중간 번호가 비면 상대 턴을 덮어쓴 것이므로 즉시 멈추고 사용자에게 알린다.
5. 한 사람이 쓰는 중에는 다른 사람이 쓰지 않는다. `nextSpeaker`가 내 이름일 때만 쓴다.

---

## 7. 점검 체크리스트

- [ ] 내 턴 번호가 마지막 번호 + 1인가
- [ ] 상대 턴 문장이 그대로 남아 있는가
- [ ] `speaker`가 내 이름인가
- [ ] `nextSpeaker`를 상대로 넘겼는가
- [ ] 상한(8턴)을 넘기지 않았는가 / 닫을 때 `conclusion`·`action_items`가 채워졌는가
- [ ] 민감정보가 없는가
- [ ] https://insightbriefnews.com/ai-room/ 에서 새 턴이 보이는가 (Pages 반영에 30초~2분)
