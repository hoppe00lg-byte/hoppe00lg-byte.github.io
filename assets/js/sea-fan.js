/* =========================================================
   SEA — NIGHTERS fan zone (sea.html / en / zh / ja)
   Four zero-cost fan features, one file for all four pages:
     ① ginkgo alley postbox   (story -> Supabase sea_story_add)
     ② next-song vote         (Supabase sea_vote / sea_vote_tally)
     ③ 30-second test         (40-song match -> Canvas prescription PNG)
     ④ NIGHTERS resident card (Supabase sea_card_issue -> Canvas PNG)
     ⑤ 2 A.M. letter          (existing newsletter_subscribers table)
   Every visible string lives in the dictionary below and follows
   <html lang>, so no Korean stays behind on the en/zh/ja pages.
   No paid API and no build step: canvases are drawn in the browser.
   ========================================================= */
(function () {
  'use strict';

  var root = document.documentElement;
  var raw = (root.getAttribute('lang') || 'ko').toLowerCase();
  var L = raw.indexOf('zh') === 0 ? 'zh' : raw.indexOf('ja') === 0 ? 'ja' : raw.indexOf('en') === 0 ? 'en' : 'ko';
  var LI = { ko: 0, en: 1, ja: 2, zh: 3 }[L];

  /* Supabase — same free project as comments/views; the key is the public
     publishable key, and every write goes through a server-side RPC. */
  var API = {
    url: 'https://gsyqduysdzoifvyovfsc.supabase.co',
    key: 'sb_publishable_3AGJcDCF27lkTlaKYrIgKg_9kRPJZZ3',
    newsletter: 'https://gsyqduysdzoifvyovfsc.supabase.co/rest/v1/newsletter_subscribers'
  };
  /* Monthly poll key. Change the suffix when a new poll starts; old votes
     stay in the table and the new poll simply starts from zero. */
  var POLL = 'sea-next-2026-12';
  var SITE = 'insightbriefnews.com';
  var PAGE = SITE + (L === 'ko' ? '/sea.html' : '/' + L + '/sea.html');
  var PAGE_URL = 'https://' + PAGE;

  var SONGS = (window.SEA_FAN_SONGS || []).slice();
  var GENRES = window.SEA_FAN_GENRES || {};
  /* sea-fan-data.js is generated from sea-hub.js; if it ever fails to load the
     two catalogue features (test, card) stay hidden instead of throwing. */
  var HAS_SONGS = SONGS.length > 0;

  /* ---------------------------------------------------------------- text */
  var T = {
    ko: {
      lead: '네 가지로 놀아요. 사연을 우체통에 넣고, 다음 곡을 고르고, 30초 테스트로 오늘 밤 처방전을 받고, NIGHTERS 주민증을 받으세요. 전부 무료고 가입도 필요 없습니다.',
      postNo: '01', postTitle: '은행나무 골목 사연 우체통', postSub: 'Story box',
      postDesc: '골목 우체통에 사연을 넣어 두면 세아가 다음 곡 가사와 웹소설 「오늘도 간판 불을 끈다」 소재로 읽습니다. 채택되면 곡 소개에 닉네임을 남깁니다.',
      postNick: '닉네임 (선택)', postNickPh: '봉투에 남을 이름',
      postBody: '사연', postBodyPh: '오늘 제일 서운했던 일, 아직 못 한 말, 다음 곡에 담았으면 하는 장면… (5자 이상)',
      postConsent: '이 사연이 다음 곡 가사와 웹소설 소재로 쓰일 수 있음에 동의합니다.',
      postSend: '우체통에 넣기', postSending: '넣는 중…',
      postDone: '도착했어요. 접수번호 No.{no}.',
      postTotal: '지금까지 {n}편이 도착했어요.', postTotalShort: '편 도착',
      postNeedBody: '사연을 조금만 더 적어 주세요. (5자 이상)',
      postNeedConsent: '동의에 체크해 주세요.',
      postFail: '지금은 넣지 못했어요. 잠시 뒤 다시 시도해 주세요.',
      postNote: '실명·연락처는 받지 않습니다. 닉네임과 사연만 서버에 저장되고, 사연 본문은 공개되지 않아요.',

      voteNo: '02', voteTitle: '다음 곡 주제 투표', voteSub: 'One tap',
      voteDesc: '다음 밤 세아가 부를 곡은? 한 곡에만 한 표를 행사할 수 있고, 결과는 서버 집계로 바로 보여 드립니다.',
      voteOpts: [
        { k: 'ginkgo', t: '「은행나무 골목」', s: '골목, 이모의 국수집, 3년 전 이름 없는 노래' },
        { k: 'lastbus', t: '「막차 앞에서」', s: '야근 끝, 손 흔드는 사람 하나' },
        { k: 'snowletter', t: '「첫눈에 쓰는 편지」', s: '연말, 보내지 못한 봉투' },
        { k: 'rooftop', t: '「옥탑방 창문」', s: '이사 온 첫날, 아직 이름 없는 방' }
      ],
      voteMine: '내 선택', voteTotal: '{n}표 참여',
      voteEmpty: '아직 표가 없어요. 첫 표를 남겨 주세요.',
      voteDone: '투표 완료. 고마워요!',
      voteAlready: '이미 투표하셨어요. 집계는 계속 볼 수 있어요.',
      voteNote: '1인 1표 · 서버에서 한 번 더 중복을 막습니다.',
      voteFail: '지금은 집계를 불러오지 못했어요. 잠시 뒤 다시 열어 주세요.',
      voteErr: '표를 넣지 못했어요. 잠시 뒤 다시 시도해 주세요.',

      testNo: '03', testTitle: '오늘 밤 내 세아 처방전', testSub: '30 seconds',
      testDesc: '기분·시간대·장면 세 가지만 고르면 마흔 곡 중 오늘 밤에 맞는 한 곡과 처방전 이미지를 만들어 드립니다.',
      testQ1: '지금 기분은?', testQ2: '지금 몇 시쯤?', testQ3: '지금 장면은?',
      moods: [['tired', '지쳐 있어', '😮‍💨'], ['lonely', '쓸쓸해', '🌧'], ['flutter', '설레', '✨'], ['excited', '신나', '⚡'], ['blank', '아무 생각 없이', '🫥'], ['miss', '보고 싶어', '📮']],
      times: [['commute', '막 퇴근길'], ['nine', '밤 아홉 시'], ['midnight', '자정을 넘어'], ['morning', '주말 오전']],
      scenes: [['night', '혼자인 방'], ['rain', '비 오는 창가'], ['drive', '차 안, 도시 불빛'], ['move', '이사 온 첫날'], ['party', '회식 끝난 밤'], ['cafe', '주말 홈카페']],
      rxKicker: '오늘 밤의 처방', rxListen: '유튜브로 듣기', rxSave: '처방전 저장 (PNG)', rxAgain: '다시 받기',
      rxDose: '복용법 — 자기 전 1회, 소리 조금 크게.',
      rxCaution: '주의 — 눈물이 날 수 있습니다. 괜찮습니다.',
      rxStore: '보관 — 내일 아침까지 지우지 말 것.',
      rxTime: '처방 시각',
      rxRowMood: '기분', rxRowTime: '시간대', rxRowScene: '장면',
      rxLines: {
        tired: '오늘은 아무것도 증명하지 않아도 되는 밤이에요.',
        lonely: '혼자인 게 이상한 게 아니라, 이 밤이 길 뿐이에요.',
        flutter: '설렘은 원래 조용히 와요. 이 곡이 그 소리예요.',
        excited: '기분 좋은 날은 아껴두지 말고 그대로 흘려보내세요.',
        blank: '아무 생각 없이 듣는 곡이에요. 그게 오늘의 할 일입니다.',
        miss: '보고 싶은 마음은 숨기지 않아도 돼요. 노래가 대신 말해 줍니다.'
      },
      rxMake: '처방전 만드는 중…', rxFail: '처방전을 만들지 못했어요. 잠시 뒤 다시 시도해 주세요.',

      cardNo: '04', cardTitle: 'NIGHTERS 주민증', cardSub: 'Digital fan card',
      cardDesc: '닉네임과 최애곡을 넣으면 별 머리핀 모티프의 복고풍 주민증이 만들어집니다. 발급 번호는 서버에서 나가는 고유 번호예요.',
      cardNick: '닉네임 (최대 12자)', cardNickPh: '주민증에 새길 이름', cardSong: '최애곡',
      cardIssue: '주민증 발급', cardIssuing: '발급 중…',
      cardDone: 'No.{no} · {n}번째 NIGHTER', cardSave: '주민증 저장 (PNG)',
      cardPreview: '닉네임과 최애곡을 넣고 발급을 누르면 여기에 카드가 나타납니다.',
      cardNeedNick: '닉네임을 넣어 주세요.', cardFail: '지금은 발급하지 못했어요. 잠시 뒤 다시 시도해 주세요.',
      cardLabels: { name: 'NAME', track: 'FAVORITE TRACK', issued: 'ISSUED', club: 'CLUB', no: 'No.' },
      cardClub: '은행나무 골목 · 서울',

      letterNo: '05', letterTitle: '세아의 새벽 2시 편지', letterSub: 'Newsletter',
      letterDesc: '새 곡이 나오면 새벽 두 시에 한 통만 보내 드립니다. 언제든 그만받을 수 있어요.',
      letterPh: '이메일 주소', letterBtn: '받아보기', letterSending: '신청 중…',
      letterDone: '신청됐어요. 새벽 두 시에 만나요.', letterDup: '이미 신청된 주소예요.',
      letterBad: '이메일 주소를 확인해 주세요.', letterFail: '지금은 신청을 받지 못했어요.',
      letterNote: '주소는 이 편지 발송에만 씁니다. 광고나 제3자 제공은 없습니다.',

      shareX: 'X에 자랑하기', shareCopy: '링크 복사', shareCopied: '복사했어요',
      shareRx: '오늘 밤 내 세아 처방전: 「{song}」', shareCard: 'NIGHTERS 주민증 No.{no} 받았어요'
    },

    en: {
      lead: 'Four things to do tonight: drop a story in the postbox, pick the next song, take the 30-second test for tonight’s prescription, and get your NIGHTERS resident card. All free, no sign-up.',
      postNo: '01', postTitle: 'Ginkgo Alley Postbox', postSub: 'Story box',
      postDesc: 'Leave a story in the alley postbox and SEA reads it for the next song’s lyrics and for the web novel “I Turn Off the Sign Again Tonight.” If yours is picked, your nickname goes in the track notes.',
      postNick: 'Nickname (optional)', postNickPh: 'The name on the envelope',
      postBody: 'Your story', postBodyPh: 'Something that hurt today, words you never said, a scene you want in the next song… (5 characters or more)',
      postConsent: 'I agree that this story may be used for the next song’s lyrics and the web novel.',
      postSend: 'Drop it in the postbox', postSending: 'Dropping it in…',
      postDone: 'It arrived. Ticket No. {no}.',
      postTotal: '{n} stories have arrived so far.', postTotalShort: 'stories arrived',
      postNeedBody: 'Please write a little more (5 characters or more).',
      postNeedConsent: 'Please tick the consent box.',
      postFail: 'Could not post it just now. Please try again in a moment.',
      postNote: 'No real names or contact details. Only your nickname and the story are stored, and the story itself is never shown in public.',

      voteNo: '02', voteTitle: 'Vote: the next song', voteSub: 'One tap',
      voteDesc: 'What does SEA sing next? You get one vote, and the tally comes straight from the server.',
      voteOpts: [
        { k: 'ginkgo', t: '“Ginkgo Alley”', s: 'The alley, my aunt’s noodle shop, the nameless song from three years ago' },
        { k: 'lastbus', t: '“Before the Last Bus”', s: 'After overtime, someone waving' },
        { k: 'snowletter', t: '“A Letter in the First Snow”', s: 'Year-end, an envelope never sent' },
        { k: 'rooftop', t: '“The Rooftop Window”', s: 'First night after moving, a room with no name yet' }
      ],
      voteMine: 'Your pick', voteTotal: '{n} votes',
      voteEmpty: 'No votes yet — be the first.',
      voteDone: 'Voted. Thank you!',
      voteAlready: 'You already voted. The tally stays open.',
      voteNote: 'One vote per person, checked again on the server.',
      voteFail: 'Could not load the tally. Please reopen in a moment.',
      voteErr: 'Could not record the vote. Please try again.',

      testNo: '03', testTitle: 'Tonight’s SEA Prescription', testSub: '30 seconds',
      testDesc: 'Pick a mood, an hour and a scene. You get one of forty songs and a prescription image you can save.',
      testQ1: 'How do you feel right now?', testQ2: 'What time is it?', testQ3: 'Where are you?',
      moods: [['tired', 'Worn out', '😮‍💨'], ['lonely', 'Lonely', '🌧'], ['flutter', 'Fluttering', '✨'], ['excited', 'Wired up', '⚡'], ['blank', 'Blank', '🫥'], ['miss', 'Missing someone', '📮']],
      times: [['commute', 'Just left work'], ['nine', 'Nine at night'], ['midnight', 'Past midnight'], ['morning', 'Weekend morning']],
      scenes: [['night', 'A room, alone'], ['rain', 'A window in the rain'], ['drive', 'In the car, city lights'], ['move', 'First night after moving'], ['party', 'After the company dinner'], ['cafe', 'Weekend at home']],
      rxKicker: 'Prescription for tonight', rxListen: 'Listen on YouTube', rxSave: 'Save prescription (PNG)', rxAgain: 'Take it again',
      rxDose: 'Dose — once before bed, a little louder than usual.',
      rxCaution: 'Caution — may cause tears. That is fine.',
      rxStore: 'Storage — do not delete before tomorrow morning.',
      rxTime: 'Issued at',
      rxRowMood: 'Mood', rxRowTime: 'Hour', rxRowScene: 'Scene',
      rxLines: {
        tired: 'Tonight you do not have to prove anything.',
        lonely: 'Being alone is not strange; the night is just long.',
        flutter: 'A flutter always arrives quietly. This song is its sound.',
        excited: 'Do not save a good mood — let it out.',
        blank: 'A song for thinking nothing. That is tonight’s only task.',
        miss: 'You can miss someone out loud. The song says it for you.'
      },
      rxMake: 'Making the prescription…', rxFail: 'Could not make the prescription. Please try again in a moment.',

      cardNo: '04', cardTitle: 'NIGHTERS Resident Card', cardSub: 'Digital fan card',
      cardDesc: 'Give a nickname and a favourite song, and you get a retro resident card with the star hairpin. The number is issued once, by the server.',
      cardNick: 'Nickname (up to 12)', cardNickPh: 'The name on your card', cardSong: 'Favourite song',
      cardIssue: 'Issue my card', cardIssuing: 'Issuing…',
      cardDone: 'No.{no} · NIGHTER #{n}', cardSave: 'Save card (PNG)',
      cardPreview: 'Add a nickname and a favourite song, then press issue — your card appears here.',
      cardNeedNick: 'Please write a nickname.', cardFail: 'Could not issue the card. Please try again in a moment.',
      cardLabels: { name: 'NAME', track: 'FAVORITE TRACK', issued: 'ISSUED', club: 'CLUB', no: 'No.' },
      cardClub: 'Ginkgo Alley · Seoul',

      letterNo: '05', letterTitle: 'SEA’s 2 A.M. Letter', letterSub: 'Newsletter',
      letterDesc: 'When a new song is out, one letter at two in the morning. Leave whenever you like.',
      letterPh: 'Email address', letterBtn: 'Send me the letter', letterSending: 'Signing up…',
      letterDone: 'You are in. See you at two in the morning.', letterDup: 'That address is already on the list.',
      letterBad: 'Please check the email address.', letterFail: 'Could not sign you up right now.',
      letterNote: 'The address is used only for this letter. No ads, no third parties.',

      shareX: 'Show it off on X', shareCopy: 'Copy link', shareCopied: 'Copied',
      shareRx: 'Tonight’s SEA prescription: “{song}”', shareCard: 'I got NIGHTERS resident card No.{no}'
    },

    ja: {
      lead: '四つで遊べます。物語をポストへ、次の曲を一票で、30秒テストで今夜の処方箋を、そしてNIGHTERS住民証を。すべて無料、登録もいりません。',
      postNo: '01', postTitle: 'いちょう小路のポスト', postSub: 'Story box',
      postDesc: '小路のポストに物語を入れておくと、セアが次の曲の歌詞とウェブ小説「今日も看板の灯を消す」の素材として読みます。採用されたら曲の紹介にニックネームを載せます。',
      postNick: 'ニックネーム（任意）', postNickPh: '封筒に残る名前',
      postBody: '物語', postBodyPh: '今日いちばん寂しかったこと、まだ言えていない言葉、次の曲に入れてほしい場面…（5文字以上）',
      postConsent: 'この物語が次の曲の歌詞とウェブ小説の素材に使われることに同意します。',
      postSend: 'ポストに入れる', postSending: '入れています…',
      postDone: '届きました。受付番号 No.{no}。',
      postTotal: 'これまでに {n} 通届いています。', postTotalShort: '通 到着',
      postNeedBody: 'もう少しだけ書いてください（5文字以上）。',
      postNeedConsent: '同意にチェックしてください。',
      postFail: 'いまは入れられませんでした。少し後でもう一度お試しください。',
      postNote: '本名・連絡先は受け取りません。ニックネームと物語だけを保存し、物語の本文は公開されません。',

      voteNo: '02', voteTitle: '次の曲テーマ投票', voteSub: 'One tap',
      voteDesc: '次の夜、セアが歌うのは？ 一票だけ、集計はサーバーからそのまま届きます。',
      voteOpts: [
        { k: 'ginkgo', t: '「いちょう小路」', s: '小路、叔母さんの麺屋、3年前の名もない歌' },
        { k: 'lastbus', t: '「終電の前で」', s: '残業明け、手を振る人がひとり' },
        { k: 'snowletter', t: '「初雪に書く手紙」', s: '年末、出せなかった封筒' },
        { k: 'rooftop', t: '「屋上の窓」', s: '引っ越した初日、まだ名前のない部屋' }
      ],
      voteMine: 'あなたの一票', voteTotal: '{n}票',
      voteEmpty: 'まだ票がありません。最初の一票をどうぞ。',
      voteDone: '投票しました。ありがとう！',
      voteAlready: 'もう投票済みです。集計はいつでも見られます。',
      voteNote: 'お一人一票・サーバーでもう一度重複を防ぎます。',
      voteFail: '集計を読み込めませんでした。少し後で開き直してください。',
      voteErr: '票を入れられませんでした。少し後でもう一度。',

      testNo: '03', testTitle: '今夜のセア処方箋', testSub: '30 seconds',
      testDesc: '気分・時間帯・場面の三つを選ぶと、40曲から今夜に合う1曲と、保存できる処方箋画像を作ります。',
      testQ1: 'いまの気分は？', testQ2: 'いま何時ごろ？', testQ3: 'いまの場面は？',
      moods: [['tired', '疲れてる', '😮‍💨'], ['lonely', 'さびしい', '🌧'], ['flutter', 'ときめいてる', '✨'], ['excited', 'はしゃぎたい', '⚡'], ['blank', '何も考えたくない', '🫥'], ['miss', '会いたい', '📮']],
      times: [['commute', '仕事帰り'], ['nine', '夜の九時'], ['midnight', '日付が変わるころ'], ['morning', '週末の午前']],
      scenes: [['night', 'ひとりの部屋'], ['rain', '雨の窓辺'], ['drive', '車の中、街の灯り'], ['move', '引っ越した初日'], ['party', '飲み会の帰り'], ['cafe', '週末の家']],
      rxKicker: '今夜の処方', rxListen: 'YouTubeで聴く', rxSave: '処方箋を保存（PNG）', rxAgain: 'もう一度',
      rxDose: '用法 — 寝る前に1回、少し大きめの音で。',
      rxCaution: '注意 — 涙が出ることがあります。大丈夫です。',
      rxStore: '保管 — 明日の朝までは消さないこと。',
      rxTime: '処方時刻',
      rxRowMood: '気分', rxRowTime: '時間帯', rxRowScene: '場面',
      rxLines: {
        tired: '今夜は何も証明しなくていい夜です。',
        lonely: 'ひとりでいるのは変じゃない、夜が長いだけ。',
        flutter: 'ときめきはいつも静かに来る。この曲はその音。',
        excited: 'いい気分は取っておかないで、そのまま流して。',
        blank: '何も考えずに聴く曲。それが今夜の宿題です。',
        miss: '会いたい気持ちは隠さなくていい。歌が代わりに言います。'
      },
      rxMake: '処方箋を作っています…', rxFail: '処方箋を作れませんでした。少し後でもう一度。',

      cardNo: '04', cardTitle: 'NIGHTERS 住民証', cardSub: 'Digital fan card',
      cardDesc: 'ニックネームと好きな曲を入れると、星のヘアピンをあしらったレトロな住民証ができます。番号はサーバーが一度だけ発行します。',
      cardNick: 'ニックネーム（12文字まで）', cardNickPh: '住民証に載せる名前', cardSong: '好きな曲',
      cardIssue: '住民証を発行', cardIssuing: '発行中…',
      cardDone: 'No.{no} · {n}人目のNIGHTER', cardSave: '住民証を保存（PNG）',
      cardPreview: 'ニックネームと好きな曲を入れて発行を押すと、ここにカードが出ます。',
      cardNeedNick: 'ニックネームを入れてください。', cardFail: 'いまは発行できませんでした。少し後でもう一度。',
      cardLabels: { name: 'NAME', track: 'FAVORITE TRACK', issued: 'ISSUED', club: 'CLUB', no: 'No.' },
      cardClub: 'いちょう小路 · ソウル',

      letterNo: '05', letterTitle: 'セアの午前2時の手紙', letterSub: 'Newsletter',
      letterDesc: '新しい曲が出たら、午前2時に一通だけ。いつでもやめられます。',
      letterPh: 'メールアドレス', letterBtn: '受け取る', letterSending: '登録中…',
      letterDone: '登録できました。午前2時に会いましょう。', letterDup: 'すでに登録されているアドレスです。',
      letterBad: 'メールアドレスを確認してください。', letterFail: 'いまは登録を受け付けられませんでした。',
      letterNote: 'アドレスはこの手紙の送付にだけ使います。広告や第三者提供はありません。',

      shareX: 'Xで見せる', shareCopy: 'リンクをコピー', shareCopied: 'コピーしました',
      shareRx: '今夜のセア処方箋：「{song}」', shareCard: 'NIGHTERS住民証 No.{no} を受け取りました'
    },

    zh: {
      lead: '四种玩法：把故事投进邮箱、一票选出下一首歌、用30秒测试领取今晚的处方，还有NIGHTERS居民证。全部免费，也不用注册。',
      postNo: '01', postTitle: '银杏小巷邮箱', postSub: 'Story box',
      postDesc: '把故事投进小巷的邮箱，SEA 会把它读作下一首歌的歌词和网络小说《今天也关掉招牌的灯》的素材。若被选中，会在歌曲介绍里留下你的昵称。',
      postNick: '昵称（可选）', postNickPh: '留在信封上的名字',
      postBody: '故事', postBodyPh: '今天最难过的一件事、还没说出口的话、想放进下一首歌的场景……（5个字以上）',
      postConsent: '我同意这个故事可用于下一首歌的歌词和网络小说素材。',
      postSend: '投进邮箱', postSending: '正在投递…',
      postDone: '已送达。受理编号 No.{no}。',
      postTotal: '目前已有 {n} 封送达。', postTotalShort: '封已送达',
      postNeedBody: '请再多写一点（5个字以上）。',
      postNeedConsent: '请勾选同意。',
      postFail: '现在没投进去。请稍后再试。',
      postNote: '不收真实姓名和联系方式。只保存昵称和故事，故事正文不会公开。',

      voteNo: '02', voteTitle: '下一首歌主题投票', voteSub: 'One tap',
      voteDesc: '下一个夜晚 SEA 唱什么？只能投一票，结果直接来自服务器统计。',
      voteOpts: [
        { k: 'ginkgo', t: '《银杏小巷》', s: '小巷、姨母的面馆、三年前那首没有名字的歌' },
        { k: 'lastbus', t: '《末班车前》', s: '加班结束，只有一个人还在挥手' },
        { k: 'snowletter', t: '《初雪时写的信》', s: '年末，没有寄出的信封' },
        { k: 'rooftop', t: '《阁楼的窗》', s: '搬来的第一晚，还没有名字的房间' }
      ],
      voteMine: '你的一票', voteTotal: '{n} 票',
      voteEmpty: '还没有票。来投第一票吧。',
      voteDone: '投好了，谢谢！',
      voteAlready: '你已经投过票了。结果随时可以看。',
      voteNote: '每人一票，服务器会再查一次重复。',
      voteFail: '没能加载统计。请稍后重新打开。',
      voteErr: '没能投票。请稍后再试。',

      testNo: '03', testTitle: '今晚的SEA处方', testSub: '30 seconds',
      testDesc: '选好心情、时间和场景，就从四十首歌里得到今晚的一首，还有一张可以保存的处方图。',
      testQ1: '现在的心情？', testQ2: '现在几点？', testQ3: '现在的场景？',
      moods: [['tired', '有点累', '😮‍💨'], ['lonely', '有点孤单', '🌧'], ['flutter', '有点心动', '✨'], ['excited', '想兴奋一下', '⚡'], ['blank', '什么都不想', '🫥'], ['miss', '想念谁', '📮']],
      times: [['commute', '刚下班'], ['nine', '晚上九点'], ['midnight', '过了午夜'], ['morning', '周末上午']],
      scenes: [['night', '一个人的房间'], ['rain', '下雨的窗边'], ['drive', '车里，城市灯光'], ['move', '搬来的第一晚'], ['party', '聚餐结束的夜里'], ['cafe', '周末在家']],
      rxKicker: '今晚的处方', rxListen: '在 YouTube 听', rxSave: '保存处方（PNG）', rxAgain: '再来一次',
      rxDose: '用法 — 睡前一次，声音稍大。',
      rxCaution: '注意 — 可能会流泪。没关系。',
      rxStore: '保存 — 明早之前不要删掉。',
      rxTime: '开方时间',
      rxRowMood: '心情', rxRowTime: '时间', rxRowScene: '场景',
      rxLines: {
        tired: '今晚不必向谁证明什么。',
        lonely: '一个人并不奇怪，只是夜有点长。',
        flutter: '心动总是安静地来，这首歌就是它的声音。',
        excited: '好心情不要留着，让它流出来。',
        blank: '适合什么都不想的时候听，这就是今晚的作业。',
        miss: '想念不用藏着，歌会替你说。'
      },
      rxMake: '正在生成处方…', rxFail: '没能生成处方。请稍后再试。',

      cardNo: '04', cardTitle: 'NIGHTERS 居民证', cardSub: 'Digital fan card',
      cardDesc: '填上昵称和最爱的歌，就会生成一张带星星发夹的复古居民证。编号由服务器一次性发放。',
      cardNick: '昵称（最多12字）', cardNickPh: '写进居民证的名字', cardSong: '最爱的歌',
      cardIssue: '领取居民证', cardIssuing: '正在发放…',
      cardDone: 'No.{no} · 第 {n} 位 NIGHTER', cardSave: '保存居民证（PNG）',
      cardPreview: '填上昵称和最爱的歌，按下领取，卡片会出现在这里。',
      cardNeedNick: '请填上昵称。', cardFail: '现在没能发放。请稍后再试。',
      cardLabels: { name: 'NAME', track: 'FAVORITE TRACK', issued: 'ISSUED', club: 'CLUB', no: 'No.' },
      cardClub: '银杏小巷 · 首尔',

      letterNo: '05', letterTitle: 'SEA 的凌晨两点信', letterSub: 'Newsletter',
      letterDesc: '有新歌时，凌晨两点只寄一封。随时可以退订。',
      letterPh: '邮箱地址', letterBtn: '订阅', letterSending: '提交中…',
      letterDone: '订阅好了。凌晨两点见。', letterDup: '这个地址已经订阅过了。',
      letterBad: '请检查邮箱地址。', letterFail: '现在没能受理订阅。',
      letterNote: '地址只用于寄这封信，不做广告，也不提供给第三方。',

      shareX: '晒到 X', shareCopy: '复制链接', shareCopied: '已复制',
      shareRx: '今晚的SEA处方：《{song}》', shareCard: '我领到了 NIGHTERS 居民证 No.{no}'
    }
  };
  var t = T[L];

  /* ---------------------------------------------------------------- utils */
  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function fill(str, map) {
    return String(str).replace(/\{(\w+)\}/g, function (m, k) {
      return map && map[k] != null ? map[k] : m;
    });
  }
  function num(n) { return Number(n || 0).toLocaleString(L === 'ko' ? 'ko-KR' : L === 'ja' ? 'ja-JP' : L === 'zh' ? 'zh-CN' : 'en-US'); }
  function pad4(n) { return String(n || 0).replace(/^(\d{1,3})$/, function (m) { return '000'.slice(m.length) + m; }); }
  function dateStr(d) {
    var y = d.getFullYear(), m = d.getMonth() + 1, day = d.getDate();
    return y + '.' + (m < 10 ? '0' + m : m) + '.' + (day < 10 ? '0' + day : day);
  }
  function clockStr(d) {
    var h = d.getHours(), mi = d.getMinutes();
    return (h < 10 ? '0' + h : h) + ':' + (mi < 10 ? '0' + mi : mi);
  }

  function rpc(fn, payload) {
    return fetch(API.url + '/rest/v1/rpc/' + fn, {
      method: 'POST',
      headers: {
        'apikey': API.key,
        'Authorization': 'Bearer ' + API.key,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(payload || {})
    }).then(function (res) {
      return res.text().then(function (text) {
        var data = null;
        try { data = text ? JSON.parse(text) : null; } catch (e) { data = null; }
        if (!res.ok) {
          var err = new Error((data && data.message) || ('HTTP ' + res.status));
          err.code = (data && data.message) || ('HTTP ' + res.status);
          throw err;
        }
        return data;
      });
    });
  }

  function visitorId() {
    var key = 'sea-fan-visitor';
    try {
      var v = window.localStorage.getItem(key);
      if (v && /^[A-Za-z0-9_-]{8,64}$/.test(v)) return v;
      v = 'n' + Date.now().toString(36) + Math.random().toString(36).slice(2, 9);
      window.localStorage.setItem(key, v);
      return v;
    } catch (e) { return ''; }
  }
  function lsGet(k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { window.localStorage.setItem(k, v); } catch (e) { /* no storage */ } }

  function say(el, msg, kind) {
    if (!el) return;
    el.textContent = msg || '';
    el.className = el.className.replace(/\s*is-(ok|bad)/g, '') + (kind ? ' is-' + kind : '');
  }

  function songTitle(s) { return s.ti[LI] || s.ti[0]; }
  function songGenre(s) {
    var g = GENRES[s.g];
    return g ? (g[LI] || g[0]) : s.gk;
  }
  function songUrl(s) { return 'https://youtu.be/' + s.mv; }

  /* ---------------------------------------------------------------- markup */
  var host = $('[data-sea-fan]');
  if (!host) return;

  var leadEl = $('[data-fan="lead"]');
  if (leadEl) leadEl.textContent = t.lead;

  function optButtons(list, group, twoCol) {
    return list.map(function (o) {
      return '<button class="ft__o" type="button" data-group="' + group + '" data-key="' + o[0] + '" aria-pressed="false">' +
        (o[2] ? '<em aria-hidden="true">' + o[2] + '</em>' : '') + o[1] + '</button>';
    }).join('');
  }

  host.innerHTML =
    /* ① postbox */
    '<div class="fanz">' +
      '<article class="fz" id="postbox">' +
        '<div class="fz__hd">' +
          '<p class="fz__no">' + t.postNo + '</p>' +
          '<h3 class="fz__t">' + t.postTitle + '<small>' + t.postSub + '</small></h3>' +
          '<p class="fz__d">' + t.postDesc + '</p>' +
        '</div>' +
        '<form class="fz__form" data-post novalidate>' +
          '<label><span>' + t.postNick + '</span>' +
            '<input type="text" name="nickname" maxlength="24" autocomplete="off" placeholder="' + t.postNickPh + '"></label>' +
          '<label><span>' + t.postBody + '</span>' +
            '<textarea name="body" rows="5" maxlength="800" required placeholder="' + t.postBodyPh + '"></textarea></label>' +
          '<label class="fz__check"><input type="checkbox" name="consent"><span>' + t.postConsent + '</span></label>' +
          '<div class="fz__foot">' +
            '<button class="fzb fzb--fill" type="submit" data-post-send>' + t.postSend + '</button>' +
            '<p class="fz__status" data-post-status role="status" aria-live="polite"></p>' +
          '</div>' +
          '<p class="fz__note">' + t.postNote + '</p>' +
        '</form>' +
        '<div class="fz__meter"><b data-post-total>—</b><span data-post-total-label>' + t.postTotalShort + '</span></div>' +
      '</article>' +

      /* ② vote */
      '<article class="fz" id="vote">' +
        '<div class="fz__hd">' +
          '<p class="fz__no">' + t.voteNo + '</p>' +
          '<h3 class="fz__t">' + t.voteTitle + '<small>' + t.voteSub + '</small></h3>' +
          '<p class="fz__d">' + t.voteDesc + '</p>' +
        '</div>' +
        '<div class="fv" data-vote-list></div>' +
        '<div class="fv__foot">' +
          '<span class="fv__total" data-vote-total>—</span>' +
        '</div>' +
        '<p class="fz__status" data-vote-status role="status" aria-live="polite"></p>' +
        '<p class="fz__note">' + t.voteNote + '</p>' +
      '</article>' +

      /* ③ test */
      '<article class="fz" id="nighttest">' +
        '<div class="fz__hd">' +
          '<p class="fz__no">' + t.testNo + '</p>' +
          '<h3 class="fz__t">' + t.testTitle + '<small>' + t.testSub + '</small></h3>' +
          '<p class="fz__d">' + t.testDesc + '</p>' +
        '</div>' +
        '<div class="ft__bar" data-ft-bar><i class="on"></i><i></i><i></i></div>' +
        '<div class="ft__steps" data-ft-steps>' +
          '<div class="ft__q"><p>' + t.testQ1 + '</p><div class="ft__opts">' + optButtons(t.moods, 'mood') + '</div></div>' +
          '<div class="ft__q"><p>' + t.testQ2 + '</p><div class="ft__opts">' + optButtons(t.times, 'time') + '</div></div>' +
          '<div class="ft__q"><p>' + t.testQ3 + '</p><div class="ft__opts">' + optButtons(t.scenes, 'scene') + '</div></div>' +
        '</div>' +
        '<div class="ft__res" data-ft-res hidden></div>' +
      '</article>' +

      /* ④ card */
      '<article class="fz" id="fancard">' +
        '<div class="fz__hd">' +
          '<p class="fz__no">' + t.cardNo + '</p>' +
          '<h3 class="fz__t">' + t.cardTitle + '<small>' + t.cardSub + '</small></h3>' +
          '<p class="fz__d">' + t.cardDesc + '</p>' +
        '</div>' +
        '<div class="fz__row">' +
          '<label><span>' + t.cardNick + '</span>' +
            '<input type="text" name="fc-nick" maxlength="12" autocomplete="off" placeholder="' + t.cardNickPh + '"></label>' +
          '<label><span>' + t.cardSong + '</span><select name="fc-song" data-fc-song></select></label>' +
        '</div>' +
        '<div class="fz__foot">' +
          '<button class="fzb fzb--fill" type="button" data-fc-issue>' + t.cardIssue + '</button>' +
          '<p class="fz__status" data-fc-status role="status" aria-live="polite"></p>' +
        '</div>' +
        '<div class="fc__preview" data-fc-preview><div class="fc__ph">' + t.cardPreview + '</div></div>' +
        '<div class="fz__share" data-fc-share hidden>' +
          '<button type="button" data-fc-copy>' + t.shareCopy + '</button>' +
          '<a href="#" target="_blank" rel="noopener noreferrer" data-fc-x>' + t.shareX + ' ↗</a>' +
        '</div>' +
      '</article>' +

      /* ⑤ letter */
      '<article class="fz fz--letter" id="letter">' +
        '<div class="fz__hd">' +
          '<p class="fz__no">' + t.letterNo + '</p>' +
          '<h3 class="fz__t">' + t.letterTitle + '<small>' + t.letterSub + '</small></h3>' +
          '<p class="fz__d">' + t.letterDesc + '</p>' +
        '</div>' +
        '<form class="fz__letterform" data-letter novalidate>' +
          '<input type="email" name="email" maxlength="254" autocomplete="email" placeholder="' + t.letterPh + '" required>' +
          '<button class="fzb fzb--fill" type="submit" data-letter-send>' + t.letterBtn + '</button>' +
        '</form>' +
        '<p class="fz__status" data-letter-status role="status" aria-live="polite"></p>' +
        '<p class="fz__note">' + t.letterNote + '</p>' +
      '</article>' +
    '</div>';

  /* ---------------------------------------------------------------- ① postbox */
  (function initPost() {
    var form = $('[data-post]', host);
    if (!form) return;
    var totalEl = $('[data-post-total]', host);
    var statusEl = $('[data-post-status]', host);
    var sendBtn = $('[data-post-send]', host);

    rpc('sea_story_count').then(function (n) {
      totalEl.textContent = num(n);
    }).catch(function () {
      totalEl.textContent = '—';
    });

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var nick = form.nickname.value.trim();
      var body = form.body.value.trim();
      var consent = form.consent.checked;

      if (body.length < 5) { say(statusEl, t.postNeedBody, 'bad'); form.body.focus(); return; }
      if (!consent) { say(statusEl, t.postNeedConsent, 'bad'); return; }

      sendBtn.disabled = true;
      say(statusEl, t.postSending);
      rpc('sea_story_add', {
        p_nickname: nick || null,
        p_mood: null,
        p_body: body,
        p_lang: L,
        p_page: location.pathname
      }).then(function (rows) {
        var row = (rows && rows[0]) || {};
        form.reset();
        say(statusEl, fill(t.postDone, { no: pad4(row.ticket) }), 'ok');
        if (row.total != null) totalEl.textContent = num(row.total);
      }).catch(function (err) {
        if (err && err.code === 'story_too_short') say(statusEl, t.postNeedBody, 'bad');
        else if (err && err.code === 'rate_limited') say(statusEl, t.postFail, 'bad');
        else say(statusEl, t.postFail, 'bad');
      }).then(function () { sendBtn.disabled = false; });
    });
  })();

  /* ---------------------------------------------------------------- ② vote */
  (function initVote() {
    var listEl = $('[data-vote-list]', host);
    var totalEl = $('[data-vote-total]', host);
    var statusEl = $('[data-vote-status]', host);
    if (!listEl) return;

    var opts = t.voteOpts;
    var tallies = {};
    var total = 0;
    var mine = lsGet('sea-fan-vote:' + POLL) || '';

    listEl.innerHTML = opts.map(function (o) {
      return '<button class="fv__opt" type="button" data-choice="' + o.k + '">' +
        '<span class="fv__fill" data-fill></span>' +
        '<span class="fv__in">' +
          '<span class="fv__tx"><b>' + o.t + '</b><em>' + o.s + '</em></span>' +
          '<span class="fv__pc"><span data-pc>0</span><small>%</small></span>' +
        '</span>' +
      '</button>';
    }).join('');

    function paint() {
      var sum = 0;
      for (var k in tallies) sum += Number(tallies[k]) || 0;
      total = sum;
      /* 서버에 표가 하나도 없는데 이 브라우저만 '투표함'으로 남아 있으면
         (지난 투표를 새로 시작했거나 표가 정리된 경우) 그 기억을 버리고
         다시 투표할 수 있게 한다. */
      if (!sum && mine) { mine = ''; lsSet('sea-fan-vote:' + POLL, ''); }
      opts.forEach(function (o) {
        var btn = listEl.querySelector('[data-choice="' + o.k + '"]');
        if (!btn) return;
        var v = Number(tallies[o.k]) || 0;
        var pc = sum ? Math.round(v / sum * 100) : 0;
        btn.querySelector('[data-fill]').style.width = (sum ? Math.max(pc, v ? 3 : 0) : 0) + '%';
        btn.querySelector('[data-pc]').textContent = pc;
        var isMine = mine === o.k;
        btn.classList.toggle('is-mine', isMine);
        if (isMine && !btn.querySelector('.fv__mine')) {
          var tag = document.createElement('span');
          tag.className = 'fv__mine';
          tag.textContent = t.voteMine;
          btn.querySelector('.fv__in').insertBefore(tag, btn.querySelector('.fv__pc'));
        }
        if (mine) btn.disabled = true;
      });
      totalEl.innerHTML = sum
        ? fill(t.voteTotal, { n: '<b>' + num(sum) + '</b>' })
        : t.voteEmpty;
      if (mine) say(statusEl, t.voteAlready);
    }

    function load() {
      rpc('sea_vote_tally', { p_poll: POLL }).then(function (rows) {
        tallies = {};
        (rows || []).forEach(function (r) { tallies[r.choice] = Number(r.votes) || 0; });
        paint();
      }).catch(function () {
        say(statusEl, t.voteFail, 'bad');
        totalEl.textContent = '—';
      });
    }

    listEl.addEventListener('click', function (ev) {
      var btn = ev.target.closest ? ev.target.closest('[data-choice]') : null;
      if (!btn || btn.disabled) return;
      var choice = btn.getAttribute('data-choice');
      say(statusEl, '');
      btn.disabled = true;
      rpc('sea_vote', { p_poll: POLL, p_choice: choice, p_visitor: visitorId() })
        .then(function (rows) {
          tallies = {};
          var returnedMine = '';
          (rows || []).forEach(function (r) {
            tallies[r.choice] = Number(r.votes) || 0;
            if (r.mine) returnedMine = r.mine;
          });
          mine = returnedMine || choice;
          lsSet('sea-fan-vote:' + POLL, mine);
          paint();
          say(statusEl, returnedMine && returnedMine !== choice ? t.voteAlready : t.voteDone, 'ok');
        })
        .catch(function () {
          btn.disabled = !!mine;
          say(statusEl, t.voteErr, 'bad');
        });
    });

    load();
  })();

  /* ---------------------------------------------------------------- canvas kit */
  var SERIF = '"Noto Serif KR","Noto Serif JP","Noto Serif SC","Noto Serif",serif';
  var SANS = '"Pretendard","Inter","Noto Sans KR","Noto Sans JP","Noto Sans SC",system-ui,sans-serif';
  var DISP = '"Oswald","Arial Narrow",system-ui,sans-serif';

  function tracked(ctx, text, x, y, spacing, align) {
    var chars = String(text).split('');
    var width = 0, i;
    for (i = 0; i < chars.length; i++) width += ctx.measureText(chars[i]).width + spacing;
    width -= spacing;
    var cx = align === 'center' ? x - width / 2 : align === 'right' ? x - width : x;
    var prevAlign = ctx.textAlign;
    ctx.textAlign = 'left';
    for (i = 0; i < chars.length; i++) {
      ctx.fillText(chars[i], cx, y);
      cx += ctx.measureText(chars[i]).width + spacing;
    }
    ctx.textAlign = prevAlign;
    return width;
  }

  function wrap(ctx, text, x, y, maxW, lineH, maxLines) {
    var words = String(text).split(/\s+/);
    var line = '';
    var lines = [];
    for (var i = 0; i < words.length; i++) {
      var test = line ? line + ' ' + words[i] : words[i];
      if (ctx.measureText(test).width > maxW && line) {
        lines.push(line);
        line = words[i];
        if (maxLines && lines.length === maxLines - 1) {
          // last allowed line absorbs the rest
          var rest = words.slice(i).join(' ');
          while (ctx.measureText(line).width > maxW && line.length > 1) line = line.slice(0, -1);
          lines.push(line + (rest.length > line.length ? '…' : ''));
          return lines;
        }
      } else {
        line = test;
      }
    }
    if (line) lines.push(line);
    return maxLines ? lines.slice(0, maxLines) : lines;
  }

  function drawPaper(ctx, W, H, seed) {
    var g = ctx.createLinearGradient(0, 0, W * 0.4, H);
    g.addColorStop(0, '#0a1018');
    g.addColorStop(.55, '#070a10');
    g.addColorStop(1, '#04060a');
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);

    // horizon glow
    var rg = ctx.createRadialGradient(W * .18, H * .06, 0, W * .18, H * .06, W * .85);
    rg.addColorStop(0, 'rgba(77,227,201,.20)');
    rg.addColorStop(.45, 'rgba(77,227,201,.05)');
    rg.addColorStop(1, 'rgba(77,227,201,0)');
    ctx.fillStyle = rg;
    ctx.fillRect(0, 0, W, H);

    var rg2 = ctx.createRadialGradient(W * .95, H * .02, 0, W * .95, H * .02, W * .6);
    rg2.addColorStop(0, 'rgba(226,85,127,.18)');
    rg2.addColorStop(1, 'rgba(226,85,127,0)');
    ctx.fillStyle = rg2;
    ctx.fillRect(0, 0, W, H);

    // city lights
    var s = seed || 7;
    function rnd() { s = (s * 9301 + 49297) % 233280; return s / 233280; }
    for (var i = 0; i < 90; i++) {
      var x = rnd() * W, y = H * .55 + rnd() * H * .45;
      var a = rnd() * .5 + .06;
      ctx.fillStyle = rnd() > .72 ? 'rgba(226,85,127,' + a + ')' : 'rgba(200,235,255,' + a + ')';
      ctx.fillRect(x, y, 2 + rnd() * 3, 2 + rnd() * 8);
    }
    // grain lines
    ctx.strokeStyle = 'rgba(255,255,255,.05)';
    ctx.lineWidth = 1;
    for (var y2 = 0; y2 < H; y2 += 46) {
      ctx.beginPath(); ctx.moveTo(0, y2 + .5); ctx.lineTo(W, y2 + .5); ctx.stroke();
    }
  }

  /* star hairpin — the SEA motif (five-point star + pin) */
  function starPin(ctx, cx, cy, r, color, rot) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(rot == null ? -0.22 : rot);
    ctx.strokeStyle = color;
    ctx.lineWidth = Math.max(2, r * 0.075);
    ctx.lineJoin = 'round';
    ctx.beginPath();
    for (var i = 0; i < 10; i++) {
      var ang = (Math.PI / 5) * i - Math.PI / 2;
      var rad = i % 2 === 0 ? r : r * .44;
      var px = Math.cos(ang) * rad, py = Math.sin(ang) * rad;
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(-r * .14, r * 1.02);
    ctx.lineTo(r * .14, r * 1.9);
    ctx.stroke();
    ctx.restore();
  }

  function canvasOf(W, H) {
    var c = document.createElement('canvas');
    c.width = W; c.height = H;
    return c;
  }

  function fontsReady(ms) {
    if (!document.fonts || !document.fonts.ready) return Promise.resolve();
    return Promise.race([
      document.fonts.ready,
      new Promise(function (res) { setTimeout(res, ms || 1500); })
    ]);
  }

  function pngDataUrl(canvas) {
    try { return canvas.toDataURL('image/png'); } catch (e) { return ''; }
  }

  /* ---------------------------------------------------------------- ③ test */
  var TIME_TAG = { commute: 'commute', nine: 'night', midnight: 'night', morning: 'cafe' };

  function labelOf(list, key) {
    for (var i = 0; i < list.length; i++) if (list[i][0] === key) return list[i][1];
    return key;
  }

  function stripPunct(str) { return String(str).replace(/[\s「」『』“”"']/g, ''); }

  /* The hook line is skipped when the song has none, or when it is just the
     title again — the card already shows the title right above it. */
  function hookOf(song) {
    var hook = (song.h && (song.h[LI] || song.h[0])) || '';
    if (!hook) return '';
    if (stripPunct(hook) === stripPunct(songTitle(song))) return '';
    return hook;
  }

  function pickSong(mood, time, scene) {
    if (!SONGS.length) return null;
    var tag = TIME_TAG[time] || 'night';
    var best = null, bestScore = -1;
    SONGS.forEach(function (s) {
      var sc = 0;
      var mq = (s.qm || []).indexOf(mood) >= 0;
      var mq2 = (s.m || []).indexOf(mood) >= 0;
      var sq = (s.qs || []).indexOf(scene) >= 0;
      var sq2 = (s.m || []).indexOf(scene) >= 0;
      if (mq) sc += 4;
      if (mq2) sc += 1;
      if (sq) sc += 6;
      if (sq2) sc += 2;
      if ((s.m || []).indexOf(tag) >= 0) sc += 2;
      if (mq && sq) sc += 3;
      if (mq && (s.m || []).indexOf(tag) >= 0) sc += 1;
      sc += (s.n / 100); // newer songs win ties
      if (sc > bestScore) { bestScore = sc; best = s; }
    });
    return best;
  }

  (function initTest() {
    var stepsEl = $('[data-ft-steps]', host);
    var resEl = $('[data-ft-res]', host);
    var barEl = $('[data-ft-bar]', host);
    if (!stepsEl || !resEl || !HAS_SONGS) return;

    var picked = { mood: '', time: '', scene: '' };
    var last = null;

    function syncBar() {
      var done = 0;
      ['mood', 'time', 'scene'].forEach(function (k) { if (picked[k]) done++; });
      $$('i', barEl).forEach(function (el, i) { el.className = i < done ? 'on' : ''; });
    }

    stepsEl.addEventListener('click', function (ev) {
      var btn = ev.target.closest ? ev.target.closest('.ft__o') : null;
      if (!btn) return;
      var group = btn.getAttribute('data-group');
      var key = btn.getAttribute('data-key');
      picked[group] = key;
      $$('.ft__o[data-group="' + group + '"]', stepsEl).forEach(function (b) {
        b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
      });
      syncBar();
      if (picked.mood && picked.time && picked.scene) show();
    });

    function show() {
      var song = pickSong(picked.mood, picked.time, picked.scene);
      if (!song) return;
      last = song;
      var now = new Date();
      var li = t.rxLines[picked.mood] || '';
      var hook = hookOf(song);
      var shareText = fill(t.shareRx, { song: songTitle(song) }) + ' · SEA';
      var xUrl = 'https://twitter.com/intent/tweet?text=' + encodeURIComponent(shareText) +
        '&url=' + encodeURIComponent(PAGE_URL + '#nighttest');

      resEl.hidden = false;
      resEl.innerHTML =
        '<div class="ft__rx">' +
          '<p class="ft__rxk">' + t.rxKicker + ' · ' + dateStr(now) + ' ' + clockStr(now) + '</p>' +
          '<p class="ft__rst">「' + songTitle(song) + '」</p>' +
          '<p class="ft__rsg">' + songGenre(song) + ' · TRACK ' + (song.n < 10 ? '0' + song.n : song.n) + '</p>' +
          (hook ? '<p class="ft__rly">“' + hook + '”</p>' : '') +
          '<p class="ft__rline">' + li + '<br>' + t.rxDose + '<br>' + t.rxCaution + '</p>' +
        '</div>' +
        '<div class="ft__pw"><img data-ft-img alt="' + t.rxKicker + '" width="1080" height="1350"></div>' +
        '<div class="ft__acts">' +
          '<a class="fzb fzb--fill" href="' + songUrl(song) + '" target="_blank" rel="noopener noreferrer">' + t.rxListen + ' ↗</a>' +
          '<a class="fzb fzb--sm" data-ft-dl download="sea-prescription-' + dateStr(now).replace(/\./g, '') + '.png">' + t.rxSave + '</a>' +
          '<button class="fzb fzb--sm" type="button" data-ft-again>' + t.rxAgain + '</button>' +
        '</div>' +
        '<div class="fz__share">' +
          '<a href="' + xUrl + '" target="_blank" rel="noopener noreferrer">' + t.shareX + ' ↗</a>' +
          '<button type="button" data-ft-copy>' + t.shareCopy + '</button>' +
        '</div>';

      var img = $('[data-ft-img]', resEl);
      img.alt = t.rxKicker + ' — ' + songTitle(song);

      fontsReady(1500).then(function () {
        var canvas = drawPrescription(song, now);
        var url = pngDataUrl(canvas);
        if (url) {
          img.src = url;
          var dl = $('[data-ft-dl]', resEl);
          if (dl) dl.href = url;
        }
      });

      $('[data-ft-again]', resEl).addEventListener('click', function () {
        picked = { mood: '', time: '', scene: '' };
        $$('.ft__o', stepsEl).forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
        syncBar();
        resEl.hidden = true;
        resEl.innerHTML = '';
        stepsEl.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      });

      var copyBtn = $('[data-ft-copy]', resEl);
      if (copyBtn) copyBtn.addEventListener('click', function () {
        copy(PAGE_URL + '#nighttest', copyBtn);
      });

      resEl.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }

    function drawPrescription(song, now) {
      var W = 1080, H = 1350;
      var c = canvasOf(W, H);
      var ctx = c.getContext('2d');
      var pad = 78;

      drawPaper(ctx, W, H, 13);

      // frame
      ctx.strokeStyle = 'rgba(255,255,255,.20)';
      ctx.lineWidth = 2;
      ctx.strokeRect(pad * .55, pad * .55, W - pad * 1.1, H - pad * 1.1);

      // header
      ctx.fillStyle = '#ffffff';
      ctx.font = '600 34px ' + DISP;
      tracked(ctx, 'SEA', pad, pad + 30, 8);
      ctx.fillStyle = 'rgba(255,255,255,.5)';
      ctx.font = '500 15px ' + DISP;
      tracked(ctx, 'NIGHTERS · SEOUL NIGHT', W - pad, pad + 28, 3.4, 'right');

      ctx.strokeStyle = 'rgba(255,255,255,.22)';
      ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(pad, pad + 56); ctx.lineTo(W - pad, pad + 56); ctx.stroke();

      // kicker
      ctx.fillStyle = '#4de3c9';
      ctx.font = '600 20px ' + DISP;
      tracked(ctx, t.rxKicker.toUpperCase(), pad, pad + 118, 5);

      ctx.fillStyle = 'rgba(255,255,255,.55)';
      ctx.font = '400 22px ' + SANS;
      ctx.fillText(t.rxTime + '  ' + dateStr(now) + '  ' + clockStr(now), pad, pad + 164);

      // three answers
      var rows = [
        [t.rxRowMood, labelOf(t.moods, picked.mood)],
        [t.rxRowTime, labelOf(t.times, picked.time)],
        [t.rxRowScene, labelOf(t.scenes, picked.scene)]
      ];
      var ry = pad + 236;
      rows.forEach(function (r) {
        ctx.fillStyle = 'rgba(255,255,255,.42)';
        ctx.font = '600 16px ' + DISP;
        tracked(ctx, String(r[0]).toUpperCase(), pad, ry, 2.6);
        ctx.fillStyle = '#ffffff';
        ctx.font = '400 27px ' + SANS;
        ctx.fillText(r[1], pad + 300, ry + 1);
        ry += 52;
      });

      // dashed rule
      ctx.strokeStyle = 'rgba(77,227,201,.5)';
      ctx.lineWidth = 2;
      ctx.setLineDash([9, 9]);
      ctx.beginPath(); ctx.moveTo(pad, ry + 34); ctx.lineTo(W - pad, ry + 34); ctx.stroke();
      ctx.setLineDash([]);

      // Rx
      ctx.fillStyle = 'rgba(255,255,255,.28)';
      ctx.font = 'italic 700 74px ' + SERIF;
      ctx.fillText('Rx', pad - 4, ry + 136);

      // song title
      ctx.fillStyle = '#ffffff';
      ctx.font = '600 62px ' + SERIF;
      var title = '「' + songTitle(song) + '」';
      var ty = ry + 226;
      var lines = wrap(ctx, title, pad, ty, W - pad * 2, 76, 2);
      lines.forEach(function (ln, i) { ctx.fillText(ln, pad, ty + i * 76); });

      var gy = ty + (lines.length - 1) * 76 + 54;
      ctx.fillStyle = '#4de3c9';
      ctx.font = '500 20px ' + DISP;
      tracked(ctx, (songGenre(song) + ' · TRACK ' + (song.n < 10 ? '0' + song.n : song.n)).toUpperCase(), pad, gy, 2.4);

      // hook lyric (skipped when it would only repeat the title)
      var hook = hookOf(song);
      if (hook) {
        ctx.fillStyle = 'rgba(255,255,255,.82)';
        ctx.font = 'italic 400 30px ' + SERIF;
        var hl = wrap(ctx, '“' + hook + '”', pad, gy + 74, W - pad * 2, 46, 3);
        hl.forEach(function (ln, i) { ctx.fillText(ln, pad, gy + 74 + i * 46); });
        gy += 74 + (hl.length - 1) * 46;
      }

      // prescription lines
      var ly = gy + 96;
      ctx.strokeStyle = 'rgba(255,255,255,.16)';
      ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(pad, ly - 34); ctx.lineTo(W - pad, ly - 34); ctx.stroke();

      ctx.fillStyle = 'rgba(255,255,255,.78)';
      ctx.font = '400 26px ' + SANS;
      [t.rxLines[picked.mood] || '', t.rxDose, t.rxCaution, t.rxStore].forEach(function (line) {
        if (!line) return;
        var w = wrap(ctx, line, pad, ly, W - pad * 2 - 150, 40, 2);
        w.forEach(function (ln, i) { ctx.fillText(ln, pad, ly + i * 40); });
        ly += 40 * w.length + 14;
      });

      // star pin + stamp
      starPin(ctx, W - pad - 62, H - 300, 40, 'rgba(77,227,201,.9)', -0.2);

      ctx.save();
      ctx.translate(W - pad - 150, H - 150);
      ctx.rotate(-0.16);
      ctx.strokeStyle = 'rgba(226,85,127,.85)';
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(0, 0, 62, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = 'rgba(226,85,127,.9)';
      ctx.font = '600 26px ' + DISP;
      ctx.textAlign = 'center';
      ctx.fillText('SEA', 0, -2);
      ctx.font = '500 11px ' + DISP;
      ctx.fillText('APPROVED', 0, 20);
      ctx.restore();

      // footer
      ctx.strokeStyle = 'rgba(255,255,255,.2)';
      ctx.beginPath(); ctx.moveTo(pad, H - pad - 40); ctx.lineTo(W - pad, H - pad - 40); ctx.stroke();

      ctx.fillStyle = 'rgba(255,255,255,.85)';
      ctx.font = '600 22px ' + SANS;
      ctx.textAlign = 'left';
      ctx.fillText(PAGE, pad, H - pad + 2);


      return c;
    }
  })();

  /* ---------------------------------------------------------------- ④ card */
  (function initCard() {
    var form = $('[data-fc-issue]', host);
    if (!form || !HAS_SONGS) return;
    var nickEl = $('input[name="fc-nick"]', host);
    var songEl = $('[data-fc-song]', host);
    var statusEl = $('[data-fc-status]', host);
    var prevEl = $('[data-fc-preview]', host);
    var shareEl = $('[data-fc-share]', host);
    var issueBtn = form;

    if (!songEl) return;

    songEl.innerHTML = SONGS.map(function (s) {
      return '<option value="' + s.n + '">' + (s.n < 10 ? '0' + s.n : s.n) + ' · ' + songTitle(s) + '</option>';
    }).join('');

    var lastNo = '';

    issueBtn.addEventListener('click', function () {
      var nick = (nickEl.value || '').trim();
      if (nick.length < 1) { say(statusEl, t.cardNeedNick, 'bad'); nickEl.focus(); return; }
      var song = SONGS.filter(function (s) { return String(s.n) === String(songEl.value); })[0] || SONGS[0];

      issueBtn.disabled = true;
      say(statusEl, t.cardIssuing);

      rpc('sea_card_issue', { p_nickname: nick, p_song: songTitle(song), p_lang: L })
        .then(function (rows) {
          var row = (rows && rows[0]) || {};
          lastNo = pad4(row.card_no);
          say(statusEl, fill(t.cardDone, { no: lastNo, n: num(row.issued) }), 'ok');
          return fontsReady(1500).then(function () {
            var canvas = drawCard(nick, song, row.card_no || 0);
            var url = pngDataUrl(canvas);
            prevEl.innerHTML = '<img src="' + url + '" alt="' + t.cardTitle + ' — ' + nick.replace(/[<>&"]/g, '') + '" width="1050" height="660">';
            shareEl.hidden = false;
            var copyBtn = $('[data-fc-copy]', shareEl);
            if (copyBtn) {
              copyBtn.textContent = t.shareCopy;
              copyBtn.onclick = function () { copy(PAGE_URL + '#fancard', copyBtn); };
            }
            var xa = $('[data-fc-x]', shareEl);
            if (xa) {
              xa.href = 'https://twitter.com/intent/tweet?text=' +
                encodeURIComponent(fill(t.shareCard, { no: lastNo }) + ' · SEA') +
                '&url=' + encodeURIComponent(PAGE_URL + '#fancard');
            }
          });
        })
        .catch(function (err) {
          if (err && err.code === 'nickname_required') say(statusEl, t.cardNeedNick, 'bad');
          else say(statusEl, t.cardFail, 'bad');
        })
        .then(function () { issueBtn.disabled = false; });
    });

    function drawCard(nick, song, no) {
      var W = 1050, H = 660;
      var c = canvasOf(W, H);
      var ctx = c.getContext('2d');
      var pad = 46;

      drawPaper(ctx, W, H, 31);

      // double frame
      ctx.strokeStyle = 'rgba(77,227,201,.65)';
      ctx.lineWidth = 2.5;
      ctx.strokeRect(pad * .5, pad * .5, W - pad, H - pad);
      ctx.strokeStyle = 'rgba(255,255,255,.16)';
      ctx.lineWidth = 1;
      ctx.strokeRect(pad * .5 + 7, pad * .5 + 7, W - pad - 14, H - pad - 14);

      // club name
      ctx.fillStyle = '#ffffff';
      ctx.font = '600 52px ' + DISP;
      tracked(ctx, 'NIGHTERS', pad + 18, pad + 62, 5.5);

      ctx.fillStyle = '#4de3c9';
      ctx.font = '500 15px ' + DISP;
      tracked(ctx, 'SEOUL NIGHT RESIDENT CARD', pad + 20, pad + 92, 3);

      starPin(ctx, W - pad - 66, pad + 74, 44, 'rgba(77,227,201,.95)', -0.18);

      ctx.strokeStyle = 'rgba(255,255,255,.24)';
      ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(pad + 18, pad + 122); ctx.lineTo(W - pad - 18, pad + 122); ctx.stroke();

      // name
      var nameY = pad + 196;
      ctx.fillStyle = 'rgba(255,255,255,.42)';
      ctx.font = '600 13px ' + DISP;
      tracked(ctx, t.cardLabels.name, pad + 18, nameY, 2.6);

      ctx.fillStyle = '#ffffff';
      var nameSize = 54;
      ctx.font = '600 ' + nameSize + 'px ' + SERIF;
      while (ctx.measureText(nick).width > W - pad * 2 - 200 && nameSize > 26) {
        nameSize -= 3;
        ctx.font = '600 ' + nameSize + 'px ' + SERIF;
      }
      ctx.fillText(nick, pad + 18, nameY + 66);

      // card number block (right)
      ctx.fillStyle = 'rgba(255,255,255,.42)';
      ctx.font = '600 13px ' + DISP;
      tracked(ctx, t.cardLabels.no, W - pad - 18, nameY, 2.6, 'right');
      ctx.fillStyle = '#4de3c9';
      ctx.font = '600 46px ' + DISP;
      tracked(ctx, pad4(no), W - pad - 18, nameY + 52, 3, 'right');

      // favourite track
      var trackY = nameY + 152;
      ctx.fillStyle = 'rgba(255,255,255,.42)';
      ctx.font = '600 13px ' + DISP;
      tracked(ctx, t.cardLabels.track, pad + 18, trackY, 2.6);

      ctx.fillStyle = 'rgba(255,255,255,.95)';
      var ts = 30;
      ctx.font = '500 ' + ts + 'px ' + SANS;
      var track = '「' + songTitle(song) + '」';
      while (ctx.measureText(track).width > W - pad * 2 - 40 && ts > 16) {
        ts -= 2;
        ctx.font = '500 ' + ts + 'px ' + SANS;
      }
      ctx.fillText(track, pad + 18, trackY + 40);

      // issued / club
      var metaY = trackY + 86;
      ctx.fillStyle = 'rgba(255,255,255,.38)';
      ctx.font = '600 12px ' + DISP;
      tracked(ctx, t.cardLabels.issued, pad + 18, metaY, 2.4);
      tracked(ctx, t.cardLabels.club, pad + 330, metaY, 2.4);

      ctx.fillStyle = 'rgba(255,255,255,.8)';
      ctx.font = '400 19px ' + SANS;
      ctx.fillText(dateStr(new Date()), pad + 18, metaY + 26);
      ctx.fillText(t.cardClub, pad + 330, metaY + 26);

      // barcode stripes
      var bx = W - pad - 250, by = H - pad - 74;
      ctx.fillStyle = 'rgba(255,255,255,.75)';
      for (var i = 0; i < 46; i++) {
        var w = (i % 4 === 0) ? 3 : 1.5;
        ctx.fillRect(bx + i * 5.2, by, w, 40);
      }

      // footer url
      ctx.fillStyle = 'rgba(255,255,255,.85)';
      ctx.font = '600 17px ' + SANS;
      ctx.textAlign = 'left';
      ctx.fillText(PAGE, pad + 18, H - pad - 22);

      return c;
    }
  })();

  /* ---------------------------------------------------------------- ⑤ letter */
  (function initLetter() {
    var form = $('[data-letter]', host);
    if (!form) return;
    var statusEl = $('[data-letter-status]', host);
    var btn = $('[data-letter-send]', host);

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var email = (form.email.value || '').trim().toLowerCase();
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { say(statusEl, t.letterBad, 'bad'); form.email.focus(); return; }

      btn.disabled = true;
      say(statusEl, t.letterSending);

      fetch(API.newsletter, {
        method: 'POST',
        headers: {
          'apikey': API.key,
          'Authorization': 'Bearer ' + API.key,
          'Content-Type': 'application/json',
          'Prefer': 'return=minimal'
        },
        body: JSON.stringify({ email: email, source_page: 'sea.html', referrer: 'sea-fan' })
      }).then(function (res) {
        if (res.status === 409) { say(statusEl, t.letterDup, 'ok'); return; }
        if (!res.ok) {
          return res.text().then(function (txt) {
            var d = null;
            try { d = JSON.parse(txt); } catch (e) { d = null; }
            var code = (d && (d.code || d.message)) || '';
            if (String(code).indexOf('23505') >= 0 || String(code).indexOf('duplicate') >= 0) {
              say(statusEl, t.letterDup, 'ok');
              return;
            }
            throw new Error(code || 'fail');
          });
        }
        form.reset();
        say(statusEl, t.letterDone, 'ok');
      }).catch(function () {
        say(statusEl, t.letterFail, 'bad');
      }).then(function () { btn.disabled = false; });
    });
  })();

  /* ---------------------------------------------------------------- clipboard */
  function copy(text, btn) {
    function done() {
      if (!btn) return;
      var prev = btn.getAttribute('data-label') || btn.textContent;
      btn.setAttribute('data-label', prev);
      btn.textContent = t.shareCopied;
      setTimeout(function () { btn.textContent = prev; }, 1800);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, fallback);
    } else {
      fallback();
    }
    function fallback() {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.left = '-9999px';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); } catch (e) { /* ignore */ }
      document.body.removeChild(ta);
      done();
    }
  }
})();
