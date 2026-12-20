/* =========================================================
   INSIGHT BRIEF — ITLG 가짜 토큰 판별기·보유 수량 시나리오 (itlg)
   · 01 판별기: Base 0x36b6…5208 / Solana DK8Q…pump / Solana 5j4A…pump 사칭 의심 주소와
               ITLG 티커, 공식 포털 itlg.interlinklabs.ai 를 브라우저 안에서만 대조합니다.
   · 04 계산기: 보유 수량 × 사용자가 직접 입력한 가정 단가(USD) × 가정 환율(원/달러)의
               산술 참고치만 계산합니다. 공식 가격·상장가·예측이 아닙니다.
   · 05 체크리스트: P2P 사기·특금법 주의 5단계 확인 상태를 셉니다.
   · 서버로 아무것도 보내지 않습니다. 상장가/날짜를 추정하지 않습니다.
   기준일 2026-12-20.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').toLowerCase();
  if (CODE.indexOf('zh') === 0) CODE = 'zh';
  else CODE = CODE.slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  var ADDR = {
    base: '0x36b60f9E95Eb59FAfBdA4DDD805BeF65Bb1d5208',
    solDk: 'DK8QXwcQkPnc4RrkkYKdY6JBcjS5mhmYHrC9tSE6pump',
    sol5j: '5j4A64gJPpVACBCapVbNX75eXeR5dcRomEtJGZDzpump'
  };

  var T = {
    ko: {
      res: {
        empty: {
          tag: '대기', cls: 'is-empty',
          title: '주소나 티커를 입력하거나 위 예시를 누르세요',
          html: '<p>입력한 값은 이 브라우저 안에서만 대조하며 서버로 보내지 않습니다. Base·Solana 사칭 의심 주소 3종과 티커, 공식 포털을 바로 판별합니다.</p>'
        },
        fake_base: {
          tag: '사칭 의심 · 공식 아님', cls: 'is-fake',
          title: 'Base 「InterLink Network (ITLG)」 — 인터링크 공식 토큰이 아닙니다',
          html: '<span class="addr">Base · 0x36b60f9E95Eb59FAfBdA4DDD805BeF65Bb1d5208</span>' +
            '<ul>' +
            '<li><b>공식 연결 없음</b> — Base 체인에 배포된 ‘InterLink Network (ITLG)’는 인터링크 프로젝트와 연결이 확인되지 않은 미검증(lookalike) 토큰으로 분류됩니다(2026-12-16 보도).</li>' +
            '<li><b>구조</b> — 총공급 10억 개, 보유 지갑 35개·상위 10개 지갑이 공급의 100%(GoPlus 토큰 보안 스캔). 유동성은 극히 낮습니다.</li>' +
            '<li><b>가격 페이지 주의</b> — Coinbase·Birdeye 같은 DEX 집계 페이지에 자동으로 표시되는 가격은 이 별개 토큰의 값이며 공식 ITLG의 상장 가격이 아닙니다.</li>' +
            '<li><b>하지 말 것</b> — 구매·전송·지갑 승인(approve). 공식 자산은 앱·ITLX 지갑·공식 클레임 포털(itlg.interlinklabs.ai)에서만 확인하세요.</li>' +
            '</ul>'
        },
        fake_sol_dk: {
          tag: '사칭 의심 · 공식 아님', cls: 'is-fake',
          title: 'Solana 「Intelink Network (ITLG)」 — 인터링크 공식 토큰이 아닙니다',
          html: '<span class="addr">Solana · DK8QXwcQkPnc4RrkkYKdY6JBcjS5mhmYHrC9tSE6pump</span>' +
            '<ul>' +
            '<li><b>공식 연결 없음</b> — pump.fun에서 2025-08-01 생성된 별개 토큰입니다. 이름 ‘Intelink’(t 없음)도 ‘InterLink’와 다릅니다.</li>' +
            '<li><b>위험 신호</b> — Solflare 위험 스캐너: 위험(Danger) 등급 · 미검증(Unverified) · 창작자의 러그 이력 · 메타데이터 변경 가능 · 유동성 낮음.</li>' +
            '<li><b>가격 페이지 주의</b> — 2026-12-15 Coinbase India 페이지에 ₹0.0006796로 표시됐지만, 공식 ITLG 가격이 아니라 이 토큰의 DEX 시세입니다.</li>' +
            '<li><b>하지 말 것</b> — 구매·전송·지갑 승인. 티커가 같아도 컨트랙트 주소가 다르면 다른 자산입니다.</li>' +
            '</ul>'
        },
        fake_sol_5j: {
          tag: '사칭 의심 · 공식 아님', cls: 'is-fake',
          title: 'Solana 「İNTERLİNK GENESİS (İTLG)」 — 인터링크 공식 토큰이 아닙니다',
          html: '<span class="addr">Solana · 5j4A64gJPpVACBCapVbNX75eXeR5dcRomEtJGZDzpump</span>' +
            '<ul>' +
            '<li><b>공식 연결 없음</b> — 점이 붙은 터키어 대문자(İ)로 ‘INTERLINK GENESIS’를 흉내 낸 이름·티커(İTLG)입니다.</li>' +
            '<li><b>구조</b> — 총공급 10억 개. 2026-12-15 Coinbase India 페이지에 ₹0.0001887로 표시됐지만 공식과의 연결은 확인되지 않았습니다.</li>' +
            '<li><b>하지 말 것</b> — 구매·전송·지갑 승인. 공식 ITLG는 이 체인에 배포된 적이 없습니다.</li>' +
            '</ul>'
        },
        official: {
          tag: '공식 포털', cls: 'is-official',
          title: 'itlg.interlinklabs.ai — 인터링크 공식 ITLG 클레임 포털',
          html: '<span class="addr">https://itlg.interlinklabs.ai/</span>' +
            '<ul>' +
            '<li>KYC를 통과한 자격 이용자가 <b>릴리스(차수)마다</b> 전송 가능한 ITLG를 클레임하는 공식 포털입니다.</li>' +
            '<li>공식 사이트 <b>interlinklabs.ai</b>와 공식 채널 공지에서 이 주소만 안내합니다. 공식 ITLG는 Base·Solana 같은 외부 체인에 공개된 컨트랙트 주소가 없습니다.</li>' +
            '<li>인터링크는 개인키·복구 문구를 절대 요구하지 않습니다.</li>' +
            '</ul>'
        },
        ticker: {
          tag: '티커만으로는 구분 불가', cls: 'is-warn',
          title: '‘ITLG’ 티커만으로는 진짜를 구분할 수 없습니다',
          html: '<ul>' +
            '<li>어느 체인에서든 누구나 같은 이름·티커의 토큰을 배포할 수 있습니다. <b>2026-12-20 기준 인터링크의 공식 거래소 상장·가격은 없습니다.</b></li>' +
            '<li>‘ITLG’ 가격이 보이는 거래소·DEX 페이지는 대부분 사칭 토큰의 시세입니다. 공식 ITLG는 앱의 <b>Mined ITLG</b>, 온체인 <b>oITLG</b>, 검증된 <b>vITLG</b> 세 가지 상태로만 존재합니다.</li>' +
            '<li>거래 상대가 보여 준 티커·가격 페이지가 아니라 <b>컨트랙트(민트) 주소 전체</b>를 확인하고, 확인 창구는 공식 클레임 포털 <b>itlg.interlinklabs.ai</b>와 공식 앱을 쓰세요.</li>' +
            '</ul>'
        },
        unknown_addr: {
          tag: '목록에 없는 주소', cls: 'is-warn',
          title: '목록에 없는 주소 — 공식 ITLG가 아닙니다',
          html: '<span class="addr">{addr}</span>' +
            '<ul>' +
            '<li>입력한 주소는 사칭 의심 토큰 3종 목록에 없습니다.</li>' +
            '<li>그러나 <b>공식 ITLG는 외부 체인에 배포되지 않았으므로</b>, 목록에 없는 주소도 공식 자산으로 보면 안 됩니다.</li>' +
            '<li>공식 ITLG는 인터링크 앱·ITLX 지갑·공식 클레임 포털(itlg.interlinklabs.ai) 밖에서 발행되지 않았습니다. 구매·전송·지갑 승인 전에 공식 채널에서 확인하세요.</li>' +
            '</ul>'
        },
        unknown_text: {
          tag: '일치 없음', cls: 'is-warn',
          title: '일치하는 주소나 티커가 없습니다',
          html: '<p>입력값: <b>{q}</b></p>' +
            '<ul>' +
            '<li>확인 가능한 예시: Base <b>0x36b6…5208</b>, Solana <b>DK8Q…pump</b>, Solana <b>5j4A…pump</b>(모두 사칭 의심), 티커 <b>ITLG</b>, 공식 포털 <b>itlg.interlinklabs.ai</b>.</li>' +
            '<li>공식 ITLG가 아닌 모든 주소는 사칭으로 간주하세요.</li>' +
            '</ul>'
        }
      },
      calc: {
        none: '—',
        empty: '보유 수량과 가정 단가를 입력하면 계산됩니다.',
        subNone: '가정 단가 입력 전',
        subFmt: '× {p} USD × {fx}'
      },
      ck0: '아직 확인한 항목이 없습니다. 다섯 항목을 하나씩 점검하세요.',
      ckPre: '{n} / 5 확인 — 남은 항목 {left}개를 점검하세요.',
      ckAll: '5개 항목을 모두 확인했습니다. 그래도 공식 채널 공지와 공식 클레임 포털(itlg.interlinklabs.ai)을 먼저 확인하세요.'
    },

    en: {
      res: {
        empty: {
          tag: 'Standby', cls: 'is-empty',
          title: 'Paste an address or ticker, or press an example above',
          html: '<p>What you type is compared only inside this browser and is never sent to a server. It instantly checks the three suspected lookalike addresses on Base and Solana, the ITLG ticker and the official portal.</p>'
        },
        fake_base: {
          tag: 'Suspect lookalike · not official', cls: 'is-fake',
          title: 'Base “InterLink Network (ITLG)” — not an official InterLink token',
          html: '<span class="addr">Base · 0x36b60f9E95Eb59FAfBdA4DDD805BeF65Bb1d5208</span>' +
            '<ul>' +
            '<li><b>No verified link</b> — “InterLink Network (ITLG)” on Base is classed as an unverified lookalike token with no confirmed connection to the InterLink project (report of 2026-12-16).</li>' +
            '<li><b>Structure</b> — 1 billion total supply, 35 holding wallets and the top 10 wallets hold 100% of supply (GoPlus token security scan). Liquidity is extremely thin.</li>' +
            '<li><b>Beware of price pages</b> — the price shown automatically on DEX aggregators such as Coinbase or Birdeye belongs to this separate token and is not an official ITLG listing price.</li>' +
            '<li><b>Do not</b> — buy, send or approve it in your wallet. Check official assets only in the app, the ITLX wallet and the official claim portal (itlg.interlinklabs.ai).</li>' +
            '</ul>'
        },
        fake_sol_dk: {
          tag: 'Suspect lookalike · not official', cls: 'is-fake',
          title: 'Solana “Intelink Network (ITLG)” — not an official InterLink token',
          html: '<span class="addr">Solana · DK8QXwcQkPnc4RrkkYKdY6JBcjS5mhmYHrC9tSE6pump</span>' +
            '<ul>' +
            '<li><b>No verified link</b> — a separate token created on pump.fun on 2025-08-01. Even the name “Intelink” (no r) differs from “InterLink”.</li>' +
            '<li><b>Red flags</b> — Solflare risk scanner: Danger rating · Unverified · creator has a history of rugging tokens · metadata is mutable · low liquidity.</li>' +
            '<li><b>Beware of price pages</b> — Coinbase India showed ₹0.0006796 on 2026-12-15, but that is this token’s DEX quote, not the price of official ITLG.</li>' +
            '<li><b>Do not</b> — buy, send or approve it. The same ticker with a different contract address is a different asset.</li>' +
            '</ul>'
        },
        fake_sol_5j: {
          tag: 'Suspect lookalike · not official', cls: 'is-fake',
          title: 'Solana “İNTERLİNK GENESİS (İTLG)” — not an official InterLink token',
          html: '<span class="addr">Solana · 5j4A64gJPpVACBCapVbNX75eXeR5dcRomEtJGZDzpump</span>' +
            '<ul>' +
            '<li><b>No verified link</b> — a name and ticker (İTLG) that imitates “INTERLINK GENESIS” with dotted Turkish capital İ letters.</li>' +
            '<li><b>Structure</b> — 1 billion total supply. Coinbase India showed ₹0.0001887 on 2026-12-15, but no connection to the official project has been verified.</li>' +
            '<li><b>Do not</b> — buy, send or approve it. Official ITLG has never been issued on this chain.</li>' +
            '</ul>'
        },
        official: {
          tag: 'Official portal', cls: 'is-official',
          title: 'itlg.interlinklabs.ai — the official InterLink ITLG claim portal',
          html: '<span class="addr">https://itlg.interlinklabs.ai/</span>' +
            '<ul>' +
            '<li>Eligible users who passed KYC claim their transferable ITLG <b>at each release</b> on this official portal.</li>' +
            '<li>This is the only address named by the official site <b>interlinklabs.ai</b> and official channels. Official ITLG has no published contract address on outer chains such as Base or Solana.</li>' +
            '<li>InterLink never asks for your private key or recovery phrase.</li>' +
            '</ul>'
        },
        ticker: {
          tag: 'Ticker alone cannot tell', cls: 'is-warn',
          title: 'The “ITLG” ticker alone cannot prove anything is genuine',
          html: '<ul>' +
            '<li>Anyone can deploy a token with the same name and ticker on any chain. <b>As of 2026-12-20 InterLink has announced no official exchange listing or price.</b></li>' +
            '<li>Most exchange or DEX pages showing an “ITLG” price are quoting lookalike tokens. Official ITLG exists only in three states: <b>Mined ITLG</b> in the app, on-chain <b>oITLG</b> and verified <b>vITLG</b>.</li>' +
            '<li>Check the <b>full contract (mint) address</b>, not the ticker or price page a counterparty shows you, and verify it through the official portal <b>itlg.interlinklabs.ai</b> and the official app.</li>' +
            '</ul>'
        },
        unknown_addr: {
          tag: 'Address not on the list', cls: 'is-warn',
          title: 'Address not on the list — not official ITLG',
          html: '<span class="addr">{addr}</span>' +
            '<ul>' +
            '<li>This address is not among the three suspected lookalike tokens.</li>' +
            '<li>But <b>official ITLG has not been deployed on outer chains</b>, so an address missing from the list must not be treated as an official asset either.</li>' +
            '<li>Official ITLG has never been issued outside the InterLink app, the ITLX wallet and the official claim portal (itlg.interlinklabs.ai). Confirm with official channels before buying, sending or approving it.</li>' +
            '</ul>'
        },
        unknown_text: {
          tag: 'No match', cls: 'is-warn',
          title: 'No matching address or ticker',
          html: '<p>Your input: <b>{q}</b></p>' +
            '<ul>' +
            '<li>Examples you can check: Base <b>0x36b6…5208</b>, Solana <b>DK8Q…pump</b>, Solana <b>5j4A…pump</b> (all suspected lookalikes), ticker <b>ITLG</b>, official portal <b>itlg.interlinklabs.ai</b>.</li>' +
            '<li>Treat any address that is not official ITLG as an impersonation.</li>' +
            '</ul>'
        }
      },
      calc: {
        none: '—',
        empty: 'Enter your holding and an assumed price to calculate.',
        subNone: 'No assumed price yet',
        subFmt: '× ${p} × {fx}'
      },
      ck0: 'No item checked yet. Go through the five items one by one.',
      ckPre: '{n} / 5 checked — {left} item(s) left to check.',
      ckAll: 'All five items checked. Still confirm the official channel notices and the official claim portal (itlg.interlinklabs.ai) first.'
    },

    zh: {
      res: {
        empty: {
          tag: '待机', cls: 'is-empty',
          title: '输入地址或代币代码，或点击上方示例',
          html: '<p>输入的值只在本浏览器内比对，不会发送到服务器。可即时判定 Base、Solana 上 3 个疑似仿冒地址、ITLG 代币代码和官方门户。</p>'
        },
        fake_base: {
          tag: '疑似仿冒 · 非官方', cls: 'is-fake',
          title: 'Base「InterLink Network (ITLG)」——不是 InterLink 官方代币',
          html: '<span class="addr">Base · 0x36b60f9E95Eb59FAfBdA4DDD805BeF65Bb1d5208</span>' +
            '<ul>' +
            '<li><b>无官方关联</b>——部署在 Base 链上的“InterLink Network (ITLG)”被归为与 InterLink 项目无可证实关联的未验证仿冒（lookalike）代币（2026-12-16 报道）。</li>' +
            '<li><b>结构</b>——总供应量 10 亿枚，持有钱包 35 个、前 10 个钱包占供应量 100%（GoPlus 代币安全扫描）。流动性极低。</li>' +
            '<li><b>注意价格页面</b>——Coinbase、Birdeye 等 DEX 聚合页面自动显示的价格属于这个另外的代币，不是官方 ITLG 的上线价格。</li>' +
            '<li><b>不要做</b>——购买、转账、钱包授权（approve）。官方资产只能在 App、ITLX 钱包和官方领取门户（itlg.interlinklabs.ai）确认。</li>' +
            '</ul>'
        },
        fake_sol_dk: {
          tag: '疑似仿冒 · 非官方', cls: 'is-fake',
          title: 'Solana「Intelink Network (ITLG)」——不是 InterLink 官方代币',
          html: '<span class="addr">Solana · DK8QXwcQkPnc4RrkkYKdY6JBcjS5mhmYHrC9tSE6pump</span>' +
            '<ul>' +
            '<li><b>无官方关联</b>——2025-08-01 在 pump.fun 上创建的另外的代币。名称“Intelink”（少一个 r）也与“InterLink”不同。</li>' +
            '<li><b>危险信号</b>——Solflare 风险扫描：危险（Danger）等级 · 未验证（Unverified）· 创建者有 Rug 历史 · 元数据可修改 · 流动性低。</li>' +
            '<li><b>注意价格页面</b>——2026-12-15 Coinbase India 页面显示 ₹0.0006796，但那是该代币的 DEX 行情，不是官方 ITLG 价格。</li>' +
            '<li><b>不要做</b>——购买、转账、钱包授权。代币代码相同但合约地址不同就是不同资产。</li>' +
            '</ul>'
        },
        fake_sol_5j: {
          tag: '疑似仿冒 · 非官方', cls: 'is-fake',
          title: 'Solana「İNTERLİNK GENESİS (İTLG)」——不是 InterLink 官方代币',
          html: '<span class="addr">Solana · 5j4A64gJPpVACBCapVbNX75eXeR5dcRomEtJGZDzpump</span>' +
            '<ul>' +
            '<li><b>无官方关联</b>——用带点的土耳其语大写字母 İ 模仿“INTERLINK GENESIS”的名称和代码（İTLG）。</li>' +
            '<li><b>结构</b>——总供应量 10 亿枚。2026-12-15 Coinbase India 页面显示 ₹0.0001887，但未证实与官方有关联。</li>' +
            '<li><b>不要做</b>——购买、转账、钱包授权。官方 ITLG 从未在该链发行。</li>' +
            '</ul>'
        },
        official: {
          tag: '官方门户', cls: 'is-official',
          title: 'itlg.interlinklabs.ai——InterLink 官方 ITLG 领取门户',
          html: '<span class="addr">https://itlg.interlinklabs.ai/</span>' +
            '<ul>' +
            '<li>通过 KYC 的合格用户<b>按批次（release）</b>在此官方门户领取可转账 ITLG。</li>' +
            '<li>官方网站 <b>interlinklabs.ai</b> 与官方频道公告只指引这个地址。官方 ITLG 在 Base、Solana 等外部链上没有公开的合约地址。</li>' +
            '<li>InterLink 绝不会索要私钥或助记词。</li>' +
            '</ul>'
        },
        ticker: {
          tag: '仅凭代码无法区分', cls: 'is-warn',
          title: '仅凭“ITLG”代码无法辨认真伪',
          html: '<ul>' +
            '<li>任何人都可以在任何链上部署同名同代码的代币。<b>截至 2026-12-20，InterLink 没有发布任何官方交易所上线或价格。</b></li>' +
            '<li>显示“ITLG”价格的交易所、DEX 页面大多是仿冒代币的行情。官方 ITLG 只以三种状态存在：App 内的 <b>Mined ITLG</b>、链上 <b>oITLG</b>、已验证的 <b>vITLG</b>。</li>' +
            '<li>不要看对方发来的代码或价格页面，要核对<b>完整合约（mint）地址</b>，并通过官方领取门户 <b>itlg.interlinklabs.ai</b> 和官方 App 确认。</li>' +
            '</ul>'
        },
        unknown_addr: {
          tag: '不在列表中的地址', cls: 'is-warn',
          title: '不在列表中的地址——不是官方 ITLG',
          html: '<span class="addr">{addr}</span>' +
            '<ul>' +
            '<li>该地址不在 3 个疑似仿冒代币列表中。</li>' +
            '<li>但<b>官方 ITLG 没有部署在外部链上</b>，所以不在列表中的地址也不能视为官方资产。</li>' +
            '<li>官方 ITLG 未在 InterLink App、ITLX 钱包、官方领取门户（itlg.interlinklabs.ai）之外发行。购买、转账、钱包授权前请先向官方频道确认。</li>' +
            '</ul>'
        },
        unknown_text: {
          tag: '无匹配', cls: 'is-warn',
          title: '没有匹配的地址或代币代码',
          html: '<p>输入：<b>{q}</b></p>' +
            '<ul>' +
            '<li>可查询示例：Base <b>0x36b6…5208</b>、Solana <b>DK8Q…pump</b>、Solana <b>5j4A…pump</b>（均为疑似仿冒）、代码 <b>ITLG</b>、官方门户 <b>itlg.interlinklabs.ai</b>。</li>' +
            '<li>凡不是官方 ITLG 的地址，一律按仿冒处理。</li>' +
            '</ul>'
        }
      },
      calc: {
        none: '—',
        empty: '输入持有数量和假设单价后即可计算。',
        subNone: '尚未输入假设单价',
        subFmt: '× ${p} × {fx}'
      },
      ck0: '尚未确认任何项目。请逐项核对五个项目。',
      ckPre: '已确认 {n} / 5 —— 还有 {left} 项需要核对。',
      ckAll: '五项已全部确认。仍请先查看官方频道公告与官方领取门户（itlg.interlinklabs.ai）。'
    },

    ja: {
      res: {
        empty: {
          tag: '待機', cls: 'is-empty',
          title: 'アドレスまたはティッカーを入力するか、上の例を押してください',
          html: '<p>入力値はこのブラウザ内だけで照合し、サーバーには送りません。Base・Solana の偽トークン疑いアドレス3件、ティッカー、公式ポータルをすぐに判定します。</p>'
        },
        fake_base: {
          tag: '偽トークン疑い・非公式', cls: 'is-fake',
          title: 'Base「InterLink Network (ITLG)」— InterLink 公式トークンではありません',
          html: '<span class="addr">Base · 0x36b60f9E95Eb59FAfBdA4DDD805BeF65Bb1d5208</span>' +
            '<ul>' +
            '<li><b>公式との関連なし</b> — Base チェーンに配布された「InterLink Network (ITLG)」は、InterLink プロジェクトとの関連が確認されていない未検証（lookalike）トークンに分類されています（2026-12-16 報道）。</li>' +
            '<li><b>構造</b> — 総供給10億枚、保有ウォレット35個・上位10ウォレットが供給の100%（GoPlus トークンセキュリティスキャン）。流動性は極めて低いです。</li>' +
            '<li><b>価格ページに注意</b> — Coinbase・Birdeye などの DEX 集計ページに自動表示される価格は、この別トークンの値であり、公式 ITLG の上場価格ではありません。</li>' +
            '<li><b>してはいけないこと</b> — 購入・送金・ウォレットの承認（approve）。公式資産はアプリ・ITLX ウォレット・公式クレームポータル（itlg.interlinklabs.ai）でのみ確認してください。</li>' +
            '</ul>'
        },
        fake_sol_dk: {
          tag: '偽トークン疑い・非公式', cls: 'is-fake',
          title: 'Solana「Intelink Network (ITLG)」— InterLink 公式トークンではありません',
          html: '<span class="addr">Solana · DK8QXwcQkPnc4RrkkYKdY6JBcjS5mhmYHrC9tSE6pump</span>' +
            '<ul>' +
            '<li><b>公式との関連なし</b> — 2025-08-01 に pump.fun で作成された別トークンです。名前「Intelink」（r なし）も「InterLink」と違います。</li>' +
            '<li><b>危険サイン</b> — Solflare リスクスキャナー：危険（Danger）評価・未検証（Unverified）・作成者のラグ履歴あり・メタデータ変更可能・流動性低い。</li>' +
            '<li><b>価格ページに注意</b> — 2026-12-15 に Coinbase India ページで ₹0.0006796 と表示されましたが、公式 ITLG 価格ではなくこのトークンの DEX 相場です。</li>' +
            '<li><b>してはいけないこと</b> — 購入・送金・ウォレット承認。ティッカーが同じでもコントラクトアドレスが違えば別の資産です。</li>' +
            '</ul>'
        },
        fake_sol_5j: {
          tag: '偽トークン疑い・非公式', cls: 'is-fake',
          title: 'Solana「İNTERLİNK GENESİS (İTLG)」— InterLink 公式トークンではありません',
          html: '<span class="addr">Solana · 5j4A64gJPpVACBCapVbNX75eXeR5dcRomEtJGZDzpump</span>' +
            '<ul>' +
            '<li><b>公式との関連なし</b> — 点付きのトルコ語大文字（İ）で「INTERLINK GENESIS」に見せかけた名前・ティッカー（İTLG）です。</li>' +
            '<li><b>構造</b> — 総供給10億枚。2026-12-15 に Coinbase India ページで ₹0.0001887 と表示されましたが、公式との関連は確認されていません。</li>' +
            '<li><b>してはいけないこと</b> — 購入・送金・ウォレット承認。公式 ITLG はこのチェーンに発行されたことがありません。</li>' +
            '</ul>'
        },
        official: {
          tag: '公式ポータル', cls: 'is-official',
          title: 'itlg.interlinklabs.ai — InterLink 公式 ITLG クレームポータル',
          html: '<span class="addr">https://itlg.interlinklabs.ai/</span>' +
            '<ul>' +
            '<li>KYC を通過した対象者が<b>リリース（回次）ごとに</b>送金可能な ITLG をクレームする公式ポータルです。</li>' +
            '<li>公式サイト <b>interlinklabs.ai</b> と公式チャネルの告知ではこのアドレスだけが案内されます。公式 ITLG は Base・Solana などの外部チェーンに公開されたコントラクトアドレスを持ちません。</li>' +
            '<li>InterLink は秘密鍵やリカバリーフレーズを決して求めません。</li>' +
            '</ul>'
        },
        ticker: {
          tag: 'ティッカーだけでは区別不可', cls: 'is-warn',
          title: '「ITLG」のティッカーだけでは本物を区別できません',
          html: '<ul>' +
            '<li>どのチェーンでも誰でも同じ名前・ティッカーのトークンを発行できます。<b>2026-12-20 時点で InterLink の公式取引所上場・価格はありません。</b></li>' +
            '<li>「ITLG」の価格が見える取引所・DEX ページは大半が偽トークンの相場です。公式 ITLG はアプリの <b>Mined ITLG</b>、オンチェーンの <b>oITLG</b>、検証済みの <b>vITLG</b> の3状態にだけ存在します。</li>' +
            '<li>相手が示したティッカーや価格ページではなく<b>コントラクト（mint）アドレス全体</b>を確認し、確認窓口は公式クレームポータル <b>itlg.interlinklabs.ai</b> と公式アプリを使ってください。</li>' +
            '</ul>'
        },
        unknown_addr: {
          tag: 'リストにないアドレス', cls: 'is-warn',
          title: 'リストにないアドレス — 公式 ITLG ではありません',
          html: '<span class="addr">{addr}</span>' +
            '<ul>' +
            '<li>入力したアドレスは偽トークン疑い3件のリストにありません。</li>' +
            '<li>ただし<b>公式 ITLG は外部チェーンに配布されていないため</b>、リストにないアドレスも公式資産と見なしてはいけません。</li>' +
            '<li>公式 ITLG は InterLink アプリ・ITLX ウォレット・公式クレームポータル（itlg.interlinklabs.ai）の外で発行されていません。購入・送金・ウォレット承認の前に公式チャネルで確認してください。</li>' +
            '</ul>'
        },
        unknown_text: {
          tag: '一致なし', cls: 'is-warn',
          title: '一致するアドレスやティッカーがありません',
          html: '<p>入力値：<b>{q}</b></p>' +
            '<ul>' +
            '<li>確認できる例：Base <b>0x36b6…5208</b>、Solana <b>DK8Q…pump</b>、Solana <b>5j4A…pump</b>（いずれも偽トークン疑い）、ティッカー <b>ITLG</b>、公式ポータル <b>itlg.interlinklabs.ai</b>。</li>' +
            '<li>公式 ITLG でないアドレスはすべて偽物と見なしてください。</li>' +
            '</ul>'
        }
      },
      calc: {
        none: '—',
        empty: '保有数量と仮定単価を入力すると計算されます。',
        subNone: '仮定単価の入力前',
        subFmt: '× ${p} × {fx}'
      },
      ck0: 'まだ確認した項目はありません。5項目を一つずつ点検してください。',
      ckPre: '{n} / 5 確認済み — 残り {left} 項目を確認してください。',
      ckAll: '5項目すべて確認しました。それでも公式チャネルの告知と公式クレームポータル（itlg.interlinklabs.ai）を先に確認してください。'
    }
  };

  var L = T[CODE] || T.ko;

  function $(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function comma(n) {
    var s = String(Math.round(n));
    var neg = s.charAt(0) === '-';
    if (neg) s = s.slice(1);
    s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return (neg ? '-' : '') + s;
  }
  function numOf(id) {
    var el = $(id);
    if (!el) return 0;
    var v = parseFloat(String(el.value).replace(/,/g, '').trim());
    return isFinite(v) && v > 0 ? v : 0;
  }
  function fmtNum(x) {
    if (!isFinite(x)) return '0';
    var r = Math.round(x * 1e8) / 1e8;
    if (Math.abs(r - Math.round(r)) < 1e-9) return comma(r);
    var s = r.toFixed(8).replace(/0+$/, '').replace(/\.$/, '');
    var p = s.split('.');
    return p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (p[1] ? '.' + p[1] : '');
  }
  function fmtUsd(x) {
    if (!(x > 0)) return '$0';
    var d = x >= 1 ? 2 : (x >= 0.01 ? 4 : 6);
    var s = x.toFixed(d);
    var p = s.split('.');
    return '$' + p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (p[1] ? '.' + p[1] : '');
  }

  /* ---------- 01 판별기 ---------- */
  function classify(raw) {
    var q = String(raw == null ? '' : raw).trim();
    if (!q) return { key: 'empty', q: '' };
    var low = q.toLowerCase().replace(/^https?:\/\//, '').replace(/\/+$/, '');
    var evmHit = q.match(/0x[a-fA-F0-9]{40}/);
    if (evmHit && evmHit[0].toLowerCase() === ADDR.base.toLowerCase()) return { key: 'fake_base', q: q };
    if (q.indexOf(ADDR.solDk) !== -1) return { key: 'fake_sol_dk', q: q };
    if (q.indexOf(ADDR.sol5j) !== -1) return { key: 'fake_sol_5j', q: q };
    if (/(^|[^a-z0-9.-])(itlg\.)?interlinklabs\.ai(\/|$|[^a-z0-9.-])/.test(low)) return { key: 'official', q: q };
    var tick = q.toUpperCase().replace(/^\$/, '').replace(/\s+/g, ' ').trim();
    var TICKS = ['ITLG', 'ITL', 'İTLG', 'ITLG.', 'INTELINK', 'INTELINK NETWORK',
      'INTERLINK', 'INTERLINK NETWORK', 'INTERLINK GENESIS', 'İNTERLİNK GENESİS'];
    if (TICKS.indexOf(tick) !== -1) return { key: 'ticker', q: q };
    if (/^0x[a-fA-F0-9]{40}$/.test(q)) return { key: 'unknown_addr', q: q };
    if (/^[1-9A-HJ-NP-Za-km-z]{32,44}$/.test(q)) return { key: 'unknown_addr', q: q };
    return { key: 'unknown_text', q: q };
  }

  function renderResult(info) {
    var box = $('itlg-verdict');
    if (!box) return;
    var item = (L.res && L.res[info.key]) || L.res.empty;
    var html = String(item.html || '')
      .replace(/\{q\}/g, esc(info.q))
      .replace(/\{addr\}/g, esc(info.q));
    box.className = 'itlg-res ' + (item.cls || 'is-empty');
    box.innerHTML = '<span class="tag">' + esc(item.tag) + '</span>' +
      '<h3>' + esc(item.title) + '</h3>' + html;
  }

  function analyze(raw) {
    renderResult(classify(raw));
  }

  /* ---------- 04 보유 수량 시나리오 ---------- */
  function recalc() {
    var qty = numOf('itlg-bal');
    var fx = numOf('itlg-fx');
    var prices = [numOf('itlg-p1'), numOf('itlg-p2'), numOf('itlg-p3')];
    var ids = ['itlg-k1', 'itlg-k2', 'itlg-k3'];
    var rowHtml = '';
    var any = false;
    for (var i = 0; i < 3; i++) {
      var usd = 0, krw = 0, has = qty > 0 && prices[i] > 0;
      var out = $(ids[i]);
      var outSub = $(ids[i] + '-sub');
      if (has) {
        usd = qty * prices[i];
        krw = fx > 0 ? usd * fx : 0;
        any = true;
      }
      if (out) {
        out.textContent = has ? fmtUsd(usd) : L.calc.none;
        if (outSub) {
          outSub.textContent = has
            ? '₩' + comma(krw) + ' · ' + L.calc.subFmt.replace('{p}', fmtNum(prices[i])).replace('{fx}', fmtNum(fx))
            : L.calc.subNone;
        }
      }
      if (has) {
        rowHtml += '<tr><td><b>' + ['A', 'B', 'C'][i] + '</b></td>' +
          '<td class="num">' + comma(qty) + ' ITLG × $' + fmtNum(prices[i]) + '</td>' +
          '<td class="num">' + fmtUsd(usd) + ' · ₩' + comma(krw) + '</td></tr>';
      }
    }
    var body = $('itlg-calc-body');
    if (body) {
      body.innerHTML = any ? rowHtml
        : '<tr><td colspan="3">' + esc(L.calc.empty) + '</td></tr>';
    }
    var fxOut = $('itlg-kfx');
    if (fxOut) fxOut.textContent = fx > 0 ? '₩' + comma(fx) : L.calc.none;
    var qOut = $('itlg-kqty');
    if (qOut) qOut.textContent = qty > 0 ? comma(qty) + ' ITLG' : L.calc.none;
  }

  /* ---------- 05 P2P 체크리스트 ---------- */
  function recalcChecklist() {
    var all = document.querySelectorAll('.itlg-check input[type="checkbox"]');
    var n = 0;
    for (var i = 0; i < all.length; i++) {
      if (all[i].checked) n++;
      var lab = all[i].closest ? all[i].closest('.itlg-check') : all[i].parentNode;
      if (lab && lab.classList) {
        if (all[i].checked) lab.classList.add('is-on');
        else lab.classList.remove('is-on');
      }
    }
    var box = $('itlg-ck-verdict');
    if (!box) return;
    var total = all.length || 5;
    var p = box.querySelector('p') || box;
    if (n === 0) p.textContent = L.ck0;
    else if (n >= total) p.textContent = L.ckAll;
    else p.textContent = L.ckPre.replace('{n}', String(n)).replace('{left}', String(total - n));
    box.className = 'vw-verdict' + (n >= total ? ' is-pass' : '');
  }

  function init() {
    var q = $('itlg-q');
    if (q) {
      var t = null;
      q.addEventListener('input', function () {
        if (t) clearTimeout(t);
        t = setTimeout(function () { analyze(q.value); }, 120);
      });
      q.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') { e.preventDefault(); analyze(q.value); }
      });
    }
    var go = $('itlg-go');
    if (go) go.addEventListener('click', function () { if (q) analyze(q.value); });
    var chips = document.querySelectorAll('[data-itlg-sample]');
    for (var i = 0; i < chips.length; i++) {
      chips[i].addEventListener('click', function () {
        var val = this.getAttribute('data-itlg-sample') || '';
        if (q) { q.value = val; analyze(val); }
      });
    }
    var calcIds = ['itlg-bal', 'itlg-p1', 'itlg-p2', 'itlg-p3', 'itlg-fx'];
    for (var c = 0; c < calcIds.length; c++) {
      var el = $(calcIds[c]);
      if (el) {
        el.addEventListener('input', recalc);
        el.addEventListener('change', recalc);
      }
    }
    var cboxes = document.querySelectorAll('.itlg-check input[type="checkbox"]');
    for (var k = 0; k < cboxes.length; k++) cboxes[k].addEventListener('change', recalcChecklist);

    analyze(q ? q.value : '');
    recalc();
    recalcChecklist();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
