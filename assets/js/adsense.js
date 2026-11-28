/* =========================================================
   INSIGHT BRIEF — 애드센스 수익 계산기 · 승인 자가진단기
   · 수익 계산: 페이지뷰 × CTR × CPC → 일·월·연(원·달러), 목표 역산표
   · 자가진단: 제목·메타·본문을 붙여넣으면 100점 만점 적합도와 보완 항목
   · 모든 계산은 브라우저 안에서만. 서버로 아무것도 보내지 않습니다.
   · 화면 문구는 페이지 언어(html lang)에 맞춰 이 파일 안에서 고릅니다.
     (/en/ /zh/ /ja/ 페이지에서도 같은 계산기가 그 언어로 동작하도록)
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  var T = {
    ko: {
      locale: 'ko-KR', won: '원', cur: '₩', usd: '$',
      dash: '—',
      goalCustom: '직접 입력한 목표',
      goals: ['월 100만 원', '월 300만 원', '월 500만 원'],
      progress: '{p}% 도달',
      progressOver: '목표 초과',
      needNote: 'CTR·CPC가 지금 그대로일 때 필요한 값입니다.',
      cCommentTitle: '지금 입력값 진단',
      cOk: '지금 조건이면 {goal} 목표를 넘습니다. 다음은 단가가 더 높은 주제로 글을 옮길 차례입니다.',
      cLowPv: '페이지뷰가 {pv}회입니다. 이 규모에서는 단가보다 글 수가 먼저입니다. 검색 유입 글을 주 2편씩 쌓으면 3개월에 두 배를 기대할 수 있습니다.',
      cLowCtr: 'CTR이 {ctr}%입니다. 1% 아래라면 광고 위치와 제목을 먼저 보세요. 본문 중간과 첫 화면 아래가 가장 잘 눌립니다.',
      cLowCpc: 'CPC가 {cpc}원입니다. 같은 방문자로 수익을 두 배로 만들려면 금융·보험·법률 키워드를 주제에 붙이는 편이 빠릅니다.',
      cHighCtr: 'CTR이 {ctr}%로 높은 편입니다. 이 수치는 광고 과다로 볼 수 있으니 체류 시간이 떨어지지 않는지 함께 확인하세요.',
      cGap: '{goal} 목표까지 지금의 {k}배 방문자가 필요합니다. 필요 일 페이지뷰는 {pv}회입니다.',
      ruler: '{n}자',
      gEmpty: '제목과 본문을 붙여넣고 진단하기를 누르면 점수가 나옵니다.',
      gNoBody: '본문이 비어 있습니다. 진단할 글을 붙여넣어 주세요.',
      gSummary: '{ok}개 항목이 배점을 채웠고, {no}개 항목이 모자랍니다.',
      gKicker: '진단 결과',
      gTableTitle: '항목별 점수',
      gNeedFix: '먼저 고칠 항목',
      gOkHead: '배점을 채운 항목',
      gAllOk: '배점을 모두 채웠습니다. 이 결로 20편을 쌓은 뒤 신청하세요.',
      gTableHead: ['항목', '배점', '획득'],
      gCol: '항목',
      grade: [
        { min: 85, name: '승인 가능성 높음', desc: '구조와 근거가 갖춰졌습니다. 같은 결로 20편을 쌓은 뒤 신청하세요.' },
        { min: 70, name: '한두 항목만 보완', desc: '큰 틀은 통과권입니다. 아래 부족한 항목 두세 개만 채우면 충분합니다.' },
        { min: 50, name: '보완 필요', desc: '심사에서 걸릴 항목이 남았습니다. 글자수와 표·수치부터 채우세요.' },
        { min: 0, name: '아직 이릅니다', desc: '지금 올리면 반려 가능성이 큽니다. 아래 목록 순서대로 한 번 더 쓰세요.' }
      ],
      items: {
        content: { label: '본문 글자수', tip: '본문이 {n}자입니다(공백 제외). 2,400자까지 사례·수치·표로 채우세요.' },
        headings: { label: '소제목(H2/H3)', tip: '소제목이 {n}개뿐입니다. 3개 이상으로 나누고, 소제목만 읽어도 흐름이 잡히게 쓰세요.' },
        para: { label: '문단 길이', tip: '한 문단이 평균 {n}자입니다. 250자 아래로 끊고 3~4문장마다 줄을 바꾸세요.' },
        list: { label: '목록(불릿)', tip: '목록이 없습니다. 비교·조건은 3줄 이상 목록으로 빼세요.' },
        numbers: { label: '구체적 수치', tip: '숫자가 {n}개뿐입니다. 금액·비율·기간·건수를 8개 이상 넣으세요.' },
        table: { label: '표', tip: '표가 없습니다. 조건별 비교는 3행 이상 표로 만들면 체류 시간이 올라갑니다.' },
        sources: { label: '출처 링크', tip: '출처 링크가 없습니다. 공식 문서나 통계 원문을 1개 이상 걸어 주세요.' },
        faq: { label: 'FAQ', tip: 'FAQ 구역이 없습니다. "자주 묻는 질문" 아래 3문항을 넣으세요.' },
        images: { label: '이미지', tip: '이미지가 {n}장입니다. 직접 찍은 사진을 3장 이상 넣으세요.' },
        captions: { label: '이미지 설명', tip: '이미지에 설명이 없습니다. 무엇을 찍었는지 alt나 캡션으로 한 줄 적으세요.' },
        title: { label: '제목 길이', tip: '제목이 {n}자입니다. 20~45자에서 핵심 키워드를 앞에 두세요.' },
        meta: { label: '메타 설명', tip: '메타 설명이 {n}자입니다. 70~160자로 검색 결과 두 줄을 채우세요.' },
        ai: { label: 'AI 상투어', tip: '상투어가 {n}종 나옵니다. 지우고 직접 확인한 사실로 바꾸세요.' },
        keyword: { label: '고단가 키워드', tip: '고단가 키워드가 {n}개입니다. 주제와 맞는 단가 높은 질문을 하나 더 붙이세요.' },
        photo: { label: '직접 촬영 사진', tip: '직접 찍은 사진이 있는지 확인하세요. 스톡 이미지만 있으면 심사에서 약합니다.' },
        policy: { label: '정책 페이지 3종', tip: '개인정보처리방침·문의·소개 페이지를 만들어 두세요. 심사에서 실제로 확인합니다.' },
        domain: { label: '도메인 30일·글 20편', tip: '도메인 개설 30일과 색인 20편을 채운 뒤 신청하는 편이 안전합니다.' }
      },
      aiWords: ['결론적으로', '다시 말해', '요약하자면', '시사하는 바가 크다', '주목할 만하다', '다양한', '핵심적인 역할', '빠르게 변화하는', '오늘날', '라고 할 수 있다', '잠재력', '매우 중요', '이를 통해', '살펴보겠습니다', '지금부터 알아보겠습니다', '라고 해도 과언이 아니다', '한마디로'],
      kwWords: ['보험', '대출', '금리', '예금', '적금', '주식', '부동산', '청약', '전세', '세금', '종합소득세', '상속', '증여', '법률', '변호사', '소송', '병원', '시술', '임플란트', '다이어트', '영양제', '렌터카', '이사', '상조', '정부지원금', '실업급여', '지원금', '연금', 'insurance', 'loan', 'mortgage', 'tax refund', 'lawyer', 'dentist', 'investment'],
      sampleTitle: '중고 노트북을 팔 때 손해 보지 않는 법',
      sampleMeta: '중고 노트북을 팔 때 확인할 항목과 시세 표, 사진 찍는 법을 정리했습니다.',
      sampleBody: '결론적으로 중고 노트북은 상태를 정확히 적는 것이 가장 중요합니다. 배터리 사이클과 액정 잔상은 가격을 가장 크게 흔드는 항목이라 먼저 확인합니다.\n\n## 팔기 전에 확인할 것\n배터리 사이클 400회를 넘으면 시세가 15% 정도 내려갑니다. 액정 잔상은 흰 화면을 30초 띄워 두면 보입니다. 두 항목을 먼저 적어 두면 협상에서 밀리지 않습니다.\n\n## 모델별 시세\n| 모델 | 2023년식 | 2024년식 |\n| --- | --- | --- |\n| A사 14인치 | 68만 원 | 52만 원 |\n| B사 15인치 | 74만 원 | 58만 원 |\n\n## 사진과 설명\n![액정 잔상 확인 사진](photo1.jpg) 흰 화면에서 잔상이 보이지 않는 것을 확인했습니다.\n![배터리 사이클 화면](photo2.jpg) 428회가 표시된 화면입니다.\n\n올릴 때는 세 가지만 지키면 됩니다.\n- 액정·키보드·하판을 각각 찍습니다.\n- 구성품(충전기·박스)을 한 장에 모아 찍습니다.\n- 사이클 수치를 본문 첫 문단에 적습니다.\n\n다양한 방법이 있지만 사진 6장과 사이클 수치를 함께 올리면 문의가 두 배 늘었습니다.'
    },
    en: {
      locale: 'en-US', won: ' KRW', cur: '₩', usd: '$',
      dash: '—',
      goalCustom: 'Your target',
      goals: ['1.0M KRW / mo', '3.0M KRW / mo', '5.0M KRW / mo'],
      progress: '{p}% of goal',
      progressOver: 'Goal passed',
      needNote: 'Assumes today\'s CTR and CPC stay the same.',
      cCommentTitle: 'What these numbers say',
      cOk: 'At these settings you clear the {goal} goal. The next step is moving your writing toward higher-value topics.',
      cLowPv: 'At {pv} pageviews the limit is output, not the ad rate. Two search-driven posts a week can double traffic in about three months.',
      cLowCtr: 'A CTR of {ctr}% is low. Check placement before anything else: mid-article and just below the first screen get clicked most.',
      cLowCpc: 'A CPC of {cpc} KRW is low. Attaching finance, insurance or legal questions to the same topic raises revenue faster than more traffic.',
      cHighCtr: 'A CTR of {ctr}% is high. That can mean too many ad units, so check time on page before raising it further.',
      cGap: 'Reaching {goal} needs about {k}× today\'s traffic, or {pv} pageviews a day.',
      ruler: '{n} characters',
      gEmpty: 'Paste a title and body, then press Check to get the score.',
      gNoBody: 'The body is empty. Paste the text you want checked.',
      gSummary: '{ok} criteria are fully met and {no} still fall short.',
      gKicker: 'Result',
      gTableTitle: 'Score by criterion',
      gNeedFix: 'Fix these first',
      gOkHead: 'Criteria met in full',
      gAllOk: 'Every criterion scored full marks. Publish twenty posts in this shape, then apply.',
      gTableHead: ['Criterion', 'Points', 'Scored'],
      gCol: 'Criterion',
      grade: [
        { min: 85, name: 'Strong approval odds', desc: 'Structure and evidence are in place. Build twenty posts in this shape before applying.' },
        { min: 70, name: 'One or two gaps', desc: 'The frame passes. Filling the two or three items below is enough.' },
        { min: 50, name: 'Needs work', desc: 'Several items would draw a reviewer\'s objection. Start with length, tables and numbers.' },
        { min: 0, name: 'Too early', desc: 'Applying now invites a rejection. Rewrite following the list below in order.' }
      ],
      items: {
        content: { label: 'Body length', tip: 'The body is {n} characters (spaces excluded). Reach 2,400 with cases, numbers and a table.' },
        headings: { label: 'Subheads (H2/H3)', tip: 'Only {n} subhead. Use three or more, and make the subheads alone tell the story.' },
        para: { label: 'Paragraph length', tip: 'Paragraphs average {n} characters. Break under 250 and start a new line every three or four sentences.' },
        list: { label: 'Bulleted list', tip: 'No list found. Pull comparisons and conditions into a list of three lines or more.' },
        numbers: { label: 'Concrete figures', tip: 'Only {n} numbers. Add amounts, rates, periods and counts — eight or more in total.' },
        table: { label: 'Table', tip: 'No table found. A three-row comparison table lifts time on page.' },
        sources: { label: 'Source links', tip: 'No source link. Cite at least one official document or statistics page.' },
        faq: { label: 'FAQ', tip: 'No FAQ block. Add three questions under a "Frequently asked" heading.' },
        images: { label: 'Images', tip: '{n} images. Add at least three photos you took yourself.' },
        captions: { label: 'Image description', tip: 'Images have no description. Add one line of alt text or a caption saying what it shows.' },
        title: { label: 'Title length', tip: 'The title is {n} characters. Aim for 20–45 with the key phrase first.' },
        meta: { label: 'Meta description', tip: 'The meta description is {n} characters. Fill both lines of the search result — 70 to 160.' },
        ai: { label: 'AI stock phrases', tip: '{n} stock phrases appear. Delete them and put what you actually verified.' },
        keyword: { label: 'High-value keywords', tip: '{n} high-value keywords. Add one more question on the same topic that advertisers pay for.' },
        photo: { label: 'Own photography', tip: 'Confirm you have photos you took. Stock images alone are weak in review.' },
        policy: { label: 'Policy pages', tip: 'Have a privacy policy, contact and about page. Reviewers do check them.' },
        domain: { label: 'Domain age · 20 posts', tip: 'Safer to wait 30 days with 20 indexed posts before applying.' }
      },
      aiWords: ['in conclusion', 'furthermore', 'it is worth noting', 'plays a crucial role', 'rapidly changing', 'in today\'s world', 'delve', 'landscape', 'unlock the potential', 'a testament to', 'navigating the', 'seamless', 'cutting-edge', 'game-changer', 'let\'s dive in'],
      kwWords: ['insurance', 'loan', 'mortgage', 'interest rate', 'savings', 'stock', 'real estate', 'tax', 'inheritance', 'lawyer', 'lawsuit', 'hospital', 'dental', 'diet', 'supplement', 'car rental', 'moving', 'pension', 'grant', 'refund'],
      sampleTitle: 'How to sell a used laptop without losing money',
      sampleMeta: 'What to check, what it sells for and how to photograph a used laptop.',
      sampleBody: 'In conclusion, describing the condition accurately matters most. Battery cycles and screen burn-in move the price more than anything else, so check them first.\n\n## Before you sell\nPast 400 battery cycles the price drops about 15%. Screen burn-in shows after 30 seconds of a white screen. Write both down before you talk to a buyer.\n\n## What models sell for\n| Model | 2023 model | 2024 model |\n| --- | --- | --- |\n| Brand A 14-inch | KRW 680,000 | KRW 520,000 |\n| Brand B 15-inch | KRW 740,000 | KRW 580,000 |\n\n## Photos and description\n![Screen burn-in check](photo1.jpg) A clean white screen with no ghosting.\n![Battery cycle count](photo2.jpg) The screen showing 428 cycles.\n\nThree rules when you post it.\n- Shoot the screen, the keyboard and the bottom separately.\n- Put the charger and box in one frame.\n- Put the cycle count in the first paragraph.\n\nThere are various ways to do it, but six photos plus the cycle count doubled enquiries.'
    },
    zh: {
      locale: 'zh-CN', won: '韩元', cur: '₩', usd: '$',
      dash: '—',
      goalCustom: '自定目标',
      goals: ['月 100 万韩元', '月 300 万韩元', '月 500 万韩元'],
      progress: '达成 {p}%',
      progressOver: '已超目标',
      needNote: '假设点击率与单次点击收入保持不变。',
      cCommentTitle: '当前输入读数',
      cOk: '按当前条件已超过{goal}。下一步是把写作转向单价更高的主题。',
      cLowPv: '页面浏览量为 {pv} 次。这个量级先拼篇数：每周两篇搜索型文章，三个月后流量有望翻倍。',
      cLowCtr: '点击率 {ctr}% 偏低。先看广告位置：正文中段和首屏下方最容易被点击。',
      cLowCpc: '单次点击收入 {cpc} 韩元偏低。把金融、保险、法律问题写进同一主题，比单纯增加流量更快。',
      cHighCtr: '点击率 {ctr}% 偏高。可能是广告位过多，提高之前先看停留时间。',
      cGap: '要达到{goal}，流量约为现在的 {k} 倍，即每天 {pv} 次页面浏览。',
      ruler: '{n} 字',
      gEmpty: '粘贴标题和正文，点击诊断即可得到分数。',
      gNoBody: '正文为空，请先粘贴需要诊断的文章。',
      gSummary: '共 {ok} 项满分，{no} 项仍不足。',
      gKicker: '诊断结果',
      gTableTitle: '各项得分',
      gNeedFix: '优先修改',
      gOkHead: '已达满分的项目',
      gAllOk: '各项均满分。按这个结构写满 20 篇后再申请。',
      gTableHead: ['项目', '分值', '得分'],
      gCol: '项目',
      grade: [
        { min: 85, name: '通过可能性高', desc: '结构与依据齐备。按这个结构累积 20 篇后再申请。' },
        { min: 70, name: '只差一两项', desc: '整体框架可以过关，补齐下面两三处即可。' },
        { min: 50, name: '需要补强', desc: '仍有会被审核挑出的项目，先从字数、表格和数字补起。' },
        { min: 0, name: '时机尚早', desc: '现在提交很可能被拒。按下面清单顺序重写一遍。' }
      ],
      items: {
        content: { label: '正文字数', tip: '正文 {n} 字（不含空格）。请用案例、数字和表格补到 2400 字。' },
        headings: { label: '小标题(H2/H3)', tip: '只有 {n} 个小标题。请分到 3 个以上，只看小标题也能读懂脉络。' },
        para: { label: '段落长度', tip: '段落平均 {n} 字。请拆到 250 字以下，每三四句换行。' },
        list: { label: '列表', tip: '没有列表。对比和条件请做成三行以上的列表。' },
        numbers: { label: '具体数字', tip: '只有 {n} 个数字。请补充金额、比例、期间、件数，共 8 个以上。' },
        table: { label: '表格', tip: '没有表格。把条件对比做成三行以上的表格能提高停留时间。' },
        sources: { label: '来源链接', tip: '没有来源链接。请至少引用一份官方文件或统计原文。' },
        faq: { label: '常见问题', tip: '没有常见问题区。请在“常见问题”下补三个问答。' },
        images: { label: '图片', tip: '图片 {n} 张。请加入自己拍摄的三张以上照片。' },
        captions: { label: '图片说明', tip: '图片没有说明。请用替代文字或图注写一句拍的是什么。' },
        title: { label: '标题长度', tip: '标题 {n} 字。建议 20~45 字，并把关键词放前面。' },
        meta: { label: '描述(meta)', tip: '描述 {n} 字。请写到 70~160 字，填满搜索结果的两行。' },
        ai: { label: 'AI 套话', tip: '出现 {n} 种套话。请删掉，换成亲自确认的事实。' },
        keyword: { label: '高单价关键词', tip: '高单价关键词 {n} 个。请再加一个与主题相关、广告主愿意出价的提问。' },
        photo: { label: '自己拍摄的照片', tip: '确认有自己拍的照片。只有图库图片在审核中很弱。' },
        policy: { label: '政策页面三项', tip: '请准备隐私政策、联系我们、关于页面，审核时会实际查看。' },
        domain: { label: '域名 30 天·20 篇', tip: '域名开通满 30 天、收录 20 篇后再申请更稳妥。' }
      },
      aiWords: ['综上所述', '总而言之', '值得注意的是', '发挥着关键作用', '快速变化的', '当今', '深入探讨', '潜力', '至关重要', '由此可见', '首先', '其次', '最后', '让我们', '不难发现'],
      kwWords: ['保险', '贷款', '利率', '储蓄', '股票', '房产', '房贷', '税', '继承', '律师', '诉讼', '医院', '种植牙', '减肥', '保健品', '租车', '搬家', '养老金', '补贴', '退税'],
      sampleTitle: '卖二手笔记本不吃亏的方法',
      sampleMeta: '整理卖二手笔记本时要确认的项目、行情表与拍照方法。',
      sampleBody: '综上所述，把成色写准确最重要。电池循环次数与屏幕残影对价格影响最大，先确认这两项。\n\n## 出售前确认\n循环次数超过400次，价格约下降15%。残留影像在白屏亮30秒后就能看见。先把这两项写下来，谈价时不会被动。\n\n## 各机型行情\n| 机型 | 2023款 | 2024款 |\n| --- | --- | --- |\n| A 社 14 英寸 | 68万韩元 | 52万韩元 |\n| B 社 15 英寸 | 74万韩元 | 58万韩元 |\n\n## 照片与说明\n![屏幕残影确认照片](photo1.jpg) 白屏下没有残影。\n![电池循环次数画面](photo2.jpg) 屏幕显示428次。\n\n上架时只要守三条。\n- 屏幕、键盘、底壳各拍一张。\n- 充电器与包装盒放在一张里。\n- 把循环次数写进第一段。\n\n方法有很多，但六张照片加循环次数，咨询量会翻倍。'
    },
    ja: {
      locale: 'ja-JP', won: 'ウォン', cur: '₩', usd: '$',
      dash: '—',
      goalCustom: '任意の目標',
      goals: ['月 100万ウォン', '月 300万ウォン', '月 500万ウォン'],
      progress: '達成 {p}%',
      progressOver: '目標超過',
      needNote: 'CTRとCPCが今のまま続くと仮定した値です。',
      cCommentTitle: 'いまの入力値の診断',
      cOk: 'この条件なら{goal}を超えます。次は単価の高いテーマへ記事を移す番です。',
      cLowPv: 'ページビューが {pv} 回です。この規模では単価より本数が先です。検索流入の記事を週2本積むと3か月で倍が狙えます。',
      cLowCtr: 'CTR {ctr}% は低めです。まず広告の位置を確認してください。本文中盤とファーストビュー直下が最も押されます。',
      cLowCpc: 'CPC {cpc} ウォンは低めです。金融・保険・法律のキーワードを同じテーマに足すほうが、訪問者を増やすより速いです。',
      cHighCtr: 'CTR {ctr}% は高めです。広告過多の可能性があるので、滞在時間が落ちていないかも見てください。',
      cGap: '{goal}には今の約 {k} 倍の訪問者、1日 {pv} ページビューが必要です。',
      ruler: '{n} 文字',
      gEmpty: 'タイトルと本文を貼り付けて「診断する」を押すと点数が出ます。',
      gNoBody: '本文が空です。診断する記事を貼り付けてください。',
      gSummary: '{ok}項目が満点で、{no}項目が不足しています。',
      gKicker: '診断結果',
      gTableTitle: '項目別の得点',
      gNeedFix: '先に直す項目',
      gOkHead: '満点の項目',
      gAllOk: '全項目が満点です。この形で20本積んでから申請してください。',
      gTableHead: ['項目', '配点', '得点'],
      gCol: '項目',
      grade: [
        { min: 85, name: '承認の可能性が高い', desc: '構成と根拠がそろっています。この形で20本積んでから申請してください。' },
        { min: 70, name: 'あと一、二項目', desc: '枠組みは通ります。下の2〜3項目を埋めれば十分です。' },
        { min: 50, name: '補強が必要', desc: '審査で指摘される項目が残っています。文字数と表・数字から埋めてください。' },
        { min: 0, name: 'まだ早い', desc: '今出すと否認の可能性が高いです。下の順に書き直してください。' }
      ],
      items: {
        content: { label: '本文の文字数', tip: '本文は {n} 文字（空白除く）です。事例・数値・表で2,400文字まで増やしてください。' },
        headings: { label: '小見出し(H2/H3)', tip: '小見出しが {n} 個だけです。3個以上に分け、小見出しだけで流れが分かるようにしてください。' },
        para: { label: '段落の長さ', tip: '1段落が平均 {n} 文字です。250文字以下に切り、3〜4文ごとに改行してください。' },
        list: { label: '箇条書き', tip: '箇条書きがありません。比較や条件は3行以上のリストにしてください。' },
        numbers: { label: '具体的な数値', tip: '数字が {n} 個だけです。金額・比率・期間・件数を8個以上入れてください。' },
        table: { label: '表', tip: '表がありません。条件別の比較を3行以上の表にすると滞在時間が上がります。' },
        sources: { label: '出典リンク', tip: '出典リンクがありません。公式文書か統計の原文を1つ以上貼ってください。' },
        faq: { label: 'FAQ', tip: 'FAQがありません。「よくある質問」の下に3問入れてください。' },
        images: { label: '画像', tip: '画像が {n} 枚です。自分で撮った写真を3枚以上入れてください。' },
        captions: { label: '画像の説明', tip: '画像に説明がありません。何を撮ったかを alt かキャプションで1行書いてください。' },
        title: { label: 'タイトルの長さ', tip: 'タイトルが {n} 文字です。20〜45文字で主要語を前に置いてください。' },
        meta: { label: 'メタディスクリプション', tip: 'メタ説明が {n} 文字です。70〜160文字で検索結果の2行を埋めてください。' },
        ai: { label: 'AIの定型句', tip: '定型句が {n} 種出ています。消して、実際に確認した事実に置き換えてください。' },
        keyword: { label: '高単価キーワード', tip: '高単価キーワードが {n} 個です。テーマに合う単価の高い問いをもう1つ足してください。' },
        photo: { label: '自分で撮った写真', tip: '自分で撮った写真があるか確認してください。ストック画像だけでは審査で弱いです。' },
        policy: { label: 'ポリシーページ3種', tip: 'プライバシーポリシー・お問い合わせ・運営者情報を用意してください。審査で実際に見られます。' },
        domain: { label: 'ドメイン30日・20本', tip: 'ドメイン開設30日と20本の索引を満たしてから申請するほうが安全です。' }
      },
      aiWords: ['結論として', 'まとめると', '注目に値する', '重要な役割', '急速に変化する', '今日', '深掘り', '潜在力', '非常に重要', 'これにより', '見ていきましょう', 'と言えるでしょう', 'まず', '次に', '最後に'],
      kwWords: ['保険', 'ローン', '金利', '預金', '株', '不動産', '住宅ローン', '税金', '相続', '弁護士', '訴訟', '病院', 'インプラント', 'ダイエット', 'サプリ', 'レンタカー', '引越し', '年金', '補助金', '還付'],
      sampleTitle: '中古ノートPCを損せず売る方法',
      sampleMeta: '中古ノートPCを売るときの確認項目・相場表・撮影の仕方をまとめました。',
      sampleBody: '結論として、状態を正確に書くことが最も重要です。バッテリーのサイクル数と画面の残像が価格を最も左右するので、先に確認します。\n\n## 売る前の確認\nサイクル400回を超えると相場は15%ほど下がります。残像は白画面を30秒出せば見えます。この2つを先に書いておくと交渉で不利になりません。\n\n## 型番別の相場\n| 型番 | 2023年モデル | 2024年モデル |\n| --- | --- | --- |\n| A社 14インチ | 68万ウォン | 52万ウォン |\n| B社 15インチ | 74万ウォン | 58万ウォン |\n\n## 写真と説明\n![画面の残像確認](photo1.jpg) 白画面で残像が出ていないことを確認しました。\n![バッテリーのサイクル数](photo2.jpg) 428回と表示された画面です。\n\n出品時に守るのは3つだけです。\n- 画面・キーボード・底面をそれぞれ撮ります。\n- 付属品（充電器・箱）を1枚にまとめます。\n- サイクル数を本文の第1段落に書きます。\n\n方法はいろいろありますが、写真6枚とサイクル数を一緒に載せると問い合わせが2倍になりました。'
    }
  }[CODE];

  /* ---------------------------------------------------------------- 도우미 */
  function $(id) { return document.getElementById(id); }
  function nf(n) {
    if (!isFinite(n)) return T.dash;
    return Math.round(n).toLocaleString(T.locale);
  }
  function money(n) {
    if (!isFinite(n) || n < 0) return T.dash;
    return CODE === 'ko' ? nf(n) + T.won : T.cur + nf(n);
  }
  function usdOf(krw, fx) {
    if (!isFinite(krw) || !fx || fx <= 0) return T.dash;
    var v = krw / fx;
    return T.usd + (v >= 100 ? nf(v) : v.toFixed(2));
  }
  function val(el, def) {
    if (!el) return def;
    var v = parseFloat(String(el.value || '').replace(/[,\s]/g, ''));
    return isFinite(v) ? v : def;
  }
  function txt(s, vars) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return vars && vars[k] !== undefined ? vars[k] : m;
    });
  }
  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  /* ================================================================ 모듈 A */
  var PRESETS = [
    { cpc: 1500, ctr: 1.0 },  // 금융·보험·법률
    { cpc: 1000, ctr: 1.1 },  // 부동산·세금
    { cpc: 700, ctr: 1.2 },   // 건강·의료
    { cpc: 500, ctr: 1.3 },   // IT·테크·AI
    { cpc: 200, ctr: 1.6 }    // 일상·잡블로그
  ];
  var MONTH_DAYS = 30, YEAR_DAYS = 365;
  var els = {
    pv: $('as-pv'), ppv: $('as-ppv'), ctr: $('as-ctr'), cpc: $('as-cpc'), fx: $('as-fx'),
    preset: $('as-preset'), target: $('as-target'),
    day: $('as-day'), dayUsd: $('as-day-usd'),
    month: $('as-month'), monthUsd: $('as-month-usd'),
    year: $('as-year'), yearUsd: $('as-year-usd'),
    rpm: $('as-rpm'), rpmUsd: $('as-rpm-usd'),
    goalBody: $('as-goal-body'), comment: $('as-comment')
  };

  function calcRevenue() {
    if (!els.pv) return;
    var pv = Math.max(0, val(els.pv, 0));
    var ppv = Math.max(0.1, val(els.ppv, 1.6));
    var ctr = Math.min(100, Math.max(0, val(els.ctr, 0)));
    var cpc = Math.max(0, val(els.cpc, 0));
    var fx = Math.max(1, val(els.fx, 1343));

    var clicks = pv * ctr / 100;
    var perDay = clicks * cpc;
    var perMonth = perDay * MONTH_DAYS;
    var perYear = perDay * YEAR_DAYS;
    var rpm = pv > 0 ? perDay / pv * 1000 : 0;

    els.day.textContent = money(perDay);
    els.dayUsd.textContent = usdOf(perDay, fx);
    els.month.textContent = money(perMonth);
    els.monthUsd.textContent = usdOf(perMonth, fx);
    els.year.textContent = money(perYear);
    els.yearUsd.textContent = usdOf(perYear, fx);
    els.rpm.textContent = money(rpm);
    els.rpmUsd.textContent = usdOf(rpm, fx);

    /* 목표 역산표 */
    var targets = T.goals.slice();
    var rows = [];
    var perPvRevenue = (ctr / 100) * cpc;   // 페이지뷰 1회당 수익
    function goalRow(label, amount, isCustom) {
      var needMonthPv = perPvRevenue > 0 ? amount / perPvRevenue : Infinity;
      var needDayPv = needMonthPv / MONTH_DAYS;
      var needVisitors = needDayPv / ppv;
      var p = amount > 0 ? perMonth / amount * 100 : 0;
      var barW = Math.max(0, Math.min(100, p));
      var pLabel = p >= 100 ? T.progressOver : txt(T.progress, { p: Math.round(p) });
      return '<tr' + (isCustom ? ' class="is-goal"' : '') + '>' +
        '<td><b>' + esc(label) + '</b></td>' +
        '<td class="num">' + (isFinite(needDayPv) ? nf(needDayPv) : T.dash) + '</td>' +
        '<td class="num">' + (isFinite(needVisitors) ? nf(needVisitors) : T.dash) + '</td>' +
        '<td class="num">' + pLabel + '<span class="bar"><i style="width:' + barW + '%"></i></span></td>' +
        '</tr>';
    }
    targets.forEach(function (g, i) {
      rows.push(goalRow(g, [1000000, 3000000, 5000000][i], false));
    });
    var custom = Math.max(0, val(els.target, 0));
    rows.push(goalRow(T.goalCustom, custom, true));
    els.goalBody.innerHTML = rows.join('');

    /* 진단 문단 */
    var out = [];
    var mainGoal = custom > 0 ? T.goalCustom : T.goals[0];
    if (perPvRevenue > 0 && perMonth >= (custom > 0 ? custom : 1000000)) {
      out.push(txt(T.cOk, { goal: mainGoal }));
    }
    if (pv < 1000) out.push(txt(T.cLowPv, { pv: nf(pv) }));
    if (ctr > 0 && ctr < 1) out.push(txt(T.cLowCtr, { ctr: ctr }));
    else if (ctr >= 3) out.push(txt(T.cHighCtr, { ctr: ctr }));
    if (cpc > 0 && cpc < 300) out.push(txt(T.cLowCpc, { cpc: nf(cpc) }));
    if (perPvRevenue > 0) {
      var goalAmt = custom > 0 ? custom : 1000000;
      var gapMonthPv = goalAmt / perPvRevenue;
      var gapDayPv = gapMonthPv / MONTH_DAYS;
      if (perMonth < goalAmt) {
        var k = goalDayPvRatio(gapDayPv, pv);
        out.push(txt(T.cGap, { goal: custom > 0 ? T.goalCustom : T.goals[0], k: k, pv: nf(gapDayPv) }));
      }
    }
    els.comment.innerHTML = '<p><strong>' + esc(T.cCommentTitle) + '</strong></p>' +
      out.map(function (s) { return '<p>' + esc(s) + '</p>'; }).join('');

    function goalDayPvRatio(need, have) {
      if (!have) return '∞';
      var r = need / have;
      return r >= 10 ? nf(r) : r.toFixed(1).replace(/\.0$/, '');
    }
  }

  if (els.pv) {
    /* 환율 기본값은 시황판의 원·달러 고시를 쓰고, 읽지 못하면 입력된 값을 그대로 둡니다. */
    (function syncFx() {
      if (!window.fetch) return;
      fetch('data/market.json', { cache: 'no-store' })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (m) {
          if (!m || !m.oilFx) return;
          for (var i = 0; i < m.oilFx.length; i++) {
            var row = m.oilFx[i];
            if (row && row.code === 'USD/KRW' && row.price > 0) {
              els.fx.value = Math.round(row.price * 10) / 10;
              els.fx.setAttribute('data-src', row.date || '');
              calcRevenue();
              return;
            }
          }
        })
        .catch(function () { /* 로컬 파일로 열면 실패 — 입력값 유지 */ });
    })();

    ['as-pv', 'as-ppv', 'as-ctr', 'as-cpc', 'as-fx', 'as-target'].forEach(function (id) {
      var el = $(id);
      if (el) el.addEventListener('input', calcRevenue);
    });
    if (els.preset) {
      els.preset.addEventListener('change', function () {
        var i = els.preset.selectedIndex;
        if (i >= 0 && i < PRESETS.length) {
          els.cpc.value = PRESETS[i].cpc;
          els.ctr.value = PRESETS[i].ctr;
          calcRevenue();
        }
      });
    }
    calcRevenue();
  }

  /* ================================================================ 모듈 B */
  var g = {
    title: $('as-g-title'), meta: $('as-g-meta'), body: $('as-g-body'),
    out: $('as-g-result')
  };
  var CHECKS = ['photo', 'policy', 'domain'];

  var AI_RE_WORDS = T.aiWords;
  var KW_WORDS = T.kwWords;

  function paragraphsOf(text) {
    return text.split(/\n\s*\n/).map(function (s) { return s.trim(); }).filter(Boolean);
  }
  function countMatches(text, re) {
    var m = text.match(re);
    return m ? m.length : 0;
  }
  function imageList(text) {
    var out = [];
    var re = /!\[([^\]]*)\]\(([^)\s]+)/g, m;
    while ((m = re.exec(text))) out.push({ alt: m[1] || '', src: m[2] || '' });
    var re2 = /<img\b[^>]*>/gi, m2;
    while ((m2 = re2.exec(text))) {
      var a = /alt\s*=\s*"([^"]*)"/i.exec(m2[0]) || /alt\s*=\s*'([^']*)'/i.exec(m2[0]);
      out.push({ alt: a ? a[1] : '', src: '' });
    }
    return out;
  }
  function scale(value, full) {
    if (full <= 0) return 0;
    return Math.max(0, Math.min(full, Math.round(full * value)));
  }

  function scoreText(title, meta, body, checks) {
    var items = [];
    function add(key, got, max, extra) {
      items.push({ key: key, got: Math.round(got), max: max, vars: extra || {} });
    }

    var chars = body.replace(/\s/g, '').length;
    add('content', scale(chars / 2400, 18), 18, { n: nf(chars) });

    var heads = countMatches(body, /^[ \t]*#{2,3}[ \t]+\S/gm) + countMatches(body, /<h[23][\s>]/gi);
    add('headings', chars < 200 ? 0 : (heads >= 3 ? 10 : heads === 2 ? 7 : heads === 1 ? 4 : 0), 10, { n: nf(heads) });

    var paras = paragraphsOf(body);
    var avg = paras.length ? chars / paras.length : 0;
    var paraScore = 0;
    if (paras.length >= 3 && avg <= 250) paraScore = 5;
    else if (paras.length >= 3 && avg <= 400) paraScore = 3;
    else if (paras.length >= 2) paraScore = 1;
    add('para', paraScore, 5, { n: nf(avg) });

    var lists = countMatches(body, /^[ \t]*[-*][ \t]+\S/gm) + countMatches(body, /<li[\s>]/gi);
    add('list', lists >= 3 ? 4 : lists > 0 ? 2 : 0, 4, { n: nf(lists) });

    var nums = countMatches(body, /\d[\d,]*(?:\.\d+)?/g);
    add('numbers', scale(nums / 8, 8), 8, { n: nf(nums) });

    var tables = countMatches(body, /\|[ \t]*:?-{2,}/g) + countMatches(body, /<table[\s>]/gi);
    add('table', tables > 0 ? 6 : 0, 6, { n: nf(tables) });

    var links = (body + ' ' + meta).match(/https?:\/\/[^\s)<>"']+/g) || [];
    var uniqLinks = {};
    links.forEach(function (u) { uniqLinks[u.replace(/[.,]$/, '')] = 1; });
    var nLinks = Object.keys(uniqLinks).length;
    add('sources', nLinks >= 1 ? 4 : 0, 4, { n: nf(nLinks) });

    var hasFaq = /(FAQ|자주\s*묻는|よくある質問|常见问题|Frequently\s+asked|Q\s*[.:：]\s*|질문\s*[1-3])/i.test(body);
    add('faq', hasFaq ? 4 : 0, 4, {});

    var imgs = imageList(body);
    add('images', imgs.length >= 3 ? 6 : imgs.length === 2 ? 4 : imgs.length === 1 ? 3 : 0, 6, { n: nf(imgs.length) });

    var capt = imgs.filter(function (im) { return (im.alt || '').trim().length >= 8; }).length;
    add('captions', capt >= 1 ? 4 : 0, 4, { n: nf(capt) });

    var tLen = Array.from(title.trim()).length;
    var titleScore = 0;
    if (tLen >= 20 && tLen <= 45) titleScore = 4;
    else if (tLen >= 12 && tLen <= 60) titleScore = 2;
    else if (tLen > 0) titleScore = 1;
    add('title', titleScore, 4, { n: nf(tLen) });

    var mLen = Array.from(meta.trim()).length;
    var metaScore = 0;
    if (mLen >= 70 && mLen <= 160) metaScore = 5;
    else if (mLen >= 40 && mLen <= 200) metaScore = 3;
    else if (mLen > 0) metaScore = 1;
    add('meta', metaScore, 5, { n: nf(mLen) });

    var all = title + '\n' + meta + '\n' + body;
    var hitAI = AI_RE_WORDS.filter(function (w) { return all.toLowerCase().indexOf(w.toLowerCase()) >= 0; });
    var aiScore = hitAI.length === 0 ? 6 : hitAI.length <= 1 ? 6 : hitAI.length <= 3 ? 4 : hitAI.length <= 6 ? 2 : 0;
    add('ai', aiScore, 6, { n: nf(hitAI.length) });

    var hitKW = KW_WORDS.filter(function (w) { return all.toLowerCase().indexOf(w.toLowerCase()) >= 0; });
    add('keyword', hitKW.length >= 2 ? 4 : hitKW.length === 1 ? 2 : 0, 4, { n: nf(hitKW.length) });

    CHECKS.forEach(function (key) {
      add(key, checks[key] ? 4 : 0, 4, {});
    });

    var score = items.reduce(function (a, b) { return a + b.got; }, 0);
    return { items: items, score: Math.max(0, Math.min(100, score)), chars: chars, hitAI: hitAI, hitKW: hitKW, nLinks: nLinks };
  }

  function gradeOf(score) {
    for (var i = 0; i < T.grade.length; i++) if (score >= T.grade[i].min) return T.grade[i];
    return T.grade[T.grade.length - 1];
  }

  function renderResult(r) {
    var grade = gradeOf(r.score);
    var ok = r.items.filter(function (it) { return it.got >= it.max; });
    var no = r.items.filter(function (it) { return it.got < it.max; });
    no.sort(function (a, b) { return (b.max - b.got) - (a.max - a.got); });

    var C = 2 * Math.PI * 52;
    var off = C * (1 - r.score / 100);

    var html = '';
    html += '<div class="as-score">' +
      '<div class="as-ring" role="img" aria-label="' + r.score + ' / 100">' +
      '<svg viewBox="0 0 118 118" aria-hidden="true">' +
      '<circle cx="59" cy="59" r="52" fill="none" stroke="#e5e7eb" stroke-width="9"></circle>' +
      '<circle cx="59" cy="59" r="52" fill="none" stroke="' + (r.score >= 70 ? '#1f6b3b' : r.score >= 50 ? '#b3261e' : '#872798') + '" stroke-width="9" stroke-linecap="butt" stroke-dasharray="' + C.toFixed(1) + '" stroke-dashoffset="' + off.toFixed(1) + '"></circle>' +
      '</svg><span class="val">' + r.score + '<i>/100</i></span></div>' +
      '<div class="as-grade"><span class="g">' + esc(T.gKicker) + '</span>' +
      '<h3>' + esc(grade.name) + '</h3><p>' + esc(grade.desc) + '</p>' +
      '<p>' + esc(txt(T.gSummary, { ok: ok.length, no: no.length })) + '</p></div>' +
      '</div>';

    html += '<div class="as-body">';
    if (no.length) {
      html += '<h4 class="ad-sub">' + esc(T.gNeedFix) + '<span>' + esc(no.length) + '</span></h4><ul class="as-list">';
      no.slice(0, 6).forEach(function (it) {
        var meta = T.items[it.key];
        html += '<li class="no"><b>' + esc(meta.label) + '</b> <em>' + it.got + '/' + it.max + '</em><br>' +
          esc(txt(meta.tip, it.vars)) + '</li>';
      });
      html += '</ul>';
    } else {
      html += '<p class="ad-note">' + esc(T.gAllOk) + '</p>';
    }

    html += '<h4 class="ad-sub">' + esc(T.gTableTitle) + '<span>' + r.score + ' / 100</span></h4>';
    html += '<div class="ad-table-wrap"><table class="ad-table"><thead><tr>' +
      T.gTableHead.map(function (h) { return '<th>' + esc(h) + '</th>'; }).join('') +
      '</tr></thead><tbody>';
    r.items.forEach(function (it) {
      var meta = T.items[it.key];
      html += '<tr><td>' + esc(meta.label) + '</td><td class="num">' + it.max + '</td><td class="num"><b>' +
        it.got + '</b></td></tr>';
    });
    html += '</tbody></table></div>';

    if (ok.length) {
      html += '<h4 class="ad-sub">' + esc(T.gOkHead) + '<span>' + ok.length + ' / ' + r.items.length + '</span></h4>';
      html += '<ul class="as-list">';
      ok.forEach(function (it) {
        html += '<li class="ok">' + esc(T.items[it.key].label) + ' <em>' + it.got + '/' + it.max + '</em></li>';
      });
      html += '</ul>';
    }
    html += '</div>';

    g.out.innerHTML = html;
    g.out.classList.add('is-on');
  }

  function runGrade(force) {
    if (!g.out) return;
    var title = g.title ? g.title.value.trim() : '';
    var meta = g.meta ? g.meta.value.trim() : '';
    var body = g.body ? g.body.value : '';
    var checks = {};
    CHECKS.forEach(function (k) { var el = $('as-c-' + k); checks[k] = !!(el && el.checked); });

    if (!title && !body && !force) {
      g.out.classList.remove('is-on');
      return;
    }
    if (!body.trim()) {
      g.out.classList.add('is-on');
      g.out.innerHTML = '<div class="as-body"><p class="as-empty">' + esc(T.gNoBody) + '</p></div>';
      return;
    }
    renderResult(scoreText(title, meta, body, checks));
  }

  if (g.out) {
    var run = $('as-g-run'), reset = $('as-g-reset'), sample = $('as-g-sample');
    if (run) run.addEventListener('click', function () { runGrade(true); });
    if (reset) reset.addEventListener('click', function () {
      if (g.title) g.title.value = '';
      if (g.meta) g.meta.value = '';
      if (g.body) g.body.value = '';
      CHECKS.forEach(function (k) { var el = $('as-c-' + k); if (el) el.checked = false; });
      g.out.classList.remove('is-on');
      g.out.innerHTML = '';
      if (g.title) g.title.focus();
    });
    if (sample) sample.addEventListener('click', function () {
      if (g.title) g.title.value = T.sampleTitle;
      if (g.meta) g.meta.value = T.sampleMeta;
      if (g.body) g.body.value = T.sampleBody;
      CHECKS.forEach(function (k) { var el = $('as-c-' + k); if (el) el.checked = false; });
      runGrade(true);
    });
    /* 붙여넣은 뒤 결과가 이미 떠 있으면 다시 계산합니다(즉시 피드백). */
    var timer = null;
    [g.title, g.meta, g.body].forEach(function (el) {
      if (!el) return;
      el.addEventListener('input', function () {
        if (!g.out.classList.contains('is-on')) return;
        clearTimeout(timer);
        timer = setTimeout(function () { runGrade(false); }, 400);
      });
    });
    CHECKS.forEach(function (k) {
      var el = $('as-c-' + k);
      if (el) el.addEventListener('change', function () { if (g.out.classList.contains('is-on')) runGrade(false); });
    });
  }
})();
