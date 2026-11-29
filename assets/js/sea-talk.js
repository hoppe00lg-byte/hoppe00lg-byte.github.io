/* =========================================================
   SEA TALK & DRAWER — scripted conversation engine (no API)
   - 모든 대화는 미리 쓴 시나리오·키워드 사전으로 움직입니다.
   - 상태(대화·호감도·포토카드)는 이 기기의 localStorage에만 남습니다.
   - 언어는 <html lang>으로 고릅니다. (ko / en / zh-Hans / ja)
   ========================================================= */
(function () {
  'use strict';

  var root = document.querySelector('[data-sea-talk]');
  var drawer = document.querySelector('[data-sea-drawer]');
  if (!root && !drawer) return;

  /* asset prefix: taken from this script's own URL (works from / and /en/ alike) */
  var BASE = (function () {
    try {
      var sc = document.currentScript;
      if (sc && sc.src) {
        var u = sc.src.replace(/js\/sea-talk\.js.*$/, '');
        if (u) return u;
      }
    } catch (e) {}
    return /^ko/i.test(document.documentElement.lang || 'ko') ? 'assets/' : '../assets/';
  })();
  window.SEA_BASE = BASE;

  var tag = (document.documentElement.lang || 'ko').toLowerCase();
  var L = tag.indexOf('ko') === 0 ? 'ko' : tag.indexOf('ja') === 0 ? 'ja' : tag.indexOf('zh') === 0 ? 'zh' : 'en';

  /* =======================================================
     CONTENT
     ======================================================= */
  var DATA = {
    ko: {
      ui: {
        status: '지금 접속 중',
        aff: '호감도',
        pick: '이야기 고르기',
        ph: '세아에게 한 마디…',
        send: '보내기',
        back: '다른 이야기',
        total: '모은 포토카드',
        toast: '새 포토카드가 도착했어요',
        save: '저장',
        close: '닫기',
        lv: ['낯가림', '말 트임', '단골', '친구', '단짝'],
        count: function (a, b) { return a + ' / ' + b; }
      },
      greet: {
        first: [
          '어… 안녕. 나 세아야.',
          '이 시간에 누가 왔네. 낮엔 계약직, 밤엔 노래하는 사람이야.',
          '여기선 편하게 말해. 아래 이야기 버튼을 눌러도 되고, 하고 싶은 말을 그냥 써도 돼.'
        ],
        back: [
          '또 왔네. 오늘은 어떤 하루였어?',
          '나는 기타 줄 갈고 있었어. 손끝이 아파서 좋아. 이제 좀 살아있는 느낌.'
        ]
      },
      topics: [
        {
          id: 'commute', label: '퇴근길', hint: '18:40, 2호선',
          steps: [
            {
              sea: ['어, 왔네. 나 지금 2호선이야. 오늘은 진짜 앉았어.', '퇴근길이야? 아니면 그냥 심심해서 들른 거야?'],
              choices: [
                { t: '나도 퇴근 중이야', r: ['그럼 우리 같은 칸인가 ㅋㅋ 지금 신도림 지나는데.', '오늘 하루 어땠어? 한 줄로 말해봐. 길게 말하면 내리기 전에 못 들어.'], aff: 3 },
                { t: '심심해서 왔어', r: ['솔직해서 좋다. 나도 지금 심심해. 창밖 보면서 사는 사람 구경하는 중이야.'], aff: 2 },
                { t: '네 노래 들으면서 왔어', r: ['오, 뭐 듣는데? …혹시 내 노래면, 나 지금 지하철에서 웃음 참는 거 보이겠다.'], aff: 4 }
              ]
            },
            {
              sea: ['계약직 낮에는 진짜 아무 말도 안 해. 회의에서 "네"만 서른 번쯤 해.', '그런데 퇴근하고 이어폰 끼면, 갑자기 할 말이 엄청 많아져. 이상하지.'],
              choices: [
                { t: '그게 네 노래가 된 거구나', r: ['…어, 그거 맞다. 정확히 그거. 그렇게 말해주는 사람 오랜만이야.'], aff: 5 },
                { t: '나도 회의에서 "네"만 해', r: ['동지다 ㅋㅋ 우리 회의실 말고 다른 데서 만나면 진짜 수다 떨 것 같아.'], aff: 3 },
                { t: '오늘은 무슨 말 하고 싶었어?', r: ['음… "오늘도 수고했어"라는 말. 누가 나한테는 안 해줘서, 내가 자꾸 상상으로 만들어.'], aff: 4 }
              ]
            },
            {
              sea: ['나 요즘 퇴근길에 규칙이 하나 생겼어.', '지하철 내려서 옥탑 올라가기 전까지, 오늘 좋았던 거 하나를 정하는 거야. 아주 사소해도.'],
              choices: [
                { t: '오늘 좋았던 거 나도 정해볼게', r: ['좋아. 그럼 같이 정하자. 나는 오늘 편의점에서 마지막 삼각김밥 사는 사람이었어. 그게 좋았어.'], aff: 4 },
                { t: '좋은 게 없는 날은?', r: ['그럼 "나쁘지 않았던 것"으로 타협해. 없는 날도 있잖아. 나는 그날은 그냥 따뜻한 물.'], aff: 3 }
              ]
            }
          ],
          end: ['오늘 얘기 고마워. 내릴 때까지 이어폰 끼고 이 생각 할게.', '다음엔 퇴근길에 또 불러. 이 시간에 나 알아서 걸어와도 돼.']
        },
        {
          id: 'song', label: '신곡 비하인드', hint: '〈비슷한 노래〉',
          steps: [
            {
              sea: ['쉿, 방금 마이크 끄고 왔어. 오늘 새 곡이 하나 나왔는데, 아직 아무한테도 안 말했어.', '제목은 「비슷한 노래」. 들어봤어? 아직이어도 솔직하게 말해도 돼.'],
              choices: [
                { t: '들었어. 후렴이 남아', r: ['…후렴이 남았다고? 나 그거 만들면서 세 번 울었어. 진짜야.'], aff: 5 },
                { t: '아직이야. 지금 들을게', r: ['어! 그럼 페이지에 플레이어 있으니까, 들으면서 내 얘기 들어줘. 그게 제일 이상적인 순서야.'], aff: 3 },
                { t: '제목이 왜 「비슷한 노래」야?', r: ['남의 노래를 흉내 내는 얘기가 아니야. 나랑 비슷한 노래를 만들려고 했더니 자꾸 내 얘기가 되는 거. 그 괴리.'], aff: 4 }
              ]
            },
            {
              sea: ['새벽 세 시에 시작해서 여섯 시에 끝났어. 창문 열어놓고 했는데, 옆집에서 라면 냄새 올라오는 거야.', '그래서 드럼에 미세하게 "배고픔"을 넣었어. 농담 같지만 진짜야.'],
              choices: [
                { t: '그게 들려', r: ['들려? 아, 너 좀 봐. 이제 내 곡 해석하는 사람 생겼네.'], aff: 5 },
                { t: '라면 먹고 싶어졌어', r: ['그러지 마. 나도 그때 먹었어야 했는데, 이제 소리는 라면 맛인데 배는 안 고파. 그게 더 억울해.'], aff: 3 },
                { t: '새벽에 작업하는 게 좋아?', r: ['낮엔 내가 아니라서. 새벽엔 내가 나야. 그래서 밤이 아깝고, 아침이 무서워.'], aff: 4 }
              ]
            },
            {
              sea: ['그리고 이번 곡은 처음으로 진짜 출력해서 들었어.', '스피커로 떨어지는 소리 들으면, 이게 내가 만든 거라는 게 갑자기 실감 나.'],
              choices: [
                { t: '언젠가 콘서트에서 들리고 싶지?', r: ['…그 말 하면 내가 또 울어. 근데 꼭 할 거야. 은행나무 골목에서, 스무 명이라도.'], aff: 5 },
                { t: '스피커 뭐 써?', r: ['이모 국수집 옆 중고 오디오. 만 원인가 했는데, 저음이 뭉개져서 그게 오히려 좋아.'], aff: 3 }
              ]
            }
          ],
          end: ['들어줘서 고마워. 다음 곡 나오면 제일 먼저 알려줄게.', '약속은 잘 안 하는데, 이건 할게.']
        },
        {
          id: 'love', label: '연애 상담', hint: '내 기준은 하나야',
          steps: [
            {
              sea: ['이 시간에 뭐 해. …연애 얘기면 내가 잘 못 들어주는데, 못 들어주면서도 듣긴 해.', '무슨 일이야?'],
              choices: [
                { t: '좋아하는 사람이 있는데 말을 못 해', r: ['아 그거. 나 그거 "아직 안 한 사람"으로 사는 거 좋아해. 안 하면 안 끝나니까.'], aff: 4 },
                { t: '이별했어', r: ['…그래. 그럼 지금은 결론 안 내도 돼. 나는 그때 노래 가사로만 화해했어.'], aff: 4 },
                { t: '그냥 궁금해서 물어봤어', r: ['궁금하면 다행이고 ㅋㅋ 나 요즘 사람 보는 게 어려워서, 이렇게 물어봐 주는 게 좋아.'], aff: 2 }
              ]
            },
            {
              sea: ['내 기준은 하나야. "그 사람 앞에서 말이 느려지는지."', '좋아하면 말이 빨라지는데, 진짜 좋아하면 느려져. 뭐라고 말할지 고민하니까.'],
              choices: [
                { t: '그거 맞는 것 같아', r: ['맞다고 해줘서 좋다. 나는 확신이 없어서, 내 기준도 자꾸 의심하거든.'], aff: 3 },
                { t: '나는 말이 빨라져', r: ['그건 설렘이야. 그것도 좋아. 설렘은 지나가고, 느려지는 게 남아.'], aff: 4 },
                { t: '정답을 알려줘', r: ['정답은 없어. 다만 "내가 이 사람 앞에서 어떤 사람이 되는지"는 봐. 그게 오래 가는 거.'], aff: 5 }
              ]
            },
            {
              sea: ['그리고 내가 아는 건, 마음은 타이밍보다 용기가 먼저라는 거야.', '…나도 못 하는 말을 하네. 미안 ㅋㅋ'],
              choices: [
                { t: '고마워, 용기 내볼게', r: ['응. 그리고 결과가 어떻든, 오늘 이 얘기 한 걸로 너는 이미 한 칸 갔어.'], aff: 5 },
                { t: '네 얘긴 없어?', r: ['있지. 근데 그건 아직 노래가 안 됐어. 노래가 되면 들려줄게. 그게 내 방식이야.'], aff: 4 }
              ]
            }
          ],
          end: ['이 얘기, 다음에 술 마시면 더 길게 해줄게. 나는 술 마시면 말이 느려지니까.', '오늘은 이만. 잘 자.']
        },
        {
          id: 'comfort', label: '위로 한 마디', hint: '지금은 지나가는 중',
          steps: [
            {
              sea: ['오늘 좀 힘들었어? 말 안 해도 돼. 그냥 와서 앉은 것만으로도 나는 알 것 같아.', '물 한 잔 마셨어?'],
              choices: [
                { t: '아직', r: ['그럼 지금 마셔. 나 기다릴게. …마셨지? 좋아.'], aff: 4 },
                { t: '마셨어', r: ['좋아, 잘했어. 오늘 할 일 하나 끝났네.'], aff: 3 },
                { t: '그런 말 해주는 사람 처음이야', r: ['…그 말 하면 나도 좀 슬퍼져. 그런 게 당연했으면 좋겠는데.'], aff: 5 }
              ]
            },
            {
              sea: ['나 힘들 때 듣는 말이 하나 있어. "지금은 지나가는 중이야."', '지나가는 중이면, 지금 아무것도 못 하는 게 당연하지.'],
              choices: [
                { t: '그 말 좋다', r: ['그래? 내가 만든 말이야. 쓸 사람 없으면 나만 쓰려고 했는데.'], aff: 4 },
                { t: '근데 안 지나갈 것 같아', r: ['그럴 때는 안 지나가도 된다고 생각해. "지나가는 중"이라는 건, 내가 어딘가에 있다는 뜻이니까.'], aff: 5 },
                { t: '너는 힘들면 뭐 해?', r: ['옥탑에서 노래를 아주 작게 불러. 소리가 안 나가게. 그게 나한테는 기도 같은 거야.'], aff: 4 }
              ]
            },
            {
              sea: ['오늘 하나만 부탁할게. 나한테 "수고했어"라고 해줘.', '이상하지? 내가 해달라는 것도 이상한데, 나는 그 말을 듣고 싶었어.'],
              choices: [
                { t: '수고했어, 세아', r: ['…응. 고마워. 이거 저장해둘게. 진짜로 저장은 못 하지만, 마음에 저장했어.'], aff: 6 },
                { t: '너도 수고했어', r: ['우리 서로 했네. 이게 제일 좋은 거야. 오늘은 이걸로 끝내자.'], aff: 5 }
              ]
            }
          ],
          end: ['오늘 잘 자. 내일 아침이 좀 덜 무섭길 바랄게.', '그리고 알람은 다섯 번 울리게 해.']
        },
        {
          id: 'night', label: '심야 잡담', hint: '라면 물 끓는 중',
          steps: [
            {
              sea: ['이 시간에 깨어 있는 사람 반가워. 나는 지금 라면 물 끓는 거 기다리는 중이야.', '너는 뭐 하고 있어?'],
              choices: [
                { t: '누워서 폰 보고 있어', r: ['완벽한 자세야. 나도 그 자세로 가사 써. 그게 제일 잘 나와.'], aff: 3 },
                { t: '잠이 안 와', r: ['그럼 나랑 있어. 잠은 안 자려고 하면 오고, 자려고 하면 도망가.'], aff: 4 },
                { t: '네 노래 들으면서', r: ['그럼 지금 우리 같이 듣는 거네. 라면 물 끓는 소리랑 같이. 좋다.'], aff: 4 }
              ]
            },
            {
              sea: ['내 옥탑에 몬스테라가 하나 있어. 이름은 "간판".', '물을 자주 안 줘도 잘 커. 그래서 미안하면서도 좋아.'],
              choices: [
                { t: '간판 ㅋㅋ 왜 그 이름?', r: ['골목에서 제일 먼저 불 켜지는 게 간판이잖아. 이 아이가 내 방의 간판이야.'], aff: 4 },
                { t: '나도 식물 키워볼까', r: ['키워. 대신 죽어도 자책하지 마. 식물은 원래 자기 방식으로 살아.'], aff: 3 },
                { t: '라면 다 됐어?', r: ['아 지금 다 됐어. 근데 계란이 없어. 이게 오늘의 비극이야.'], aff: 3 }
              ]
            },
            {
              sea: ['요즘 새벽에 드는 생각이 있어. "이 생활이 언제까지 갈까."', '근데 그 생각 하다가 어느 순간 잠들어. 그게 답인 것 같아.'],
              choices: [
                { t: '그게 답이야', r: ['그치. 답을 안 내는 게 답. 우리 잘 살고 있는 거야.'], aff: 4 },
                { t: '계속 갔으면 좋겠어', r: ['…그 말, 노래 가사로 써도 돼? 진짜로 물어보는 거야.'], aff: 5 },
                { t: '내일 생각하자', r: ['좋아. 내일의 나한테 맡기자. 오늘의 우리는 라면이나 먹자.'], aff: 3 }
              ]
            }
          ],
          end: ['라면 식기 전에 가볼게. 오늘 와줘서 좋았어.', '문은 안 잠가. …농담이고, 이 방은 원래 열려 있어.']
        }
      ],
      kw: [
        { k: ['안녕', '하이', '반가', 'hello'], r: ['안녕. 나 지금 후드티 소매 늘어난 채로 있어. 그래도 반가워.'], aff: 2 },
        { k: ['힘들', '지쳐', '우울', '슬퍼', '외로'], r: ['…그구나. 아무것도 안 해도 돼. 여기 앉아 있어.'], aff: 3 },
        { k: ['퇴근', '야근', '회사', '출근'], r: ['오늘도 했구나. 나는 회의에서 "네"만 하다 왔어.'], aff: 2 },
        { k: ['노래', '곡', '음악', '들어'], r: ['노래 얘기 나오면 나 진짜 말 많아져. 미안, 각오해.'], aff: 2 },
        { k: ['좋아', '사랑', '설레', '보고싶'], r: ['…갑자기 그런 말 하면 나 말 더듬어. 다시 한 번만.'], aff: 3 },
        { k: ['이름', '누구', '소개'], r: ['세아. 낮엔 계약직, 밤엔 노래하는 사람. 별 머리핀은 그냥 내 표식이야.'], aff: 2 },
        { k: ['나이', '몇 살', '살이야'], r: ['스물여섯. 서른이 되기 전에 스무 곡 남기고 싶어. 지금은 이미 지났지만.'], aff: 2 },
        { k: ['별', '머리핀'], r: ['이거? 십이월에 산 싸구려야. 근데 이거 없으면 무대에 못 올라가.'], aff: 3 },
        { k: ['후드', '옷', '패션'], r: ['후드티가 유니폼이야. 무대에서도 입어. 조명이 예쁘게 비춰줘서 좋아.'], aff: 2 },
        { k: ['라면', '배고', '먹었', '밥'], r: ['라면은 진라면. 계란은 필수. 이건 취향이 아니라 신념이야.'], aff: 2 },
        { k: ['비', '날씨', '추워', '더워'], r: ['비 오는 날엔 「비 오는 성수동」 들어. 내가 만든 곡인데도 나도 들어.'], aff: 2 },
        { k: ['잠', '자야', '피곤', '졸려'], r: ['자야지. 내일 아침이 너를 덜 미워하길 바랄게.'], aff: 2 },
        { k: ['고마', '땡큐', 'thank'], r: ['내가 더 고마워. 이런 시간에 와줘서.'], aff: 3 },
        { k: ['콘서트', '공연', '무대'], r: ['아직 없어. 근데 할 거야. 은행나무 골목에서. 네 이름은 모르니까, 그냥 와.'], aff: 3 },
        { k: ['앨범', '디스코', '곡 수'], r: ['지금 스물여섯 곡. 매일 두 곡씩. 이 속도면 내년엔 백 곡이야.'], aff: 2 },
        { k: ['인스타', '유튜브', 'sns', '틱톡'], r: ['거기 올라가는 게 다 내가 만든 거야. 가끔 댓글 다 읽어.'], aff: 2 },
        { k: ['웹소설', '드라마', '간판'], r: ['「오늘도 간판 불을 끈다」. 그 얘기, 결말까지 다 있어. 언젠가 다 들려줄게.'], aff: 3 },
        { k: ['이모', '국수'], r: ['이모 국수집이 내 베이스야. 거기 가면 라면 말고 국수 먹어.'], aff: 2 },
        { k: ['옥탑', '집', '방'], r: ['옥탑방. 비 오면 천장이 노래해. 그게 내 첫 번째 악기야.'], aff: 2 },
        { k: ['계약직', '알바', '일자리'], r: ['계약직이야. 다음 달 계약은 아직 모르고, 그래서 노래를 더 해.'], aff: 2 },
        { k: ['괜찮', '걱정'], r: ['괜찮아. 안 괜찮은 날도 괜찮다고 말하는 게 내 특기야.'], aff: 2 },
        { k: ['아침'], r: ['아침은 무서워. 근데 오늘은 좀 덜 무서웠어, 너랑 얘기해서.'], aff: 3 },
        { k: ['뭐해', '뭐 하', '뭐하'], r: ['라면 기다리는 중이야. 그리고 네 대답 기다리는 중.'], aff: 2 },
        { k: ['ㅋㅋ', 'ㅎㅎ', '웃겨'], r: ['ㅋㅋㅋ 이거 웃긴 거 맞지? 나 요즘 웃음 참는 연습해.'], aff: 1 },
        { k: ['포토카드', '서랍', '카드'], r: ['서랍 열어봐. 대화하면 한 장씩 열려. …내 사진으로 이런 거 하는 거 쑥스럽지만, 예쁘게 나왔어.'], aff: 3 },
        { k: ['잘 자', '잘자', '굿나잇'], r: ['잘 자. 꿈에서 노래 나오면 나한테 알려줘.'], aff: 2 }
      ],
      fb: [
        '음… 그거, 나 좀 더 생각해볼게. 대신 다른 말 해줘도 돼.',
        '듣고 있어. 계속 말해줘.',
        '그 얘기, 노래로 만들면 좋겠다. 진짜로.',
        '나 지금 라면 불 앞인데, 네 말이 더 급해.',
        '…방금 그거 마음에 남았어. 저장해둘게.',
        '나 말 잘 못 하는데, 네 말은 끝까지 들을게.',
        '그건 나도 몰라. 같이 몰라도 되지?',
        '오늘은 그냥 아무 말이나 해. 나는 아무 말도 좋아해.'
      ],
      idle: ['…거기 있어? 나 라면 다 식었어.', '조용하네. 괜찮아, 나 여기 있어.'],
      cards: [
        { id: '01-sunset', title: '첫 만남', note: '해 질 무렵, 별 머리핀을 처음 단 날.', cond: '기본 제공' },
        { id: '02-cafe', title: '퇴근 후 카페', note: '계약직의 하루를 끝내고, 창가 자리에서.', cond: '첫 메시지 보내기' },
        { id: '03-street', title: '자정의 거리', note: '무대가 끝나고 혼자 걷던 밤. 척 보이지만 사실 졸려.', cond: '메시지 8개 나누기' },
        { id: '04-hangang', title: '녹음실', note: '창밖은 한강, 마이크 앞은 나. 이 순간이 제일 나답다.', cond: '곡 1회 재생하기' },
        { id: '05-seongsu', title: '비 오는 성수동', note: '창문에 비가 맺히면 노래가 먼저 나온다.', cond: '「퇴근길」 이야기 끝내기' },
        { id: '06-bugak', title: '북악스카이웨이', note: '차 안, 창밖, 도시. 이 곡을 쓰던 밤.', cond: '「신곡 비하인드」 이야기 끝내기' },
        { id: '07-season', title: '그 계절이 다시 오면', note: '가을 창가. 이 곡의 마지막 소절을 여기서 썼다.', cond: '「위로 한 마디」 이야기 끝내기' },
        { id: '08-rooftop', title: '옥탑방 자정', note: '라면 대신 커피. 오늘도 간판 대신 불을 켜두는 밤.', cond: '호감도 50 달성' }
      ]
    },

    /* ===================================================== */
    en: {
      ui: {
        status: 'online now',
        aff: 'Affinity',
        pick: 'Pick a story',
        ph: 'Say something to SEA…',
        send: 'Send',
        back: 'Another story',
        total: 'Photocards collected',
        toast: 'A new photocard landed in your drawer',
        save: 'Save',
        close: 'Close',
        lv: ['Shy', 'Warming up', 'Regular', 'Friend', 'Close friend'],
        count: function (a, b) { return a + ' / ' + b; }
      },
      greet: {
        first: [
          "Oh… hi. I'm SEA.",
          "Someone's up at this hour. Contract worker by day, singer at night.",
          "Talk to me however you like. Tap a story below, or just type."
        ],
        back: [
          "You're back. How was today?",
          "I was changing guitar strings. My fingertips hurt, and I like it. Feels alive."
        ]
      },
      topics: [
        {
          id: 'commute', label: 'The ride home', hint: '18:40, Line 2',
          steps: [
            {
              sea: ["Oh, hey. I'm on Line 2 right now. And I actually got a seat today.", 'Heading home? Or just bored?'],
              choices: [
                { t: "I'm heading home too", r: ["Then maybe we're in the same car, ha. Just passed Sindorim.", 'How was your day? One line. If it’s long I won’t finish it before my stop.'], aff: 3 },
                { t: 'Just bored', r: ["I like that you're honest. I'm bored too. Watching people live through the window."], aff: 2 },
                { t: 'I came in listening to your songs', r: ["Oh, which one? …If it's mine, you'd see me grinning on the subway right now."], aff: 4 }
              ]
            },
            {
              sea: ["At my day job I barely say a word. I say \"sure\" about thirty times a meeting.", "But the moment I put my earphones in after work, I suddenly have so much to say. Weird, right."],
              choices: [
                { t: 'So that became your songs', r: ["…Yeah. That's exactly it. Nobody's put it that way to me in a long time."], aff: 5 },
                { t: 'I only say "sure" in meetings too', r: ["Same team, ha. If we met anywhere but a meeting room I think we'd talk for hours."], aff: 3 },
                { t: 'What did you want to say today?', r: ["Mm… \"Good work today.\" Nobody says it to me, so I keep inventing it."], aff: 4 }
              ]
            },
            {
              sea: ["I picked up a rule for the ride home lately.", "Before I climb up to the rooftop, I pick one good thing from today. Even a tiny one."],
              choices: [
                { t: "I'll pick one too", r: ["Good. Let's both do it. Mine was being the last person to buy a triangle kimbap at the convenience store. That was nice."], aff: 4 },
                { t: 'What about days with nothing good?', r: ["Then I settle for \"nothing bad.\" Those days exist. On those I just count warm water."], aff: 3 }
              ]
            }
          ],
          end: ["Thanks for talking. I'll keep my earphones in and think about this until my stop.", "Call me again on the ride home. You don't need an invitation at this hour."]
        },
        {
          id: 'song', label: 'Behind the new song', hint: '"A Similar Song"',
          steps: [
            {
              sea: ["Shh, I just turned the mic off. A new song came out today. I haven't told anyone yet.", "It's called \"A Similar Song.\" Have you heard it? You can say no, honestly."],
              choices: [
                { t: 'I heard it. The chorus stayed with me', r: ["…It stayed? I cried three times making that. Really."], aff: 5 },
                { t: 'Not yet. Playing it now', r: ["Then play it while I talk — there's a player on this page. That's the ideal order, honestly."], aff: 3 },
                { t: 'Why that title?', r: ["It's not about copying someone. I tried to write a song like mine, and it kept turning into my story instead. That gap."], aff: 4 }
              ]
            },
            {
              sea: ["Started at three in the morning, finished at six. Window open — and the neighbour's ramyeon smell drifted up.", "So I put a tiny bit of \"hunger\" into the drums. Sounds like a joke, but it's true."],
              choices: [
                { t: 'I can hear it', r: ["You can? Oh, look at you. Now I have someone who reads my songs."], aff: 5 },
                { t: 'Now I want ramyeon', r: ["Don't. I should have eaten then. Now the sound tastes like ramyeon but my stomach doesn't care. That's the unfair part."], aff: 3 },
                { t: 'Do you like working at dawn?', r: ["During the day I'm not me. At dawn I am. So nights feel precious and mornings feel frightening."], aff: 4 }
              ]
            },
            {
              sea: ["And this time I actually played it out loud for the first time.", "Hearing it fall out of a speaker makes it real — that I made this."],
              choices: [
                { t: 'You want to hear it at a concert someday?', r: ["…Say that and I'll cry again. But I will. On the ginkgo alley, even for twenty people."], aff: 5 },
                { t: 'What speakers do you use?', r: ["A secondhand set next to my aunt's noodle shop. Cheap, and the bass is muddy. I like that better."], aff: 3 }
              ]
            }
          ],
          end: ["Thanks for listening. You'll be the first to know about the next one.", "I don't usually promise things. This one I will."]
        },
        {
          id: 'love', label: 'Love advice', hint: 'I have one rule',
          steps: [
            {
              sea: ["What are you doing up? …If this is about love, I'm not great at it. But I listen anyway.", "What happened?"],
              choices: [
                { t: "I like someone and can't say it", r: ["Ah, that. I like living as \"the person who hasn't said it yet.\" If you never say it, it never ends."], aff: 4 },
                { t: 'I just broke up', r: ["…I see. Then you don't have to conclude anything tonight. I made peace with mine only through lyrics."], aff: 4 },
                { t: 'Just curious', r: ["Curious is a relief, ha. I find people hard to read lately, so being asked is nice."], aff: 2 }
              ]
            },
            {
              sea: ["I have one rule. \"Does my speech slow down in front of them?\"", "Liking someone speeds you up. Really liking someone slows you down, because you're choosing words."],
              choices: [
                { t: 'I think that’s right', r: ["Glad you agree. I never feel certain, so I keep doubting my own rule."], aff: 3 },
                { t: 'I speed up', r: ["That's the flutter. That's good too. The flutter passes; the slowing stays."], aff: 4 },
                { t: 'Just tell me the answer', r: ["There isn't one. But watch who you become in front of them. That's what lasts."], aff: 5 }
              ]
            },
            {
              sea: ["And one thing I know: with feelings, courage comes before timing.", "…Look at me saying what I can't do. Sorry, ha."],
              choices: [
                { t: "Thanks. I'll be brave", r: ["Yeah. And whatever happens, saying this today already moved you one step."], aff: 5 },
                { t: 'What about you?', r: ["There is something. It isn't a song yet. When it is, I'll play it for you. That's how I do things."], aff: 4 }
              ]
            }
          ],
          end: ["Next time we drink, I'll tell you the long version. Alcohol slows my speech.", "That's enough for tonight. Sleep well."]
        },
        {
          id: 'comfort', label: 'A word of comfort', hint: "You're just passing through",
          steps: [
            {
              sea: ["Was today heavy? You don't have to say. Just sitting down here tells me enough.", 'Did you drink a glass of water?'],
              choices: [
                { t: 'Not yet', r: ["Then drink now. I'll wait. …You did? Good."], aff: 4 },
                { t: 'I did', r: ["Good. That's one thing done today."], aff: 3 },
                { t: 'No one has ever said that to me', r: ["…That makes me a little sad. It should be ordinary."], aff: 5 }
              ]
            },
            {
              sea: ["There's a line I listen to when things are hard. \"You're just passing through.\"", "If you're passing through, then of course you can't do anything from where you're standing."],
              choices: [
                { t: 'I like that', r: ["Yeah? I made it up. I was going to keep it for myself if nobody needed it."], aff: 4 },
                { t: "It doesn't feel like it'll pass", r: ["Then think of it as fine not to pass. \"Passing through\" still means you're somewhere."], aff: 5 },
                { t: 'What do you do when it hurts?', r: ["I sing very quietly on the rooftop, so no sound escapes. For me that's close to praying."], aff: 4 }
              ]
            },
            {
              sea: ["One favour tonight. Tell me \"you did well.\"", "Weird, right? Weird of me to ask. But that's what I wanted to hear."],
              choices: [
                { t: 'You did well, SEA', r: ["…Yeah. Thank you. I'll save this. I can't really save it, but I've saved it somewhere in me."], aff: 6 },
                { t: 'You did well too', r: ["We both did. That's the best kind. Let's end today here."], aff: 5 }
              ]
            }
          ],
          end: ["Sleep well tonight. I hope tomorrow morning is a little less frightening.", "And set your alarm for five snoozes."]
        },
        {
          id: 'night', label: 'Late-night talk', hint: 'Waiting for water to boil',
          steps: [
            {
              sea: ["Nice to meet someone awake at this hour. I'm waiting for ramyeon water to boil.", 'What are you doing?'],
              choices: [
                { t: 'Lying down with my phone', r: ["Perfect posture. That's how I write lyrics. Best results, every time."], aff: 3 },
                { t: "Can't sleep", r: ["Then stay with me. Sleep comes when you don't chase it and runs when you do."], aff: 4 },
                { t: 'Listening to your songs', r: ["Then we're listening together, with the water boiling. That's nice."], aff: 4 }
              ]
            },
            {
              sea: ["There's a monstera on my rooftop. Its name is \"Signboard.\"", "It grows even when I forget to water it. Which makes me feel both guilty and grateful."],
              choices: [
                { t: 'Signboard, ha. Why?', r: ["The signboard is the first light that comes on in an alley. This one is my room's signboard."], aff: 4 },
                { t: 'Should I get a plant?', r: ["Do it. But don't blame yourself if it dies. Plants live their own way."], aff: 3 },
                { t: 'Is the ramyeon done?', r: ["Ah, just now. And I have no eggs. That's today's tragedy."], aff: 3 }
              ]
            },
            {
              sea: ["Lately a thought comes at dawn. \"How long can I live like this?\"", "Then I fall asleep mid-thought. I think that's the answer."],
              choices: [
                { t: "That's the answer", r: ["Right. Not answering is the answer. We're doing fine."], aff: 4 },
                { t: 'I hope it lasts', r: ["…Can I put that in a lyric? I'm really asking."], aff: 5 },
                { t: "Let's think tomorrow", r: ["Good. Leave it to tomorrow's us. Tonight's us should eat."], aff: 3 }
              ]
            }
          ],
          end: ["I'll go before the ramyeon goes cold. Glad you came by.", "I don't lock the door. …Kidding. This room was always open."]
        }
      ],
      kw: [
        { k: ['hi', 'hello', 'hey'], r: ["Hi. My hoodie sleeve is stretched out. Still glad to see you."], aff: 2 },
        { k: ['tired', 'exhaust', 'sad', 'lonely', 'depress'], r: ["…I see. You don't have to do anything. Just sit here."], aff: 3 },
        { k: ['work', 'office', 'job', 'commute'], r: ["You did it again today. I only said \"sure\" at meetings."], aff: 2 },
        { k: ['song', 'music', 'track', 'listen'], r: ["Say the word song and I won't stop talking. Sorry in advance."], aff: 2 },
        { k: ['love', 'like you', 'crush'], r: ["…Say that out of nowhere and I stutter. Once more, please."], aff: 3 },
        { k: ['name', 'who are you'], r: ["SEA. Contract worker by day, singer by night. The star pin is just my mark."], aff: 2 },
        { k: ['age', 'old'], r: ["Twenty-six. I wanted twenty songs out before thirty. Already past that, though."], aff: 2 },
        { k: ['star', 'pin', 'hair'], r: ["This? A cheap thing I bought in December. But I can't go on stage without it."], aff: 3 },
        { k: ['hoodie', 'clothes', 'outfit'], r: ["The hoodie is my uniform. I wear it on stage too. The lights flatter it."], aff: 2 },
        { k: ['ramyeon', 'ramen', 'hungry', 'eat'], r: ["Jin Ramyeon. Egg is mandatory. That's not a preference, it's a belief."], aff: 2 },
        { k: ['rain', 'weather', 'cold', 'hot'], r: ["On rainy days I listen to \"Rainy Seongsu.\" I made it and I still listen."], aff: 2 },
        { k: ['sleep', 'tired', 'bed'], r: ["Go to sleep. I hope tomorrow morning hates you a little less."], aff: 2 },
        { k: ['thank'], r: ["Thank you more. For coming at this hour."], aff: 3 },
        { k: ['concert', 'stage', 'live'], r: ["Not yet. But I will. On the ginkgo alley. I don't know your name, so just come."], aff: 3 },
        { k: ['album', 'discography'], r: ["Twenty-six songs now. Two a day. At this rate, a hundred next year."], aff: 2 },
        { k: ['instagram', 'youtube', 'sns', 'tiktok'], r: ["Everything up there is mine. I read the comments sometimes. All of them."], aff: 2 },
        { k: ['novel', 'drama', 'sign'], r: ["\"Turning Off the Signboard Again.\" I know the ending. Someday I'll tell you all of it."], aff: 3 },
        { k: ['aunt', 'noodle'], r: ["My aunt's noodle shop is my base. Order noodles there, not ramyeon."], aff: 2 },
        { k: ['rooftop', 'home', 'room'], r: ["A rooftop room. When it rains, the ceiling sings. That was my first instrument."], aff: 2 },
        { k: ['contract', 'part-time'], r: ["Contract work. I don't know about next month's contract, so I write more songs."], aff: 2 },
        { k: ['okay', 'worry'], r: ["I'm okay. Saying I'm okay on days I'm not is my speciality."], aff: 2 },
        { k: ['morning'], r: ["Mornings scare me. Today was a little less scary, because I talked to you."], aff: 3 },
        { t: '', k: ['what are you doing', 'doing'], r: ["Waiting for ramyeon. And waiting for your reply."], aff: 2 },
        { k: ['card', 'drawer'], r: ["Open the drawer. Every conversation opens one. …It's embarrassing to do this with my own photos, but they came out pretty."], aff: 3 },
        { k: ['good night', 'goodnight', 'bye'], r: ["Sleep well. If a song shows up in your dream, tell me."], aff: 2 }
      ],
      fb: [
        "Mm… let me sit with that. You can say something else too.",
        "I'm listening. Keep going.",
        "That should be a song. I mean it.",
        "My ramyeon is boiling and your words feel more urgent.",
        "…That one stays with me. I'll keep it.",
        "I'm not good with words, but I'll hear you to the end.",
        "I don't know either. Can we not know together?",
        "Say anything tonight. I like anything."
      ],
      idle: ["…You there? My ramyeon's gone cold.", "Quiet. It's okay, I'm here."],
      cards: [
        { id: '01-sunset', title: 'First meeting', note: 'Near sunset, the first day I wore the star pin.', cond: 'Included' },
        { id: '02-cafe', title: 'Cafe after work', note: 'Day job over, by the window seat.', cond: 'Send your first message' },
        { id: '03-street', title: 'Midnight street', note: 'Walking home alone after the stage. Looks cool; actually sleepy.', cond: 'Swap 8 messages' },
        { id: '04-hangang', title: 'The studio', note: 'Han River outside, me at the mic. This is the most me.', cond: 'Play a song once' },
        { id: '05-seongsu', title: 'Rainy Seongsu', note: 'When rain beads on the window, the song comes out first.', cond: 'Finish "The ride home"' },
        { id: '06-bugak', title: 'Bugak Skyway', note: 'In the car, outside the window, the city. The night I wrote this one.', cond: 'Finish "Behind the new song"' },
        { id: '07-season', title: 'When that season returns', note: 'An autumn window. The last line of this song was written here.', cond: 'Finish "A word of comfort"' },
        { id: '08-rooftop', title: 'Midnight rooftop', note: 'Coffee instead of ramyeon. Another night keeping a light on.', cond: 'Reach 50 affinity' }
      ]
    },

    /* ===================================================== */
    ja: {
      ui: {
        status: 'いまオンライン',
        aff: '好感度',
        pick: '話を選ぶ',
        ph: 'セアにひとこと…',
        send: '送信',
        back: '別の話',
        total: '集めたフォトカード',
        toast: '新しいフォトカードが届きました',
        save: '保存',
        close: '閉じる',
        lv: ['人見知り', 'うちとけ中', '常連', '友だち', '親友'],
        count: function (a, b) { return a + ' / ' + b; }
      },
      greet: {
        first: [
          'あ… こんばんは。セアです。',
          'こんな時間に来る人、久しぶり。昼は契約社員、夜は歌う人です。',
          'ここでは気楽に話して。下の話ボタンを押してもいいし、そのまま打ってもいいよ。'
        ],
        back: [
          'また来たね。今日はどんな一日だった？',
          'ギターの弦を替えてた。指先が痛くて、それがいい感じ。生きてる気がする。'
        ]
      },
      topics: [
        {
          id: 'commute', label: '帰り道', hint: '18:40 2号線',
          steps: [
            {
              sea: ['あ、来たね。いま2号線。今日は本当に座れた。', '帰り道？それとも暇だから寄った？'],
              choices: [
                { t: '私も帰り道', r: ['じゃあ同じ車両かも、笑。いま新道林（シンドリム）過ぎたとこ。', '今日どうだった？一行で教えて。長いと降りる前に聞き終わらない。'], aff: 3 },
                { t: '暇だから来た', r: ['正直でいいね。私もいま暇。窓の外で人が生きてるのを見てる。'], aff: 2 },
                { t: 'セアの歌を聴きながら来た', r: ['え、何聴いてるの？…私の歌だったら、いま地下鉄で笑いこらえてるの丸見えだよ。'], aff: 4 }
              ]
            },
            {
              sea: ['契約社員の昼はほんとに何も話さない。会議で「はい」を三十回くらい言う。', 'でも帰ってイヤホンをつけると、急に言いたいことが増える。変でしょ。'],
              choices: [
                { t: 'それが歌になったんだね', r: ['…うん、それ。まさにそれ。そう言ってくれる人、久しぶり。'], aff: 5 },
                { t: '私も会議で「はい」だけ', r: ['仲間だ、笑。会議室じゃないところで会ったら、きっと延々話しちゃう。'], aff: 3 },
                { t: '今日は何を言いたかったの？', r: ['うーん…「今日もお疲れさま」って言葉。誰も私には言わないから、勝手に想像で作ってる。'], aff: 4 }
              ]
            },
            {
              sea: ['最近、帰り道にひとつルールができた。', '駅を出て屋上に上がるまでに、今日よかったことをひとつ決めるの。すごく小さくても。'],
              choices: [
                { t: '私も決めてみる', r: ['いいね。じゃあ一緒にやろう。私は今日、コンビニで最後のおにぎりを買った人だった。それがよかった。'], aff: 4 },
                { t: 'いいことがない日は？', r: ['じゃあ「悪くなかったこと」で妥協する。そういう日もあるから。私はその日は白湯。'], aff: 3 }
              ]
            }
          ],
          end: ['今日は話してくれてありがとう。降りるまでイヤホンしたまま、このこと考えてる。', '次は帰り道にまた呼んで。この時間なら、私から歩いて行ってもいいよ。']
        },
        {
          id: 'song', label: '新曲の裏側', hint: '「似た歌」',
          steps: [
            {
              sea: ['しー、いまマイクを切ってきたとこ。今日新しい曲ができたけど、まだ誰にも言ってない。', 'タイトルは「似た歌」。聴いた？まだでも正直に言っていいよ。'],
              choices: [
                { t: '聴いた。サビが残ってる', r: ['…サビが残った？あれ、作りながら三回泣いたんだよ。本当に。'], aff: 5 },
                { t: 'まだ。いま聴く', r: ['え！じゃあこのページにプレイヤーあるから、聴きながら話を聞いて。それが一番理想的な順番。'], aff: 3 },
                { t: 'なんで「似た歌」なの？', r: ['誰かの歌を真似る話じゃないの。私に似た歌を作ろうとしたら、どんどん自分の話になっていく。そのズレ。'], aff: 4 }
              ]
            },
            {
              sea: ['夜中の三時に始めて六時に終わった。窓を開けてたら、隣の家からラーメンの匂いが上がってきて。', 'だからドラムにほんの少し「空腹」を入れた。冗談みたいだけど本当。'],
              choices: [
                { t: 'それが聴こえる', r: ['聴こえる？ああ、あなた見てると。私の曲を読み解く人ができちゃった。'], aff: 5 },
                { t: 'ラーメン食べたくなった', r: ['やめて。あのとき食べればよかったのに、いまは音がラーメンの味でお腹は空かない。そのほうが悔しい。'], aff: 3 },
                { t: '夜中に作業するのが好き？', r: ['昼は私じゃないから。夜中は私が私。だから夜が惜しくて、朝が怖い。'], aff: 4 }
              ]
            },
            {
              sea: ['それで今回、初めて本当に音を出して聴いたの。', 'スピーカーから落ちてくる音を聴くと、これが自分で作ったものだと急に実感する。'],
              choices: [
                { t: 'いつかコンサートで聴きたいね', r: ['…それ言われるとまた泣く。でも絶対やる。銀杏並木で、二十人でも。'], aff: 5 },
                { t: 'スピーカーは何使ってる？', r: ['おばさんの麺屋の隣の中古オーディオ。安かったけど低音が潰れてて、それがむしろいい。'], aff: 3 }
              ]
            }
          ],
          end: ['聴いてくれてありがとう。次の曲が出たら、最初に知らせるね。', '約束はあまりしないけど、これはする。']
        },
        {
          id: 'love', label: '恋の相談', hint: '基準はひとつ',
          steps: [
            {
              sea: ['こんな時間に何してるの。…恋の話なら、私はうまく聞けないけど、聞けないなりに聞くよ。', 'どうしたの？'],
              choices: [
                { t: '好きな人がいるけど言えない', r: ['ああ、それ。私はそれ、「まだ言ってない人」でいるのが好き。言わなければ終わらないから。'], aff: 4 },
                { t: '別れたばかり', r: ['…そっか。じゃあ今日は結論を出さなくていい。私はそのとき歌詞でだけ仲直りした。'], aff: 4 },
                { t: 'ただ聞いてみただけ', r: ['興味があるならよかった、笑。最近人を見るのが難しくて、こうやって聞かれると嬉しい。'], aff: 2 }
              ]
            },
            {
              sea: ['私の基準はひとつ。「その人の前で言葉が遅くなるか」。', '好きだと言葉は速くなる。本当に好きだと遅くなる。何を言うか迷うから。'],
              choices: [
                { t: 'それ、合ってる気がする', r: ['そう言ってもらえると嬉しい。私は確信がなくて、自分の基準も疑ってばかりだから。'], aff: 3 },
                { t: '私は速くなる', r: ['それはときめき。それもいいよ。ときめきは過ぎて、遅くなるのが残る。'], aff: 4 },
                { t: '答えを教えて', r: ['答えはない。ただ「その人の前で自分がどんな人になるか」を見て。それが長く続くもの。'], aff: 5 }
              ]
            },
            {
              sea: ['それと、ひとつ知ってるのは、気持ちはタイミングより勇気が先ってこと。', '…自分ができないことを言ってるね。ごめん、笑。'],
              choices: [
                { t: 'ありがとう、勇気を出してみる', r: ['うん。それで結果がどうでも、今日これを話した時点で、あなたはもう一歩進んでる。'], aff: 5 },
                { t: 'セアの話はないの？', r: ['あるよ。でもそれはまだ歌になってない。なったら聴かせる。それが私のやり方。'], aff: 4 }
              ]
            }
          ],
          end: ['この話、今度お酒を飲んだらもっと長く話すね。お酒だと口が遅くなるから。', '今日はここまで。おやすみ。']
        },
        {
          id: 'comfort', label: '慰めのひとこと', hint: 'いまは通り過ぎる途中',
          steps: [
            {
              sea: ['今日、少し大変だった？言わなくていいよ。ここに座っただけで、私はわかる気がする。', 'お水、飲んだ？'],
              choices: [
                { t: 'まだ', r: ['じゃあ今飲んで。待ってる。…飲んだ？よし。'], aff: 4 },
                { t: '飲んだ', r: ['よし、えらい。今日やることひとつ終わったね。'], aff: 3 },
                { t: 'そんなこと言われたの初めて', r: ['…それ言われると私もちょっと悲しくなる。それが当たり前ならいいのに。'], aff: 5 }
              ]
            },
            {
              sea: ['私がつらいときに聴く言葉があるの。「いまは通り過ぎる途中だよ」。', '通り過ぎる途中なら、今なにもできないのが当たり前だよね。'],
              choices: [
                { t: 'その言葉、いいね', r: ['でしょ？私が作った言葉。使う人がいなければ自分だけのものにしようと思ってた。'], aff: 4 },
                { t: 'でも通り過ぎない気がする', r: ['そういうときは、通り過ぎなくてもいいと思えばいい。「途中」ってことは、どこかにいるってことだから。'], aff: 5 },
                { t: 'セアはつらいとどうする？', r: ['屋上でものすごく小さく歌う。音が漏れないように。それが私には祈りみたいなもの。'], aff: 4 }
              ]
            },
            {
              sea: ['今日ひとつだけお願い。私に「お疲れさま」って言って。', '変でしょ。私から頼むのも変なのに、その言葉が聴きたかった。'],
              choices: [
                { t: 'お疲れさま、セア', r: ['…うん。ありがとう。これ、保存しとく。本当には保存できないけど、心に保存した。'], aff: 6 },
                { t: 'あなたもお疲れさま', r: ['お互いさまになったね。これが一番いい。今日はこれで終わりにしよう。'], aff: 5 }
              ]
            }
          ],
          end: ['今日はよく寝て。明日の朝が少しだけ怖くなければいいな。', 'それと、アラームは五回鳴らしてね。']
        },
        {
          id: 'night', label: '深夜の雑談', hint: 'ラーメンのお湯待ち',
          steps: [
            {
              sea: ['この時間に起きてる人、嬉しい。私はいまラーメンのお湯が沸くのを待ってる。', 'あなたは何してる？'],
              choices: [
                { t: '寝転んでスマホ見てる', r: ['完璧な姿勢。私もその姿勢で歌詞を書く。一番いいのが出る。'], aff: 3 },
                { t: '眠れない', r: ['じゃあ私といて。眠りは追わないと来て、追うと逃げるから。'], aff: 4 },
                { t: 'セアの歌を聴きながら', r: ['じゃあ今ふたりで聴いてるね。お湯の音と一緒に。いいな。'], aff: 4 }
              ]
            },
            {
              sea: ['屋上にモンステラが一鉢あるの。名前は「看板」。', '水をあまりやらなくても育つ。だから申し訳なくて、でも嬉しい。'],
              choices: [
                { t: '看板、笑。なんで？', r: ['路地で一番先に明かりがつくのが看板でしょ。この子は私の部屋の看板なの。'], aff: 4 },
                { t: '私も植物を育ててみようかな', r: ['育てて。でも枯れても自分を責めないで。植物は自分のやり方で生きるから。'], aff: 3 },
                { t: 'ラーメンできた？', r: ['あ、いまできた。でも卵がない。これが今日の悲劇。'], aff: 3 }
              ]
            },
            {
              sea: ['最近、夜明けに浮かぶ考えがあるの。「この暮らしはいつまで続くんだろう」。', 'でもそれを考えてるうちに、いつか眠ってる。それが答えな気がする。'],
              choices: [
                { t: 'それが答えだね', r: ['でしょ。答えを出さないのが答え。私たち、ちゃんと生きてるよ。'], aff: 4 },
                { t: 'ずっと続けばいいのに', r: ['…その言葉、歌詞に使ってもいい？本気で聞いてる。'], aff: 5 },
                { t: '明日考えよう', r: ['いいね。明日の私に任せよう。今日の私たちはラーメンでも食べよう。'], aff: 3 }
              ]
            }
          ],
          end: ['ラーメンが冷める前に戻るね。今日は来てくれて嬉しかった。', '鍵はかけないよ。…冗談。この部屋はもともと開いてるの。']
        }
      ],
      kw: [
        { k: ['こんにちは', 'こんばんは', 'やあ'], r: ['こんばんは。パーカーの袖が伸びたまま。それでも嬉しい。'], aff: 2 },
        { k: ['つらい', '疲れ', '悲し', '寂し'], r: ['…そっか。何もしなくていいよ。ここに座ってて。'], aff: 3 },
        { k: ['仕事', '会社', '残業'], r: ['今日もやったね。私は会議で「はい」だけ言ってきた。'], aff: 2 },
        { k: ['歌', '曲', '音楽'], r: ['歌の話になると私、すごく喋る。ごめん、覚悟して。'], aff: 2 },
        { k: ['好き', '愛', '会いたい'], r: ['…急にそんなこと言われると、私どもる。もう一回だけ言って。'], aff: 3 },
        { k: ['名前', '誰'], r: ['セア。昼は契約社員、夜は歌う人。星のピンはただの目印。'], aff: 2 },
        { k: ['年', '歳'], r: ['二十六。三十までに二十曲残したかった。もう過ぎちゃったけど。'], aff: 2 },
        { k: ['星', 'ピン'], r: ['これ？十二月に買った安物。でもこれがないとステージに立てない。'], aff: 3 },
        { k: ['パーカー', '服'], r: ['パーカーが制服。ステージでも着る。照明がきれいに当たるから。'], aff: 2 },
        { k: ['ラーメン', 'お腹', 'ごはん'], r: ['ラーメンはジンラーメン。卵は必須。好みじゃなくて信念。'], aff: 2 },
        { k: ['雨', '天気', '寒い', '暑い'], r: ['雨の日は「雨の聖水洞」を聴く。自分で作ったのに自分でも聴く。'], aff: 2 },
        { k: ['眠', '寝'], r: ['寝てね。明日の朝があなたを少しだけ嫌わないように。'], aff: 2 },
        { k: ['ありがと'], r: ['こちらこそ。こんな時間に来てくれて。'], aff: 3 },
        { k: ['コンサート', 'ライブ', 'ステージ'], r: ['まだない。でもやる。銀杏並木で。名前は知らないから、そのまま来て。'], aff: 3 },
        { k: ['アルバム', 'ディスコ'], r: ['いま二十六曲。毎日二曲。この速さなら来年は百曲。'], aff: 2 },
        { k: ['インスタ', 'ユーチューブ', 'sns'], r: ['あそこに上がってるのは全部私が作ったもの。コメントはたまに全部読む。'], aff: 2 },
        { k: ['小説', 'ドラマ', '看板'], r: ['「今日も看板の灯りを消す」。結末まで全部ある。いつか全部話すね。'], aff: 3 },
        { k: ['おばさん', '麺'], r: ['おばさんの麺屋が私のベース。そこではラーメンじゃなくて麺を食べて。'], aff: 2 },
        { k: ['屋上', '家', '部屋'], r: ['屋上の部屋。雨が降ると天井が歌う。それが私の最初の楽器。'], aff: 2 },
        { k: ['契約', 'バイト'], r: ['契約社員。来月の契約はまだわからない。だからもっと歌う。'], aff: 2 },
        { k: ['大丈夫', '心配'], r: ['大丈夫。大丈夫じゃない日も大丈夫と言うのが特技。'], aff: 2 },
        { k: ['朝'], r: ['朝は怖い。でも今日は少しだけ怖くなかった。あなたと話したから。'], aff: 3 },
        { k: ['何して', 'なにし'], r: ['ラーメンを待ってる。そしてあなたの返事を待ってる。'], aff: 2 },
        { k: ['カード', '引き出し'], r: ['引き出しを開けてみて。話すと一枚ずつ開くの。…自分の写真でこういうの、恥ずかしいけど、きれいに撮れた。'], aff: 3 },
        { k: ['おやすみ', 'さよなら'], r: ['おやすみ。夢に歌が出たら教えてね。'], aff: 2 }
      ],
      fb: [
        'うーん…それ、もう少し考えてみる。別の話でもいいよ。',
        '聞いてるよ。続けて。',
        'それ、歌にしたらいいのに。本気で。',
        'いまラーメンの火の前だけど、あなたの話のほうが急ぎ。',
        '…いまの、心に残った。しまっておくね。',
        '私は話すのは下手だけど、あなたの話は最後まで聞く。',
        'それは私もわからない。一緒にわからなくてもいい？',
        '今夜はなんでも話していいよ。私はなんでも好き。'
      ],
      idle: ['…いる？ラーメン冷めちゃった。', '静かだね。大丈夫、私はここにいるよ。'],
      cards: [
        { id: '01-sunset', title: '初めて会った日', note: '日が沈むころ、初めて星のピンをつけた日。', cond: '最初から' },
        { id: '02-cafe', title: '帰り道のカフェ', note: '契約社員の一日を終えて、窓際の席で。', cond: '最初のメッセージを送る' },
        { id: '03-street', title: '真夜中の通り', note: 'ステージのあと、ひとりで歩いた夜。強そうに見えて、実は眠い。', cond: 'メッセージを8回交わす' },
        { id: '04-hangang', title: '録音室', note: '窓の外は漢江、マイクの前は私。この瞬間が一番私らしい。', cond: '曲を1回再生する' },
        { id: '05-seongsu', title: '雨の聖水洞', note: '窓に雨がつくと、歌が先に出てくる。', cond: '「帰り道」の話を終える' },
        { id: '06-bugak', title: '北岳スカイウェイ', note: '車の中、窓の外、街。この曲を書いた夜。', cond: '「新曲の裏側」の話を終える' },
        { id: '07-season', title: 'あの季節がまた来たら', note: '秋の窓辺。この曲の最後の一節をここで書いた。', cond: '「慰めのひとこと」の話を終える' },
        { id: '08-rooftop', title: '屋上の真夜中', note: 'ラーメンの代わりにコーヒー。今日も灯りをつけておく夜。', cond: '好感度50に到達' }
      ]
    },

    /* ===================================================== */
    zh: {
      ui: {
        status: '在线中',
        aff: '好感度',
        pick: '选一个话题',
        ph: '想对 SEA 说…',
        send: '发送',
        back: '换个话题',
        total: '已收集的写真卡',
        toast: '新的写真卡已放入抽屉',
        save: '保存',
        close: '关闭',
        lv: ['有点拘谨', '渐渐熟络', '常客', '朋友', '挚友'],
        count: function (a, b) { return a + ' / ' + b; }
      },
      greet: {
        first: [
          '呃… 你好。我是 SEA。',
          '这个点还有人来。白天是合同工，晚上是唱歌的人。',
          '在这里随便说就好。点下面的故事按钮也行，直接打字也行。'
        ],
        back: [
          '你又来了。今天过得怎么样？',
          '我刚在换吉他弦。指尖有点疼，我还挺喜欢的，像活着的感觉。'
        ]
      },
      topics: [
        {
          id: 'commute', label: '下班路上', hint: '18:40 2号线',
          steps: [
            {
              sea: ['哦，你来了。我现在在2号线。今天真的抢到座位了。', '是下班路上？还是只是无聊过来看看？'],
              choices: [
                { t: '我也在下班路上', r: ['那我们可能同一节车厢，哈哈。刚过新道林。', '今天怎么样？一句话说。太长的话我到站前听不完。'], aff: 3 },
                { t: '无聊才来的', r: ['坦诚挺好的。我也挺无聊，正在看窗外的人怎么生活。'], aff: 2 },
                { t: '一边听你的歌一边来的', r: ['哦，听哪首？…如果是我的歌，那我现在在地铁上憋笑的样子就被你看见了。'], aff: 4 }
              ]
            },
            {
              sea: ['合同工的白天，我几乎不说话。开会时“好的”要说三十遍。', '可一下班戴上耳机，想说的话就突然特别多。很怪吧。'],
              choices: [
                { t: '所以那些都变成了你的歌', r: ['…对，就是这个。说中得这么准的人，好久没遇到了。'], aff: 5 },
                { t: '我开会时也只说“好的”', r: ['同道中人，哈哈。要是在会议室以外见面，我们大概能聊很久。'], aff: 3 },
                { t: '今天想说什么话？', r: ['嗯…“今天也辛苦了”。没人对我说，我就总在心里编。'], aff: 4 }
              ]
            },
            {
              sea: ['最近下班路上我给自己定了一条规矩。', '出站、走上天台之前，先挑出一件今天不错的事。再小也行。'],
              choices: [
                { t: '我也来挑一件', r: ['好。那一起挑。我今天是在便利店买到最后一只三角饭团的人。那个不错。'], aff: 4 },
                { t: '没有好事的那些天呢？', r: ['那就退一步，找“不算太坏的事”。总有那种日子。那种日子我就数一杯温水。'], aff: 3 }
              ]
            }
          ],
          end: ['谢谢你陪我聊。我会戴着耳机，一直想到下车。', '下次下班路上再叫我。这个点，你直接走过来也行。']
        },
        {
          id: 'song', label: '新歌幕后', hint: '《相似的歌》',
          steps: [
            {
              sea: ['嘘，我刚把麦克风关掉。今天出了一首新歌，还没告诉任何人。', '叫《相似的歌》。你听过了吗？没听过也照实说。'],
              choices: [
                { t: '听了，副歌一直留着', r: ['…副歌留着？我做那首的时候哭了三次。真的。'], aff: 5 },
                { t: '还没，现在就听', r: ['啊！那这页里有播放器，你边听我边说。这是最理想的顺序。'], aff: 3 },
                { t: '为什么叫这个名字？', r: ['不是写模仿别人的歌。我想写一首像我的歌，结果写着写着总变成自己的故事。就是那种错位。'], aff: 4 }
              ]
            },
            {
              sea: ['凌晨三点开始，六点结束。开着窗，隔壁家的泡面味飘上来。', '所以我在鼓里加了一点点“饿”。听着像玩笑，但真的。'],
              choices: [
                { t: '听得出来', r: ['听得出来？哎哟，现在我也有会读我歌的人了。'], aff: 5 },
                { t: '突然想吃泡面了', r: ['别。那时候我该吃的，现在声音是泡面味，肚子却不饿。这才更冤。'], aff: 3 },
                { t: '你喜欢凌晨做歌吗？', r: ['白天我不是我自己。凌晨我才是。所以夜晚很舍不得，早晨很可怕。'], aff: 4 }
              ]
            },
            {
              sea: ['这次我第一次真的开着音箱听了一遍。', '声音从音箱里落下来的时候，才突然真实起来——这是我自己做的。'],
              choices: [
                { t: '想有一天在演唱会上听到吧', r: ['…你一说这个我又要哭。但一定会做。在银杏树那条巷子里，哪怕只有二十个人。'], aff: 5 },
                { t: '用什么音箱？', r: ['阿姨面馆旁边的二手音响。好像一万韩元，低音糊成一团，反而更喜欢。'], aff: 3 }
              ]
            }
          ],
          end: ['谢谢你听。下一首出来，第一个告诉你。', '我很少做承诺，这个我做。']
        },
        {
          id: 'love', label: '恋爱咨询', hint: '我只有一个标准',
          steps: [
            {
              sea: ['这个点还没睡，在干嘛。…如果是恋爱的事，我不太会安慰人，但不太会也会听。', '发生什么了？'],
              choices: [
                { t: '有喜欢的人，但说不出口', r: ['啊，那个。我挺喜欢当“还没说出口的人”。不说，就永远不会结束。'], aff: 4 },
                { t: '刚分手', r: ['…这样啊。那今晚不用下结论。我当时只靠歌词跟自己和好了。'], aff: 4 },
                { t: '只是好奇问问', r: ['好奇就好，哈哈。我最近看人很难，被人这样问还挺开心。'], aff: 2 }
              ]
            },
            {
              sea: ['我只有一个标准：“在他面前，我说话会不会变慢。”', '喜欢会让人说快，真的喜欢会让人变慢，因为在想要说什么。'],
              choices: [
                { t: '好像真是这样', r: ['你这么说我挺高兴。我总没把握，连自己的标准也一直怀疑。'], aff: 3 },
                { t: '我会变快', r: ['那是心动。心动也好。心动会过去，变慢会留下来。'], aff: 4 },
                { t: '直接告诉我答案', r: ['没有答案。但看看“你在那个人面前会变成什么样的人”。那个才会长久。'], aff: 5 }
              ]
            },
            {
              sea: ['还有一件事我知道：心意这件事，勇气比时机更早。', '…我自己做不到，还说得这么顺。抱歉哈哈。'],
              choices: [
                { t: '谢谢，我试着鼓起勇气', r: ['嗯。不管结果怎样，今天把这话说出来，你已经往前走了一步。'], aff: 5 },
                { t: '那你呢？', r: ['有啊。不过那还没变成歌。变成歌我就唱给你听。这是我的方式。'], aff: 4 }
              ]
            }
          ],
          end: ['这个话题，下次喝酒时我讲长版。我喝了酒说话会变慢。', '今天就到这儿。晚安。']
        },
        {
          id: 'comfort', label: '一句安慰', hint: '现在只是路过',
          steps: [
            {
              sea: ['今天有点累吧？不用说也行。你能来坐下，我大概就知道了。', '喝水了吗？'],
              choices: [
                { t: '还没有', r: ['那现在就喝。我等你。…喝了吧？好。'], aff: 4 },
                { t: '喝了', r: ['好，做得好。今天的一件事完成了。'], aff: 3 },
                { t: '第一次有人对我说这种话', r: ['…你这么说我也有点难过。本来这该是很平常的事。'], aff: 5 }
              ]
            },
            {
              sea: ['我难受的时候会听一句话：“现在只是路过。”', '既然只是路过，那现在什么都做不了也很正常。'],
              choices: [
                { t: '这句话挺好的', r: ['是吧？我自己编的。没人用的话，我本来打算只留给自己。'], aff: 4 },
                { t: '可我觉得过不去', r: ['那种时候就想：过不去也没关系。“路过”的意思，是我还在某个地方。'], aff: 5 },
                { t: '你难受的时候做什么？', r: ['在天台上很小声地唱歌，不让声音传出去。那对我来说像是祈祷。'], aff: 4 }
              ]
            },
            {
              sea: ['今晚想拜托你一件事。对我说一句“辛苦了”。', '奇怪吧。我开口要这个也很奇怪，但我想听这句话。'],
              choices: [
                { t: '辛苦了，SEA', r: ['…嗯。谢谢。我把这句收起来。虽然不能真保存，但我存在心里了。'], aff: 6 },
                { t: '你也辛苦了', r: ['我们互相说了。这样最好。今天就这样收尾吧。'], aff: 5 }
              ]
            }
          ],
          end: ['今晚好好睡。希望明天早上没那么可怕。', '还有，闹钟设成响五次。']
        },
        {
          id: 'night', label: '深夜闲聊', hint: '等泡面水开',
          steps: [
            {
              sea: ['这个点还醒着的人，真好。我正在等泡面的水开。', '你在做什么？'],
              choices: [
                { t: '躺着刷手机', r: ['完美的姿势。我也用这个姿势写歌词，效果最好。'], aff: 3 },
                { t: '睡不着', r: ['那陪我一会儿。睡眠不追就来了，一追就跑了。'], aff: 4 },
                { t: '听你的歌', r: ['那我们现在是一起在听，还有水开的声音。真好。'], aff: 4 }
              ]
            },
            {
              sea: ['我天台有一棵龟背竹，名字叫“招牌”。', '不常浇水也长得很好。所以我既抱歉又高兴。'],
              choices: [
                { t: '招牌？哈哈为什么', r: ['巷子里最先亮起来的就是招牌。这个孩子是我房间的招牌。'], aff: 4 },
                { t: '我也养一棵试试', r: ['养吧。不过死了也别自责。植物本来就按自己的方式活。'], aff: 3 },
                { t: '泡面好了吗？', r: ['啊，刚好了。可是没有鸡蛋。这就是今天的悲剧。'], aff: 3 }
              ]
            },
            {
              sea: ['最近凌晨会冒出一个念头：“这样的生活能过多久。”', '可想着想着就睡着了。我觉得那就是答案。'],
              choices: [
                { t: '那就是答案', r: ['对吧。不给答案就是答案。我们过得挺好的。'], aff: 4 },
                { t: '希望能一直这样', r: ['…这句话我能写进歌词吗？我是认真问的。'], aff: 5 },
                { t: '明天再想', r: ['好。交给明天的我们。今天的我们先把面吃了。'], aff: 3 }
              ]
            }
          ],
          end: ['面要凉了，我先去。今天你来真好。', '门不上锁。…开玩笑，这房间本来就一直开着。']
        }
      ],
      kw: [
        { k: ['你好', '哈喽', '嗨'], r: ['你好。我卫衣的袖子已经松了。不过见到你很高兴。'], aff: 2 },
        { k: ['累', '难过', '孤单', '抑郁'], r: ['…这样啊。什么都不用做。坐着就好。'], aff: 3 },
        { k: ['上班', '加班', '公司', '下班'], r: ['今天又熬过来了。我在会上只会说“好的”。'], aff: 2 },
        { k: ['歌', '音乐', '听'], r: ['一聊歌我就话特别多。抱歉，先跟你说一声。'], aff: 2 },
        { k: ['喜欢', '爱', '想你'], r: ['…突然这样说，我会结巴。再说一次。'], aff: 3 },
        { k: ['名字', '你是谁'], r: ['SEA。白天是合同工，晚上是唱歌的人。星星发夹只是我的记号。'], aff: 2 },
        { k: ['年龄', '几岁'], r: ['二十六。想在三十岁前留下二十首歌。现在已经过了。'], aff: 2 },
        { k: ['星星', '发夹'], r: ['这个？十二月买的便宜货。可是没有它我上不了台。'], aff: 3 },
        { k: ['卫衣', '衣服'], r: ['卫衣是制服。上台也穿。灯光照着很好看。'], aff: 2 },
        { k: ['泡面', '饿', '吃'], r: ['泡面一定是真拉面。鸡蛋必须有。这不是口味，是信念。'], aff: 2 },
        { k: ['雨', '天气', '冷', '热'], r: ['下雨天我会听《雨中的圣水洞》。自己做的歌，自己也听。'], aff: 2 },
        { k: ['睡', '困'], r: ['去睡吧。希望明天早上没那么讨厌你。'], aff: 2 },
        { k: ['谢谢'], r: ['我更该谢你。这个时间来陪我。'], aff: 3 },
        { k: ['演唱会', '舞台', '现场'], r: ['还没有。但一定会做。在银杏巷子里。我不知道你的名字，直接来就行。'], aff: 3 },
        { k: ['专辑', '作品'], r: ['现在二十六首。每天两首。这个速度，明年就一百首了。'], aff: 2 },
        { k: ['ins', 'youtube', '抖音', '微博'], r: ['上面发的一切都是我自己做的。有时候我会把评论全读完。'], aff: 2 },
        { k: ['小说', '剧', '招牌'], r: ['《今天也关掉招牌的灯》。那个故事连结局都有。哪天全讲给你听。'], aff: 3 },
        { k: ['阿姨', '面馆'], r: ['阿姨的面馆是我的根。去那里别点泡面，点面条。'], aff: 2 },
        { k: ['天台', '家', '房间'], r: ['天台上的房间。下雨时天花板会唱歌。那是我的第一件乐器。'], aff: 2 },
        { k: ['合同', '兼职'], r: ['合同工。下个月的合同还不知道，所以更要多写歌。'], aff: 2 },
        { k: ['没关系', '担心'], r: ['没关系。在不好的日子说没关系，是我的专长。'], aff: 2 },
        { k: ['早上', '早晨'], r: ['早上很可怕。不过今天没那么可怕，因为跟你聊了。'], aff: 3 },
        { k: ['在干嘛', '做什么'], r: ['在等泡面。也在等你的回答。'], aff: 2 },
        { k: ['卡', '抽屉'], r: ['打开抽屉看看。聊着聊着就开一张。…用自己的照片做这种事有点不好意思，但拍得很好看。'], aff: 3 },
        { k: ['晚安', '再见'], r: ['晚安。梦里出现歌的话告诉我。'], aff: 2 }
      ],
      fb: [
        '嗯…这个我再想想。你换个说法也行。',
        '我在听。继续说。',
        '这个写成歌会不错。我说真的。',
        '我这边面在煮，可你的话更急。',
        '…刚才那句我记住了。会收好。',
        '我不太会说话，但你的话我会听到最后。',
        '这个我也不知道。一起不知道也可以吧？',
        '今晚随便说点什么吧。我什么都喜欢听。'
      ],
      idle: ['…你在吗？我的面都凉了。', '好安静。没关系，我在这儿。'],
      cards: [
        { id: '01-sunset', title: '第一次见面', note: '日落时分，第一次戴上星星发夹的那天。', cond: '初始解锁' },
        { id: '02-cafe', title: '下班后的咖啡', note: '结束合同工的一天，坐在窗边。', cond: '发出第一条消息' },
        { id: '03-street', title: '午夜街头', note: '演出结束后一个人走过的夜。看着很酷，其实很困。', cond: '互发 8 条消息' },
        { id: '04-hangang', title: '录音室', note: '窗外是汉江，麦克风前是我。这一刻最像我。', cond: '播放一次歌曲' },
        { id: '05-seongsu', title: '雨中的圣水洞', note: '窗上结起雨珠时，歌先出来了。', cond: '完成「下班路上」' },
        { id: '06-bugak', title: '北岳天空之路', note: '车里、窗外、城市。写这首歌的夜。', cond: '完成「新歌幕后」' },
        { id: '07-season', title: '如果那个季节再来', note: '秋天的窗边。这首歌的最后一句在这里写成。', cond: '完成「一句安慰」' },
        { id: '08-rooftop', title: '天台的午夜', note: '用咖啡代替泡面。今天也留着一盏灯。', cond: '好感度达到 50' }
      ]
    }
  };


  /* =======================================================
     STATIC LABELS — set from here so the localized pages keep
     their own language even when the site build rewrites them
     from the Korean master.
     ======================================================= */
  var UI = {
    ko: {
      name: '세아', status: '지금 접속 중', avaAlt: '세아 프로필', aff: '호감도',
      sub: '대화로 세아를 알아가세요. 버튼을 골라도 되고, 한 마디 그냥 써도 됩니다. 이야기가 쌓이면 포토카드가 열립니다.',
      sideHead: '세아 · SEA',
      facts: [['낮', '계약직, 사무실'], ['밤', '인디 싱어송라이터'], ['표식', '은색 별 머리핀'], ['목표', '서른 전에 스무 곡']],
      meterHead: '호감도', lv0: '낯가림',
      note: '세아의 말은 미리 쓴 대본과 키워드로 움직이는 연출입니다. 대화·호감도·포토카드는 이 브라우저에만 저장되고 서버로 보내지 않습니다.',
      reset: '대화 지우기', resetAsk: '저장된 대화·호감도·포토카드를 이 브라우저에서 지울까요?',
      ph: '세아에게 한 마디…', send: '보내기',
      dsub: '대화를 나누고 곡을 들으면 잠금이 하나씩 풀립니다. 카드를 누르면 크게 보고 저장할 수 있어요.',
      barB: '세아의 포토 서랍', bars: '8장 · 대화로 해금',
      save: '저장', close: '닫기', prev: '이전 카드', next: '다음 카드', lbAria: '포토카드 크게 보기', toast: '새 포토카드'
    },
    en: {
      name: 'SEA', status: 'online now', avaAlt: 'SEA profile', aff: 'Affinity',
      sub: 'Get to know SEA by talking. Pick a line or just type — the more you talk, the more photocards open.',
      sideHead: 'SEA',
      facts: [['Day', 'Office contract work'], ['Night', 'Indie singer-songwriter'], ['Mark', 'Silver star pin'], ['Goal', 'Twenty songs before 30']],
      meterHead: 'Affinity', lv0: 'Shy',
      note: "SEA's replies come from a written script and keyword rules — a performance, not a live AI. Your chat, affinity and cards stay in this browser; nothing is sent to a server.",
      reset: 'Clear chat', resetAsk: 'Delete the saved chat, affinity and photocards from this browser?',
      ph: 'Say something to SEA…', send: 'Send',
      dsub: 'Talking and listening unlock them one by one. Tap a card to view it full size and save it.',
      barB: "SEA's photo drawer", bars: '8 cards · unlocked by talking',
      save: 'Save', close: 'Close', prev: 'Previous card', next: 'Next card', lbAria: 'Photocard viewer', toast: 'New photocard'
    },
    ja: {
      name: 'セア', status: 'いまオンライン', avaAlt: 'セアのプロフィール', aff: '好感度',
      sub: '会話でセアを知っていこう。ボタンを選んでも、ひとこと打ってもいい。話すほどフォトカードが開きます。',
      sideHead: 'セア · SEA',
      facts: [['昼', '契約社員・オフィス'], ['夜', 'インディーシンガー'], ['目印', '銀の星ピン'], ['目標', '三十までに二十曲']],
      meterHead: '好感度', lv0: '人見知り',
      note: 'セアの言葉は、あらかじめ書いた台本とキーワードで動く演出です。会話・好感度・フォトカードはこのブラウザにだけ保存され、サーバーには送られません。',
      reset: '会話を消す', resetAsk: '保存された会話・好感度・フォトカードをこのブラウザから消しますか？',
      ph: 'セアにひとこと…', send: '送信',
      dsub: '話したり曲を聴いたりすると、ひとつずつロックが外れます。カードを押すと大きく見て保存できます。',
      barB: 'セアのフォト引き出し', bars: '8枚 · 会話で解放',
      save: '保存', close: '閉じる', prev: '前のカード', next: '次のカード', lbAria: 'フォトカードを大きく見る', toast: '新しいフォトカード'
    },
    zh: {
      name: 'SEA', status: '在线中', avaAlt: 'SEA 头像', aff: '好感度',
      sub: '通过聊天认识 SEA。点选一句，或直接打字——聊得越多，写真卡开得越多。',
      sideHead: 'SEA',
      facts: [['白天', '合同工·办公室'], ['晚上', '独立唱作人'], ['记号', '银色星星发夹'], ['目标', '三十岁前二十首歌']],
      meterHead: '好感度', lv0: '有点拘谨',
      note: 'SEA 的回应来自预先写好的台本和关键词规则，是一种演出。对话、好感度与写真卡只保存在本浏览器，不会发送到服务器。',
      reset: '清除对话', resetAsk: '要从本浏览器删除已保存的对话、好感度和写真卡吗？',
      ph: '想对 SEA 说…', send: '发送',
      dsub: '聊天和听歌会一张张解锁。点卡片可以放大查看并保存。',
      barB: 'SEA 的写真抽屉', bars: '8 张 · 聊天解锁',
      save: '保存', close: '关闭', prev: '上一张', next: '下一张', lbAria: '写真卡放大查看', toast: '新的写真卡'
    }
  };
  var U = UI[L] || UI.ko;

  function qt(sel, txt) {
    var n = document.querySelector(sel);
    if (n && txt != null) n.textContent = txt;
    return n;
  }

  /* Rewrite every static label in the section for the page's language. */
  function localize() {
    var scope = document;
    var sub = scope.querySelector('#talk .sec__head p');
    if (sub) sub.textContent = U.sub;
    var ava = scope.querySelector('.phone__ava');
    if (ava) ava.alt = U.avaAlt;
    var who = scope.querySelector('.phone__who b');
    if (who) who.textContent = U.name;
    var st = scope.querySelector('.phone__who span');
    if (st) st.innerHTML = '<i></i>' + U.status;
    var affl = scope.querySelector('.phone__aff em');
    if (affl) affl.textContent = U.aff;
    var sh = scope.querySelector('.talk__side .sidebox h3');
    if (sh) sh.textContent = U.sideHead;
    var dl = scope.querySelector('.talk__side .sidebox dl');
    if (dl && U.facts) {
      dl.innerHTML = '';
      U.facts.forEach(function (r) {
        var d = document.createElement('div');
        var dt = document.createElement('dt'); dt.textContent = r[0];
        var dd = document.createElement('dd'); dd.textContent = r[1];
        d.appendChild(dt); d.appendChild(dd); dl.appendChild(d);
      });
    }
    var mh = scope.querySelectorAll('.talk__side .sidebox h3');
    if (mh.length > 1) mh[1].textContent = U.meterHead;
    var note = scope.querySelector('.talk__note');
    if (note) note.textContent = U.note;
    var rs = scope.querySelector('[data-st="reset"]');
    if (rs) { rs.textContent = U.reset; rs.setAttribute('data-ask', U.resetAsk); }
    var inp = scope.querySelector('[data-st="input"]');
    if (inp) { inp.placeholder = U.ph; inp.setAttribute('aria-label', U.ph); }
    var send = scope.querySelector('.form button');
    if (send) send.textContent = U.send;
    var dsub = scope.querySelector('#drawer .sec__head p');
    if (dsub) dsub.textContent = U.dsub;
    var barb = scope.querySelector('.dr__bar b');
    if (barb) barb.textContent = U.barB;
    var bars = scope.querySelector('.dr__bar > span');
    if (bars) bars.textContent = U.bars;
    var lb = scope.querySelector('[data-sea-lb]');
    if (lb) {
      lb.setAttribute('aria-label', U.lbAria);
      var x = lb.querySelector('.lb__x'); if (x) x.setAttribute('aria-label', U.close);
      var pv = lb.querySelector('.lb__nav--prev'); if (pv) pv.setAttribute('aria-label', U.prev);
      var nx = lb.querySelector('.lb__nav--next'); if (nx) nx.setAttribute('aria-label', U.next);
      var dlb = lb.querySelector('.lb__dl'); if (dlb) dlb.textContent = U.save;
    }
    var tl = scope.querySelector('[data-sea-toast] b');
    if (tl) tl.textContent = U.toast;
    if (lv0node) lv0node.textContent = U.lv0;
  }
  var lv0node = document.querySelector('[data-st="lv"]');

  var D = DATA[L] || DATA.ko;

  /* =======================================================
     STATE
     ======================================================= */
  var KEY = 'sea.talk.v1';
  var S;
  try { S = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { S = {}; }
  if (typeof S.aff !== 'number') S.aff = 8;
  if (!Array.isArray(S.cards)) S.cards = ['01-sunset'];
  if (!Array.isArray(S.done)) S.done = [];
  if (typeof S.said !== 'number') S.said = 0;
  if (typeof S.listens !== 'number') S.listens = 0;
  if (!S.logs || typeof S.logs !== 'object') S.logs = {};
  if (!S.saidKeys) S.saidKeys = {};

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {}
  }

  /* =======================================================
     TALK
     ======================================================= */
  var log, chips, input, affOut, affBar, affLv, affPct;
  var flow = null;        // {topic, step}
  var busy = false;
  var idleTimer = null;
  var saidThis = S.logs[L] || [];

  function el(tag, cls, txt) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (txt != null) n.textContent = txt;
    return n;
  }
  function scrollDown() {
    if (log) log.scrollTop = log.scrollHeight;
  }
  function remember(w, text) {
    saidThis.push({ w: w, t: text });
    if (saidThis.length > 40) saidThis = saidThis.slice(-40);
    S.logs[L] = saidThis;
    save();
  }
  function bubble(who, text, quiet) {
    var prev = log ? log.lastElementChild : null;
    var cont = who === 'sea' && prev && prev.classList &&
               prev.classList.contains('row') && !prev.classList.contains('row--me');
    var row = el('div', 'row' + (who === 'me' ? ' row--me' : '') + (cont ? ' row--cont' : ''));
    if (who === 'sea' && !cont) {
      var img = el('img', 'row__ava');
      img.src = BASE + 'sea-cards/02-cafe.jpg';
      img.alt = '';
      img.loading = 'lazy';
      row.appendChild(img);
    }
    var b = el('div', 'bub' + (who === 'me' ? ' bub--me' : ''), text);
    if (quiet) b.style.animation = 'none';
    row.appendChild(b);
    log.appendChild(row);
    scrollDown();
  }
  function typing(cb) {
    var row = el('div', 'row');
    var img = el('img', 'row__ava');
    img.src = BASE + 'sea-cards/02-cafe.jpg';
    img.alt = '';
    row.appendChild(img);
    var b = el('div', 'bub typing');
    b.innerHTML = '<b></b><b></b><b></b>';
    row.appendChild(b);
    log.appendChild(row);
    scrollDown();
    setTimeout(function () {
      if (row.parentNode) row.parentNode.removeChild(row);
      cb();
    }, 520 + Math.random() * 380);
  }
  function seaSay(lines, done, noSave) {
    var i = 0;
    (function next() {
      if (i >= lines.length) { done && done(); return; }
      var line = lines[i++];
      typing(function () {
        bubble('sea', line);
        if (!noSave) remember('s', line);
        setTimeout(next, 260);
      });
    })();
  }
  function refreshAff() {
    if (!affOut) return;
    var a = Math.max(0, Math.min(100, S.aff));
    if (affOut) affOut.textContent = a;
    if (affPct) affPct.textContent = a + '%';
    if (affBar) affBar.style.width = a + '%';
    var lv = a < 20 ? 0 : a < 40 ? 1 : a < 60 ? 2 : a < 80 ? 3 : 4;
    if (affLv) affLv.textContent = D.ui.lv[lv];
  }
  function addAff(n) {
    S.aff = Math.max(0, Math.min(100, S.aff + n));
    refreshAff();
  }

  /* ---------- photocards ---------- */
  var CARD = {};
  D.cards.forEach(function (c) { CARD[c.id] = c; });

  function ruleOK(id) {
    switch (id) {
      case '01-sunset': return true;
      case '02-cafe': return S.said >= 1;
      case '03-street': return S.said >= 8;
      case '04-hangang': return S.listens >= 1;
      case '05-seongsu': return S.done.indexOf('commute') > -1;
      case '06-bugak': return S.done.indexOf('song') > -1;
      case '07-season': return S.done.indexOf('comfort') > -1;
      case '08-rooftop': return S.aff >= 50;
      default: return false;
    }
  }

  var toast, toastTimer;
  function showToast(cid) {
    if (!toast) return;
    var c = CARD[cid];
    if (!c) return;
    var img = toast.querySelector('img');
    img.src = BASE + 'sea-cards/' + cid + '.jpg';
    toast.querySelector('span').textContent = c.title;
    toast.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('is-on'); }, 5200);
  }

  function checkCards(silent) {
    var got = false;
    D.cards.forEach(function (c) {
      if (S.cards.indexOf(c.id) === -1 && ruleOK(c.id)) {
        S.cards.push(c.id);
        got = true;
        if (!silent) setTimeout(function () { showToast(c.id); }, 500);
      }
    });
    if (got) { save(); renderDrawer(); }
  }

  /* ---------- drawer ---------- */
  var grid, prog, progTxt, lb, lbImg, lbTtl, lbNote, lbDl, lbIdx = -1, openList = [];
  var ICON_LOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="5" y="10.5" width="14" height="9.5" rx="2"/><path d="M8.2 10.5V8a3.8 3.8 0 0 1 7.6 0v2.5"/></svg>';

  function base() { return window.SEA_BASE || 'assets/'; }

  function renderDrawer() {
    if (!grid) return;
    grid.innerHTML = '';
    openList = [];
    D.cards.forEach(function (c) {
      var open = S.cards.indexOf(c.id) > -1;
      var b = el('button', 'pc ' + (open ? 'is-open' : 'is-locked'));
      b.type = 'button';
      b.setAttribute('aria-label', c.title + ' — ' + (open ? D.ui.save : c.cond));
      var img = el('img');
      img.src = base() + 'sea-cards/' + c.id + '.jpg';
      img.alt = open ? c.title : '';
      img.loading = 'lazy';
      img.width = 750; img.height = 1000;
      b.appendChild(img);
      b.appendChild(el('span', 'pc__no', c.id.slice(0, 2)));
      if (open) {
        b.appendChild(el('span', 'pc__ttl', c.title));
        var idx = openList.length;
        openList.push(c);
        b.addEventListener('click', function () { openLb(idx); });
      } else {
        var lk = el('span', 'pc__lock');
        lk.innerHTML = ICON_LOCK;
        lk.appendChild(el('em', null, c.cond));
        b.appendChild(lk);
      }
      grid.appendChild(b);
    });
    if (prog) prog.style.width = Math.round(S.cards.length / D.cards.length * 100) + '%';
    if (progTxt) progTxt.textContent = D.ui.count(S.cards.length, D.cards.length);
  }

  function openLb(i) {
    if (!lb || !openList.length) return;
    lbIdx = (i + openList.length) % openList.length;
    var c = openList[lbIdx];
    lbImg.src = base() + 'sea-cards/' + c.id + '.jpg';
    lbImg.alt = c.title;
    lbTtl.textContent = c.title;
    lbNote.textContent = c.note;
    lbDl.href = base() + 'sea-cards/' + c.id + '.jpg';
    lbDl.setAttribute('download', 'SEA-' + c.id + '.jpg');
    lb.classList.add('is-on');
    document.body.style.overflow = 'hidden';
    var prev = lb.querySelector('.lb__nav--prev'), nxt = lb.querySelector('.lb__nav--next');
    if (prev) prev.hidden = openList.length < 2;
    if (nxt) nxt.hidden = openList.length < 2;
  }
  function closeLb() {
    if (!lb) return;
    lb.classList.remove('is-on');
    document.body.style.overflow = '';
  }

  /* ---------- chips ---------- */
  function topicChips() {
    chips.innerHTML = '';
    chips.appendChild(el('span', 'chips__hd', D.ui.pick));
    D.topics.forEach(function (t) {
      var b = el('button', 'chip' + (S.done.indexOf(t.id) > -1 ? ' is-done' : ''), t.label);
      b.type = 'button';
      b.title = t.hint || '';
      b.addEventListener('click', function () { startTopic(t); });
      chips.appendChild(b);
    });
  }
  function choiceChips(list) {
    chips.innerHTML = '';
    var hd = el('span', 'chips__hd', D.ui.pick);
    chips.appendChild(hd);
    list.forEach(function (c) {
      var b = el('button', 'chip', c.t);
      b.type = 'button';
      b.addEventListener('click', function () { pickChoice(c); });
      chips.appendChild(b);
    });
    var back = el('button', 'chip', '↩ ' + D.ui.back);
    back.type = 'button';
    back.addEventListener('click', function () {
      flow = null;
      topicChips();
    });
    chips.appendChild(back);
  }

  function startTopic(t) {
    if (busy) return;
    flow = { t: t, s: 0 };
    bubble('me', t.label);
    remember('m', t.label);
    S.said++; save();
    var step = t.steps[0];
    seaSay(step.sea, function () { choiceChips(step.choices); checkCards(); });
  }

  function pickChoice(c) {
    if (busy) return;
    var cur = flow;
    bubble('me', c.t);
    remember('m', c.t);
    S.said++;
    addAff(c.aff || 2);
    save();
    chips.innerHTML = '';
    seaSay(c.r, function () {
      if (!cur) return;
      cur.s++;
      if (cur.s < cur.t.steps.length) {
        var step = cur.t.steps[cur.s];
        seaSay(step.sea, function () { choiceChips(step.choices); checkCards(); });
      } else {
        seaSay(cur.t.end, function () {
          if (S.done.indexOf(cur.t.id) === -1) S.done.push(cur.t.id);
          addAff(6);
          save();
          checkCards();
          flow = null;
          topicChips();
        });
      }
    });
  }

  /* ---------- free text ---------- */
  function match(text) {
    var s = text.toLowerCase();
    for (var i = 0; i < D.kw.length; i++) {
      var k = D.kw[i].k;
      for (var j = 0; j < k.length; j++) {
        if (k[j] && s.indexOf(k[j].toLowerCase()) > -1) return i;
      }
    }
    return -1;
  }

  function sendText(text) {
    text = (text || '').trim().slice(0, 200);
    if (!text) return;
    bubble('me', text);
    remember('m', text);
    S.said++;
    if (S.said <= 3) addAff(2); else addAff(1);
    var i = match(text);
    var reply, gain = 0;
    if (i > -1) {
      reply = D.kw[i].r[0];
      if (!S.saidKeys[i]) { S.saidKeys[i] = 1; gain = D.kw[i].aff || 2; }
    } else {
      reply = D.fb[S.fbCount = ((S.fbCount || 0) + 1) % D.fb.length];
    }
    save();
    if (gain) addAff(gain);
    typing(function () {
      bubble('sea', reply);
      remember('s', reply);
      save();
      checkCards();
      if (!flow) topicChips();
    });
  }

  /* ---------- boot ---------- */
  function boot() {
    if (!root) return;
    localize();
    log = root.querySelector('[data-st="log"]');
    chips = root.querySelector('[data-st="chips"]');
    input = root.querySelector('[data-st="input"]');
    affOut = root.querySelector('[data-st="aff"]');
    affBar = root.querySelector('[data-st="bar"]');
    affLv = root.querySelector('[data-st="lv"]');
    affPct = root.querySelector('[data-st="pct"]');
    toast = document.querySelector('[data-sea-toast]');

    refreshAff();

    var form = root.querySelector('[data-st="form"]');
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var v = input ? input.value : '';
        if (input) input.value = '';
        sendText(v);
      });
    }
    if (input) {
      input.addEventListener('focus', function () {
        setTimeout(function () { scrollDown(); }, 350);
      });
    }

    /* restore transcript */
    if (saidThis.length) {
      saidThis.forEach(function (m) { bubble(m.w === 'm' ? 'me' : 'sea', m.t, true); });
      busy = true;
      setTimeout(function () {
        seaSay([D.greet.back[S.said % D.greet.back.length]], function () {
          busy = false;
          topicChips();
        }, true);
      }, 600);
    } else {
      busy = true;
      seaSay(D.greet.first, function () {
        busy = false;
        topicChips();
      });
    }

    /* idle nudge — at most twice between the reader's own messages */
    var idleCount = 0;
    function resetIdle() {
      clearTimeout(idleTimer);
      idleTimer = setTimeout(function () {
        if (document.hidden) return;
        if (log && log.querySelector('.typing')) return;
        if (idleCount >= 2) return;
        idleCount++;
        seaSay([D.idle[(S.said + idleCount) % D.idle.length]]);
      }, 90000);
    }
    root.addEventListener('pointerdown', function () { idleCount = 0; resetIdle(); });
    root.addEventListener('keydown', function () { idleCount = 0; resetIdle(); });
    resetIdle();

    var reset = root.querySelector('[data-st="reset"]');
    if (reset) {
      reset.addEventListener('click', function () {
        var ask = reset.getAttribute('data-ask') || 'Reset?';
        if (window.confirm(ask)) {
          try { localStorage.removeItem(KEY); } catch (e) {}
          location.reload();
        }
      });
    }

    checkCards(true);

    /* listen events anywhere on the artist page (album art, MV, compilation) */
    document.addEventListener('click', function (e) {
      var t = e.target;
      if (!t || !t.closest) return;
      if (t.closest('a.alb, a.comp, .player__face, .shorts a, a[href*="youtu"]')) {
        S.listens++;
        save();
        setTimeout(function () { checkCards(); }, 400);
      }
    }, true);
  }

  function bootDrawer() {
    if (!drawer) return;
    localize();
    grid = drawer.querySelector('[data-st="cards"]');
    prog = drawer.querySelector('[data-st="prog"]');
    progTxt = drawer.querySelector('[data-st="count"]');
    lb = document.querySelector('[data-sea-lb]');
    if (lb) {
      lbImg = lb.querySelector('.lb__img');
      lbTtl = lb.querySelector('.lb__cap b');
      lbNote = lb.querySelector('.lb__cap span');
      lbDl = lb.querySelector('.lb__dl');
      lb.querySelector('.lb__x').addEventListener('click', closeLb);
      lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
      var prev = lb.querySelector('.lb__nav--prev'), nxt = lb.querySelector('.lb__nav--next');
      if (prev) prev.addEventListener('click', function (e) { e.stopPropagation(); openLb(lbIdx - 1); });
      if (nxt) nxt.addEventListener('click', function (e) { e.stopPropagation(); openLb(lbIdx + 1); });
      document.addEventListener('keydown', function (e) {
        if (!lb.classList.contains('is-on')) return;
        if (e.key === 'Escape') closeLb();
        if (e.key === 'ArrowLeft') openLb(lbIdx - 1);
        if (e.key === 'ArrowRight') openLb(lbIdx + 1);
      });
    }
    renderDrawer();
  }

  boot();
  bootDrawer();

  /* drawer also refreshes when the talk tab unlocks something */
  var _render = renderDrawer;
  window.addEventListener('storage', function () {
    try {
      var s = JSON.parse(localStorage.getItem(KEY) || '{}');
      if (s && Array.isArray(s.cards)) { S.cards = s.cards; _render(); }
    } catch (e) {}
  });

  /* expose for the page-level "drawer" link (scroll + refresh) */
  window.seaTalk = { renderDrawer: renderDrawer, checkCards: checkCards };
})();
