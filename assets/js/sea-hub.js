/* =========================================================
   SEA — creator BGM hub · mood picker · story box  (sea.html)
   One file for all four language pages: every visible string
   comes from the dictionary below and follows <html lang>.
   No paid API, no server: the lyric card is drawn on a Canvas.
   ========================================================= */
(function () {
  'use strict';

  var root = document.documentElement;
  var raw = (root.getAttribute('lang') || 'ko').toLowerCase();
  var L = raw.indexOf('zh') === 0 ? 'zh' : raw.indexOf('ja') === 0 ? 'ja' : raw.indexOf('en') === 0 ? 'en' : 'ko';
  var LI = { ko: 0, en: 1, ja: 2, zh: 3 }[L];

  /* ---------------------------------------------------------------- genres */
  var G = {
    citypop: ['시티팝', 'City Pop', 'シティポップ', '城市流行'],
    rnb: ['R&B', 'R&B', 'R&B', 'R&B'],
    soulrnb: ['소울 R&B', 'Soul R&B', 'ソウルR&B', '灵魂R&B'],
    ballad: ['피아노 발라드', 'Piano Ballad', 'ピアノバラード', '钢琴抒情曲'],
    rock: ['모던록', 'Modern Rock', 'モダンロック', '现代摇滚'],
    rockballad: ['모던록 발라드', 'Rock Ballad', 'ロックバラード', '摇滚抒情曲'],
    rockindie: ['모던록·인디팝', 'Indie Rock', 'インディーロック', '独立摇滚'],
    hiphoprnb: ['힙합 R&B', 'Hip-hop R&B', 'ヒップホップR&B', '嘻哈R&B'],
    dreampop: ['드림팝', 'Dream Pop', 'ドリームポップ', '梦幻流行'],
    indie: ['인디팝', 'Indie Pop', 'インディーポップ', '独立流行'],
    funk: ['펑키 시티팝', 'Funk City Pop', 'ファンキーシティポップ', '放克城市流行'],
    synthpop: ['신스팝', 'Synth Pop', 'シンセポップ', '合成器流行'],
    dance: ['K팝 댄스', 'K-Pop Dance', 'K-POPダンス', 'K-POP舞曲'],
    trot: ['세미트롯', 'Semi-trot', 'セミトロット', '半演歌'],
    carol: ['크리스마스 캐롤', 'Christmas Carol', 'クリスマスキャロル', '圣诞颂歌'],
    krnb: ['R&B 팝', 'R&B Pop', 'R&Bポップ', 'R&B流行'],
    electropop: ['전자 팝', 'Electropop', 'エレクトロポップ', '电子流行'],
    indiefolk: ['인디포크', 'Indie Folk', 'インディーフォーク', '独立民谣']
  };

  var MOODL = {
    commute: ['퇴근길', 'Commute', '帰り道', '下班路'],
    night: ['새벽', 'Late night', '深夜', '深夜'],
    cafe: ['카페', 'Cafe', 'カフェ', '咖啡馆'],
    move: ['이사·자취', 'Moving', '引っ越し', '搬家·独居'],
    drive: ['드라이브·산책', 'Drive & walk', 'ドライブ・散歩', '兜风·散步'],
    year: ['겨울·연말', 'Winter', '冬・年末', '冬天·年末'],
    party: ['회식·모임', 'Night out', '飲み会', '聚餐'],
    comfort: ['위로', 'Comfort', 'なぐさめ', '安慰']
  };
  var MOOD_KEYS = ['commute', 'night', 'cafe', 'move', 'drive', 'year', 'party', 'comfort'];

  /* ---------------------------------------------------------------- songs
     n: track no · ti: [ko,en,ja,zh] title · g: genre key · gk: Korean genre
     from the discography · mv: YouTube id · sh: Shorts id (if published)
     m: BGM moods · qm/qs/h: quiz tags and hook lyric (quiz songs only)  */
  var SONGS = [
    { n: 53, ti: ['먼저 말해', 'Say It First', '先に言って', '你先说'], g: 'krnb', gk: 'K-R&B 그루브 팝', mv: 'l3xudP_2C5o', sh: '4hNGqdNTBdU', m: ['night', 'rnb', 'drive'], qm: ['night', 'rnb'], qs: ['night'], h: ['먼저 말해 달라 해놓고, 사실은 내가 더 급했다', 'I asked you to say it first — but really I was the impatient one', '先に言ってと言ったけど、本当は私のほうが焦ってた', '嘴上说你先开口，其实我更着急'] },
    { n: 52, ti: ['사십칠', 'Forty-Seven', '四十七', '四十七'], g: 'acoustic', gk: 'K-어쿠스틱 발라드', mv: '9poV89c85uE', sh: 'rHzBoWu77pQ', m: ['warm', 'acoustic', 'night'], qm: ['warm', 'acoustic'], qs: ['warm'], h: ['47명. 이 골목에 사는 사람 수보다 많았다', 'Forty-seven names — more than the people who live in this alley', '47人。この路地に住む人より多かった', '47个人。比住在这条巷子里的人还多'] },
    { n: 51, ti: ['여섯 명', 'Six People', '六人', '六人'], g: 'indiefolk', gk: 'K-인디포크', mv: 'TbEKuNdPnJw', sh: 'uPZ152-z9XQ', m: ['warm', 'acoustic', 'night'], qm: ['warm', 'acoustic'], qs: ['warm'], h: ['몇 명이 뭘 할 수 있냐고 — 그래도 몇 명이 있긴 하잖아', 'What can a few people do, they asked — but a few people are still here', '何人で何ができるんだと — それでも何人かはいるじゃないか', '几个人能做什么 —— 但至少还有几个人在'] },
    { n: 50, ti: ['이름은 안 물을게', 'I Won't Ask Your Name', '名前は聞かないでおく', '不问你的名字'], g: 'krnb', gk: 'K-R&B 그루브 팝', mv: 'DNIvAnIkyQ0', sh: 'R_73pEQgIrk', m: ['night', 'sexy', 'groove'], qm: ['night', 'groove'], qs: ['night'], h: ['이름은 안 물을게, 대신 약속해 — 내일도 여기서 나를 기다려', 'I won't ask your name, just promise me — wait for me here again tomorrow', '名前は聞かないでおく、代わりに約束して — 明日もここで私を待っていて', '不问你的名字，只要你答应 —— 明天也在这里等我'] },
    { n: 49, ti: ['이틀', 'Two Days', '二日', '两天'], g: 'ballad', gk: '피아노 발라드', mv: '-b3C3Vb4klM', sh: 'wNtQMOEJFQo', m: ['night', 'family', 'calm'], qm: ['night', 'calm'], qs: ['night'], h: ['수술은 스물여덟, 철거는 서른 — 그 사이가 이틀이었어', 'Surgery on the twenty-eighth, demolition on the thirtieth — the gap was two days', '手術は二十八日、取り壊しは三十日 — その間は二日だった', '手术是二十八日，拆除是三十日 —— 中间只有两天'] },
    { n: 48, ti: ['친구라고 저장해 놨어?', 'Saved As a Friend?', '友達って保存してある？', '存成朋友了？'], g: 'krnb', gk: 'K-R&B 팝', mv: 'Zgvll9oXIS0', sh: 'f7Tm_Z5MR2Y', m: ['night', 'love', 'city'], qm: ['night', 'love'], qs: ['night'], h: ['친구라고 저장해 놨으면서 알람은 내 생일로 맞춰 놨어', 'Saved me as a friend, yet the alarm was set to my birthday', '友達って保存してあるのに 目覚ましは私の誕生日だった', '把我存成朋友，闹钟却是我的生日'] },
    { n: 47, ti: ['종이 한 장', 'One Sheet of Paper', '紙一枚', '一张纸'], g: 'ballad', gk: '첼로 발라드', mv: 'qJVfIr7TeP0', sh: 'uJKEsrqDf1k', m: ['rain', 'sad', 'night'], qm: ['rain', 'sad'], qs: ['rain', 'night'], h: ['종이 한 장, 도장 하나 찍힌 자리에서 우리 집이 끝났어', 'One sheet of paper — on the spot where the seal was stamped, our home ended', '紙一枚、印が押されたその場所で私たちの家が終わった', '一张纸，在盖章的那处，我们的家结束了'] },
    { n: 46, ti: ['한 잔도 안 마셨는데', 'I Didn't Even Have a Drink', '一杯も飲んでいないのに', '一口也没喝'], g: 'krnb', gk: 'K-R&B 팝', mv: 'QQWgfAj-66U', sh: 'OABC0qOm_gQ', m: ['night', 'love', 'drive'], qm: ['night', 'love'], qs: ['night', 'love'], h: ['한 잔도 안 마셨는데, 왜 자꾸 목이 마르지', 'I haven't had a single drink — so why does my throat keep drying', '一杯も飲んでいないのに、なぜ喉が渇いてくるの', '一口也没喝，为什么嗓子一直发干'] },
    { n: 45, ti: ['아직 우리 집인데', 'It's Still Our Home', 'まだ私たちの家なのに', '这还是我们的家'], g: 'krock', gk: 'K-록 발라드', mv: 'tax6Cfloh3U', sh: 'yBsTqY--XZU', m: ['night', 'rain', 'sad'], qm: ['piano', 'rain'], qs: ['rain', 'night'], h: ['아직 우리 집인데, 문패도 이모 이름인데', 'It's still our home — the nameplate still says Auntie', 'まだ私たちの家なのに、表札もおばさんの名前なのに', '这还是我们的家，门牌上也还是姑姑的名字'] },
    { n: 44, ti: ['천천히 해도 돼', 'Take Your Time, It's Fine', 'ゆっくりでいいよ', '慢慢来也可以'], g: 'krnb', gk: 'K-R&B 팝', mv: 'h8Yjz7KtKrM', sh: 'l9LGBicXXIQ', m: ['night', 'date', 'chill'], qm: ['flutter', 'night'], qs: ['night', 'cafe'], h: ['천천히 해도 돼, 나 오늘 안 바빠', 'Take your time, it's fine — I'm not busy tonight', 'ゆっくりでいいよ、私今日は暇だから', '慢慢来也可以，我今晚不忙'] },
    { n: 43, ti: ['그거 꺼내면 너 잘려', 'If You Pull It Out, You're Fired', 'それを出したら君がクビになる', '你拿出来就会被解雇'], g: 'electropop', gk: '전자 팝', mv: 'uDJFDRVGlwA', sh: 'TEplHQ5pNBg', m: ['night', 'date', 'chill'], qm: ['flutter', 'night'], qs: ['night', 'cafe'], h: ['그거 꺼내면 너 잘려', 'If you pull that out, you're the one who gets fired', 'それを出したら君がクビになる', '你拿出来就会被解雇'] },
    { n: 42, ti: ['너 먼저 흔들렸잖아', 'You Fell First', '先に揺れたのは君でしょう', '你先动摇了'], g: 'krnb', gk: 'R&B 팝', mv: 'z-hgddEDUxw', sh: '-nqM2RuQA34', m: ['night', 'date', 'chill'], qm: ['flutter', 'night'], qs: ['night', 'cafe'], h: ['너 먼저 흔들렸잖아', 'You were the one who wavered first', '先に揺れたのは君でしょう', '先动摇的人是你'] },
    { n: 41, ti: ['조회 300', '300 Views', '再生300', '播放300'], g: 'indiefolk', gk: '인디포크', mv: '3ZfGhwYF8HY', sh: 'l6ZxfIEcDIQ', m: ['night', 'comfort', 'commute'], qm: ['blank', 'comfort', 'lonely'], qs: ['night', 'comfort'], h: ['\uadf8 \ud55c \uc904\uc774 \ub098\ub97c \uae68\uc6cc \ub193\uc5c8\uc5b4', 'That one line woke me up', 'その一行が私を起こした', '那一行把我叫醒了'] },
    { n: 40, ti: ['올해는 좀 달라질 줄 알았어', 'I Thought This Year Would Be Different', '今年はちょっと変わると思ってた', '以为今年会有点不一样'], g: 'indiepop', gk: '인디팝', mv: 'nHoV1fgWh_s', sh: 'oUTrO4Gb1Mc', m: ['commute', 'year', 'comfort'], qm: ['tired', 'comfort', 'blank'], qs: ['commute', 'year'], h: ['하나도 안 달라서 더 웃긴 해였어', 'Nothing changed, and that is what makes it funny', '何も変わらないから、よけいに笑える年だった', '一点都没变，所以才更好笑的一年'] },
    { n: 39, ti: ['이름이 없네', 'No Name on It', '名前がないね', '上面没有我的名字'], g: 'rockballad', gk: '록발라드', mv: '9yW8hWANdFw', sh: 'f1T1b-r7hMk', m: ['comfort', 'night', 'commute'], qm: ['comfort', 'lonely', 'blank'], qs: ['night', 'comfort'], h: ['이거, 네 이름이 없네', "Look here, your name isn't in it", 'ほら、あなたの名前がないね', '看，这上面没有你的名字'] },
    { n: 38, ti: ['칼퇴했는데 왜 집에 가기 싫지', "Why Don't I Wanna Go Home After Work?", '定時で帰ったのに、なぜ家に帰りたくないんだろう', '准点下班了 为什么不想回家'], g: 'citypop', gk: '1980s 부기 시티팝', mv: 'tqrpg0E2eV8', sh: 'aVAmlKhvaWo', m: ['commute', 'night', 'comfort'], qm: ['tired', 'lonely', 'blank'], qs: ['commute', 'night'], h: ['칼퇴했는데 왜 집에 가기 싫지', "I left work on time, so why don't I want to go home", '定時で帰ったのに、なぜ家に帰りたくないんだろう', '准点下班了 为什么不想回家'] },
    { n: 37, ti: ['증거 부족', 'Insufficient Evidence', '証拠が足りない', '证据不足'], g: 'ballad', gk: '피아노 발라드', mv: 'QdRJ4X7GlY4', sh: 'f0bvRIecs18', m: ['commute', 'night', 'comfort'], qm: ['blank', 'comfort'], qs: ['night', 'commute'], h: ['제가 쓴 노래인데, 증거가 부족하대', 'I wrote the song, yet they said there was not enough evidence', '私が書いた歌なのに、証拠が足りないって', '是我写的歌，却说证据不足'] },
    { n: 36, ti: ['크리스마스에 혼자면', 'Alone on Christmas', 'クリスマスにひとりなら', '一个人的圣诞节'], g: 'citypop', gk: '1980s 시티팝', mv: 'v5fv97llVC4', sh: '3V7ncECGlo4', m: ['year', 'night', 'comfort'], qm: ['lonely', 'comfort', 'blank'], qs: ['year', 'night'], h: ['산타는 안 와도 괜찮아, 오늘은 내가 내 선물이야', 'It is okay that Santa never comes \u2014 tonight I am my own present', 'サンタが来なくても大丈夫、今夜は私が私へのプレゼント', '圣诞老人不来也没关系，今晚我就是自己的礼物'] },
    { n: 35, ti: ['가진 사람', 'People Who Own It', '持っている人', '持有歌曲的人'], g: 'rock', gk: '모던록', mv: '0XFFJx1CaFM', sh: 'nzs_xm76A0M', m: ['commute', 'night', 'comfort'], qm: ['lonely', 'tired', 'blank'], qs: ['commute', 'night'], h: ['노래를 가진 사람? 그건 그냥, 가진 사람이에요', 'People who own it? That is just, someone who owns it', '歌を持っている人？それはただ、持っている人です', '拥有歌曲的人？那只是，拥有的人而已'] },
    { n: 34, ti: ['원곡자세요?', 'Are You the Original Singer?', 'オリジナル歌手ですか？', '你是原唱歌手吗？'], g: 'rnb', gk: '레트로 R&B 발라드', mv: '_02DjDOgV60', sh: 'dVDRJm--nLo', m: ['night', 'commute', 'comfort'], qm: ['lonely', 'comfort', 'blank'], qs: ['night', 'commute'], h: ['마이크 앞에서, 처음으로 제 목소리가 제 것 같았어요', 'In front of the mic, my voice sounded like it was mine', 'マイクの前で、初めて私の声が私のもののようでした', '站在麦克风前，第一次觉得这声音是我自己的'] },
    { n: 33, ti: ['삼천만 원', 'Thirty Million Won', '三千万ウォン', '三千万韩元'], g: 'hiphoprnb', gk: '힙합 R&B', mv: '-onepkN7T34', sh: 'rmGuxh2YyWc', m: ['night', 'commute', 'comfort'], qm: ['lonely', 'tired', 'blank'], qs: ['night', 'commute'], h: ['그 돈으로는 제 이름을 못 사요', 'That money cannot buy my name', 'そのお金じゃ私の名前は買えない', '那笔钱买不走我的名字'] },
    { n: 32, ti: ['테이프 한 면', 'One Side of the Tape', 'テープの片面', '磁带的一面'], g: 'indie', gk: '인디팝', mv: 'k1zQCkvoxws', sh: 'mfeWKVWJbiw', m: ['commute', 'night', 'comfort'], qm: ['lonely', 'comfort', 'tired'], qs: ['commute', 'night', 'cafe'], h: ['기계는 거짓말을 안 해요', 'Machines don\u2019t lie', '機械は嘘をつかない', '机器不会说谎'] },
    { n: 31, ti: ['들은 사람', 'The Ones Who Heard', '聞いた人', '听过的人'], g: 'indiefolk', gk: '인디포크', mv: 'ZXBd2O8h2I0', sh: 'U8CwAoAy6q4', m: ['commute', 'night', 'comfort'], qm: ['tired', 'lonely', 'comfort'], qs: ['commute', 'night'], h: ['증거는 없어도 들은 사람은 있어요', 'Even without proof, there are people who heard', '証拠がなくても 聞いた人はいるんです', '即使没有证据，也有人在听'] },
    { n: 30, ti: ['박스 테이프', 'Packing Tape', '段ボールテープ', '胶带'], g: 'soulrnb', gk: '소울 RnB', mv: 'kZExSbAVYIo', sh: 'crOlNcMf4JQ', m: ['move', 'commute', 'comfort'], qm: ['tired', 'lonely', 'miss'], qs: ['move', 'night'], h: ['이번엔 내가 먼저 돌아설게', 'This time I will turn away first', '今度は私から先に背を向けるね', '这次我先转身离开'] },
    { n: 29, ti: ['복도에서', 'In the Hallway', '廊下で', '走廊里'], g: 'soulrnb', gk: '소울 RnB', mv: 'AQfwHAQ_r8s', sh: 'hiuiaftObsk', m: ['commute', 'night', 'comfort'], qm: ['miss', 'blank', 'lonely'], qs: ['commute', 'night'], h: ['칠 년이 세 걸음이 돼', 'Seven years became three steps', '七年が三歩になる', '七年变成三步'] },
    { n: 28, ti: ['남의 노래', "Someone Else's Song", '他人の歌', '别人的歌'], g: 'dreampop', gk: '드림팝', mv: 'EiP4rBF3Zs8', sh: '6c55zLoqNNo', m: ['night', 'comfort'] },
    { n: 27, ti: ['사인', 'Sign', 'サイン', '签名'], g: 'ballad', gk: '피아노 발라드', mv: '55aVkz5hNyA', sh: 'wWhyHE7QNac', m: ['night', 'comfort'], qm: ['lonely', 'miss'], qs: ['night'], h: ['내가 제일 예쁘게 쓴 이름이었어', 'The prettiest name I ever wrote', '一番きれいに書いた私の名前', '是我写得最漂亮的名字'] },
    { n: 26, ti: ['비슷한 노래', 'A Similar Song', '似た歌', '相似的歌'], g: 'hiphoprnb', gk: '힙합 RnB', mv: '6LJUEmlj75M', sh: 'SKYaBaEhhvE', m: ['night', 'comfort'] },
    { n: 25, ti: ['삼백만 원', 'Three Million Won', '三百万ウォン', '三百万韩元'], g: 'rock', gk: '모던록', mv: 'G6vWBAG2_ag', sh: 'Y_QWxzNK9QI', m: ['commute', 'night', 'comfort'] },
    { n: 24, ti: ['새해 복 많이 받아, 라고 쓰다가', "New Year's Greetings, Written and Erased", '明けましておめでとう、と書いては消した', '写到“新年快乐”又删掉'], g: 'dreampop', gk: '드림팝', mv: '_TqQaVIbnCA', sh: '9HP-_AtMgv4', m: ['year', 'night', 'cafe'] },
    { n: 23, ti: ['이번 달 월세는 노래로 낼게요', "I'll Pay This Month's Rent in a Song", '今月の家賃は歌で払います', '这个月的房租我用一首歌来付'], g: 'indie', gk: '인디팝', mv: 'P6PuFQ3diiQ', sh: 'lSMc5jDiEOU', m: ['move', 'night', 'comfort'], qm: ['tired', 'lonely'], qs: ['move', 'night'], h: ['계좌 말고 이 목소리로', 'Not your account — with this voice', '口座じゃなく この声で', '不是转账 是这把声音'] },
    { n: 22, ti: ['다음 주부터는 안 나와도 돼요', "You Don't Have to Come In from Next Week", '来週からは出なくていいんだって', '从下周起你不用来了'], g: 'rockballad', gk: '모던록 발라드', mv: 'gzcyvHEL3CE', sh: 'LU1ArOwysY0', m: ['commute', 'comfort'], qm: ['tired', 'lonely'], qs: ['commute', 'night'], h: ['그 말이 생각보다 조용했어', 'The words were quieter than I expected', 'その言葉は 思ったより静かだった', '那句话比想象中还要安静'] },
    { n: 21, ti: ['건배사는 짧게 할게', 'Keep the Toast Short', '乾杯の挨拶は短くするね', '祝酒词我就说短一点'], g: 'funk', gk: '펑키 시티팝', mv: 'Aix0uxAjrjM', sh: 'OAwWsd4UM50', m: ['party', 'commute'], qm: ['tired', 'blank'], qs: ['party', 'commute'], h: ['길게 말하면 눈물 나니까', "If I talk too long, I'll cry", '長く話したら 涙が出るから', '说长了 我会哭'] },
    { n: 20, ti: ['엔딩 크레딧은 아직이야', "The End Credits Aren't Rolling Yet", 'エンドクレジットはまだだよ', '片尾字幕还没开始'], g: 'rockindie', gk: '모던록 인디팝', mv: 'vXLRlcCgLnY', m: ['commute', 'comfort'] },
    { n: 19, ti: ['지도에 없는 길로', 'On a Road Not on the Map', '地図にない道へ', '走向地图上没有的路'], g: 'synthpop', gk: '로드트립 신스팝', mv: '5HzD8pmukgU', m: ['drive', 'night'] },
    { n: 18, ti: ['반찬통은 돌려줘야지', 'Bring Back the Banchan Containers', 'おかずの容器は返さなくちゃ', '小菜盒得还回去'], g: 'hiphoprnb', gk: '힙합 RnB 발라드', mv: 'px3JzwlOMDo', m: ['commute', 'cafe'] },
    { n: 17, ti: ['십이월의 마지막 금요일', 'The Last Friday of December', '十二月の最後の金曜日', '十二月的最后一个星期五'], g: 'citypop', gk: '연말 시티팝', mv: 'ca-hoXVE0Pk', m: ['year', 'cafe', 'drive'] },
    { n: 16, ti: ['한 바퀴만 돌고 올게', 'One More Lap', 'もう一回りだけしてくるね', '再绕一圈就回来'], g: 'rnb', gk: '강아지 겨울 산책 RnB', mv: 'lQ8UVa3TIKo', m: ['drive', 'year'] },
    { n: 15, ti: ['토요일 열한 시', 'Saturday at Eleven', '土曜日の十一時', '星期六十一点'], g: 'citypop', gk: '주말 홈카페 시티팝', mv: 'QwR3nrZ8mAA', m: ['cafe', 'year'], qm: ['blank', 'flutter'], qs: ['cafe'], h: ['토요일 열한 시, 이게 내 주말이야', 'Saturday at eleven — this is my weekend', '土曜日の十一時 これが私の週末', '星期六十一点 这就是我的周末'] },
    { n: 14, ti: ['빨래는 다 돌았어', 'The Wash Is Done', '洗濯はもう回り終わった', '衣服洗完了'], g: 'rnb', gk: '새벽 코인세탁소 RnB', mv: 'bV2-zOeRUf0', m: ['night', 'move'] },
    { n: 13, ti: ['전구 하나가 안 들어와', "One Bulb Won't Light", '電球がひとつ点かない', '有一个灯泡不亮'], g: 'citypop', gk: '겨울 스트리트 시티팝', mv: '-GpHLM9Wl20', m: ['year', 'night', 'move'] },
    { n: 12, ti: ['축의금은 십만 원', 'A Hundred Thousand Won', 'ご祝儀は十万ウォン', '礼金十万韩元'], g: 'hiphoprnb', gk: '힙합 RnB 발라드', mv: 'InmDOdGGHcA', m: ['party', 'year'] },
    { n: 11, ti: ['붕어빵은 꼬리부터', 'Bungeoppang: Tail First', 'たい焼きはしっぽから', '鲷鱼烧从尾巴吃起'], g: 'citypop', gk: '겨울 스트리트 시티팝', mv: 'gu4yIftAS6w', m: ['year', 'drive'] },
    { n: 10, ti: ['검진 결과는 다음 주', 'Results Next Week', '検査結果は来週', '体检结果下周出'], g: 'soulrnb', gk: '감성 소울 RnB', mv: 'gBGi902Jbw8', m: ['commute', 'night', 'comfort'] },
    { n: 9, ti: ['네고는 안 돼요', 'No Haggling', '値引きはダメよ', '不讲价哦'], g: 'trot', gk: '어쿠스틱 세미트롯', mv: '4ATZxW51Q7U', m: ['cafe', 'party'] },
    { n: 8, ti: ['내일부터', 'From Tomorrow', '明日から', '从明天起'], g: 'dance', gk: 'K팝 댄스', mv: 'kUoY6bwA3oc', m: ['drive', 'party'], qm: ['excited'], qs: ['party', 'commute'], h: ['내일부터 내일부터 진짜 시작이야', 'From tomorrow, for real this time', '明日から 明日から 本当に始める', '从明天起 从明天起 真的开始'] },
    { n: 7, ti: ['이사 가는 날', 'Moving Day', '引っ越しの日', '搬家的那天'], g: 'soulrnb', gk: '감성 소울 RnB', mv: '7NAhJu1hItU', m: ['move', 'night', 'comfort'], qm: ['lonely', 'blank'], qs: ['move', 'night'], h: ['내일이면 남이 되는 이사 가는 날', 'Tomorrow this room belongs to someone else', '明日には他人になる 引っ越しの日', '明天就成了别人的 搬家的那天'] },
    { n: 6, ti: ['아무렇지 않은 척', "Acting Like It's Fine", '平気なふり', '装作无所谓'], g: 'hiphoprnb', gk: '힙합 RnB 소울', mv: '8GVv0EEfEHw', m: ['commute', 'night', 'comfort'], qm: ['tired', 'blank', 'lonely'], qs: ['commute', 'night'], h: ['괜찮냐고 물으면 괜찮다고 해', "If you ask, I say I'm okay", '大丈夫？と聞かれたら 大丈夫と答える', '有人问起 我就说我没事'] },
    { n: 5, ti: ['첫눈 오는 크리스마스', 'First Snow Christmas', '初雪のクリスマス', '初雪圣诞'], g: 'carol', gk: '포근한 크리스마스 캐롤', mv: 'Xm2iycQsMDo', m: ['year', 'cafe'], qm: ['flutter'], qs: ['cafe', 'night'], h: ['트리 불빛 아래서 영원을 약속해', 'Under the tree lights we promise forever', 'ツリーの灯りの下で 永遠を約束して', '在圣诞树灯光下 约定永远'] },
    { n: 4, ti: ['그 계절이 다시 오면', 'When That Season Comes Again', 'あの季節がまた来たら', '那个季节再来时'], g: 'ballad', gk: '감성 발라드', mv: 'Hgl6pUcZqq8', m: ['night', 'comfort', 'year'] },
    { n: 3, ti: ['북악스카이웨이', 'Night Drive: Bukak Skyway', '北岳スカイウェイ', '北岳天空之路'], g: 'citypop', gk: '나이트 드라이브 시티팝', mv: '2fmj2WmQy60', m: ['drive', 'night'], qm: ['excited', 'blank'], qs: ['drive', 'night'], h: ['푸른색 하이웨이를 달려 자유롭게', 'Racing the blue highway, free', '青いハイウェイを 自由に走る', '在蓝色公路上自由地奔驰'] },
    { n: 2, ti: ['비 오는 성수동', 'Rainy Seongsu-dong', '雨の聖水洞', '下雨的圣水洞'], g: 'rnb', gk: '새벽 RnB 발라드', mv: 'ptbodJqf2sk', m: ['night', 'cafe', 'comfort'], qm: ['lonely', 'blank'], qs: ['rain', 'cafe', 'night'], h: ['조금은 쓸쓸해도 이상하게 포근해', 'A little lonely, but strangely warm', '少しさびしくても 不思議とあたたかい', '有点寂寞 却莫名地温暖'] },
    { n: 1, ti: ['한강의 밤바람', 'Hangang Night Breeze', '漢江の夜風', '汉江的夜风'], g: 'citypop', gk: '서울 시티팝 발라드', mv: 'PG2WsXq30ho', m: ['drive', 'night', 'cafe'], qm: ['flutter', 'lonely'], qs: ['drive', 'night', 'rain'], h: ['그리움인지 설렘인지 난 잘 몰라요', "Is it longing or a flutter — I don't know", '恋しさなのか ときめきなのか わからない', '是思念还是心动 我也说不清'] }
  ];

  var MOOD_OPTS = [
    { k: 'tired', e: '😮‍💨', l: ['지쳐 있어', 'Worn out', '疲れてる', '有点累'] },
    { k: 'lonely', e: '🌧', l: ['쓸쓸해', 'Lonely', 'さびしい', '有点孤单'] },
    { k: 'flutter', e: '✨', l: ['설레', 'Fluttering', 'ときめいてる', '有点心动'] },
    { k: 'excited', e: '⚡', l: ['신나', 'Wired up', 'はしゃぎたい', '想兴奋一下'] },
    { k: 'blank', e: '🫥', l: ['아무 생각 없이', 'Blank', '何も考えたくない', '什么都不想'] },
    { k: 'miss', e: '📮', l: ['보고 싶어', 'Missing someone', '会いたい', '想念谁'] }
  ];
  var SCENE_OPTS = [
    { k: 'commute', e: '🚌', l: ['퇴근길 버스 안', 'On the bus home', '帰りのバス', '下班的公交上'] },
    { k: 'night', e: '🌙', l: ['새벽, 혼자인 방', 'Late night, alone', '深夜、ひとりの部屋', '深夜 一个人的房间'] },
    { k: 'rain', e: '☔', l: ['비 오는 창가', 'A window in the rain', '雨の窓辺', '下雨的窗边'] },
    { k: 'drive', e: '🌃', l: ['차 안, 도시 불빛', 'In the car, city lights', '車の中、街の灯り', '车里 城市灯光'] },
    { k: 'move', e: '📦', l: ['이사 온 첫날', 'First night after moving', '引っ越した初日', '搬来的第一晚'] },
    { k: 'cafe', e: '☕', l: ['주말 아침, 집에서', 'Weekend morning at home', '週末の朝、家で', '周末早上 在家'] },
    { k: 'party', e: '🥂', l: ['회식 끝난 밤', 'After the company dinner', '飲み会の帰り', '聚餐结束的夜里'] }
  ];
  var SCENE_FALLBACK = { commute: 22, night: 29, rain: 2, drive: 3, move: 7, cafe: 15, party: 21 };
  var MOOD_FALLBACK = { tired: 6, lonely: 27, flutter: 1, excited: 8, blank: 15, miss: 29 };

  /* ---------------------------------------------------------------- text */
  var T = {
    ko: {
      bgmBadges: ['무료 BGM', 'Shorts 리믹스 허용', '수익화 채널 OK', '출처 표기'],
      bgmAll: '전체',
      bgmCount: '{n}곡',
      bgmMv: 'MV', bgmShorts: '쇼츠', bgmCopy: '출처 복사', bgmCopied: '복사됨',
      bgmEmpty: '이 분위기의 곡을 준비 중입니다.',
      bgmNoteTitle: '쇼츠·릴스 배경음악으로 쓰기',
      bgmNoteBody: '세아의 53곡은 유튜브에 공개된 그대로 쇼츠·릴스 배경음악으로 쓸 수 있습니다. 아래 조건만 지켜 주세요.',
      bgmRules: [
        '<b>유튜브 쇼츠</b> — 각 곡의 쇼츠에서 ‘리믹스(동영상·오디오)’로 바로 붙여 쓸 수 있습니다. 리믹스 버튼이 보이지 않으면 사연함으로 알려 주세요. 열어 드립니다.',
        '<b>수익화 채널</b> — 광고가 붙는 채널에서도 사용할 수 있습니다.',
        '<b>출처 표기</b> — 영상 설명에 ‘SEA (세아) — 곡명’과 링크를 남겨 주세요. 카드의 [출처 복사]를 누르면 그대로 복사됩니다.',
        '<b>릴스·틱톡</b> — 음원 파일과 사용 범위는 아래 사연함으로 문의해 주세요. 곡별로 안내드립니다.'
      ],
      bgmMore: '유튜브 채널', bgmPlaylist: '1시간 플레이리스트',
      quizHead: '오늘 내 기분별 세아 추천곡',
      quizStep1: '지금 기분은?',
      quizStep2: '지금 장면은?',
      quizBack: '이전 단계',
      quizKicker: '오늘의 추천곡',
      quizTrack: 'TRACK',
      quizSave: '가사 카드 저장 (PNG)',
      quizListen: '유튜브로 듣기',
      quizAgain: '다시 고르기',
      quizCopyLyric: '가사 복사',
      quizNote: '카드는 1080×1350 PNG로 이 브라우저에서 바로 만들어집니다. 두 번만 고르면 끝나요.',
      quizPhTitle: '이렇게 골라요',
      quizPh: ['① 지금 기분을 고르고', '② 지금 장면을 고르면', '③ 오늘의 곡과 가사 카드가 나옵니다'],
      cardKicker: '오늘의 기분별 추천곡',
      cardSub: 'AI 보컬 · 서울',
      storyNick: '닉네임 (선택)', storyNickPh: '부르고 싶은 이름',
      storyMood: '원하는 분위기 (선택)',
      storyMoodNone: '상관없어요',
      storyLabel: '사연',
      storyPh: '오늘 있었던 일, 아직 못 한 말, 다음 곡에 담았으면 하는 장면…',
      storyConsent: '사연이 다음 곡 가사와 팟캐스트 소재로 쓰일 수 있음에 동의합니다.',
      storySend: '사연 보내기',
      storySending: '보내는 중…',
      storySlow: '아직 보내는 중이에요. 이 화면을 닫지 말고 조금만 기다려 주세요.',
      storyDone: '도착했어요. 다음 곡에서 만나요.',
      storyFail: '보내지 못했어요. 잠시 뒤 다시 시도해 주세요.',
      storyMail: '메일로 보내기',
      storyNeedStory: '사연을 조금만 더 적어 주세요.',
      storyNeedConsent: '동의에 체크해 주세요.',
      storyPrivacy: '사연은 편집실 메일로만 접수되고 이 사이트 서버에는 저장되지 않습니다. 실명·연락처는 적지 않아도 됩니다.',
      storySideTitle: '이런 사연을 기다려요',
      storyPrompts: ['오늘 제일 서운했던 일 한 가지', '아직 못 한 말', '다음 곡에 담았으면 하는 장면'],
      storySideNote: '채택된 사연은 다음 곡 가사와 숏폼 드라마에 반영됩니다. 이름을 적지 않아도 됩니다.'
    },
    en: {
      bgmBadges: ['Free BGM', 'Shorts remix allowed', 'Monetized channels OK', 'Credit the artist'],
      bgmAll: 'All',
      bgmCount: '{n} tracks',
      bgmMv: 'MV', bgmShorts: 'Shorts', bgmCopy: 'Copy credit', bgmCopied: 'Copied',
      bgmEmpty: 'Tracks for this mood are on the way.',
      bgmNoteTitle: 'Using SEA as your BGM',
      bgmNoteBody: "All 35 SEA tracks can be used as background music for Shorts and Reels, exactly as published on YouTube. Three things to keep in mind.",
      bgmRules: [
        '<b>YouTube Shorts</b> — tap Remix (video or audio) on a track’s Short and use it directly. If the Remix button is missing, tell us through the story box and we will open it.',
        '<b>Monetized channels</b> — yes, you can use it on a channel with ads.',
        '<b>Credit</b> — leave “SEA — track title” and the link in your description. The [Copy credit] button copies it for you.',
        '<b>Reels · TikTok</b> — for audio files and the scope of use, write to the story box below and we will reply per track.'
      ],
      bgmMore: 'YouTube channel', bgmPlaylist: '1-hour playlist',
      quizHead: 'A SEA song for today’s mood',
      quizStep1: 'How do you feel right now?',
      quizStep2: 'Where are you right now?',
      quizBack: 'Back',
      quizKicker: 'Today’s pick',
      quizTrack: 'TRACK',
      quizSave: 'Save lyric card (PNG)',
      quizListen: 'Listen on YouTube',
      quizAgain: 'Pick again',
      quizCopyLyric: 'Copy lyric',
      quizNote: 'The card is rendered here in your browser at 1080×1350. Two taps and you are done.',
      quizPhTitle: 'How it works',
      quizPh: ['① Pick your mood', '② Pick where you are', '③ Get today’s song and a lyric card'],
      cardKicker: 'TODAY’S MOOD PICK',
      cardSub: 'AI VOCAL · SEOUL',
      storyNick: 'Nickname (optional)', storyNickPh: 'What should we call you',
      storyMood: 'Mood you want (optional)',
      storyMoodNone: 'No preference',
      storyLabel: 'Your story',
      storyPh: 'What happened today, what you never got to say, a scene you want in the next song…',
      storyConsent: 'I agree that my story may be used as material for the next song’s lyrics and the podcast.',
      storySend: 'Send my story',
      storySending: 'Sending…',
      storySlow: 'Still sending — please keep this page open a moment.',
      storyDone: 'It arrived. See you in the next song.',
      storyFail: 'Could not send. Please try again in a moment.',
      storyMail: 'Send by email',
      storyNeedStory: 'Please write a little more.',
      storyNeedConsent: 'Please tick the consent box.',
      storyPrivacy: 'Your story goes only to the editorial inbox and is not stored on this site. No real name or contact details needed.',
      storySideTitle: 'Stories we are waiting for',
      storyPrompts: ['One thing that hurt today', 'Words you never said', 'A scene you want in the next song'],
      storySideNote: 'Selected stories become lyrics and episodes of the short-form drama. You do not need to give your name.'
    },
    ja: {
      bgmBadges: ['無料BGM', 'Shortsリミックス可', '収益化チャンネルOK', 'クレジット表記'],
      bgmAll: 'すべて',
      bgmCount: '{n}曲',
      bgmMv: 'MV', bgmShorts: 'Shorts', bgmCopy: 'クレジットをコピー', bgmCopied: 'コピーしました',
      bgmEmpty: 'この気分の曲は準備中です。',
      bgmNoteTitle: 'Shorts・リールのBGMとして',
      bgmNoteBody: 'SEAの41曲は、YouTubeで公開されているそのままの形でShorts・リールのBGMに使えます。次の3点だけお願いします。',
      bgmRules: [
        '<b>YouTube Shorts</b> — 各曲のShortsからリミックス（動画・音声）でそのまま使えます。リミックスのボタンが見当たらないときはストーリーボックスでお知らせください。開放します。',
        '<b>収益化チャンネル</b> — 広告が付くチャンネルでも使えます。',
        '<b>クレジット</b> — 概要欄に「SEA — 曲名」とリンクを残してください。[クレジットをコピー]でそのまま貼れます。',
        '<b>リール・TikTok</b> — 音源ファイルと利用範囲は下のストーリーボックスからお問い合わせください。曲ごとにご案内します。'
      ],
      bgmMore: 'YouTubeチャンネル', bgmPlaylist: '1時間プレイリスト',
      quizHead: '今日の気分に合わせたSEAの一曲',
      quizStep1: '今の気分は？',
      quizStep2: '今の場面は？',
      quizBack: '戻る',
      quizKicker: '今日のおすすめ',
      quizTrack: 'TRACK',
      quizSave: '歌詞カードを保存（PNG）',
      quizListen: 'YouTubeで聴く',
      quizAgain: '選び直す',
      quizCopyLyric: '歌詞をコピー',
      quizNote: 'カードはこのブラウザで1080×1350で作られます。2回選ぶだけです。',
      quizPhTitle: '選び方',
      quizPh: ['① 今の気分を選ぶ', '② 今の場面を選ぶ', '③ 今日の曲と歌詞カードが出ます'],
      cardKicker: '今日の気分に合わせた一曲',
      cardSub: 'AIボーカル · ソウル',
      storyNick: 'ニックネーム（任意）', storyNickPh: '呼ばれたい名前',
      storyMood: '希望する雰囲気（任意）',
      storyMoodNone: 'こだわらない',
      storyLabel: '物語',
      storyPh: '今日あったこと、まだ言えていない言葉、次の曲に入れてほしい場面…',
      storyConsent: 'この物語が次の曲の歌詞とポッドキャストの素材に使われることに同意します。',
      storySend: '物語を送る',
      storySending: '送信中…',
      storySlow: 'まだ送信中です。この画面を閉じずにもう少しお待ちください。',
      storyDone: '届きました。次の曲で会いましょう。',
      storyFail: '送れませんでした。少し後でもう一度お試しください。',
      storyMail: 'メールで送る',
      storyNeedStory: 'もう少しだけ書いてください。',
      storyNeedConsent: '同意にチェックしてください。',
      storyPrivacy: '物語は編集部のメールにのみ届き、このサイトには保存されません。本名・連絡先は不要です。',
      storySideTitle: '待っている物語',
      storyPrompts: ['今日いちばん寂しかったこと', 'まだ言えていない言葉', '次の曲に入れてほしい場面'],
      storySideNote: '採用された物語は次の曲の歌詞とショートドラマに反映されます。名前は不要です。'
    },
    zh: {
      bgmBadges: ['免费BGM', '允许Shorts二创', '可开通收益', '请标注出处'],
      bgmAll: '全部',
      bgmCount: '{n}首',
      bgmMv: 'MV', bgmShorts: 'Shorts', bgmCopy: '复制出处', bgmCopied: '已复制',
      bgmEmpty: '这个心情的曲子还在准备中。',
      bgmNoteTitle: '把SEA用作短视频BGM',
      bgmNoteBody: 'SEA的38首作品都可以按YouTube上公开的样子，用作Shorts和Reels的背景音乐。只需遵守下面三点。',
      bgmRules: [
        '<b>YouTube Shorts</b> — 在每首歌的Shorts中点“二创（视频·音频）”，即可直接使用。如果没有看到二创按钮，请通过故事箱告诉我们，我们会为你开启。',
        '<b>收益化频道</b> — 有广告的频道也可以使用。',
        '<b>标注出处</b> — 请在简介中留下“SEA — 曲名”和链接。点[复制出处]即可直接粘贴。',
        '<b>Reels·TikTok</b> — 音频文件与使用范围请通过下面的故事箱咨询，我们会按曲目回复。'
      ],
      bgmMore: 'YouTube频道', bgmPlaylist: '1小时合辑',
      quizHead: '今天的心情，配一首SEA',
      quizStep1: '现在的心情是？',
      quizStep2: '现在的场景是？',
      quizBack: '上一步',
      quizKicker: '今日推荐',
      quizTrack: 'TRACK',
      quizSave: '保存歌词卡（PNG）',
      quizListen: '在YouTube收听',
      quizAgain: '重新选择',
      quizCopyLyric: '复制歌词',
      quizNote: '卡片在你的浏览器里以1080×1350生成，只需选择两次。',
      quizPhTitle: '这样选',
      quizPh: ['① 选择现在的心情', '② 选择现在的场景', '③ 得到今天的歌和歌词卡'],
      cardKicker: '今日心情推荐曲',
      cardSub: 'AI演唱 · 首尔',
      storyNick: '昵称（可选）', storyNickPh: '想被怎么称呼',
      storyMood: '希望的氛围（可选）',
      storyMoodNone: '都可以',
      storyLabel: '故事',
      storyPh: '今天发生的事、还没说出口的话、希望写进下一首歌的场景……',
      storyConsent: '我同意这个故事可能被用作下一首歌的歌词和播客素材。',
      storySend: '发送故事',
      storySending: '发送中…',
      storySlow: '还在发送，请保持此页面打开稍等。',
      storyDone: '已收到。下一首歌里见。',
      storyFail: '发送失败，请稍后再试。',
      storyMail: '用邮件发送',
      storyNeedStory: '请再多写一点。',
      storyNeedConsent: '请勾选同意。',
      storyPrivacy: '故事只会发送到编辑部邮箱，不会保存在本站服务器。无需填写真实姓名或联系方式。',
      storySideTitle: '我们在等这样的故事',
      storyPrompts: ['今天最委屈的一件事', '还没说出口的话', '希望写进下一首歌的场景'],
      storySideNote: '被选中的故事会写进下一首歌和短剧。不需要写名字。'
    }
  };
  function t(k, n) {
    var v = (T[L] && T[L][k]) != null ? T[L][k] : T.ko[k];
    if (typeof v === 'string' && n != null) v = v.replace('{n}', n);
    return v;
  }
  function gname(s) { return L === 'ko' ? (s.gk || G[s.g][0]) : G[s.g][LI]; }
  function title(s) { return s.ti[LI]; }
  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt != null) e.textContent = txt;
    return e;
  }

  /* ---------------------------------------------------------------- 01 BGM hub */
  var bgmBox = document.querySelector('[data-sea-bgm]');
  if (bgmBox) {
    var filter = 'all';
    var bar = bgmBox.querySelector('[data-bgm-bar]');
    var grid = bgmBox.querySelector('[data-bgm-grid]');
    var countEl = bgmBox.querySelector('[data-bgm-count]');

    var tabs = [{ k: 'all', l: ['전체', 'All', 'すべて', '全部'] }].concat(
      MOOD_KEYS.map(function (k) { return { k: k, l: MOODL[k] }; })
    );
    tabs.forEach(function (tab) {
      var b = el('button', 'bgm__tab', tab.l[LI]);
      b.type = 'button';
      b.setAttribute('data-mood', tab.k);
      b.setAttribute('aria-pressed', tab.k === 'all' ? 'true' : 'false');
      if (tab.k === 'all') b.classList.add('is-on');
      b.addEventListener('click', function () {
        filter = tab.k;
        Array.prototype.forEach.call(bar.querySelectorAll('.bgm__tab'), function (x) {
          var on = x.getAttribute('data-mood') === filter;
          x.classList.toggle('is-on', on);
          x.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
        render();
      });
      bar.appendChild(b);
    });

    function creditText(s) {
      return L === 'ko'
        ? 'SEA (세아) — ' + s.ti[0] + ' · https://youtu.be/' + s.mv
        : 'SEA — ' + title(s) + ' · https://youtu.be/' + s.mv;
    }

    function render() {
      grid.innerHTML = '';
      var shown = 0;
      SONGS.forEach(function (s) {
        if (filter !== 'all' && s.m.indexOf(filter) < 0) return;
        shown++;

        var card = el('article', 'bgm__card');

        var thumb = el('a', 'bgm__thumb');
        thumb.href = 'https://youtu.be/' + s.mv;
        thumb.target = '_blank';
        thumb.rel = 'noopener noreferrer';
        var img = el('img');
        img.src = 'https://i.ytimg.com/vi/' + s.mv + '/mqdefault.jpg';
        img.width = 320; img.height = 180;
        img.loading = 'lazy';
        img.alt = title(s) + ' — ' + gname(s);
        thumb.appendChild(img);
        thumb.appendChild(el('span', 'bgm__no', String(s.n)));

        var moods = el('span', 'bgm__moods');
        s.m.slice(0, 2).forEach(function (mk) {
          moods.appendChild(el('span', null, MOODL[mk][LI]));
        });
        thumb.appendChild(moods);
        card.appendChild(thumb);

        var tx = el('div', 'bgm__tx');
        tx.appendChild(el('b', null, title(s)));
        tx.appendChild(el('em', null, gname(s)));
        card.appendChild(tx);

        var acts = el('div', 'bgm__acts');
        var mv = el('a', 'bgm__act bgm__act--go', t('bgmMv'));
        mv.href = 'https://youtu.be/' + s.mv;
        mv.target = '_blank'; mv.rel = 'noopener noreferrer';
        acts.appendChild(mv);

        if (s.sh) {
          var sh = el('a', 'bgm__act', t('bgmShorts'));
          sh.href = 'https://www.youtube.com/shorts/' + s.sh;
          sh.target = '_blank'; sh.rel = 'noopener noreferrer';
          acts.appendChild(sh);
        }

        var cp = el('button', 'bgm__act', t('bgmCopy'));
        cp.type = 'button';
        cp.addEventListener('click', function () {
          copy(creditText(s), function () {
            cp.textContent = t('bgmCopied');
            setTimeout(function () { cp.textContent = t('bgmCopy'); }, 1600);
          });
        });
        acts.appendChild(cp);
        card.appendChild(acts);

        grid.appendChild(card);
      });

      if (!shown) grid.appendChild(el('p', 'bgm__empty', t('bgmEmpty')));
      countEl.textContent = t('bgmCount', shown);
    }

    /* badges */
    var badges = bgmBox.querySelector('[data-bgm-badges]');
    if (badges) {
      badges.innerHTML = '';
      t('bgmBadges').forEach(function (b, i) {
        var s = el('span', 'bgm__badge' + (i === 0 ? ' bgm__badge--hot' : ''));
        s.appendChild(el('i'));
        s.appendChild(document.createTextNode(b));
        badges.appendChild(s);
      });
    }

    /* note block */
    var note = bgmBox.querySelector('[data-bgm-note]');
    if (note) {
      var left = el('div');
      left.appendChild(el('h3', null, t('bgmNoteTitle')));
      left.appendChild(el('p', null, t('bgmNoteBody')));
      var links = el('div', 'bgm__links');
      var a1 = el('a', null, t('bgmMore') + ' ↗');
      a1.href = 'https://www.youtube.com/@SEA-citypop';
      a1.target = '_blank'; a1.rel = 'noopener noreferrer';
      var a2 = el('a', null, t('bgmPlaylist') + ' ↗');
      a2.href = 'https://youtu.be/iJuadfp-Kys';
      a2.target = '_blank'; a2.rel = 'noopener noreferrer';
      links.appendChild(a1); links.appendChild(a2);
      left.appendChild(links);

      var right = el('ul', 'bgm__rules');
      t('bgmRules').forEach(function (h) {
        var li = el('li');
        li.innerHTML = h;
        right.appendChild(li);
      });
      note.appendChild(left);
      note.appendChild(right);
    }

    render();
  }

  /* ---------------------------------------------------------------- 02 mood quiz */
  var quizBox = document.querySelector('[data-sea-quiz]');
  if (quizBox) {
    var stepsBox = quizBox.querySelector('[data-quiz-steps]');
    var resBox = quizBox.querySelector('[data-quiz-result]');
    var sideBox = quizBox.querySelector('[data-quiz-side]');
    var qs = { step: 1, mood: null, scene: null, song: null };

    function optBlock(no, question, opts, onPick) {
      var wrap = el('div', 'quiz__step');
      wrap.appendChild(el('p', 'quiz__n', no));
      wrap.appendChild(el('h3', 'quiz__q', question));
      var list = el('div', 'quiz__opts');
      opts.forEach(function (o) {
        var b = el('button', 'quiz__opt');
        b.type = 'button';
        b.appendChild(el('em', null, o.e));
        b.appendChild(el('b', null, o.l[LI]));
        b.addEventListener('click', function () { onPick(o.k); });
        list.appendChild(b);
      });
      wrap.appendChild(list);
      return wrap;
    }

    function renderSteps() {
      stepsBox.innerHTML = '';
      resBox.hidden = true;
      stepsBox.hidden = false;
      if (sideBox) sideBox.hidden = false;

      if (qs.step === 1) {
        stepsBox.appendChild(optBlock('01', t('quizStep1'), MOOD_OPTS, function (k) {
          qs.mood = k; qs.step = 2; renderSteps();
        }));
      } else {
        stepsBox.appendChild(optBlock('02', t('quizStep2'), SCENE_OPTS, function (k) {
          qs.scene = k; showResult();
        }));
        var back = el('button', 'quiz__back', '← ' + t('quizBack'));
        back.type = 'button';
        back.addEventListener('click', function () { qs.step = 1; qs.mood = null; renderSteps(); });
        stepsBox.appendChild(back);
      }
    }

    function pick() {
      var best = null, bestScore = -1;
      SONGS.forEach(function (s) {
        if (!s.h) return;
        var sc = 0;
        if (s.qm && s.qm.indexOf(qs.mood) >= 0) sc += 2;
        if (s.qs && s.qs.indexOf(qs.scene) >= 0) sc += 1;
        if (sc > bestScore) { bestScore = sc; best = s; }
      });
      if (!best || bestScore === 0) {
        var want = SCENE_FALLBACK[qs.scene] || MOOD_FALLBACK[qs.mood];
        best = SONGS.filter(function (s) { return s.n === want; })[0] || SONGS[0];
      }
      return best;
    }

    function showResult() {
      var song = pick();
      qs.song = song;
      resBox.innerHTML = '';
      resBox.hidden = false;
      stepsBox.hidden = true;
      if (sideBox) sideBox.hidden = true;

      var card = el('div', 'quiz__card');
      var cv = document.createElement('canvas');
      cv.width = 1080; cv.height = 1350;
      cv.setAttribute('role', 'img');
      cv.setAttribute('aria-label', title(song) + ' — ' + (song.h && song.h[LI] ? song.h[LI] : ''));
      card.appendChild(cv);
      resBox.appendChild(card);

      var meta = el('div', 'quiz__meta');
      meta.appendChild(el('p', 'hub-kicker', t('quizKicker')));
      meta.appendChild(el('h3', 'quiz__title', title(song)));
      meta.appendChild(el('p', 'quiz__genre', gname(song) + ' · ' + t('quizTrack') + ' ' + song.n));
      var hook = el('blockquote', 'quiz__hook');
      if (song.h) hook.appendChild(el('span', null, song.h[LI]));
      meta.appendChild(hook);

      var acts = el('div', 'quiz__acts');
      var save = el('button', 'quiz__btn quiz__btn--fill', '↓ ' + t('quizSave'));
      save.type = 'button';
      save.addEventListener('click', function () {
        drawCard(cv, song, qs.mood, qs.scene);
        try {
          cv.toBlob(function (blob) {
            if (!blob) return;
            var url = URL.createObjectURL(blob);
            var a = document.createElement('a');
            a.href = url;
            a.download = 'SEA_today_' + song.n + '_' + (L === 'ko' ? 'sea' : L) + '.png';
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
          }, 'image/png');
        } catch (e) { /* canvas blocked — the on-page card stays visible */ }
      });
      acts.appendChild(save);

      var listen = el('a', 'quiz__btn', t('quizListen') + ' ↗');
      listen.href = 'https://youtu.be/' + song.mv;
      listen.target = '_blank';
      listen.rel = 'noopener noreferrer';
      acts.appendChild(listen);

      var lyric = el('button', 'quiz__btn', t('quizCopyLyric'));
      lyric.type = 'button';
      lyric.addEventListener('click', function () {
        copy(title(song) + ' — ' + (song.h ? song.h[LI] : ''), function () {
          lyric.textContent = t('bgmCopied');
          setTimeout(function () { lyric.textContent = t('quizCopyLyric'); }, 1600);
        });
      });
      acts.appendChild(lyric);

      var again = el('button', 'quiz__btn', t('quizAgain'));
      again.type = 'button';
      again.addEventListener('click', function () {
        qs.step = 1; qs.mood = null; qs.scene = null; qs.song = null;
        renderSteps();
      });
      acts.appendChild(again);
      meta.appendChild(acts);
      meta.appendChild(el('p', 'quiz__note', t('quizNote')));
      resBox.appendChild(meta);

      drawCard(cv, song, qs.mood, qs.scene);
    }

    /* side placeholder text */
    var ph = quizBox.querySelector('[data-quiz-ph]');
    if (ph) {
      ph.innerHTML = '';
      ph.appendChild(el('b', null, t('quizPhTitle')));
      var ol = el('ol');
      t('quizPh').forEach(function (line) { ol.appendChild(el('li', null, line)); });
      ph.appendChild(ol);
    }

    renderSteps();
  }

  /* ---------------------------------------------------------------- 03 story box */
  var storyForm = document.querySelector('[data-sea-story]');
  if (storyForm) {
    var ENDPOINT = 'https://formsubmit.co/ajax/contact@insightbriefnews.com';
    var statusEl = storyForm.querySelector('[data-story-status]');
    var sendBtn = storyForm.querySelector('[data-story-send]');

    function label(sel, text) {
      var n = storyForm.querySelector(sel);
      if (n) n.textContent = text;
    }
    label('[data-l="nick"]', t('storyNick'));
    label('[data-l="mood"]', t('storyMood'));
    label('[data-l="story"]', t('storyLabel'));

    var nick = storyForm.querySelector('input[name="nickname"]');
    if (nick) nick.setAttribute('placeholder', t('storyNickPh'));
    var storyIn = storyForm.querySelector('textarea[name="story"]');
    if (storyIn) storyIn.setAttribute('placeholder', t('storyPh'));
    var consent = storyForm.querySelector('[data-l="consent"]');
    if (consent) consent.textContent = t('storyConsent');
    var privacy = storyForm.querySelector('[data-l="privacy"]');
    if (privacy) privacy.textContent = t('storyPrivacy');
    if (sendBtn) sendBtn.textContent = t('storySend');

    var sel = storyForm.querySelector('select[name="mood"]');
    if (sel) {
      sel.innerHTML = '';
      var none = el('option', null, t('storyMoodNone'));
      none.value = '';
      sel.appendChild(none);
      MOOD_KEYS.forEach(function (k) {
        var o = el('option', null, MOODL[k][LI]);
        o.value = k;
        sel.appendChild(o);
      });
    }

    /* side prompts */
    var side = document.querySelector('[data-story-side]');
    if (side) {
      side.innerHTML = '';
      side.appendChild(el('h3', null, t('storySideTitle')));
      var ul = el('ul');
      t('storyPrompts').forEach(function (p) { ul.appendChild(el('li', null, p)); });
      side.appendChild(ul);
      side.appendChild(el('p', null, t('storySideNote')));
    }

    function say(msg, kind) {
      if (!statusEl) return;
      statusEl.textContent = msg;
      statusEl.className = 'story__status' + (kind ? ' is-' + kind : '');
    }

    storyForm.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (storyForm.querySelector('input[name="_honey"]') &&
          storyForm.querySelector('input[name="_honey"]').value) return;

      var body = storyIn ? storyIn.value.trim() : '';
      var nickVal = nick ? nick.value.trim() : '';
      var moodVal = sel ? sel.value : '';
      var okConsent = consentCheck().checked;

      if (body.length < 5) { say(t('storyNeedStory'), 'bad'); if (storyIn) storyIn.focus(); return; }
      if (!okConsent) { say(t('storyNeedConsent'), 'bad'); return; }

      var fd = new FormData();
      fd.append('inquiry_type', 'SEA story');
      fd.append('nickname', nickVal || '(anonymous)');
      fd.append('mood', moodVal ? MOODL[moodVal][LI] : '-');
      fd.append('story', body);
      fd.append('page', location.href);
      fd.append('sent_at', new Date().toISOString());
      fd.append('_subject', '[SEA story] ' + (moodVal ? MOODL[moodVal][LI] : 'no mood') + ' · ' + (nickVal || 'anonymous'));
      fd.append('_template', 'table');
      fd.append('_captcha', 'false');
      fd.append('_honey', '');

      if (sendBtn) sendBtn.disabled = true;
      say(t('storySending'));
      var slow = setTimeout(function () {
        if (statusEl && !statusEl.classList.contains('is-ok') && !statusEl.classList.contains('is-bad')) say(t('storySlow'));
      }, 20000);

      fetch(ENDPOINT, { method: 'POST', headers: { Accept: 'application/json' }, body: fd })
        .then(function (r) { return r.text().then(function (tx) {
          var d = null; try { d = tx ? JSON.parse(tx) : null; } catch (e) { d = null; }
          if (!r.ok || (d && (d.success === false || d.success === 'false'))) throw new Error('send');
          return d;
        }); })
        .then(function () {
          clearTimeout(slow);
          storyForm.reset();
          say(t('storyDone'), 'ok');
        })
        .catch(function () {
          clearTimeout(slow);
          say(t('storyFail'), 'bad');
          if (statusEl && !statusEl.querySelector('.story__mail')) {
            var a = el('a', 'story__mail', t('storyMail'));
            a.href = 'mailto:contact@insightbriefnews.com?subject=' +
              encodeURIComponent('[SEA story]') + '&body=' + encodeURIComponent(body);
            statusEl.appendChild(document.createTextNode(' '));
            statusEl.appendChild(a);
          }
        })
        .then(function () { if (sendBtn) sendBtn.disabled = false; });
    });

    function consentCheck() {
      return storyForm.querySelector('input[name="consent"]') || { checked: false };
    }
  }

  /* ---------------------------------------------------------------- helpers */
  function copy(text, done) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    } else { fallback(); }
    function fallback() {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed'; ta.style.left = '-9999px';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); } catch (e) {}
      document.body.removeChild(ta);
      done();
    }
  }

  var PAL = {
    tired: ['#0b1220', '#1b3a49', '#7fd8c8'],
    lonely: ['#0a0f1e', '#25314f', '#8fb9ff'],
    flutter: ['#1a0e1d', '#4a2140', '#ff9ec4'],
    excited: ['#150e08', '#4a2a12', '#ffc46b'],
    blank: ['#0c0e11', '#2b3037', '#d2d8df'],
    miss: ['#0a1214', '#123a38', '#4de3c9']
  };
  var SERIF = '"Noto Serif KR","Noto Serif JP","Noto Serif SC",serif';
  var DISPLAY = '"Oswald","Arial Narrow",sans-serif';

  function hexA(hex, a) {
    var h = hex.replace('#', '');
    var r = parseInt(h.substr(0, 2), 16), g = parseInt(h.substr(2, 2), 16), b = parseInt(h.substr(4, 2), 16);
    return 'rgba(' + r + ',' + g + ',' + b + ',' + a + ')';
  }

  function wrap(ctx, text, maxW) {
    var words = String(text).split(/\s+/), lines = [], line = '';
    for (var i = 0; i < words.length; i++) {
      var test = line ? line + ' ' + words[i] : words[i];
      if (ctx.measureText(test).width > maxW && line) { lines.push(line); line = words[i]; }
      else line = test;
    }
    if (line) lines.push(line);
    return lines;
  }

  function fitText(ctx, text, maxW, maxLines, start, weight, family, color, x, y, lhRate) {
    var size = start;
    var c = ctx;
    while (size > 24) {
      c.font = weight + ' ' + size + 'px ' + family;
      var ls = wrap(c, text, maxW);
      if (ls.length <= maxLines) break;
      size -= 3;
    }
    c.font = weight + ' ' + size + 'px ' + family;
    c.fillStyle = color;
    c.textAlign = 'left';
    var lines = wrap(c, text, maxW);
    var lh = size * (lhRate || 1.2);
    for (var i = 0; i < lines.length; i++) c.fillText(lines[i], x, y + i * lh);
    return { size: size, lines: lines.length, bottom: y + (lines.length - 1) * lh };
  }

  function spaced(ctx, text, x, y, sp) {
    var cx = x;
    for (var i = 0; i < text.length; i++) {
      ctx.fillText(text[i], cx, y);
      cx += ctx.measureText(text[i]).width + sp;
    }
  }

  function dateStr() {
    var d = new Date();
    var p = function (n) { return (n < 10 ? '0' : '') + n; };
    return d.getFullYear() + '.' + p(d.getMonth() + 1) + '.' + p(d.getDate());
  }

  function drawCard(cv, song, moodKey, sceneKey) {
    var W = 1080, H = 1350;
    cv.width = W; cv.height = H;
    var c = cv.getContext('2d');
    var pal = PAL[moodKey] || PAL.blank;

    var g = c.createLinearGradient(0, 0, W * 0.35, H);
    g.addColorStop(0, pal[0]);
    g.addColorStop(0.62, pal[1]);
    g.addColorStop(1, pal[0]);
    c.fillStyle = g;
    c.fillRect(0, 0, W, H);

    var rg = c.createRadialGradient(W * 0.8, H * 0.14, 10, W * 0.8, H * 0.14, W * 0.95);
    rg.addColorStop(0, hexA(pal[2], 0.2));
    rg.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = rg;
    c.fillRect(0, 0, W, H);

    /* thin staff lines, like a lyric sheet */
    c.strokeStyle = 'rgba(255,255,255,.07)';
    c.lineWidth = 1;
    for (var y = 760; y < 1120; y += 34) {
      c.beginPath(); c.moveTo(88, y); c.lineTo(992, y); c.stroke();
    }

    c.strokeStyle = 'rgba(255,255,255,.16)';
    c.lineWidth = 2;
    c.strokeRect(40, 40, W - 80, H - 80);

    /* header */
    c.fillStyle = '#ffffff';
    c.font = '600 40px ' + DISPLAY;
    c.textAlign = 'left';
    spaced(c, 'SEA', 88, 148, 12);

    c.font = '400 22px ' + DISPLAY;
    c.fillStyle = 'rgba(255,255,255,.55)';
    c.textAlign = 'right';
    c.fillText(dateStr(), 992, 146);

    c.strokeStyle = 'rgba(255,255,255,.2)';
    c.lineWidth = 1;
    c.beginPath(); c.moveTo(88, 192); c.lineTo(992, 192); c.stroke();

    /* kicker + track */
    c.textAlign = 'left';
    c.font = '500 22px ' + DISPLAY;
    c.fillStyle = pal[2];
    c.fillText(t('cardKicker'), 88, 268);
    c.font = '400 20px ' + DISPLAY;
    c.fillStyle = 'rgba(255,255,255,.5)';
    c.fillText(t('quizTrack') + ' ' + song.n + ' · ' + gname(song), 88, 306);

    /* title */
    var titleOut = fitText(c, title(song), W - 176, 2, 104, '700', SERIF, '#ffffff', 88, 470, 1.16);
    var after = titleOut.bottom + 54;

    /* accent rule */
    c.fillStyle = pal[2];
    c.fillRect(88, after, 64, 3);

    /* hook lyric */
    if (song.h) {
      var hy = after + 96;
      c.fillStyle = 'rgba(255,255,255,.94)';
      fitText(c, '“' + song.h[LI] + '”', W - 320, 3, 52, '400', SERIF, 'rgba(255,255,255,.94)', 88, hy, L === 'ko' ? 1.55 : 1.4);
    }

    /* footer */
    c.textAlign = 'right';
    c.font = '600 300px ' + DISPLAY;
    c.fillStyle = 'rgba(255,255,255,.07)';
    c.fillText(('0' + song.n).slice(-2), 992, 1112);
    c.textAlign = 'left';

    c.strokeStyle = 'rgba(255,255,255,.18)';
    c.beginPath(); c.moveTo(88, 1148); c.lineTo(992, 1148); c.stroke();

    c.font = '400 21px ' + DISPLAY;
    c.fillStyle = 'rgba(255,255,255,.62)';
    var tag = MOODL[moodKey] ? MOODL[moodKey][LI] : '';
    if (sceneKey && typeof SCENE_OPTS !== 'undefined') {
      var sc = SCENE_OPTS.filter(function (o) { return o.k === sceneKey; })[0];
      if (sc) tag += (tag ? ' · ' : '') + sc.l[LI];
    }
    c.fillText(tag, 88, 1200);

    c.fillStyle = 'rgba(255,255,255,.88)';
    c.font = '500 22px ' + DISPLAY;
    c.fillText(L === 'ko' ? 'SEA (세아) · @SEA-citypop' : 'SEA · @SEA-citypop', 88, 1246);

    c.fillStyle = 'rgba(255,255,255,.42)';
    c.font = '400 19px ' + DISPLAY;
    c.fillText('insightbriefnews.com/sea.html · ' + t('cardSub'), 88, 1282);
  }

  /* redraw quiz card once webfonts are ready */
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(function () {
      var cv = document.querySelector('[data-sea-quiz] canvas');
      if (cv && quizBox && qsSong()) drawCard(cv, qsSong(), qsMood(), qsScene());
    });
  }
  function qsSong() { try { return qs.song; } catch (e) { return null; } }
  function qsMood() { try { return qs.mood; } catch (e) { return null; } }
  function qsScene() { try { return qs.scene; } catch (e) { return null; } }
})();
