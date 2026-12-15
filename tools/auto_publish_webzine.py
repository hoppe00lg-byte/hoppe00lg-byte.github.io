#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""인사이트 브리프 — 웹진 자동 발행(GitHub Actions용)

1차 출처(구글 뉴스 RSS·arXiv·기관 RSS)를 모아 Gemini로 심층 기사 1편을 쓰고,
`data/articles.json` 맨 앞에 넣은 뒤 `tools/build.py`(한국어 + en/zh/ja)와
`tools/seo_audit.py`를 돌리고 커밋·푸시합니다. 이미지는 Pillow 고대비 커버 카드
(1,600×900)를 만들어 넣고, 실패하면 카드 없이 본문만 발행합니다.

같은 주제를 네 나라 독자용으로 **따로 씁니다**. 한국어판을 쓴 뒤 같은 근거 자료로
영어판(미국·달러·연준 기준) · 중국어판(위안·중국 산업) · 일본어판(엔·일본 경제)을
각각 새로 쓰고, 결과는 `data/i18n-articles/{기사ID}.json` 에 넣습니다. 그 파일이 있으면
tools/i18n_data.py 가 기계번역 대신 그 원고를 그 언어판에 그대로 씁니다(없으면 지금처럼 번역).

  python3 tools/auto_publish_webzine.py --dry-run               # 오늘 남은 슬롯 확인만
  python3 tools/auto_publish_webzine.py --dry-run --category ai # 지금 1편 생성·빌드(커밋 없이)
  python3 tools/auto_publish_webzine.py --category culture      # 특정 카테고리 1편
  python3 tools/auto_publish_webzine.py                          # 예약 슬롯 중 밀린 것부터 최대 3편 발행

환경변수
  GEMINI_API_KEY    (필수) Google AI Studio 키
  GEMINI_MODEL      (선택) 첫 모델. 기본 gemini-3.5-flash → 폴백 체인
  GROQ_API_KEY      (선택) Groq 무료 플랜 키 — Gemini 크레딧이 막힐 때 0원으로 이어서 생성(2순위)
  OPENROUTER_API_KEY (선택) Groq 하루 한도가 찰 때 쓰는 무료 백업 키(3순위)
  OPENROUTER_MODEL  (선택) 백업 모델. 기본 meta/muse-ember-1.1:free
  GROQ_MODEL        (선택) Groq 첫 모델. 기본 openai/gpt-oss-120b → gpt-oss-20b → qwen/qwen3.8-27b
  GROQ_TPM          (선택) Groq 모델별 분당 토큰 한도(무료 기본 8000). 이 값으로 호출 간격을 벌린다
  AUTO_PUBLISH_MAX  (선택) 한 번에 발행할 최대 편수(기본 3, 상한 6)
  AUTO_PUBLISH_LANGS(선택) 국가별 원고를 쓸 언어(기본 ko,en,zh,ja)
  IB_SKIP_PUSH=1    (선택) 커밋·푸시를 하지 않는다(--dry-run 과 같음)
  IB_FAKE_GEMINI=1  (선택) API 없이 파이프라인만 시험한다(커밋 금지, --dry-run 전용)
  IB_FACTCHECK=off  (선택) 발행 전 팩트체크 패스(검증 모델 호출)를 끈다 — 토큰을 아낄 때만

발행 전 게이트(2026-11-30 추가): 자리표시자·자료 번호(S1)·분야와 무관한 링크·미래 날짜를
이미 일어난 일로 쓴 문장·한 문장 안 수치 모순·깨진 문장은 결정적 점검이 즉시 막고,
근거 자료에 없는 수치·지어낸 인용은 검증 모델이 한 번 더 대조한다. 걸린 원고는 싣지 않고
(슬롯도 끝남으로 기록하지 않음) 다음 회차가 다른 자료로 다시 쓴다. 시험: tools/_qa_gate.py

카테고리(9개) — 하루 36편: 9개 섹션 × 4편. 섹션은 슬롯 순번으로 돌아가며 배정합니다.
"""
from __future__ import annotations

import argparse
import hashlib
import html as htmllib
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

KST = timezone(timedelta(hours=9))
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ARTICLES = DATA / "articles.json"
SITE = DATA / "site.json"
STATE = ROOT / "tools" / "auto_publish_state.json"
API_ROOT = "https://generativelanguage.googleapis.com/v1beta"
UA = "Mozilla/5.0 (compatible; insightbrief-autopublish/1.0; +https://insightbriefnews.com)"

MODEL_CHAIN = ["gemini-3.5-flash", "gemini-flash-lite-latest", "gemini-3.1-flash-lite", "gemini-2.5-flash"]

# 무료 대체 엔진 (2026-11-29): Gemini 선불 크레딧이 소진(HTTP 402)된 동안에도 0원으로 발행이
# 이어지도록 Groq 무료 플랜(카드 불필요)을 2순위로 붙였다. GROQ_API_KEY 가 없으면 예전처럼
# Gemini 만 쓴다(동작 변화 없음). 키가 있으면 Gemini 가 막힌 실행에서는 곧바로 Groq 으로 넘어간다.
GROQ_ROOT = "https://api.groq.com/openai/v1"
# Groq 무료 플랜은 모델별 TPM 이 8,000 이라 한 번에 12,000~16,000 토큰을 요청하면 429 로 거절된다.
# 그래서 (1) 프롬프트 길이로 입력 토큰을 어림해 남은 TPM 안에서 max_tokens 를 줄이고,
#     (2) 분당 토큰 창을 로컬에서 계산해 호출 간격을 벌리고,
#     (3) 429 를 받으면 retry-after 만큼 쉬고 max_tokens 를 낮춰 다시 시도한다.
GROQ_MODEL_CHAIN = ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"]
GROQ_TPM = float(os.environ.get("GROQ_TPM", "8000"))       # 무료 플랜 모델별 분당 토큰 한도
GROQ_TPM_MARGIN = 400                                      # 헤더·계산 오차 여유

# 무료 백업 엔진 (2026-12-09): Groq 무료 한도(TPD 200,000)가 차면 OpenRouter 무료 모델로 이어 쓴다.
# `meta/muse-ember-1.1:free` 는 단가 0·입력 100만 토큰. OPENROUTER_API_KEY 가 없으면 쓰지 않는다.
OPENROUTER_ROOT = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1").rstrip("/")
OPENROUTER_MODEL_CHAIN = [m.strip() for m in
                          (os.environ.get("OPENROUTER_MODEL", "") or "meta/muse-ember-1.1:free").split(",")
                          if m.strip()]
GROQ_WINDOW: list[tuple[float, int]] = []                  # (시각, 그 호출이 쓴 토큰 추정) — 분당 창
_GROQ_LOCK = threading.Lock()
_GEMINI_DOWN = [False]  # 이번 실행에서 Gemini 가 크레딧·권한으로 막혔는지(모델 체인 재시도 낭비 방지)

# 국가별 원고 설정 — 같은 주제를 그 나라 독자의 통화·제도·사례로 다시 씁니다.
# (한국어판이 기준점이 되고, en·zh·ja 는 번역이 아니라 그 시장 기준으로 새로 쓰는 원고입니다.)
LANGS = {
    "ko": {
        "name": "한국어",
        "audience": "한국 독자 — 원화, 한국은행·금융위·정부 고시, 국내 가계와 중소기업 기준",
        "context": "한국은행·금융위·정부 고시와 국내 가계·중소기업의 실제 부담을 기준으로 쓴다. "
                   "외국 제도는 비교용으로만 쓰고, 결론은 국내 독자가 자기 통장·계약서에서 확인할 수 있는 지점으로 맺는다.",
        "author": "인사이트 브리프 편집실",
        "min_chars": 2000,
        "target": "공백 제외 2,000~2,600자",
        "title_rule": "22~46자, 엠대시( — ) 하나 포함",
        "cliche": ["결론적으로", "시사한다", "방증한다", "주목된다", "전망이다", "가능성이 높다"],
        "fc_title": "팩트체크",
        "img_alt": "기사 주제를 보여 주는 에디토리얼 이미지",
    },
    "en": {
        "name": "English",
        "audience": "readers in the United States and other English-speaking markets — dollar, the Federal Reserve, US and EU rules",
        "context": "Write it as a US-centred story, not a Korea briefing: the dollar, the Fed, US agencies and US buyers come first, "
                   "and the Korean figures are the hard data point that shows what the same move costs an importer, a factory or a household abroad. "
                   "Use US or global comparisons only where the sources support the comparison.",
        "author": "Insight Brief Desk",
        "min_words": 700,
        "target": "800~1,000 words",
        "title_rule": "55~90 characters, sentence case, must contain one em dash ( — )",
        "cliche": ["In conclusion", "It remains to be seen", "Only time will tell", "This suggests that", "It is worth noting"],
        "fc_title": "Fact check",
        "img_alt": "an editorial illustration for this story",
        "glossary": """- 납사·나프타 → Naphtha (never NAFTA — NAFTA is a trade pact, not a feedstock)
- 전주 대비 / 전주(지난주) → week-over-week (WoW) / the previous week (never the city name Jeonju)
- 김프 / 김치 프리미엄 → Kimchi Premium (never GIMP)
- ○○ 정리(작성·편집 크레딧) → 'Compiled by ○○' or 'Edited by ○○' (never theorem)
- 전주시·전주정보문화산업진흥원처럼 도시 이름일 때만 Jeonju 로 쓴다.""",
    },
    "zh": {
        "name": "中文",
        "audience": "中国及华语地区读者 — 人民币、中国海关与产业口径、中国工厂与买家",
        "context": "以人民币、中国海关与产业链位置重新组织这篇报道: 先写中国读者要用的价格、产能、关税和供应链环节, "
                   "韩国数据作为对照。不要逐句翻译韩语版, 换成中国读者熟悉的说法与案例。",
        "author": "洞察简报编辑部",
        "min_chars": 1500,
        "target": "1,600~2,100字",
        "title_rule": "20~36字, 必须含一个破折号( — ), 不用日期开头",
        "cliche": ["总而言之", "综上所述", "由此可见", "值得关注的是"],
        "fc_title": "事实核查",
        "img_alt": "与本文主题相关的编辑配图",
    },
    "ja": {
        "name": "日本語",
        "audience": "日本の読者 — 円、日本銀行、日本の輸入価格・電気代・家計",
        "context": "円と日本企業の取引条件を軸に組み直す。韓国の数値は比較材料として置き、"
                   "日本の輸入価格・電気代・家計負担に引き直したときの意味を先に書く。韓国版の逐語訳にしない。",
        "author": "インサイトブリーフ編集部",
        "min_chars": 1750,
        "target": "1,900~2,500字",
        "title_rule": "24~42字、エムダッシュ( — )を1つ入れ、日付を頭に付けない",
        "cliche": ["結論として", "示唆する", "注目される", "可能性が高い", "と言えるだろう"],
        "fc_title": "ファクトチェック",
        "img_alt": "記事のテーマを示す編集画像",
    },
}
NATIVE_DIR = DATA / "i18n-articles"  # 국가별 원고(빌드 입력) — 브라우저에 내려가지 않는 data/ 하위

# 사람이 읽는 이름·1차 출처 검색어·각도. 새 카테고리를 늘릴 때는 site.json 과 nav_spec.py 도 함께 고친다.
CATEGORIES = {
    "economy": {
        "label": "경제·금융",
        "label_en": "ECONOMY",
        "label_zh": "经济·金融",
        "label_ja": "経済・金融",
        "keywords_en": "rate rates inflation fed bond gdp korea household debt".split(),
        "keywords": "금리 물가 환율 가계 대출 은행 한은 성장률 소비 채권 증시 연준 무역수지".split(),
        "role": "경제·금융팀",
        "feeds": ["YNA_ECONOMY", "HANI_ECONOMY", "MK_ECONOMY", "FED", "GUARDIAN_BUSINESS"],
        "queries": ["한국은행 기준금리", "소비자물가 상승률", "가계부채 연체율"],
        "primary": ["site:bok.or.kr", "site:moef.go.kr", "site:kostat.go.kr"],
        "queries_en": ["Bank of Korea interest rate"],
        "cover_words": ["RATES", "FLOWS", "MARGIN", "DEBT", "YIELD"],
        "angle": "금리·물가·환율·가계부채의 실제 고시 수치로 오늘 가계와 기업이 어디에 서 있는지 계산해 보여준다.",
        "tool": ("급여·최저임금·4대보험 계산기", "https://insightbriefnews.com/salary.html"),
    },
    "trade": {
        "label": "무역·원자재",
        "label_en": "TRADE",
        "label_zh": "贸易·原材料",
        "label_ja": "貿易・原材料",
        "keywords_en": "copper oil freight shipping tariff commodity chemical steel container".split(),
        "keywords": "원자재 구리 유가 원유 운임 수출 수입 관세 화학 폴리머 철강 컨테이너 물류 공급망".split(),
        "role": "무역·원자재팀",
        "feeds": ["YNA_INDUSTRY", "MK_ECONOMY", "EIA", "GUARDIAN_BUSINESS"],
        "queries": ["원자재 가격 구리", "국제유가", "해상운임 SCFI"],
        "primary": ["site:motie.go.kr", "site:customs.go.kr", "site:kcia.kr", "site:eia.gov"],
        "queries_en": ["commodities copper price", "container freight rate"],
        "cover_words": ["FREIGHT", "SPREAD", "CARGO", "MILL", "TARIFF"],
        "angle": "원자재 가격·운임·관세의 실제 고시 수치가 국내 수입·제조 원가에 어떻게 옮겨 붙는지 계산해 보여준다.",
        "tool": ("도착원가·마진 계산기", "https://insightbriefnews.com/sourcing.html"),
    },
    "ai": {
        "label": "AI·테크",
        "label_en": "TECH",
        "label_zh": "AI·科技",
        "label_ja": "AI・テック",
        "keywords_en": "AI model chip gpu datacenter robot compute benchmark".split(),
        "keywords": "AI 인공지능 반도체 데이터센터 모델 로봇 클라우드 칩 GPU 알고리즘 학습 추론".split(),
        "role": "AI·테크팀",
        "feeds": ["ARXIV", "GUARDIAN_TECH", "YNA_INDUSTRY"],
        "queries": ["AI 모델 발표", "AI 반도체 데이터센터", "AI 규제"],
        "primary": ["site:arxiv.org", "site:msit.go.kr", "site:ftc.gov"],
        "queries_en": ["AI model release benchmark", "AI datacenter power semiconductor"],
        "cover_words": ["MODEL", "SILICON", "AGENTS", "COMPUTE", "BENCH"],
        "angle": "발표된 모델·칩·서비스의 실제 수치(가격·성능·전력·지연)를 기준으로 현장에서 무엇이 달라지는지 구분해 쓴다.",
        # 2026-11-30: AI·테크 기사에 'AI 음악·가사 생성기'(music.html)를 강제로 붙였더니
        # 암호 해독·유전체 병리 기사에도 노래 만들기 링크가 붙었습니다. 분야와 무관한 툴은 붙이지 않습니다.
        "tool": ("무료 리포트 구독", "https://insightbriefnews.com/pro.html"),
        "tool_verb": "더 보기",
    },
    "fire": {
        "label": "재난·안전",
        "label_en": "DISASTER & SAFETY",
        "label_zh": "灾难·安全",
        "label_ja": "災害・安全",
        "keywords_en": "fire safety recall sprinkler evacuation".split(),
        "keywords": "화재 소방 안전 폭발 인명 구조 대피 위험물 전기 가스 산업재해 중대재해".split(),
        "role": "재난·안전팀",
        "feeds": ["YNA_SOCIETY", "GUARDIAN_WORLD"],
        "queries": ["소방청 화재 통계", "전기장판 화재", "소방시설 과태료"],
        "primary": ["site:nfa.go.kr", "site:kfsi.re.kr", "site:kosha.or.kr"],
        "queries_en": ["fire safety standard recall", "NFPA residential fire"],
        "cover_words": ["ALARM", "EXIT", "STATUTE", "SPRINKLER", "RECALL"],
        "angle": "화재·안전 사고의 공식 통계와 법령 조문을 대조해, 기준에 있는 것과 기준에 빠진 것을 가른다.",
        "tool": ("실손·자동차보험 계산기", "https://insightbriefnews.com/insurance.html"),
    },
    "world": {
        "label": "국제·지정학",
        "label_en": "WORLD & GEOPOLITICS",
        "label_zh": "国际·地缘",
        "label_ja": "国際・地政学",
        "keywords_en": "tariff sanction summit nato china russia eu treaty export control".split(),
        "keywords": "관세 제재 정상 외교 미국 중국 EU 러시아 우크라이나 협상 조약 대통령 수출통제".split(),
        "role": "국제·지정학팀",
        "feeds": ["GUARDIAN_WORLD", "BBC_WORLD", "ALJAZEERA", "YNA_INTL"],
        "queries": ["미국 관세 중국", "한미 협력 공급망", "EU 규제"],
        "primary": ["site:whitehouse.gov", "site:ustr.gov", "site:ec.europa.eu", "site:mofa.go.kr"],
        "queries_en": ["US China tariffs", "export controls geopolitics supply chain"],
        "cover_words": ["TARIFF", "ALLIANCE", "CHOKEPOINT", "SANCTION", "BORDER"],
        "angle": "정책 발표문·관보·관세율표의 실제 문구와 수치를 확인하고, 한국 수출·수입 기업에 옮겨 붙는 지점을 계산한다.",
        "tool": ("글로벌 소싱·도착원가 계산기", "https://insightbriefnews.com/sourcing.html"),
    },
    "property": {
        "label": "부동산·생활세금",
        "label_en": "PROPERTY & TAX",
        "label_zh": "房产·税制",
        "label_ja": "不動産・税制",
        "keywords_en": "housing mortgage property tax apartment seoul real estate".split(),
        "keywords": "부동산 집값 전세 월세 아파트 청약 양도세 종부세 재건축 분양 임대차 주택".split(),
        "role": "부동산·세제팀",
        "feeds": ["YNA_ECONOMY", "MK_ECONOMY", "HANI_ECONOMY"],
        "queries": ["양도소득세 부동산", "청약 제도", "종합부동산세"],
        "primary": ["site:ftc.go.kr", "site:molit.go.kr", "site:nts.go.kr", "site:reb.or.kr"],
        "queries_en": ["Korea housing market policy", "Korea capital gains tax real estate"],
        "cover_words": ["DEED", "LTV", "SUBSCRIPTION", "TAXBASE", "CLOSING"],
        "angle": "세율표·고시·청약 규정의 실제 숫자로 1주택·다주택·청약자의 손익이 어디서 갈리는지 계산한다.",
        "tool": ("세금·연봉·건보 계산기", "https://insightbriefnews.com/tax.html"),
    },
    "energy": {
        "label": "에너지·전력·기후",
        "label_en": "ENERGY & CLIMATE",
        "label_zh": "能源·气候",
        "label_ja": "エネルギー・気候",
        "keywords_en": "power electricity grid nuclear carbon emissions solar wind lng battery datacenter".split(),
        "keywords": "전력 전기 원전 에너지 발전 탄소 기후 태양광 풍력 LNG 송전 배출 전기요금".split(),
        "role": "에너지·기후팀",
        "feeds": ["EIA", "GUARDIAN_ENVIRONMENT", "YNA_INDUSTRY"],
        "queries": ["전력수요 데이터센터", "원전 발전", "전기요금 인상"],
        "primary": ["site:eia.gov", "site:iea.org", "site:motie.go.kr", "site:kepco.co.kr"],
        "queries_en": ["datacenter electricity demand", "nuclear power carbon regulation"],
        "cover_words": ["GRID", "MEGAWATT", "CARBON", "PEAK", "REACTOR"],
        "angle": "전력 수급 계획·요금표·발전량 통계의 확인된 수치로 AI 전력난과 탄소 규제의 실제 비용을 계산한다.",
        "tool": ("원자재·환율 시황판", "https://insightbriefnews.com/market.html"),
    },
    "health": {
        "label": "바이오·헬스",
        "label_en": "HEALTH & BIO",
        "label_zh": "生物·健康",
        "label_ja": "バイオ・健康",
        "keywords_en": "health drug vaccine obesity trial fda who hospital insurance".split(),
        "keywords": "건강 의료 병원 백신 치료제 비만 급여 보험 감염 질환 임상 FDA 신약".split(),
        "role": "바이오·헬스팀",
        "feeds": ["WHO", "GUARDIAN_HEALTH", "YNA_SOCIETY"],
        "queries": ["비만치료제 급여", "건강보험 적용", "건강검진 제도"],
        "primary": ["site:mohw.go.kr", "site:hira.or.kr", "site:mfds.go.kr", "site:who.int", "site:fda.gov"],
        "queries_en": ["obesity drug reimbursement", "Korea health insurance coverage"],
        "cover_words": ["DOSE", "COVERAGE", "TRIAL", "SCREEN", "PATIENT"],
        "angle": "허가·급여 기준 고시와 임상 결과의 실제 수치를 대조해, 환자가 실제로 내는 돈과 조건을 계산한다.",
        "tool": ("실손·자동차보험 계산기", "https://insightbriefnews.com/insurance.html"),
    },
    "culture": {
        "label": "K-컬쳐·엔터",
        "label_en": "K-CULTURE",
        "label_zh": "韩流·娱乐",
        "label_ja": "Kカルチャー・エンタメ",
        "keywords_en": "k-pop idol album drama webtoon concert billboard chart music".split(),
        "keywords": "K팝 아이돌 앨범 드라마 웹툰 콘서트 가수 음악 넷플릭스 버추얼 팬덤 차트".split(),
        "role": "K-컬쳐·엔터팀",
        "feeds": ["YNA_CULTURE", "BILLBOARD", "GUARDIAN_MUSIC"],
        "queries": ["K팝 앨범 판매량", "버추얼 아이돌", "AI 음악 저작권"],
        "primary": ["site:circlechart.kr", "site:mcot.go.kr", "site:billboard.com", "site:kocca.or.kr"],
        "queries_en": ["K-pop album sales chart", "virtual idol AI music industry"],
        "cover_words": ["STAGE", "FANDOM", "CHART", "TOUR", "SYNTH"],
        "angle": "차트·공시·계약 구조의 확인된 숫자로 K-팝·드라마·웹툰·버추얼 아티스트 산업의 수익 구조를 해부한다.",
        "tool": ("AI 음악·가사 생성기", "https://insightbriefnews.com/music.html"),
        # K-컬쳐 기사 하단에 자연스럽게 붙는 채널 링크. 새 채널이 생기면 여기만 고치면 된다.
        "channels": [
            ("유튜브 · AI 가수 세아(SEA)", "시티팝·발라드로 직접 만든 AI 보컬 곡", "https://www.youtube.com/@SEA-citypop"),
        ],
        # 확장 슬롯 — K-Short Drama(세아 드라마) 채널이 재개되면 아래 주석을 풀고 URL만 넣는다.
        # ("유튜브 · 세아 K-Short Drama", "AI 배우로 만든 한국어 단편 드라마", "https://www.youtube.com/@<드라마 채널 핸들>"),
    },
    # 2026-12-11 사용자 확정 — 커뮤니티 인기글에서 출발하는 화제·트렌드 섹션.
    # 뉴스 헤드라인이 아니라 '지금 사람들이 실제로 싸우고 있는 주제'(스포츠 판정·취미 장비·
    # 소비·자동차·IT·연예)를 잡고, 규정·통계·원문으로 팩트체크해 양쪽 시각을 함께 쓴다.
    "trends": {
        "label": "화제·트렌드",
        "label_en": "TRENDS & BUZZ",
        "label_zh": "热门话题",
        "label_ja": "話題・トレンド",
        "keywords_en": ("community hot post fandom hobby running camping fishing golf bicycle "
                        "used car game esports idol controversy referee ticket").split(),
        "keywords": ("커뮤니티 인기글 화제 논란 팬덤 덕질 취미 러닝 캠핑 낚시 골프 자전거 "
                     "중고차 자동차 게임 이스포츠 아이돌 판정 티켓 예매 소비").split(),
        "role": "화제·트렌드팀",
        "feeds": ["YNA_SOCIETY", "YNA_CULTURE", "YNA_INDUSTRY"],
        "queries": ["커뮤니티 인기글 화제", "프로야구 판정 논란", "러닝 캠핑 장비 논쟁"],
        "primary": ["site:fmkorea.com", "site:theqoo.net", "site:clien.net"],
        "queries_en": ["Korea community trending post", "KBO referee controversy"],
        "cover_words": ["BUZZ", "THREAD", "FANDOM", "HOBBY", "TREND"],
        "angle": ("오늘 커뮤니티(펨코·디시·더쿠·네이트판·엠팍·클리앙·보배드림, 보조 82쿡) 인기글에서 "
                  "가장 뜨거운 스포츠·취미·생활 주제 하나를 잡아, 왜 지금 달아올랐는지와 규정·통계·원문으로 "
                  "확인되는 사실, 양쪽 시각을 함께 쓴다. 게시글 제목과 게시판·시각·조회·댓글 수는 사실로 적되, "
                  "커뮤니티 주장과 확인된 사실을 구분한다."),
        # 커뮤니티 인기글 원문(오늘 날짜로 직접 확인). RSS 가 없어 build_source_pool 이 페이지를 읽는다.
        "community": [
            # 에펨코리아는 데이터센터 IP 에 430 을 돌려줍니다(2026-12-11 확인). 실패하면 건너뜁니다.
            ("에펨코리아 포텐 터짐", "https://www.fmkorea.com/best"),
            ("디시인사이드 실시간 베스트", "https://gall.dcinside.com/board/lists/?id=dcbest"),
            ("더쿠 HOT", "https://theqoo.net/hot"),
            ("네이트판 톡커들의 선택", "https://pann.nate.com/talk/ranking"),
            ("MLBPARK 불펜", "https://mlbpark.donga.com/mp/b.php?b=bullpen&m=best"),
            ("클리앙 모두의공원", "https://www.clien.net/service/board/park"),
            ("보배드림 베스트글", "https://www.bobaedream.co.kr/list?code=best"),
            ("82쿡 자유게시판", "https://www.82cook.com/entiz/enti.php?bn=15"),
        ],
        "tool": ("무료 주간 브리핑 구독", "https://insightbriefnews.com/pro.html"),
        "tool_verb": "더 보기",
    },
}

# 예약 슬롯(KST) — 하루 36편: 9개 섹션 × 4편.
# 워크플로가 매시 07분에 깨어나 그때까지 밀린 슬롯을 최대 3편까지 채우므로,
# 매시 :40 한 칸 + 2시간마다 :20 한 칸(총 36칸)이면 한 번에 밀린 슬롯이 2개를 넘지 않고,
# 한 번 실패해도 다음 회차가 그대로 이어받습니다(24회 × 3편 = 72편 여유).
SLOT_TIMES = sorted(
    [f"{h:02d}:40" for h in range(24)]
    + [f"{h:02d}:20" for h in range(0, 24, 2)]
)
CAT_ORDER = ["economy", "trade", "ai", "fire", "world", "property", "energy", "health", "culture", "trends"]


def slot_category(index: int, day: datetime) -> str:
    """슬롯 순번과 그날 날짜로 섹션을 돌려 배정한다(9개 섹션 × 4편 = 36편).

    고정 배정이면 매일 같은 시각에 같은 섹션이 나오므로 날짜만큼 한 칸씩 밀어
    아침·점심·저녁 어느 시간대에도 특정 섹션이 몰리지 않게 한다.
    """
    return CAT_ORDER[(index + day.toordinal()) % len(CAT_ORDER)]


def slots_today(day: datetime) -> list[tuple[str, str]]:
    return [(t, slot_category(i, day)) for i, t in enumerate(SLOT_TIMES)]




# 직접 확인한 1차·주요 매체 RSS (2026-11-27 응답·항목 수 검증 완료).
# 정부 부처 대부분은 공개 RSS 가 없어, 부처 발표는 뉴스 헤드라인(구글 뉴스)으로만 잡고
# 본문 수치 인용은 아래 피드의 기사 본문에서만 하도록 프롬프트에 못박습니다.
FEEDS = {
    "YNA_ECONOMY": ("https://www.yna.co.kr/rss/economy.xml", "연합뉴스 경제"),
    "YNA_INDUSTRY": ("https://www.yna.co.kr/rss/industry.xml", "연합뉴스 산업"),
    "YNA_SOCIETY": ("https://www.yna.co.kr/rss/society.xml", "연합뉴스 사회"),
    "YNA_INTL": ("https://www.yna.co.kr/rss/international.xml", "연합뉴스 국제"),
    "YNA_CULTURE": ("https://www.yna.co.kr/rss/culture.xml", "연합뉴스 문화"),
    "HANI_ECONOMY": ("https://www.hani.co.kr/rss/economy/", "한겨레 경제"),
    "MK_ECONOMY": ("https://www.mk.co.kr/rss/30000001/", "매일경제 경제"),
    "FED": ("https://www.federalreserve.gov/feeds/press_all.xml", "미 연준 보도자료"),
    "EIA": ("https://www.eia.gov/rss/todayinenergy.xml", "미 에너지정보청(EIA)"),
    "WHO": ("https://www.who.int/rss-feeds/news-english.xml", "WHO"),
    "BILLBOARD": ("https://www.billboard.com/feed/", "Billboard"),
    "BBC_WORLD": ("https://feeds.bbci.co.uk/news/world/rss.xml", "BBC World"),
    "ALJAZEERA": ("https://www.aljazeera.com/xml/rss/all.xml", "Al Jazeera"),
    "GUARDIAN_WORLD": ("https://www.theguardian.com/world/rss", "The Guardian World"),
    "GUARDIAN_BUSINESS": ("https://www.theguardian.com/business/rss", "The Guardian Business"),
    "GUARDIAN_TECH": ("https://www.theguardian.com/technology/rss", "The Guardian Tech"),
    "GUARDIAN_ENVIRONMENT": ("https://www.theguardian.com/environment/rss", "The Guardian Environment"),
    "GUARDIAN_HEALTH": ("https://www.theguardian.com/society/health/rss", "The Guardian Health"),
    "GUARDIAN_MUSIC": ("https://www.theguardian.com/music/rss", "The Guardian Music"),
    "ARXIV": ("ARXIV", "arXiv (cs.AI·cs.LG)"),
}

DENYLIST = [
    "윈스메이드", "비엠인터내셔날", "비엠인터내셔널", "비엠아이", "BM International",
    "이종근", "이수현", "이지윤", "백석동", "일산동구", "hoppe00", "8288-8658",
]


# ---------------------------------------------------------------- 유틸
def log(msg: str) -> None:
    print(msg, flush=True)


def kst_now() -> datetime:
    return datetime.now(KST)


def http_get(url: str, timeout: int = 30, retries: int = 2) -> bytes:
    last = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": UA,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8",
            })
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    import gzip
                    raw = gzip.decompress(raw)
                return raw
        except Exception as exc:  # noqa: BLE001
            last = exc
            if attempt < retries:
                time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"GET 실패 {url}: {last}")


def strip_tags(text: str) -> str:
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", text or ""))).strip()


def load_json(path: Path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:  # noqa: BLE001
        return default


def save_json(path: Path, data) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- 1차 출처 수집
def fetch_google_news(query: str, hl: str = "ko", gl: str = "KR", ceid: str = "KR:ko",
                      limit: int = 6, period: str = "7d") -> list[dict]:
    q = urllib.parse.quote(f"{query} when:{period}")
    url = f"https://news.google.com/rss/search?q={q}&hl={hl}&gl={gl}&ceid={ceid}"
    try:
        raw = http_get(url, timeout=25)
    except Exception as exc:  # noqa: BLE001
        log(f"  ! 뉴스 RSS 실패({query}): {exc}")
        return []
    out, seen = [], set()
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return []
    for item in root.iter("item"):
        title = strip_tags(item.findtext("title") or "")
        link = (item.findtext("link") or "").strip()
        pub = item.findtext("pubDate") or ""
        src = item.find("{*}source")
        source = strip_tags(src.text) if src is not None and src.text else ""
        if not title or title in seen:
            continue
        seen.add(title)
        if source and title.endswith(" - " + source):
            title = title[: -(len(source) + 3)]
        published = ""
        if pub:
            try:
                published = datetime.strptime(pub, "%a, %d %b %Y %H:%M:%S %Z").replace(
                    tzinfo=timezone.utc).astimezone(KST).strftime("%Y-%m-%d")
            except ValueError:
                published = pub[:16]
        out.append({"title": title, "url": link, "source": source, "published": published})
        if len(out) >= limit:
            break
    return out


def fetch_arxiv(query: str = "cat:cs.AI", limit: int = 4) -> list[dict]:
    url = ("http://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(query) +
           f"&sortBy=submittedDate&sortOrder=descending&max_results={limit}")
    try:
        raw = http_get(url, timeout=30)
        root = ET.fromstring(raw)
    except Exception as exc:  # noqa: BLE001
        log(f"  ! arXiv 실패: {exc}")
        return []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for entry in root.findall("a:entry", ns):
        title = strip_tags(entry.findtext("a:title", default="", namespaces=ns))
        summary = strip_tags(entry.findtext("a:summary", default="", namespaces=ns))
        link = entry.findtext("a:id", default="", namespaces=ns)
        pub = (entry.findtext("a:published", default="", namespaces=ns) or "")[:10]
        if title:
            out.append({"title": title, "url": link, "source": "arXiv", "published": pub,
                        "abstract": summary[:900]})
    return out


def extract_readable(url: str, limit: int = 1400) -> str:
    """기사 본문에서 문단 텍스트만 건져 옵니다(외부 라이브러리 없이)."""
    try:
        raw = http_get(url, timeout=20, retries=1)
    except Exception:  # noqa: BLE001
        return ""
    try:
        text = raw.decode("utf-8", "replace")
    except Exception:  # noqa: BLE001
        return ""
    text = re.sub(r"(?is)<(script|style|noscript|svg|figure|nav|footer|form)[^>]*>.*?</\1>", " ", text)
    chunks = re.findall(r"(?is)<p[^>]*>(.*?)</p>", text)
    out = []
    for c in chunks:
        s = strip_tags(c)
        if len(s) < 60:
            continue
        out.append(s)
        if sum(len(x) for x in out) > limit:
            break
    body = " ".join(out)
    return body[:limit]


def parse_rss_date(text: str) -> str:
    text = (text or "").strip()
    if not text:
        return ""
    for fmt in ("%a, %d %b %Y %H:%M:%S %Z", "%a, %d %b %Y %H:%M:%S %z", "%Y-%m-%dT%H:%M:%S%z",
                "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(text, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(KST).strftime("%Y-%m-%d")
        except ValueError:
            continue
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
    return m.group(0) if m else ""


def fetch_feed(url: str, name: str, limit: int = 8) -> list[dict]:
    try:
        raw = http_get(url, timeout=25)
        root = ET.fromstring(raw)
    except Exception as exc:  # noqa: BLE001
        log(f"  ! RSS 실패({name}): {exc}")
        return []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    items = list(root.iter("item"))
    if items:
        for it in items[:limit]:
            title = strip_tags(it.findtext("title") or "")
            link = (it.findtext("link") or "").strip()
            desc = strip_tags(it.findtext("description") or "")
            pub = parse_rss_date(it.findtext("pubDate") or "" or it.findtext("{http://purl.org/dc/elements/1.1/}date") or "")
            if title:
                out.append({"title": title, "url": link, "source": name, "published": pub,
                            "excerpt": desc[:1200], "kind": "RSS"})
        return out
    for entry in root.findall("a:entry", ns)[:limit]:
        title = strip_tags(entry.findtext("a:title", default="", namespaces=ns))
        link = entry.findtext("a:id", default="", namespaces=ns)
        desc = strip_tags(entry.findtext("a:summary", default="", namespaces=ns))
        pub = parse_rss_date(entry.findtext("a:published", default="", namespaces=ns))
        if title:
            out.append({"title": title, "url": link, "source": name, "published": pub,
                        "excerpt": desc[:1200], "kind": "RSS"})
    return out


# ---------------------------------------------------------------- 커뮤니티 인기글 (화제·트렌드)
# 일부 커뮤니티(에펨코리아 등)는 봇 표기 UA 를 430 으로 막습니다. 인기글 목록은
# 로그인 없이 공개된 첫 화면이므로, 목록을 읽을 때만 일반 브라우저 UA 로 한 번 더 시도합니다.
BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def http_get_html(url: str, timeout: int = 25, retries: int = 1) -> str:
    """공개 목록 페이지를 문자열로 읽습니다(브라우저 UA 우선, 실패하면 사내 UA)."""
    for ua in (BROWSER_UA, UA):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": ua,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8",
            })
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    import gzip
                    raw = gzip.decompress(raw)
                return raw.decode("utf-8", "ignore") if isinstance(raw, (bytes, bytearray)) else str(raw)
        except Exception:  # noqa: BLE001
            continue
    raise RuntimeError(f"GET 실패 {url}")


def fetch_community_sources(cfg: dict, limit: int = 1400) -> list[dict]:
    """커뮤니티 인기글 페이지를 오늘 날짜로 직접 읽어 근거 풀에 넣습니다.

    RSS 가 없는 곳(펨코·디시·더쿠·네이트판·엠팍·클리앙·보배드림·82쿡)은
    게시판 첫 화면을 읽어 '지금 올라온 글' 목록을 한 건으로 남깁니다.
    모델은 이 목록에서 오늘의 주제 하나를 고르고, 원문 주소를 sources 에 적습니다.
    """
    out = []
    for name, url in (cfg.get("community") or []):
        parts = []
        try:
            parts.append(extract_readable(url) or "")
        except Exception:  # noqa: BLE001
            pass
        try:
            parts.append(strip_tags(http_get_html(url)))
        except Exception as exc:  # noqa: BLE001
            log(f"  ! 커뮤니티 읽기 실패({name}): {exc}")
        text = max(parts, key=len) if parts else ""
        text = re.sub(r"[ \t]+", " ", text).strip()
        if len(text) < 200:
            log(f"  ! 커뮤니티 인기글 비어 있음({name})")
            continue
        out.append({"title": f"오늘 인기글 목록 — {name}", "url": url, "source": name,
                    "published": kst_now().strftime("%Y-%m-%d"),
                    "excerpt": text[:limit], "kind": "커뮤니티 인기글"})
    return out


def build_source_pool(cat_id: str, exclude: set[str] | None = None) -> list[dict]:
    """근거 자료 풀. exclude 에는 오늘 같은 섹션에서 이미 쓴 자료 URL 을 넣어
    하루 4편이 같은 톱기사를 다시 쓰는 일을 막는다(자료가 모자라면 무시한다)."""
    cfg = CATEGORIES[cat_id]
    pool: list[dict] = []
    fresh_cutoff = (kst_now() - timedelta(days=30)).strftime("%Y-%m-%d")
    for s in fetch_community_sources(cfg):
        pool.append(s)
    for key in cfg.get("feeds", []):
        url, name = FEEDS[key]
        if url == "ARXIV":
            pool += [dict(s, kind="논문", source="arXiv") for s in fetch_arxiv("cat:cs.AI OR cat:cs.LG", limit=6)]
        else:
            pool += fetch_feed(url, name, limit=7)
    # 헤드라인 신호 — 구글 뉴스는 헤드라인·매체·날짜만 주고 본문이 없다(본문 수치 인용 금지).
    # 본문이 있는 자료가 5건 미만일 때만 보탠다(사실성이 우선).
    solid = sum(1 for s in pool if s.get("excerpt"))
    if solid < 5:
        for q in (cfg.get("queries", []) or [])[:2] + (cfg.get("primary", []) or [])[:2]:
            for h in fetch_google_news(q, limit=3):
                pool.append({**h, "kind": "헤드라인만", "excerpt": ""})

    seen, uniq = set(), []
    for s in pool:
        key = re.sub(r"[\s\W]+", "", s.get("title", ""))[:50]
        if not key or key in seen:
            continue
        if s.get("published") and s["published"] < fresh_cutoff:
            continue  # 30일 넘은 자료는 쓰지 않는다(오래된 뉴스가 '오늘 기사'가 되는 사고 방지)
        seen.add(key)
        uniq.append(s)
    # 오늘 이미 쓴 자료(같은 섹션의 앞 편들)는 뺀다. 빠진 뒤 후보가 2건 미만이면 그대로 쓴다.
    exclude = exclude or set()
    if exclude:
        left = [s for s in uniq if s.get("url") not in exclude]
        if len(left) >= 2:
            uniq = left
    # 최근·연관성 점수로 고른다. 제목에 분야 키워드가 있으면 3점, 발췌에 있으면 1점.
    kws = cfg.get("keywords", []) + cfg.get("keywords_en", [])
    cutoff = (kst_now() - timedelta(days=6)).strftime("%Y-%m-%d")

    def score(s: dict) -> int:
        title = s.get("title", "")
        text = title + " " + (s.get("excerpt") or "")
        sc = sum(3 for k in kws if k.lower() in title.lower()) + sum(1 for k in kws if k.lower() in text.lower())
        # 커뮤니티 인기글은 이 섹션의 1차 자료라 키워드 점수와 무관하게 후보로 남긴다.
        if str(s.get("kind", "")).startswith("커뮤니티"):
            sc += 3
        if s.get("published", "") >= cutoff:
            sc += 2
        return sc

    uniq.sort(key=lambda s: (score(s), s.get("published", "")), reverse=True)
    # 분야 키워드가 걸린 자료를 앞에, 나머지는 뒤에 붙여 최대 9건을 쓴다(자료가 1건뿐인 사고 방지).
    relevant = [s for s in uniq if score(s) >= 3]
    rest = [s for s in uniq if s not in relevant]
    picked = (relevant + rest)[:9]
    for x in picked:
        x["_score"] = score(x)
    # 본문이 짧은 상위 4건은 원문 페이지에서 문단을 더 건져 온다.
    for s in picked[:4]:
        if len(s.get("excerpt", "")) < 400 and s.get("url", "").startswith("http"):
            body = extract_readable(s["url"])
            if len(body) > len(s.get("excerpt", "")):
                s["excerpt"] = body
    return picked


def format_sources(pool: list[dict]) -> str:
    lines = []
    for i, s in enumerate(pool, 1):
        kind = s.get("kind", "")
        warn = " [헤드라인만 — 본문 없음, 수치 인용 금지]" if kind == "헤드라인만" or not s.get("excerpt") else ""
        lines.append(
            f"[S{i}] ({s.get('published') or '날짜 미상'} · {s.get('source') or '출처 미상'} · {kind}){warn} {s['title']}\n"
            f"      {s['url']}\n"
            + (f"      발췌: {s['excerpt']}\n" if s.get("excerpt") else "")
        )
    return "\n".join(lines)


# ---------------------------------------------------------------- Gemini
class GeminiError(RuntimeError):
    pass


class QuotaExhausted(GeminiError):
    """모든 모델이 429·할당량 초과로 막힌 경우. 다음 회차로 넘기고 이번 회차는 저장만 한다."""


class ProviderDown(GeminiError):
    """키 자체가 막힌 경우(402 선불 크레딧 소진 · 403 권한). 이번 실행에서는 그 엔진을 건너뛴다."""


_pace_lock = threading.Lock()
_last_call = [0.0]


def _pace() -> None:
    """호출 간격을 조금 벌려 분당 요청 한도(RPM)에 부딪치지 않게 한다(429 폭주 방지)."""
    try:
        gap = float(os.environ.get("IB_GEMINI_MIN_INTERVAL", "2.5"))
    except ValueError:
        gap = 2.5
    with _pace_lock:
        wait = gap - (time.time() - _last_call[0])
        if wait > 0:
            time.sleep(wait)
        _last_call[0] = time.time()


_FAKE_PARTS = {
    "ko": [
        "## 고시 수치가 가리키는 지점",
        "자료에 따르면 지난달 기준금리는 3.25%로 유지됐고 가계대출 잔액은 1,900조원을 넘었다. "
        "은행권 주담대 금리는 4.1~4.6% 구간에서 움직였고, 신용대출 평균은 5.8%를 기록했다. "
        "이 숫자는 통장에서 빠지는 이자를 기준으로 가계가 어디에 서 있는지를 보여준다.",
        "## 수입 원가와 환율의 관계",
        "원·달러 환율이 1,342.7원일 때 1,000달러짜리 원료를 사오면 134만2,700원이 나간다. "
        "환율이 10원 오르면 같은 물량에 1만원이 더 붙고, 이는 도착원가와 판매가 사이의 마진을 그대로 깎는다.",
        "## 제도가 정한 조건",
        "금융위 고시는 만기와 상환 방식을 조건으로 못 박고 있다. 조건을 채우지 못하면 금리 상한이 적용되지 않아 "
        "실제 부담은 고시 문구보다 커진다. 계약서에서 확인해야 할 항목은 중도상환수수료와 인상 상한이다.",
        "## 확인되지 않은 부분",
        "다음 달 추가 인상 여부는 아직 확인되지 않았다. 자료에는 위원회 일정만 있고 결정 내용은 없다.",
    ],
    "en": [
        "## What the published figures actually say",
        "The policy rate held at 3.25% last month and household loan balances passed 1,900 trillion won, "
        "according to the central bank data cited in the sources. Mortgage rates moved between 4.1% and 4.6%, "
        "while unsecured borrowing averaged 5.8%. For a borrower in Seoul or in Ohio, the number that matters "
        "is the monthly payment, not the headline rate.",
        "## Why the exchange rate moves the invoice",
        "At 1,342.7 won to the dollar, a 1,000 dollar order of raw material costs 1.34 million won. "
        "A ten won move adds 10,000 won to the same shipment and takes the same amount out of the margin "
        "between landed cost and the price a buyer will pay.",
        "## The conditions written into the rule",
        "The regulator ties the rate cap to maturity and repayment terms. A contract that misses a condition "
        "loses the cap, so the real cost ends up above the published figure. The clauses to check are the "
        "prepayment penalty and the annual increase limit.",
        "## What is not confirmed",
        "Whether the next meeting raises rates again is not confirmed. The sources carry the calendar, "
        "not the decision.",
    ],
    "zh": [
        "## 公示数字指向的位置",
        "据资料来源, 上个月基准利率维持在3.25%, 家庭贷款余额超过1,900万亿韩元。抵押贷款利率在4.1%至4.6%之间波动, "
        "信用贷款平均利率为5.8%。对中国读者来说, 真正要看的是每月还款额和进口原料的到岸成本, 而不是标题上的利率。",
        "## 汇率如何改变账单",
        "按1美元兑1,342.7韩元计算, 1,000美元的原料订单需要支付134万2,700韩元。汇率上升10韩元, 同样一批货就要多付1万韩元, "
        "这部分钱直接从到岸价与售价之间的利润里扣掉。",
        "## 规则写死的条件",
        "监管机构把利率上限与期限、还款方式绑在一起。条件不满足时上限不适用, 实际负担就会高于公示数字。"
        "合同里需要逐条核对的是提前还款手续费和年度上调幅度。",
        "## 尚未确认的部分",
        "下次会议是否继续加息尚未确认。资料里只有日程, 没有决定内容。",
    ],
    "ja": [
        "## 公表された数字が指す場所",
        "資料によると、先月の基準金利は3.25%で据え置かれ、家計貸付残高は1,900兆ウォンを超えた。"
        "住宅ローン金利は4.1~4.6%の範囲で動き、信用貸付の平均は5.8%だった。"
        "日本の読者にとって重要なのは見出しの金利ではなく、毎月の返済額と輸入原料の着荷原価である。",
        "## 為替が請求額を変える理由",
        "1ドル=1,342.7ウォンなら、1,000ドルの原料発注には134万2,700ウォンがかかる。"
        "為替が10ウォン動けば同じ荷物に1万ウォンが上乗せされ、着荷原価と販売価格の間の利益からそのまま引かれる。",
        "## 制度が決めた条件",
        "規制当局は金利上限を期間と返済方式に結び付けている。条件を満たさない契約には上限が適用されず、"
        "実際の負担は公表値より大きくなる。契約書で確認すべきは繰上返済手数料と毎年の引上げ幅だ。",
        "## 確認されていない部分",
        "次回会合でさらに利上げするかは確認されていない。資料には日程だけがあり、決定内容はない。",
    ],
}


def _fake_response(prompt: str) -> str:
    """API 없이 파이프라인(원고 구조·커버 카드·빌드·SEO 점검)만 시험할 때 쓰는 고정 응답.

    IB_FAKE_GEMINI=1 일 때만 쓰이고, 이 원고로는 커밋하지 못하게 publish() 에서 막는다.
    """
    m = re.search(r"\[작성 언어\]\s*(ko|en|zh|ja)", prompt)
    lang = m.group(1) if m else "ko"
    parts = _FAKE_PARTS[lang]
    body = "\n\n".join(parts * 3)
    if lang == "ko":
        title = "기준금리 3.25% 유지, 가계 이자 부담이 달라지는 지점"
        deck = "가계대출 잔액 1,900조원과 주담대 4.1~4.6% 구간이 만나는 곳에서 실제 부담이 갈린다."
        summary = ["기준금리 3.25% 유지로 변동금리 대출의 이자 부담이 그대로 이어진다.",
                   "가계대출 잔액 1,900조원, 주담대 4.1~4.6% 구간이 실제 상환액을 가른다.",
                   "중도상환수수료와 인상 상한을 계약서에서 확인해야 한다."]
        tags = ["기준금리", "가계부채", "주택담보대출", "환율", "도착원가"]
    elif lang == "en":
        title = "A 3.25% policy rate and 1,900 trillion won of household debt"
        deck = "Mortgage rates of 4.1% to 4.6% decide what a borrower actually pays, not the headline rate."
        summary = ["The policy rate held at 3.25%, keeping variable-rate payments where they are.",
                   "Household loan balances passed 1,900 trillion won, with mortgages at 4.1% to 4.6%.",
                   "Prepayment penalties and annual increase limits are the clauses to check."]
        tags = ["policy rate", "household debt", "mortgage", "exchange rate", "landed cost"]
    elif lang == "zh":
        title = "基准利率维持3.25%, 家庭债务超过1,900万亿韩元"
        deck = "抵押贷款利率4.1%至4.6%决定实际还款额, 而不是标题上的基准利率。"
        summary = ["基准利率维持3.25%, 浮动利率贷款负担没有变化。",
                   "家庭贷款余额突破1,900万亿韩元, 抵押贷款利率处于4.1%至4.6%区间。",
                   "合同里要核对提前还款手续费与年度上调幅度。"]
        tags = ["基准利率", "家庭债务", "抵押贷款", "汇率", "到岸成本"]
    else:
        title = "基準金利3.25%据え置き、家計債務1,900兆ウォンが示すもの"
        deck = "住宅ローン金利4.1~4.6%の範囲が実際の返済額を決める。"
        summary = ["基準金利は3.25%で据え置かれ、変動金利の返済負担は変わらない。",
                   "家計貸付残高は1,900兆ウォンを超え、住宅ローンは4.1~4.6%で動く。",
                   "契約書では繰上返済手数料と毎年の引上げ幅を確認する必要がある。"]
        tags = ["基準金利", "家計債務", "住宅ローン", "為替", "着荷原価"]
    return json.dumps({
        "id_slug": "fake-pipeline-check",
        "title": title,
        "deck": deck,
        "summary": summary,
        "body": body,
        "tags": tags,
        "cover": {"label": "CHECK FILE 01", "word": "CHECK"},
        "readMinutes": 7,
        "sources": [],
        "fact_check": {"confirmed": ["시험용 고정 문장(API 미호출)"], "unconfirmed": ["실제 사실 아님 — 파이프라인 점검용"]},
    }, ensure_ascii=False)


def _call_gemini(prompt: str, max_output_tokens: int = 12000, json_mode: bool = True,
                 temperature: float = 0.85, timeout: int = 240, attempts: int = 2) -> tuple[str, str]:
    if os.environ.get("IB_FAKE_GEMINI") == "1":
        return _fake_response(prompt), "fake"
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise GeminiError("GEMINI_API_KEY 가 없습니다.")
    chain = [os.environ.get("GEMINI_MODEL", "").strip()] + MODEL_CHAIN
    chain = [m for i, m in enumerate(chain) if m and m not in chain[:i]]
    payload = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": temperature,
            "topP": 0.95,
            "maxOutputTokens": max_output_tokens,
            "thinkingConfig": {"thinkingBudget": 0},
        },
        "safetySettings": [
            {"category": c, "threshold": "BLOCK_ONLY_HIGH"} for c in [
                "HARM_CATEGORY_HARASSMENT", "HARM_CATEGORY_HATE_SPEECH",
                "HARM_CATEGORY_SEXUALLY_EXPLICIT", "HARM_CATEGORY_DANGEROUS_CONTENT",
            ]
        ],
    }
    if json_mode:
        payload["generationConfig"]["responseMimeType"] = "application/json"
    errors = []
    for model in chain:
        url = f"{API_ROOT}/models/{model}:generateContent?key={urllib.parse.quote(api_key)}"
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        for attempt in range(max(1, attempts)):
            _pace()
            try:
                req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    data = json.loads(r.read().decode("utf-8"))
                cand = (data.get("candidates") or [{}])[0]
                text = "".join(p.get("text", "") for p in (cand.get("content") or {}).get("parts", []))
                if not text.strip():
                    raise GeminiError(f"빈 응답(finishReason={cand.get('finishReason')})")
                return text, model
            except urllib.error.HTTPError as exc:
                detail = ""
                try:
                    detail = exc.read().decode("utf-8", "replace")[:200]
                except Exception:  # noqa: BLE001
                    pass
                errors.append(f"{model} HTTP {exc.code}: {detail}")
                if exc.code in (400, 403, 404):
                    break
                if exc.code in (429, 500, 503, 504):
                    if attempt >= max(1, attempts) - 1:
                        break
                    time.sleep([10, 25][min(attempt, 1)])
                    continue
                break
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{model} {type(exc).__name__}: {exc}")
                time.sleep(6)
    joined = " | ".join(errors[-3:])
    # 키 자체가 막힌 경우(402 크레딧 소진·403 권한)는 모델을 바꿔도 풀리지 않는다.
    if errors and all(("HTTP 402" in e or "HTTP 403" in e) for e in errors):
        raise ProviderDown("Gemini 크레딧·권한 차단: " + joined)
    # 모든 모델이 할당량(429/RESOURCE_EXHAUSTED)으로 막히면 조용히 멈추고 다음 회차로 넘긴다.
    if errors and all(("429" in e or "RESOURCE_EXHAUSTED" in e or "quota" in e.lower()) for e in errors):
        raise QuotaExhausted("할당량 소진: " + joined)
    raise GeminiError("모든 모델 실패: " + joined)


def _groq_tokens(text: str) -> int:
    """프롬프트·본문 길이로 토큰 수를 어림한다.

    2026-11-29 실측(한국어 자료 프롬프트 7,791자 → 3,334토큰)에 맞춰 2.3자/토큰으로 잡았다.
    너무 크게 잡으면 출력 여유(max_tokens)가 줄어 본문이 짧아지고, 너무 작으면 429를 받는다.
    """
    return int(len(text) / 2.3) + 80


def _groq_wait(need: int) -> int:
    """분당 토큰 창(GROQ_TPM)에 이번 호출 몫을 넣을 수 있을 때까지 기다린다.

    무료 플랜은 모델별 8,000 TPM 이라 원고 한 편(입력+출력 6,000~7,000 토큰)이면
    사실상 1분에 한 편꼴이다. 기다린 초를 돌려준다."""
    waited = 0
    while True:
        now = time.time()
        with _GROQ_LOCK:
            GROQ_WINDOW[:] = [(t, n) for t, n in GROQ_WINDOW if now - t < 60]
            used = sum(n for _, n in GROQ_WINDOW)
            if used + need <= GROQ_TPM - GROQ_TPM_MARGIN or not GROQ_WINDOW:
                GROQ_WINDOW.append((now, need))
                return waited
            oldest = min(t for t, _ in GROQ_WINDOW)
            sleep_for = max(2.0, 61 - (now - oldest))
        if waited > 300:
            return waited
        log(f"    · Groq 분당 토큰 창 대기 {sleep_for:.0f}초 (사용 {used:,} / 한도 {GROQ_TPM:,.0f})")
        time.sleep(sleep_for)
        waited += int(sleep_for)


def _call_groq(prompt: str, max_output_tokens: int = 12000, json_mode: bool = True,
               temperature: float = 0.85, timeout: int = 240, attempts: int = 2) -> tuple[str, str]:
    """Groq 무료 플랜(OpenAI 호환 chat/completions)으로 같은 원고를 생성한다."""
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        raise GeminiError("GROQ_API_KEY 가 없습니다.")
    chain = [os.environ.get("GROQ_MODEL", "").strip()] + GROQ_MODEL_CHAIN
    chain = [m for i, m in enumerate(chain) if m and m not in chain[:i]]
    est_in = _groq_tokens(prompt)
    errors = []
    for model in chain:
        budget = int(GROQ_TPM - GROQ_TPM_MARGIN - est_in)
        cap = min(int(max_output_tokens), budget, 16000)
        if cap < 1200:
            errors.append(f"{model} 건너뜀: 프롬프트 {est_in:,}토큰으로 분당 한도({GROQ_TPM:,.0f})에 출력 여유 없음")
            continue
        headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}", "User-Agent": UA}
        for attempt in range(max(1, attempts)):
            _pace()
            payload = {
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": temperature,
                "top_p": 0.95,
                "max_tokens": cap,
            }
            if json_mode:
                payload["response_format"] = {"type": "json_object"}
            if model.startswith("openai/gpt-oss"):
                # 추론 토큰이 출력 한도를 잡아먹지 않게 낮춘다(원고는 JSON 본문만 필요).
                payload["reasoning_effort"] = os.environ.get("GROQ_REASONING_EFFORT", "low")
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            _groq_wait(est_in + cap)
            try:
                req = urllib.request.Request(f"{GROQ_ROOT}/chat/completions", data=body, headers=headers)
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    data = json.loads(r.read().decode("utf-8"))
                choice = (data.get("choices") or [{}])[0]
                text = (choice.get("message") or {}).get("content") or ""
                if not text.strip():
                    raise GeminiError(f"빈 응답(finish_reason={choice.get('finish_reason')})")
                used = (data.get("usage") or {})
                log(f"    · Groq {model} OK — 토큰 입력 {used.get('prompt_tokens', '?')} / 출력 "
                    f"{used.get('completion_tokens', '?')} (max_tokens {cap})")
                return text, f"groq:{model}"
            except urllib.error.HTTPError as exc:
                detail = ""
                retry_after = 0
                try:
                    detail = exc.read().decode("utf-8", "replace")[:300]
                except Exception:  # noqa: BLE001
                    pass
                try:
                    retry_after = int(float(exc.headers.get("retry-after") or 0))
                except Exception:  # noqa: BLE001
                    retry_after = 0
                errors.append(f"{model} HTTP {exc.code}: {detail}")
                if exc.code in (401, 403, 402):
                    break
                if exc.code == 429:
                    # 분당 토큰 한도면 창이 비기를 기다리고 출력 한도를 낮춰 다시 시도한다.
                    if attempt >= max(1, attempts) - 1:
                        break
                    cap = max(1200, int(cap * 0.6))
                    time.sleep(min(max(retry_after, 20), 65))
                    continue
                if exc.code in (400, 404):
                    # 모델이 없거나 형식이 안 맞으면 다음 모델로 넘어간다.
                    break
                if exc.code in (500, 503, 504):
                    if attempt >= max(1, attempts) - 1:
                        break
                    time.sleep([8, 20][min(attempt, 1)])
                    continue
                break
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{model} {type(exc).__name__}: {exc}")
                time.sleep(5)
    joined = " | ".join(errors[-3:])
    if errors and all(("HTTP 429" in e or "HTTP 401" in e or "HTTP 403" in e or "HTTP 402" in e) for e in errors):
        raise QuotaExhausted("Groq 사용 불가(한도·키): " + joined)
    raise GeminiError("Groq 모든 모델 실패: " + joined)


def _call_openrouter(prompt: str, max_output_tokens: int = 12000, json_mode: bool = True,
                     temperature: float = 0.85, timeout: int = 240, attempts: int = 2) -> tuple[str, str]:
    """OpenRouter 무료 모델(기본 meta/muse-ember-1.1:free)로 같은 원고를 생성한다.

    Groq 가 하루 토큰 한도(TPD)에 닿았을 때만 쓰이는 3순위 엔진이다.
    무료 등급도 호출 한도가 있어 429 는 Groq 와 같이 쉬었다가 한 번 더 시도한다.
    """
    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        raise GeminiError("OPENROUTER_API_KEY 가 없습니다.")
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}",
               "User-Agent": UA,
               "HTTP-Referer": "https://insightbriefnews.com", "X-Title": "insight-brief-webzine"}
    cap_max = min(int(max_output_tokens), 16000)
    errors = []
    for model in OPENROUTER_MODEL_CHAIN:
        cap = cap_max
        for attempt in range(max(1, attempts)):
            payload = {
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": temperature,
                "top_p": 0.95,
                "max_tokens": cap,
            }
            if json_mode:
                payload["response_format"] = {"type": "json_object"}
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            try:
                req = urllib.request.Request(f"{OPENROUTER_ROOT}/chat/completions", data=body, headers=headers)
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    data = json.loads(r.read().decode("utf-8"))
                choice = (data.get("choices") or [{}])[0]
                text = (choice.get("message") or {}).get("content") or ""
                if not text.strip():
                    raise GeminiError(f"빈 응답(finish_reason={choice.get('finish_reason')})")
                used = (data.get("usage") or {})
                log(f"    · OpenRouter {model} OK — 토큰 입력 {used.get('prompt_tokens', '?')} / 출력 "
                    f"{used.get('completion_tokens', '?')} (max_tokens {cap})")
                return text, f"openrouter:{model}"
            except urllib.error.HTTPError as exc:
                detail = ""
                retry_after = 0
                try:
                    detail = exc.read().decode("utf-8", "replace")[:300]
                except Exception:  # noqa: BLE001
                    pass
                try:
                    retry_after = int(float(exc.headers.get("retry-after") or 0))
                except Exception:  # noqa: BLE001
                    retry_after = 0
                errors.append(f"{model} HTTP {exc.code}: {detail}")
                if exc.code in (401, 402, 403):
                    raise QuotaExhausted("OpenRouter 사용 불가(한도·키): " + " | ".join(errors[-2:]))
                if exc.code == 429:
                    if attempt >= max(1, attempts) - 1:
                        break
                    cap = max(1200, int(cap * 0.6))
                    time.sleep(min(max(retry_after, 20), 65))
                    continue
                if exc.code in (400, 404):
                    break
                if exc.code in (500, 503, 504):
                    if attempt >= max(1, attempts) - 1:
                        break
                    time.sleep([8, 20][min(attempt, 1)])
                    continue
                break
            except urllib.error.URLError as exc:
                errors.append(f"{model} 연결 실패: {exc}")
                time.sleep(5)
                break
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{model} {type(exc).__name__}: {exc}")
                break
    joined = " | ".join(errors[-3:])
    if errors and all(("HTTP 429" in e or "HTTP 401" in e or "HTTP 403" in e or "HTTP 402" in e) for e in errors):
        raise QuotaExhausted("OpenRouter 사용 불가(한도·키): " + joined)
    raise GeminiError("OpenRouter 모든 모델 실패: " + joined)


def call_gemini(prompt: str, max_output_tokens: int = 12000, json_mode: bool = True,
                temperature: float = 0.85, timeout: int = 240, attempts: int = 2) -> tuple[str, str]:
    """원고 생성 진입점 — Gemini(있으면·살아 있으면) → Groq 무료 → OpenRouter 무료 순서로 시도한다.

    호출부는 예전과 똑같이 call_gemini()만 부르면 되고, 어느 엔진이 답했는지는 두 번째 값으로 돌려준다.
    두 엔진이 모두 크레딧·키 문제로 막히면 QuotaExhausted(→ 이번 회차만 조용히 종료)로 올린다.
    """
    errs: list[str] = []
    if os.environ.get("GEMINI_API_KEY", "").strip() and not _GEMINI_DOWN[0]:
        try:
            return _call_gemini(prompt, max_output_tokens=max_output_tokens, json_mode=json_mode,
                                temperature=temperature, timeout=timeout, attempts=attempts)
        except QuotaExhausted:
            raise
        except ProviderDown as exc:
            _GEMINI_DOWN[0] = True
            errs.append(str(exc))
        except GeminiError as exc:
            errs.append(str(exc))
    if os.environ.get("GROQ_API_KEY", "").strip():
        try:
            return _call_groq(prompt, max_output_tokens=max_output_tokens, json_mode=json_mode,
                              temperature=temperature, timeout=timeout, attempts=attempts)
        except QuotaExhausted as exc:
            errs.append(str(exc))
        except GeminiError as exc:
            errs.append(str(exc))
    if os.environ.get("OPENROUTER_API_KEY", "").strip():
        try:
            return _call_openrouter(prompt, max_output_tokens=max_output_tokens, json_mode=json_mode,
                                    temperature=temperature, timeout=timeout, attempts=attempts)
        except QuotaExhausted as exc:
            errs.append(str(exc))
        except GeminiError as exc:
            errs.append(str(exc))
    raise QuotaExhausted("사용 가능한 엔진이 없습니다 — " + " | ".join(e[:300] for e in errs[-3:]))


def extract_json(text: str) -> dict:
    t = re.sub(r"^```(?:json)?\s*", "", text.strip())
    t = re.sub(r"\s*```$", "", t)
    dec = json.JSONDecoder()
    found, i = [], 0
    while True:
        i = t.find("{", i)
        if i < 0:
            break
        try:
            obj, end = dec.raw_decode(t, i)
            if isinstance(obj, dict):
                found.append(obj)
            i = max(end, i + 1)
        except json.JSONDecodeError:
            i += 1
    if not found:
        raise ValueError("JSON 없음")
    return max(found, key=lambda o: sum(len(str(v)) for v in o.values()))


# ---------------------------------------------------------------- 기사 쓰기
COMMUNITY_RULE = """
[커뮤니티 화제 기사 규칙 — 화제·트렌드 섹션]
- 근거 자료의 '오늘 인기글 목록 — (커뮤니티)'에는 여러 커뮤니티의 게시판 첫 화면이 들어 있다.
  그중 오늘 가장 뜨거운 주제 하나만 고른다. 두 곳 이상에서 같은 주제가 올라왔으면 그 사실을 근거로 쓴다.
- 게시글 제목·게시판 이름·게시 시각·조회·댓글 수는 목록에 보이는 그대로만 적는다. 보이지 않으면 적지 않는다.
- 닉네임·아이디·실명은 쓰지 않는다. '한 커뮤니티에서', '더쿠 HOT 게시판에서'처럼 게시판 단위로 적는다.
- 커뮤니티의 주장과 확인된 사실을 구분한다. 확인된 사실은 규정·공시·통계·공식 발표로만 뒷받침하고 출처를 밝힌다.
- 양쪽 시각을 한 절에서 함께 다룬다. 한쪽을 조롱하거나 편들지 않는다.
- 본문 한 절에 '오늘 커뮤니티에서 올라온 것' 목록을 4~6건 넣는다. 각 항목은
  '커뮤니티 게시판 — 제목 (시각 · 조회/댓글)' 형식의 한 줄로 쓰고, 그 줄 끝에 원문 주소 링크를 단다.
- sources 에는 인용한 커뮤니티 게시판 주소와, 사실 확인에 쓴 공식·보도 자료를 함께 넣는다.
"""


PROMPT = """[작성 언어] ko — 본문·제목·소제목·요약·태그를 모두 한국어로 쓴다.
당신은 탐사 웹진 '인사이트 브리프'(insightbriefnews.com)의 {label} 담당 기자다.
오늘 {date} 자 {label} 기사 1편을 쓴다. 문체와 구성은 이 매체의 탐사보도 표준 기사
'유럽 복지의 청구서 — 프랑스가 남긴 세 개의 숫자'(2026-11-22)과 같은 톤을 지킨다.

[이 기사의 각도]
{angle}
{community_rule}
[이 기사가 다룰 주제 — 이 하나만 깊게 쓴다]
{main_item}
다른 자료는 이 주제의 배경·대조·계산에만 쓰고, 관계없는 사건을 한 기사에 묶지 않는다.

[매체 표준 문체 — 반드시 지킨다]
1. 제목: '큰 그림 — 구체적 대상과 숫자' 구조로, 엠대시( — )를 반드시 하나 넣는다.
   앞절은 이 사안을 부르는 명사(청구서·계산서·문턱·격차·빈자리·세 번째 경고 등),
   뒤절은 기관·국가·집단과 숫자다. 22~46자. 맨 앞 날짜·'충격'·'경악'·물음표·느낌표 금지.
2. 리드(deck): 서로 다른 숫자 3개를 먼저 나열하고, 마지막 한 문장으로 이 기사가 무엇을
   맞춰봤는지 못 박는다. 예) '사회보호 지출 23%, 프랑스 31.9%, 공공지출 57.2%.
   OECD·EU·IMF 공식 수치로 복지 모델의 재정 부담과 성장 정체를 맞춰봤다.'
3. 첫 문단은 소제목 없이 2~3문장. 핵심 모순을 한 문장으로 세우고 근거의 출처를 밝힌다.
   '알아보겠습니다·살펴보겠습니다' 같은 도입과 인사말은 쓰지 않는다.
4. 소제목은 정확히 `##` 두 개로 시작하는 H2 5개다(###·#### 금지, 번호·기호 붙이지 않음).
   질문형('유럽은 GDP의 몇 %를 복지에 쓰나')이나 단정형('복지가 나쁜 게 아니라, 재원이 문제다')으로 쓴다.
   소제목 줄 다음에는 반드시 빈 줄 하나를 두고 본문을 시작한다(소제목과 본문을 한 줄에 붙이지 않는다).
   각 절은 2~4문단이고, 첫 문단은 3문장 이내로 끊는다(한 문장은 80자 이내).
5. 모든 문단에 기관명·수치·시점을 함께 쓴다.
   예) '프랑스 공공지출은 2025년 GDP의 57.2%로 EU 평균보다 7.7%포인트 높다(OECD, 2026년 9월).'
6. 비교표 1개 이상: '| 항목 | 값 | 기준일 |' 형식의 마크다운 표로 같은 지표를 나라별·
   연도별로 나란히 놓아 격차를 드러낸다. 표 아래 한 문장으로 그 숫자가 뜻하는 바를 적는다.
   가능하면 한국·미국·일본·중국 4개국 모두의 연관 수치·영향·대응을 본문과 비교표에 함께 엮어
   4개국 독자 모두가 자기 나라 이야기처럼 읽히게 한다.
7. 인용 1개: 자료에 실제 문장이 있을 때만 '> "인용"' 다음 줄에 '> — 기관, 발표일'로 적는다.
   자료에 없는 인용을 만들지 않는다.
8. 균형 문단 1개: 반대 논거나 정책의 성과를 수치로 인정한 뒤 쟁점을 다시 좁힌다.
9. 마지막 절은 한국 독자가 통장·계약서·고시에서 확인할 지점으로 맺고,
   '다만 ~은 전망이며 ~에 따라 달라질 수 있다'로 한계를 밝힌다.
10. 분량은 공백 제외 2,000~2,600자. 문단은 3~4문장. 불릿 목록(-, *)은 쓰지 않는다.
11. 같은 내용을 다른 말로 반복하지 않는다. 모든 문장은 새로운 수치·비교·인과를 하나씩 진전시킨다.

[바로가기할 무료 툴 — 본문 마지막 절에서 자연스럽게 1번 링크]
{tool_name}: {tool_url}
(링크 앞 문구는 '{tool_verb}'로 시작한다. 이 기사 내용과 관계없는 툴 링크는 넣지 않는다.)

[확장 링크 — 아래가 있으면 본문 맨 끝 '더 보기' 문장에 1번 언급한다]
{channels}

[근거 자료 — 이 목록 밖의 사실·수치·인용은 쓰지 않는다]
{sources}

[최근에 이미 다룬 제목 — 같은 사건을 또 쓰지 말고 다른 각도로]
{recent}

[근거·사실 규칙 — 어기면 발행하지 않는다]
- 근거 자료에 없는 금액·비율·건수·기간·인원을 쓰지 않는다. 계산해 만든 숫자는 자료 값만으로 성립해야 하고,
  합계가 구성 값의 합과 맞아야 한다(예: 관세 7% + 부가세 8% + 운임 5% = 20%).
- 오늘({date})보다 뒤의 날짜는 '예정·계획·전망'으로만 쓴다. 이미 일어난 일처럼 쓰지 않는다
  (금지 예: '유럽연합은 12월 1일 보고서를 공개했다').
- 한 문장 안에서 같은 지표에 서로 다른 값을 쓰지 않는다. '유지'라면서 '상승'이라고 쓰지 않는다.
- 자료를 [S1]·[S2] 같은 번호로 부르지 않는다. 매체·기관 이름으로 쓴다.
- '장면을 설명하는 …'·'이미지 캡션 1줄' 같은 지시문 글자를 본문에 남기지 않는다.
  이미지 캡션은 이 기사의 실제 장면을 한국어 한 줄로 쓴다. 소제목에 '미상'을 남기지 않는다.
- 확인할 수 없는 발표일은 추정해 적지 말고, 그 문장을 빼거나 연·월까지만 쓴다.

[세부 규칙]
- '헤드라인만'으로 표시된 자료는 제목만 본 것이므로 그 안의 숫자를 인용하지 않는다(사실관계만 참고).
- 확인되지 않은 부분은 '확인되지 않음'이라고 본문에 적고 fact_check 에도 남긴다.
- 본문 두 번째 표(또는 3번째 H2 절) 뒤에 이미지 한 줄: ![장면을 설명하는 한국어 캡션 1줄](assets/img/articles/{article_id}.jpg)
- summary: 3문장(각 80~140자). 각 문장에 숫자와 시점을 넣고, 첫 문장은 규모, 둘째는 격차·원인, 셋째는 귀결로 쓴다.
- tags: 6~10개(고유명사·지표명·기관명 위주).
- cover: {{"label": "{label_en} FILE NN", "word": "영문 대문자 키워드 1개"}} (NN은 01~99).
- id_slug: 기사 주소에 쓸 영문 소문자·하이픈 3~6단어(예: bok-rate-hold-dec-2026).
- sources: 실제로 근거로 쓴 자료만 8~10개. {{"name": "매체·기관(발표일) — 문서명", "url": "원문 주소", "note": "이 자료에서 가져온 수치 한 줄"}}
- fact_check: {{"confirmed": ["자료로 확인한 사실 4~6개(수치·시점 포함)"], "unconfirmed": ["자료에 없어 단정하지 않은 것 1~3개"]}}
- image_brief: 표지 일러스트용 영문 장면 설명 1문장. 이 기사의 상징물(서류·동전·장부·원료 드럼·컨테이너·칩·바이알·집·송전탑 중 해당)과 배경(유럽 광장·부두·플랜트·도시·실험실·무대)을 구체적으로 적는다. 예: "a tall stack of sealed official envelopes beside piles of coins on a stone plaza in front of a baroque European square, overcast sky"

[절대 금지]
- '결론적으로', '시사한다', '방증한다', '주목된다', '~할 전망이다', '가능성이 높다', '~라고 할 수 있다' 같은 상투적 마무리·전망 문장을 쓰지 않는다.
- 실제 개인 이름, 실제 회사명, 특정 동네·주소, 연락처, 개인의 재무 상황을 쓰지 않는다.
필요하면 '○○상사', '한 중소 수입업체'처럼 일반화한다. 투자 권유·매수 추천도 쓰지 않는다.

[출력] 아래 키만 가진 JSON 하나만 출력한다. 설명 텍스트는 넣지 않는다.
{{"id_slug": "", "title": "", "deck": "", "summary": ["", "", ""], "body": "",
 "tags": [], "cover": {{"label": "", "word": ""}}, "readMinutes": 9,
 "sources": [], "fact_check": {{"confirmed": [], "unconfirmed": []}}, "image_brief": ""}}
"""


# ---------------------------------------------------------------- 국가별 별도 원고
# 한국어판을 그대로 번역하지 않고, 같은 근거 자료로 그 나라 독자(통화·제도·사례)를
# 기준으로 다시 씁니다. 한국어판은 사실·수치의 기준점으로만 보여 줍니다.
PROMPT_LANG = """[작성 언어] {lang} — 제목·부제·소제목·요약·태그를 모두 {lang_name}로 쓴다. 한국어를 남기지 않는다.
당신은 탐사 웹진 '인사이트 브리프'(insightbriefnews.com)의 {label} 담당 기자다.
오늘 {date} 자 {label} 기사를 {lang_name}로 쓴다. 독자는 {audience}.
문체와 구성은 이 매체의 탐사보도 표준 기사(제목 '큰 그림 — 구체적 대상과 숫자', 숫자 3개 리드,
분석 소제목 5개, 비교표, 균형 문단, 한국 독자용 시사점)와 같은 톤을 지킨다.

[이 기사가 다룰 주제 — 한국어판과 같은 사건 하나만]
{main_item}

[한국어판 — 사실·수치의 기준점. 번역하지 말고, 이 나라 독자에게 필요한 관점·사례·통화로 다시 쓴다]
제목: {ko_title}
부제: {ko_deck}
요약: {ko_summary}
본문:
{ko_body}

[현지 맥락 — 이 나라 독자가 자기 돈과 제도로 읽도록]
{context}
{glossary_line}
[통화·환산]
{fx_note}

[근거 자료 — 이 목록 밖의 사실·수치·인용은 쓰지 않는다]
{sources}

[매체 표준 문체 — 반드시 지킨다]
1. 제목: '큰 그림 — 구체적 대상과 숫자'. 엠대시( — )를 반드시 하나 넣는다.
   맨 앞 날짜 금지, 물음표·느낌표 금지. {title_rule}
2. 리드(deck): 서로 다른 숫자 3개를 먼저 나열하고 마지막 한 문장으로 이 기사가 무엇을 맞춰봤는지 못 박는다.
3. 첫 문단은 소제목 없이 2~3문장. 핵심 모순을 한 문장으로 세우고 근거 출처를 밝힌다.
4. 소제목은 정확히 `##` 두 개로 시작하는 H2 5개(###·#### 금지). 번호 없이 질문형이나 단정형. 각 절은 2~4문단이고 첫 문단은 3문장 이내.
5. 모든 문단에 기관명·수치·시점을 함께 쓴다.
6. 비교표 1개 이상: '| 항목 | 값 | 기준일 |' 형식. 같은 지표를 나라별·연도별로 나란히 놓는다.
7. 인용 1개: 자료에 실제 문장이 있을 때만 '> "quote"' 와 '> — 기관, 발표일'. 없는 인용을 만들지 않는다.
8. 균형 문단 1개: 반대 논거나 정책의 성과를 수치로 인정한 뒤 쟁점을 다시 좁힌다.
9. 마지막 절: 그 나라 독자의 통장·계약서·고시에서 확인할 지점으로 맺고, 추정과 전망의 한계를 밝힌다.
10. 분량 {target}. 문단은 3~4문장. 불릿 목록(-, *) 금지.
11. 같은 내용을 다른 말로 반복하지 않는다.

[바로가기할 무료 툴 — 본문 마지막 절에서 자연스럽게 1번 링크]
{tool_name}: {tool_url}

[근거·사실 규칙 — 어기면 발행하지 않는다]
- 근거 자료에 없는 금액·비율·건수·기간을 쓰지 않는다. 합계가 구성 값의 합과 맞아야 한다.
- 오늘({date})보다 뒤의 날짜를 이미 일어난 일처럼 쓰지 않는다(예정·계획·전망만).
- 한 문장 안에서 '유지'라면서 '상승'이라고 쓰지 않는다. 같은 지표에 다른 값을 쓰지 않는다.
- 자료를 [S1]처럼 번호로 부르지 않고, 지시문 글자·'미상'을 남기지 않는다.

[세부 규칙]
- 한국어판에 있는 수치는 그대로 쓴다(임의로 바꾸지 않는다). 환산할 때는 위 환율만 쓰고 '기준일'을 밝힌다.
- '헤드라인만'으로 표시된 자료는 제목만 본 것이므로 그 안의 숫자를 인용하지 않는다.
- 확인되지 않은 부분은 본문에 그 사실을 적고(예: not confirmed / 尚未确认 / 未確認) fact_check 에도 남긴다.
- 본문 3번째 H2 절 뒤에 이미지 한 줄: ![그 나라 말로 쓴 장면 설명 1줄](assets/img/articles/{article_id}.jpg)
- summary: 3문장(각 숫자 포함). deck: 숫자 3개 + 한 문장. tags: 6~10개(그 나라 말).
- cover: {{"label": "{label_en} FILE NN", "word": "대문자 핵심어 1개"}} (NN은 01~99).
- fact_check: {{"confirmed": ["자료로 확인한 사실 4~6개"], "unconfirmed": ["자료에 없어 단정하지 않은 것 1~3개"]}} — {lang_name}로.

[절대 금지]
- 상투적 마무리·전망 문장: {cliche}
- 실제 개인 이름, 실제 회사명, 특정 동네·주소, 연락처, 개인의 재무 상황. 필요하면 일반화한다. 투자 권유·매수 추천 금지.
- 한국어판을 줄줄이 직역한 티가 나는 문장·문단 구조. 문장 순서와 예시는 이 나라 독자 기준으로 다시 짠다.
- 한국어 글자·한국어 표현을 제목이나 본문에 남기는 것.

[출력] 아래 키만 가진 JSON 하나만 출력한다. 설명 텍스트는 넣지 않는다.
{{"title": "", "deck": "", "summary": ["", "", ""], "body": "",
 "tags": [], "cover": {{"label": "", "word": ""}}, "readMinutes": 9,
 "fact_check": {{"confirmed": [], "unconfirmed": []}}}}
"""


HANGUL_RE = re.compile(r"[가-힣]")


def fx_note(lang: str) -> str:
    """시토판에 기록된 고시 환율을 프롬프트에 근거로 준다(임의 환산 금지)."""
    market = load_json(DATA / "market.json", {}) or {}
    rows = {r.get("code"): r for r in (market.get("oilFx") or []) if isinstance(r, dict)}
    asof = market.get("asOf") or "기준일 미상"
    usd, cny, jpy = rows.get("USD/KRW"), rows.get("CNY/KRW"), rows.get("JPY/KRW")
    ko = "자료에 나온 원화(₩) 금액을 그대로 쓴다. 달러·유로 표기는 자료에 있을 때만 쓴다."
    if lang == "en":
        if usd and isinstance(usd.get("price"), (int, float)):
            return (f"The only conversion basis you may use is 1 USD = {usd['price']:,.1f} KRW "
                    f"(insightbriefnews.com market board, as of {asof}). Write converted amounts as 'approximately' "
                    f"and name that date. Do not use any other exchange rate.")
        return "Use the currency as printed in the sources; do not convert on your own."
    if lang == "zh":
        if cny and isinstance(cny.get("price"), (int, float)):
            return (f"只能用这一汇率换算: 1元人民币 = {cny['price']:,.2f}韩元(本站行情板 {asof} 公布)。"
                    f"换算后的金额写成“约”并注明该日期, 不得使用其他汇率。")
        return "货币单位按资料原样引用, 不要自行换算。"
    if lang == "ja":
        if jpy and isinstance(jpy.get("price"), (int, float)):
            return (f"換算に使えるのは 100円 = {jpy['price']:,.2f}ウォン(当サイトの市況ボード {asof} 時点)のみ。"
                    f"換算額は「約」と書いてその日付を添える。ほかのレートは使わない。")
        return "通貨は資料のまま引用し、独自に換算しない。"
    return ko


def measure_body(text: str, lang: str) -> tuple[int, str]:
    if lang == "en":
        return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", text or "")), "words"
    return count_chars_no_space(text), "chars"


def shorten(text: str, limit: int = 1800) -> str:
    t = re.sub(r"\s+", " ", text or "").strip()
    return t[:limit]


def make_variant(article: dict, cat_id: str, lang: str, pool: list[dict]) -> dict | None:
    """그 나라 독자용 원고 한 편. 실패하면 None(그 언어는 기존 기계번역으로 매워진다)."""
    spec = LANGS[lang]
    cfg = CATEGORIES[cat_id]
    label = cfg.get(f"label_{lang}") or cfg.get("label_en") or cfg["label"]
    tool_name, tool_url = cfg["tool"]
    ko_body = re.sub(r"!\[[^\]]*\]\([^)]*\)\s*", "", article.get("body") or "")
    prompt = PROMPT_LANG.format(
        lang=lang, lang_name=spec["name"], label=label, label_en=cfg["label_en"],
        date=kst_now().strftime("%Y-%m-%d"), audience=spec["audience"],
        main_item=f"{pool[0]['title']} ({pool[0].get('source') or '출처'} · {pool[0].get('published') or '날짜 미상'})",
        ko_title=article.get("title", ""), ko_deck=article.get("deck", ""),
        ko_summary=" / ".join(article.get("summary") or []), ko_body=shorten(ko_body, 3200),
        context=spec["context"], fx_note=fx_note(lang), sources=format_sources(pool),
        glossary_line=("\n[고정 용어 — 이 표기를 그대로 쓴다(다른 뜻으로 옮기지 않는다)]\n" + spec["glossary"] + "\n") if spec.get("glossary") else "",
        tool_name=tool_name, tool_url=tool_url, target=spec["target"],
        title_rule=spec["title_rule"], cliche=", ".join(spec["cliche"]),
        article_id=article["id"],
    )
    data = extract_json(call_gemini(prompt, max_output_tokens=14000, timeout=120, attempts=1)[0])

    # 분량 미달이면 한 번만 확장을 청한다(자료에 근거한 절을 덧붙이기).
    have, unit = measure_body(data.get("body", ""), lang)
    if have < spec["min_chars" if lang != "en" else "min_words"]:
        try:
            extra = (prompt + f"\n\n[확장] 직전 초안은 {have}{unit}로 분량이 부족하다. 기존 문장은 지우지 말고 "
                     f"자료에 근거한 H2 절을 본문 끝에 붙여 {spec['target']}로 만든다. 같은 키를 가진 JSON 전체를 다시 출력한다.\n"
                     + json.dumps({k: data.get(k) for k in ("title", "deck", "summary", "body")},
                                  ensure_ascii=False)[:12000])
            d2 = extract_json(call_gemini(extra, max_output_tokens=14000, timeout=120, attempts=1)[0])
            if measure_body(d2.get("body", ""), lang)[0] > have:
                data = d2
        except QuotaExhausted:
            raise
        except Exception as exc:  # noqa: BLE001
            log(f"    · {lang} 확장 생략: {exc}")

    body = clean_body(data.get("body", ""), article["id"], alt=spec["img_alt"])
    # 한국어가 섞이면 그 언어판으로 내보내지 않는다(번역으로 매운다).
    if HANGUL_RE.search((data.get("title") or "") + body):
        log(f"    ! {lang} 원고에 한국어가 섞여 기계번역으로 대체합니다")
        return None
    cliche = [p for p in spec["cliche"] if p in body or p in (data.get("title") or "")]
    if cliche:
        log(f"    · {lang} 상토어 {cliche} — 재작성 1회")
        try:
            d3 = extract_json(call_gemini(prompt + "\n\n[재작성] 다음 상토어가 남았다: " + ", ".join(cliche)
                                          + ". 사실과 수치 중심으로 다시 쓰고 그 표현은 삭제한다.",
                                          max_output_tokens=14000, timeout=120, attempts=1)[0])
            body3 = clean_body(d3.get("body", ""), article["id"], alt=spec["img_alt"])
            if body3 and not HANGUL_RE.search((d3.get("title") or "") + body3):
                data, body = d3, body3
        except QuotaExhausted:
            raise
        except Exception:  # noqa: BLE001
            pass
    if find_violations(data):
        log(f"    ! {lang} 금지 문자열 — 기계번역으로 대체합니다")
        return None
    tool_name, tool_url = cfg["tool"]
    if tool_url not in body:
        body += f"\n\n{tool_url}"
    fc = data.get("fact_check") if isinstance(data.get("fact_check"), dict) else {}
    block = {
        "title": (data.get("title") or "").strip(),
        "deck": (data.get("deck") or "").strip(),
        "summary": [s for s in (data.get("summary") or []) if isinstance(s, str)][:3],
        "body": body,
        "tags": [t for t in (data.get("tags") or []) if isinstance(t, str)][:10],
        "cover": data.get("cover") or {"label": cfg["label_en"] + " FILE", "word": cfg["label_en"]},
        "readMinutes": int(data.get("readMinutes") or max(5, measure_body(body, lang)[0] // 400)),
        "author": spec["author"],
        "authorRole": spec["author"],
        "factCheck": {
            "title": spec["fc_title"],
            "confirmed": [x for x in (fc.get("confirmed") or []) if isinstance(x, str)][:6],
            "unconfirmed": [x for x in (fc.get("unconfirmed") or []) if isinstance(x, str)][:4],
        },
    }
    # 그 나라 말로도 표준 문체(엠대시 제목·숫자 3개 리드·비교표)를 지켰는지 한 번 본다.
    probs = style_problems({**data, "body": body}, lang)
    probs = [x for x in probs if "분량" not in x]
    if probs:
        log(f"    · {lang} 문체 기준 미달({'; '.join(probs)}) — 한 번 다시 쓴다")
        try:
            d5 = extract_json(call_gemini(
                prompt + "\n\n[재작성] 직전 초안이 문체 기준에서 벗어났다: " + "; ".join(probs)
                + ". 제목에 엠대시( — )를 넣고, 리드는 숫자 3개 + 한 문장, 비교표 1개 이상, "
                  "H2 소제목 5개, 불릿 금지로 JSON 전체를 다시 출력한다.")[0])
            body5 = clean_body(d5.get("body", ""), article["id"], alt=spec["img_alt"])
            if body5 and not HANGUL_RE.search((d5.get("title") or "") + body5):
                data, body = d5, body5
        except QuotaExhausted:
            raise
        except Exception:  # noqa: BLE001
            pass
    if not block["title"] or not block["body"]:
        return None
    vblocks = content_gate(block, cfg, kst_now().strftime("%Y-%m-%d"), lang)
    if vblocks:
        log(f"    ! {lang} 원고가 품질 게이트에 걸려 기계번역으로 대체합니다 — "
            + "; ".join(vblocks[:4]))
        return None
    return block


def attach_variants(article: dict, cat_id: str, pool: list[dict], langs: list[str]) -> dict[str, dict]:
    """en·zh·ja 원고를 병렬로 쓴다. 한 언어가 실패해도 나머지는 그대로 쓴다."""
    todo = [l for l in langs if l != "ko" and l in LANGS]
    if not todo:
        return {}
    out: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=min(3, len(todo))) as ex:
        futs = {l: ex.submit(make_variant, article, cat_id, l, pool) for l in todo}
        for lang, fut in futs.items():
            try:
                blk = fut.result()
            except QuotaExhausted as exc:
                # 한 언어의 할당량 소진으로 한국어 원고까지 버리지 않는다.
                log(f"    ! {lang} 할당량 소진 — 이 언어만 건너뜁니다: {exc}")
                continue
            except Exception as exc:  # noqa: BLE001
                log(f"    ! {lang} 원고 실패: {exc}")
                continue
            if blk:
                out[lang] = blk
                log(f"    + {lang} 원고 {measure_body(blk['body'], lang)[0]}자 — {blk['title'][:52]}")
    return out


def recent_titles(articles: list[dict], category: str, days: int = 7) -> list[str]:
    cutoff = (kst_now() - timedelta(days=days)).strftime("%Y-%m-%d")
    out = []
    for a in articles:
        if a.get("category") != category:
            continue
        if (a.get("date") or "") < cutoff:
            continue
        out.append(f"- {a.get('title')}")
        if len(out) >= 10:
            break
    return "\n".join(out) or "- (없음)"


CLICHE_SWAP = [
    ("을 시사한다", "을 보여준다"), ("를 시사한다", "를 보여준다"), ("시사한다", "보여준다"),
    ("을 방증한다", "을 뒷받침한다"), ("를 방증한다", "를 뒷받침한다"), ("방증한다", "뒷받침한다"),
    ("결론적으로, ", ""), ("결론적으로 ", ""), ("주목된다", "눈에 띈다"),
    ("라고 할 수 있다", "이다"), ("할 전망이다", "할 것으로 보인다"),
    ("가능성이 높다", "가능성이 있다"),
]


def scrub_cliches(text: str) -> str:
    """상투적 AI 마무리 표현을 남기지 않는다(모델이 재작성에서도 놓칠 때의 마지막 그물)."""
    for a, b in CLICHE_SWAP:
        text = text.replace(a, b)
    return text


def normalise_headings(body: str) -> str:
    """소제목을 `##` 한 단계로 맞추고, 소제목과 본문이 한 줄에 붙은 것도 떼어 놓는다."""
    out: list[str] = []
    for line in body.split("\n"):
        if re.match(r"^\s{0,3}#{2,6}\s*\S", line):
            text = re.sub(r"^\s{0,3}#{2,6}\s*", "", line).strip()
            text = re.sub(r"^\d+[.)]\s*", "", text)
            text = re.sub(r"^[①-⑳]\s*", "", text)
            # '소제목? 본문…' 처럼 한 줄에 붙은 경우 소제목에서 끊는다.
            head, rest = text, ""
            m = re.match(r"^(.{6,60}?\?)\s+(.+)$", text)
            if m:
                head, rest = m.group(1), m.group(2)
            else:
                m2 = re.match(r"^([^.!?]{6,40}(?:한계|지점|구조|문제|이유|조건|배경|계산|비교|전망|의미|원인))\s+(.+)$", text)
                if m2:
                    head, rest = m2.group(1), m2.group(2)
                    # '전망 한계 가계와…' 처럼 소제목 낱말이 본문 앞에 남으면 소제목 쪽으로 되돌린다.
                    first, _, tail = rest.partition(" ")
                    if first in ("한계", "지점", "구조", "문제", "이유", "조건", "배경", "전망", "의미", "원인") and tail:
                        head, rest = head + " " + first, tail
            if out and out[-1].strip():
                out.append("")
            out.append("## " + head.strip())
            out.append("")
            if rest.strip():
                out.append(rest.strip())
            continue
        out.append(line)
    # 소제목 바로 아래에 한 낱말만 남은 줄('한계' 등)은 소제목 끝으로 붙인다.
    merged: list[str] = []
    for line in out:
        cur = line.strip()
        if cur in ("한계", "지점", "구조", "문제", "이유", "조건", "전망", "의미", "원인"):
            last = next((i for i in range(len(merged) - 1, -1, -1) if merged[i].strip()), None)
            if last is not None and merged[last].startswith("## "):
                merged[last] = merged[last] + " " + cur
                continue
        merged.append(line)
    return "\n".join(merged)


def clean_body(body: str, article_id: str, alt: str = "기사 주제를 보여 주는 에디토리얼 이미지") -> str:
    body = (body or "").replace("\r\n", "\n").strip()
    body = normalise_headings(body)
    body = scrub_cliches(body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    # 이미지 경로 강제: 본문에 이미지 한 줄이 없으면 첫 문단 뒤에 넣는다.
    # alt 문구는 그 언어로 넣어야 외국어판에 한국어가 섞이지 않는다.
    img = f"(assets/img/articles/{article_id}.jpg)"
    body = re.sub(r"\]\((?:../)*assets/img/articles/[^)]*\)", "]" + img, body)
    if "assets/img/articles/" not in body:
        parts = body.split("\n\n", 1)
        body = parts[0] + f"\n\n![{alt}]{img}" + (
            "\n\n" + parts[1] if len(parts) > 1 else "")
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body


def find_violations(obj) -> list[str]:
    text = json.dumps(obj, ensure_ascii=False)
    return [w for w in DENYLIST if w in text]


def count_chars_no_space(text: str) -> int:
    return len(re.sub(r"\s+", "", text or ""))


def slug_of(text: str) -> str:
    s = re.sub(r"[^a-z0-9-]+", "-", (text or "").lower()).strip("-")
    s = re.sub(r"-{2,}", "-", s)
    return s[:60].strip("-") or "brief"


STYLE_MIN_NO_SPACE = 2000


def style_problems(data: dict, lang: str = "ko") -> list[str]:
    """탐사보도 표준 문체(제목 엠대시·숫자 3개 리드·H2 5개·비교표·불릿 금지)에서 벗어난 점."""
    problems: list[str] = []
    title = (data.get("title") or "").strip()
    deck = (data.get("deck") or "").strip()
    body = data.get("body") or ""
    if "—" not in title and "–" not in title:
        problems.append("제목에 엠대시( — ) 구조가 없다")
    measured = re.findall(r"\d+(?:[.,]\d+)?\s*(?:%|％|퍼센트|포인트|원|달러|유로|엔|위안|배)", deck)
    if len(re.findall(r"\d", deck)) < 3 or len(measured) < 2:
        problems.append("리드에 숫자 3개가 나열되지 않았다")
    h2 = re.findall(r"^#{2,6}\s+\S", body, flags=re.M)
    if len(h2) < 4:
        problems.append(f"소제목이 {len(h2)}개뿐이다(5개 필요)")
    if not re.search(r"^\|.+(?:\|\s*[-:]+\s*\|)", body, flags=re.M):
        problems.append("비교표(마크다운 표)가 없다")
    if re.search(r"^\s*[-*]\s+\S", body, flags=re.M):
        problems.append("불릿 목록이 들어갔다(문단으로 바꿔야 한다)")
    if lang == "ko" and count_chars_no_space(body) < STYLE_MIN_NO_SPACE:
        problems.append(f"분량이 {count_chars_no_space(body)}자로 기준(2,000자)에 못 미친다")
    return problems


# ---------------------------------------------------------------- 발행 전 게이트
# 2026-11-30: Groq 무료 모델이 자동 발행한 기사 6편이 본문에 지어낸 수치와
# '12월 1일 … 공개했다' 같은 미래 날짜, `장면을 설명하는 한국어 캡션` 자리표시자,
# 자료 번호(S1·S2)를 그대로 싣고 라이브에 나갔습니다. 그 뒤로 넣은 마지막 그물입니다.
# 여기서 걸리면 그 편은 싣지 않고(슬롯도 '끝남'으로 기록하지 않음) 다음 회차가 다시 씁니다.
class QualityHold(RuntimeError):
    """발행 전 점검에서 걸린 원고 — 발행하지 않고 다음 회차로 넘깁니다."""


# 본문에 남으면 안 되는 다른 분야 툴·페이지(자기 분야 툴 하나만 허용)
GATE_SITE_PAGES = {
    "salary.html", "sourcing.html", "music.html", "insurance.html", "tax.html", "market.html",
    "forms.html", "law.html", "biz.html", "seller.html", "lotto.html", "saju.html", "experts.html",
    "links.html", "sea.html", "margin-kr.html", "mfg-cost.html", "freight.html", "visa-work.html",
    "global.html", "resell.html", "pro.html", "creator.html", "exhibitions.html", "adsense.html",
}

PLACEHOLDER_RULES = (
    (re.compile(r"장면을\s*설명하는"), "템플릿 자리표시자 '장면을 설명하는 …'"),
    (re.compile(r"한국어\s*캡션"), "템플릿 자리표시자 '한국어 캡션'"),
    (re.compile(r"(?:이미지|사진)\s*캡션\s*(?:1\s*줄|한\s*줄)"), "템플릿 자리표시자 '이미지 캡션 1줄'"),
    (re.compile(r"\[(?:TBD|TODO|XXX|PLACEHOLDER)\]", re.I), "미완성 표시(TBD/TODO)"),
    (re.compile(r"lorem\s+ipsum", re.I), "lorem ipsum"),
    (re.compile(r"\{[a-z][a-z0-9_]{1,40}\}"), "치환되지 않은 {placeholder}"),
)

SOURCE_LABEL_RE = re.compile(r"(?<![A-Za-z0-9])S[1-9](?![0-9A-Za-z])")

FULL_DATE_RE = re.compile(r"(20\d{2})\s*[년年.\-/]\s*(\d{1,2})\s*[월月.\-/]\s*(\d{1,2})\s*(?:일|日)?")
MONTH_DAY_RE = re.compile(r"(?<!년\s)(?<!年)(?<!\d)(\d{1,2})\s*[월月]\s*(\d{1,2})\s*[일日]")
EN_MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"], 1)}
EN_DATE_RE = re.compile(
    r"\b(" + "|".join(m.capitalize() for m in EN_MONTHS) + r")\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(20\d{2})", re.I)

# 이미 일어난 일로 쓴 문장 표지 / 앞으로의 일로 쓴 문장 표지
PAST_MARKERS = {
    "ko": ("했다", "됐다", "되었다", "밝혔다", "발표했다", "공개했다", "통과됐다", "통과시켰다",
           "출범했다", "시행했다", "확정했다", "나왔다", "기록했다", "제출했다", "승인했다", "완료했다",
           "마무리했다", "열렸다", "개최됐다", "선정됐다", "인용했다", "전했다", "보도했다", "개시했다",
           "체결했다", "발간했다", "지적했다", "강조했다", "말했다", "내놨다", "드러났다"),
    "en": ("said", "announced", "published", "reported", "approved", "passed", "released", "confirmed",
           "warned", "told", "rose", "fell", "signed", "rejected", "voted", "launched"),
    "zh": ("宣布", "公布", "表示", "发布", "通过", "签署", "报道", "指出"),
    "ja": ("発表した", "明らかにした", "公表した", "可決した", "述べた", "報じた", "承認した", "決定した"),
}
FUTURE_MARKERS = {
    "ko": ("예정", "계획", "전망", "예상", "앞두고", "까지", "것이다", "할 것", "모집", "공고",
           "예고", "오른다", "내린다", "발표한다", "시행한다", "개최한다", "요구한다",
           "연기", "유예", "미뤘", "미룬", "일정으로", "기한", "시점", "로 전했다", "로 밝혔다"),
    "en": ("will", "expected", "planned", "due", "forecast", "scheduled", "by ", "ahead", "from"),
    "zh": ("将", "预计", "计划", "之前", "まで"),
    "ja": ("予定", "見込み", "計画", "まで", "見通し"),
}

HOLD_MOVE_RE = re.compile(r"(유지|동결|据え置|保持|維持|unchanged|held)")
RISE_FALL_RE = re.compile(r"(상승|인상|올랐|뛰|하락|인하|내렸|빠졌|줄었|rose|raised|fell|cut|lower|higher|상승세|하락세)")
PCT_POINT_RE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:%p|퍼센트포인트|%포인트|percentage points?)")
RANGE_PCT_RE = re.compile(
    r"(\d+(?:\.\d+)?)\s*%\s*(?:에서|→|->)\s*(\d+(?:\.\d+)?)\s*%[^.。\n]{0,8}?"
    r"(\d+(?:\.\d+)?)\s*(?:%p|퍼센트포인트|%포인트)")


def split_sentences(text: str) -> list[str]:
    out = re.split(r"(?<=[.!?。！？])\s+|\n+", text or "")
    return [s.strip() for s in out if s and s.strip()]


def gate_placeholders(text: str) -> list[str]:
    return [msg for rx, msg in PLACEHOLDER_RULES if rx.search(text or "")]


def gate_source_labels(text: str) -> list[str]:
    hits = SOURCE_LABEL_RE.findall(text or "")
    if not hits:
        return []
    return ["내부 자료 번호가 본문에 남았다(" + ", ".join(sorted(set(hits))) + ") — [S1] 표기는 독자에게 뜻이 없다"]


def gate_links(body: str, cfg: dict) -> list[str]:
    """다른 분야 무료 툴 링크가 본문에 끼어들면 발행 보류."""
    pages: set[str] = set()
    for m in re.finditer(r"insightbriefnews\.com/([A-Za-z0-9._\-/]*\.html)", body or ""):
        pages.add(m.group(1).split("/")[-1])
    for m in re.finditer(r"\]\(([A-Za-z0-9._\-/]*\.html)\)", body or ""):
        pages.add(m.group(1).split("/")[-1])
    allowed = (cfg.get("tool") or ("", ""))[1].rsplit("/", 1)[-1]
    other = sorted(p for p in pages if p in GATE_SITE_PAGES and p != allowed)
    if not other:
        return []
    return ["분야와 무관한 사이트 링크가 본문에 있다(" + ", ".join(other) + f") — 허용 링크는 {allowed or '없음'}뿐"]


def _parse_dates(sent: str, today: str) -> list[str]:
    """문장 안의 날짜 표기(YYYY-MM-DD·12월 1일·December 1, 2026)를 ISO 문자열로."""
    out: list[str] = []
    for m in FULL_DATE_RE.finditer(sent):
        try:
            out.append(date(int(m.group(1)), int(m.group(2)), int(m.group(3))).isoformat())
        except ValueError:
            continue
    if out:
        return out
    for m in EN_DATE_RE.finditer(sent):
        try:
            out.append(date(int(m.group(3)), EN_MONTHS[m.group(1).lower()], int(m.group(2))).isoformat())
        except (ValueError, KeyError):
            continue
    if out:
        return out
    # 연도 없는 '12월 5일'은 연말 기사에서 다음 해인지 올해인지 가를 수 없어 보지 않는다
    # (비냐 델 마르 2월 26일 무대처럼 정상 기사를 잘못 잡는 쪽이 더 컸다).
    return out


def gate_future_dates(body: str, today: str, lang: str = "ko") -> list[str]:
    """오늘 이후 날짜를 '이미 일어난 일'로 쓴 문장 — 발행 보류.

    '12월 9일 FOMC 예정'처럼 앞으로의 일로 쓴 문장은 그대로 둡니다.
    """
    past = PAST_MARKERS.get(lang, PAST_MARKERS["ko"])
    future = FUTURE_MARKERS.get(lang, FUTURE_MARKERS["ko"])
    problems: list[str] = []
    for sent in split_sentences(body):
        if sent.startswith("|") or sent.startswith(">"):
            continue          # 표 행·인용문은 한 줄이 여러 사실을 담아 오탐이 난다
        for iso in _parse_dates(sent, today):
            if iso <= today:
                continue
            if any(w in sent for w in future):
                continue
            if any(w in sent for w in past):
                problems.append(f"미래 날짜({iso})를 이미 일어난 일로 썼다: {sent[:60]}")
                break
    return list(dict.fromkeys(problems))


def gate_numeric_conflicts(body: str) -> list[str]:
    """한 문장 안에서 수치가 서로 맞지 않는 경우 — 발행 보류."""
    problems: list[str] = []
    for sent in split_sentences(body):
        for m in RANGE_PCT_RE.finditer(sent):
            if "각각" in sent or "씩" in sent:
                continue
            a, b, c = float(m.group(1)), float(m.group(2)), float(m.group(3))
            if abs(abs(b - a) - c) > 0.06:
                problems.append(f"퍼센트 차 계산이 맞지 않는다({a}%→{b}%인데 {c}%p): {sent[:60]}")
        if HOLD_MOVE_RE.search(sent) and PCT_POINT_RE.search(sent) and RISE_FALL_RE.search(sent):
            problems.append(f"한 문장에서 '유지/동결'과 변동(%p)이 함께 서술됐다: {sent[:60]}")
    return list(dict.fromkeys(problems))


def gate_broken_text(body: str) -> list[str]:
    """깨진 표현·오타 신호(괄호·문장부호·낱자모·겹친 낱말·'미상' 소제목) — 발행 보류."""
    problems: list[str] = []
    text = body or ""
    if text.count("(") != text.count(")"):
        problems.append("괄호 짝이 맞지 않는다( ( 와 ) 개수 불일치)")
    if text.count("[") != text.count("]"):
        problems.append("대괄호 짝이 맞지 않는다")
    if text.count('"') % 2:
        problems.append("인용부호( \" ) 짝이 맞지 않는다")
    if re.search(r"[,]{2,}|[;]{2,}|[!?]{2,}|(?<!\.)\.{2}(?!\.)", text):
        problems.append("문장부호가 겹쳐 찍혔다(,, · .. · !! 등)")
    dup = re.search(r"(?<![가-힣A-Za-z])([가-힣]{2,}|[A-Za-z]{3,})\s+\1(?![가-힣A-Za-z])", text)
    if dup:
        problems.append(f"같은 낱말이 바로 두 번 나온다({dup.group(1)} {dup.group(1)})")
    jamo = re.search(r"(?<![가-힣])[ㄱ-ㅎㅏ-ㅣ]{2,}(?![가-힣])", text)
    if jamo and jamo.group(0) not in ("ㅋㅋ", "ㅎㅎ", "ㅠㅠ"):
        problems.append(f"낱자모가 남았다({jamo.group(0)})")
    for line in text.split("\n"):
        if not line.lstrip().startswith("#"):
            continue
        head = line.lstrip("#").strip()
        if "미상" in head:
            problems.append(f"소제목에 출처 날짜 '미상'이 남았다: {head[:40]}")
        if head.endswith((",", "·", "—", "-")):
            problems.append(f"소제목이 기호로 끝난다: {head[:40]}")
    return list(dict.fromkeys(problems))


def gate_translation(article: dict, lang: str) -> list[str]:
    """외국어판(en·zh·ja) 원고의 번역 품질 — 한글 잔존·대표 오역을 발행 전에 잡는다.

    2026-12-14 애드센스 '가치가 별로 없는 콘텐츠' 반려의 1번 신호가 검수 없는 기계번역이었습니다.
    직접 쓴 외국어 원고에도 같은 사고가 났습니다(바이라인이 한국어, 본문 한 단락이 한국어).
    여기 걸린 원고는 발행하지 않고, 호출부(make_variant)가 기계번역으로 되돌립니다.
    """
    if lang == "ko":
        return []
    try:
        import i18n_quality as Q  # 같은 폴더
    except Exception:  # noqa: BLE001
        return []
    texts = []
    for key in ("title", "deck", "author", "authorRole", "disclaimer", "subtitle"):
        v = article.get(key)
        if isinstance(v, str) and v.strip():
            texts.append((key, v))
    for i, s in enumerate(article.get("summary") or []):
        if isinstance(s, str) and s.strip():
            texts.append((f"summary[{i}]", s))
    if isinstance(article.get("body"), str) and article["body"].strip():
        texts.append(("body", article["body"]))
    problems: list[str] = []
    for key, text in texts:
        ko = Q.hangul_left(text)
        if ko:
            problems.append(f"{lang} 원고 {key}에 한국어가 남았다({', '.join(sorted(set(ko)))[:30]}): {text[:40]}")
        bad = Q.banned_hits(text, lang)
        if bad:
            problems.append(f"{lang} 원고 {key}에 대표 오역({bad[0]}) — 유가를 儒家·有価로 옮긴 사고와 같은 유형")
    return problems


def content_gate(article: dict, cfg: dict, today: str, lang: str = "ko") -> list[str]:
    """발행 전 결정적 점검(모델 호출 없음). 통과하면 빈 목록."""
    body = article.get("body") or ""
    head = " ".join([article.get("title") or "", article.get("deck") or ""]
                    + [s for s in (article.get("summary") or []) if isinstance(s, str)])
    problems: list[str] = []
    problems += gate_placeholders(body)
    problems += gate_placeholders(head)
    problems += gate_source_labels(body)
    problems += gate_source_labels(head)
    problems += gate_links(body, cfg)
    problems += gate_future_dates(body, today, lang)
    problems += gate_numeric_conflicts(body)
    problems += gate_broken_text(body)
    problems += gate_translation(article, lang)
    return list(dict.fromkeys(problems))


FACTCHECK_PROMPT = """[역할] 당신은 탐사 웹진 '인사이트 브리프'의 사실 검증 담당 편집자다.
아래 초안을 근거 자료와 하나씩 대조해, 발행해도 되는지 판정한다. 초안을 고쳐 쓰지 말고 판정만 한다.

[오늘] {today}

[초안 — 한국어 기사]
제목: {title}
부제: {deck}
본문:
{body}

[근거 자료 — 이 목록 밖의 사실은 근거가 없다]
{sources}

[점검 항목]
1. 초안의 모든 숫자(금액·비율·건수·기간·인원)가 근거 자료에 있는지 본다.
   자료에 없는 숫자를 지어냈다면 unsupported_numbers 에 적는다. 계산해서 만든 숫자는 자료 값만으로 그 계산이 성립하는지 확인한다.
2. {today}보다 뒤의 날짜를 '이미 일어난 일'로 쓴 문장을 future_claims 에 적는다. '예정·계획·전망'으로 쓴 것은 제외한다.
3. 한 문장 안에서 서로 모순되는 수치(예: '유지'라면서 '상승', 합계가 구성 값의 합과 다름)를 contradictions 에 적는다.
4. 표의 합계 열이 같은 행의 구성 값과 맞지 않으면 contradictions 에 적는다.
5. 오타·깨진 문장·남은 템플릿 문구·자료 번호(S1 등)를 typos 에 적는다.
6. 자료에 없는 기관 인용(> "…" — 기관, 날짜)을 만들어 썼으면 unsupported_numbers 에 적는다.

[판정 기준]
- unsupported_numbers 가 2개 이상이거나, future_claims·contradictions 가 1개 이상이면 verdict 는 hold.
- 그 밖에는 pass.

[출력] 아래 키만 가진 JSON 하나만 출력한다. 설명 문장은 넣지 않는다.
{{"verdict": "pass"|"hold", "unsupported_numbers": [], "future_claims": [], "contradictions": [], "typos": [], "reason": ""}}
"""


def fact_check_pass(article: dict, pool: list[dict], today: str) -> list[str]:
    """발행 전 팩트체크 패스 — 근거 자료와 대조해 근거 없는 수치·미래 시점을 잡는다.

    모델 호출이 실패하면 결정적 점검만 적용하고 발행을 막지 않는다(할당량 소진은 그대로 올린다).
    IB_FACTCHECK=off 로 끌 수 있다.
    """
    if os.environ.get("IB_FACTCHECK", "on").lower() in ("off", "0", "false", "no"):
        return []
    src_lines = []
    for i, s in enumerate((pool or [])[:5], 1):
        excerpt = (s.get("excerpt") or "")[:700]
        if not excerpt:
            src_lines.append(f"[S{i}] {s.get('title', '')} ({s.get('source') or '출처 미상'}) — 발췌 없음(수치 인용 금지)")
        else:
            src_lines.append(f"[S{i}] {s.get('title', '')} ({s.get('source') or '출처 미상'} · {s.get('published') or '날짜 미상'})\n발췌: {excerpt}")
    prompt = FACTCHECK_PROMPT.format(
        today=today, title=(article.get("title") or "")[:200], deck=(article.get("deck") or "")[:400],
        body=(article.get("body") or "")[:6000], sources="\n".join(src_lines) or "(자료 없음)")
    try:
        draft, _model = call_gemini(prompt, max_output_tokens=1200, json_mode=True, temperature=0.1, attempts=1)
        verdict = extract_json(draft)
    except QuotaExhausted:
        raise
    except Exception as exc:  # noqa: BLE001
        log(f"  · 팩트체크 호출 실패({exc}) — 결정적 점검만 적용")
        return []
    if str(verdict.get("verdict", "pass")).lower() != "hold":
        return []
    out: list[str] = []
    for key in ("unsupported_numbers", "future_claims", "contradictions", "typos"):
        vals = verdict.get(key)
        if isinstance(vals, list):
            out += [str(v)[:120] for v in vals if str(v).strip()]
    reason = str(verdict.get("reason") or "").strip()
    if reason:
        out.append("검증자 판정: " + reason[:200])
    return out or ["검증자 판정: hold"]


def pick_related_ids(articles: list[dict], cat_id: str, article_id: str, n: int = 3) -> list[str]:
    """기사 하단 '관련 기사'에 쓸 기사 id — 같은 섹션 최신 → 나머지 최신 순.

    기사 카드가 최신 순으로 놓이도록 publishedAt 내림차순으로 고른다.
    """
    ordered = sorted([x for x in (articles or []) if x.get("id")],
                     key=lambda x: str(x.get("publishedAt") or ""), reverse=True)
    out = [x["id"] for x in ordered if x.get("category") == cat_id and x["id"] != article_id][:n]
    for x in ordered:
        if len(out) >= n:
            break
        if x["id"] != article_id and x["id"] not in out:
            out.append(x["id"])
    return out[:n]


def make_article(cat_id: str, pool: list[dict], articles: list[dict]) -> dict:
    cfg = CATEGORIES[cat_id]
    today = kst_now().strftime("%Y-%m-%d")
    stamp = hashlib.sha1((cat_id + today + pool[0]["title"]).encode()).hexdigest()[:4]
    tmp_id = f"{cat_id}-{today.replace('-', '')}-{stamp}"
    channels = "\n".join(f"- {n} — {d} — {u}" for n, d, u in cfg.get("channels", []) or []) or "- (없음)"
    tool_name, tool_url = cfg["tool"]
    ranked = [x for x in pool if x.get("_score", 0) >= 3]
    if not ranked:
        raise RuntimeError("분야와 맞는 자료를 찾지 못했습니다(0점 자료뿐) — 이 슬롯은 건너뜁니다.")
    pool = ranked[:7]
    prompt = PROMPT.format(
        label=cfg["label"], label_en=cfg["label_en"], date=today, angle=cfg["angle"],
        community_rule=COMMUNITY_RULE if cfg.get("community") else "",
        tool_name=tool_name, tool_url=tool_url, channels=channels,
        main_item=f"{pool[0]['title']} ({pool[0].get('source') or '출처'} · {pool[0].get('published') or '날짜 미상'})",
        sources=format_sources(pool), recent=recent_titles(articles, cat_id), article_id=tmp_id,
        tool_verb=cfg.get("tool_verb", "직접 계산·확인하기"),
    )
    draft, model = call_gemini(prompt)
    data = extract_json(draft)

    # 분량 미달이면 최대 두 번 더 요청(같은 자료, 분량 지시 강화). 가장 긴 초안을 남긴다.
    for attempt in range(2):
        if count_chars_no_space(data.get("body", "")) >= STYLE_MIN_NO_SPACE:
            break
        cur = count_chars_no_space(data.get("body", ""))
        retry = (prompt + f"\n\n[재작성] 앞의 초안은 공백 제외 {cur}자로 분량이 부족했다. H2 절은 5개로 유지하되 "
                 f"각 절에 자료의 수치·비교·시점을 더 세분해 넣어 공백 제외 2,300자 이상으로 다시 쓴다. "
                 f"불릿은 쓰지 말고 문단과 비교표로 채운다.")
        draft2, model2 = call_gemini(retry, max_output_tokens=12000)
        try:
            d2 = extract_json(draft2)
        except Exception:  # noqa: BLE001
            break
        if count_chars_no_space(d2.get("body", "")) > cur:
            data, model = d2, model2

    # 그래도 짧으면 기존 본문을 살린 채 절을 덧붙이는 확장 요청(전면 재작성보다 잘 먹는다).
    cur = count_chars_no_space(data.get("body", ""))
    if cur < STYLE_MIN_NO_SPACE:
        try:
            expand = (prompt + "\n\n[직전 초안 — 삭제·축약하지 말고 확장한다]\n" + json.dumps(
                {k: data.get(k) for k in ("title", "deck", "summary", "body")}, ensure_ascii=False)[:14000]
                + f"\n\n[확장 지시] 현재 본문은 공백 제외 {cur}자다. 기존 문장은 그대로 두고, 자료에 근거한 H2 절 2개"
                  "(예: 실제 비용·수치 계산, 반대 사례와 한계)를 본문 끝에 덧붙여 2,300자 이상으로 만든다. "
                  "같은 말을 반복해 채우면 안 되고, 자료에 없는 숫자도 쓰지 않는다. 같은 키를 가진 JSON 전체를 출력한다.")
            dx, modelx = call_gemini(expand, max_output_tokens=14000)
            d2 = extract_json(dx)
            if count_chars_no_space(d2.get("body", "")) > cur:
                for k in ("title", "deck", "summary", "tags", "cover", "sources", "fact_check", "id_slug"):
                    if not d2.get(k) and data.get(k):
                        d2[k] = data[k]
                data, model = d2, modelx
        except Exception:  # noqa: BLE001
            pass

    viol = find_violations(data)
    if viol:
        # 민감 문자열이 남으면 한 번만 다시 쓴다.
        retry = prompt + "\n\n[재작성] 초안에 공개하면 안 되는 고유명사가 남았다. 일반화해서 다시 쓴다."
        data = extract_json(call_gemini(retry)[0])
        viol = find_violations(data)
        if viol:
            raise RuntimeError(f"금지 문자열 남음: {viol}")

    # 제목 앞에 붙은 날짜 접두(2026-11-27 / 2026년 11월 27일,)는 제목에서 뺀다.
    title = (data.get("title") or "").strip()
    title = re.sub(r"^\d{4}-\d{2}-\d{2}\s*[,·:]?\s*", "", title)
    title = re.sub(r"^\d{4}년\s*\d{1,2}월\s*\d{1,2}일\s*[,·:]?\s*", "", title)
    data["title"] = title.strip() or (data.get("title") or "").strip()
    article_id = f"{slug_of(data.get('id_slug') or data.get('cover', {}).get('word', 'brief'))}-{today.replace('-', '')}"
    if any(a.get("id") == article_id for a in articles):
        article_id += "-" + stamp

    body = clean_body(data.get("body", ""), article_id)
    # 상투적 AI 문장이 남으면 한 번 다시 쓴다(품질 규칙).
    cliche = [p for p in ("결론적으로", "시사한다", "방증한다", "주목된다", "전망이다", "가능성이 높다") if p in body]
    if cliche:
        try:
            d3 = extract_json(call_gemini(prompt + "\n\n[재작성] 초안에 다음 상투어가 남았다: " + ", ".join(cliche) +
                                         ". 사실과 수치 중심으로 다시 쓰고, 그 표현은 삭제한다.")[0])
            body2 = clean_body(d3.get("body", ""), article_id)
            if count_chars_no_space(body2) >= count_chars_no_space(body) - 200 and not any(p in body2 for p in cliche):
                data, body = d3, body2
        except Exception:  # noqa: BLE001
            pass
    # 탐사보도 표준 문체(엠대시 제목·숫자 3개 리드·H2 5개·비교표·불릿 금지)에서 벗어나면 한 번 고쳐 쓴다.
    problems = style_problems({**data, "body": body}, "ko")
    if problems:
        log(f"  · 문체 기준 미달({'; '.join(problems)}) — 한 번 다시 쓴다")
        try:
            d4 = extract_json(call_gemini(
                prompt + "\n\n[재작성] 직전 초안이 이 매체의 탐사보도 문체 기준에서 벗어났다: "
                + "; ".join(problems)
                + ". 아래를 지켜 JSON 전체를 다시 출력한다: 제목은 '큰 그림 — 구체적 대상과 숫자'(엠대시 1개), "
                  "리드는 숫자 3개 + 한 문장, H2 소제목 5개(번호 없이), 비교표 1개 이상, 불릿 금지, "
                  "공백 제외 2,000~2,600자. 자료에 없는 수치는 쓰지 않는다.")[0])
            body4 = clean_body(d4.get("body", ""), article_id)
            if body4 and (count_chars_no_space(body4) >= count_chars_no_space(body)
                          or count_chars_no_space(body4) >= STYLE_MIN_NO_SPACE):
                data, body = d4, body4
        except Exception as exc:  # noqa: BLE001
            log(f"    · 문체 재작성 생략: {exc}")
    # 문체를 고친 뒤에도 분량이 모자라면 마지막으로 한 번 더 늘린다(짧은 기사는 발행 기준 미달).
    if count_chars_no_space(body) < STYLE_MIN_NO_SPACE:
        cur2 = count_chars_no_space(body)
        try:
            d6 = extract_json(call_gemini(
                prompt + "\n\n[확장] 지금 초안은 공백 제외 " + str(cur2) + "자로 분량이 모자란다. "
                "기존 문장·소제목·표·인용은 그대로 두고, 자료에 근거한 문단(비교·계산·반대 사례)을 각 절에 덧붙여 "
                "공백 제외 2,300자 이상으로 만든다. 자료에 없는 숫자는 쓰지 않는다. 같은 키를 가진 JSON 전체를 출력한다.\n"
                + json.dumps({k: data.get(k) for k in ("title", "deck", "summary", "body")}, ensure_ascii=False)[:14000])[0])
            body6 = clean_body(d6.get("body", ""), article_id)
            if body6 and count_chars_no_space(body6) > cur2:
                for k in ("title", "deck", "summary", "tags", "cover", "sources", "fact_check", "id_slug", "image_brief"):
                    if not d6.get(k) and data.get(k):
                        d6[k] = data[k]
                data, body = d6, body6
                log(f"  · 분량 확장 {cur2} → {count_chars_no_space(body6)}자")
        except Exception as exc:  # noqa: BLE001
            log(f"    · 분량 확장 생략: {exc}")
    # 무료 툴·채널 링크는 본문에 반드시 남긴다(모델이 빠뜨리면 문단으로 덧붙인다).
    tool_name, tool_url = cfg["tool"]
    if tool_url not in body:
        body += f"\n\n{cfg.get('tool_verb', '직접 계산·확인하기')}: [{tool_name}]({tool_url})"
    for name, desc, url in (cfg.get("channels") or []):
        if url not in body:
            body += f"\n\n더 보기: [{name} — {desc}]({url})"
    data["body"] = body
    published = kst_now().replace(microsecond=0).isoformat()
    src = [s for s in (data.get("sources") or [])
           if isinstance(s, dict) and str(s.get("url", "")).startswith("http")
           and "news.google.com" not in s.get("url", "")]
    if len(src) < 8:
        # 모델이 출처를 적게 준 경우 근거 풀에서 채운다(표준: 8~10개).
        for s in pool:
            if len(src) >= 8:
                break
            if s.get("url", "").startswith("http") and "news.google.com" not in s.get("url", ""):
                entry = {"name": s.get("source") or "출처", "date": s.get("published") or "미상", "url": s["url"]}
                if entry["url"] not in [x["url"] for x in src]:
                    src.append(entry)
    article = {
        "id": article_id,
        "category": cat_id,
        "title": (data.get("title") or "").strip(),
        "deck": (data.get("deck") or "").strip(),
        "date": today,
        "sample": False,
        "author": "인사이트 브리프 편집실",
        "authorRole": cfg["role"],
        "publishedAt": published,
        "readMinutes": int(data.get("readMinutes") or max(5, count_chars_no_space(body) // 400)),
        "tags": [t for t in (data.get("tags") or []) if isinstance(t, str)][:10],
        "views": 0,
        "featured": False,
        "cover": data.get("cover") or {"label": cfg["label_en"] + " FILE", "word": cfg["label_en"]},
        "coverImage": f"assets/img/articles/{article_id}.jpg",
        "summary": [s for s in (data.get("summary") or []) if isinstance(s, str)][:3],
        "body": body,
        "sources": src,
        # 관련 기사 — 같은 섹션 최신 3편(없으면 다른 섹션 최신). 기사 하단 블록이 이 순서로 그린다.
        "related": pick_related_ids(articles, cat_id, article_id),
    }
    fc = data.get("fact_check")
    if isinstance(fc, dict):
        article["factCheck"] = {
            "title": "팩트체크",
            "confirmed": [x for x in (fc.get("confirmed") or []) if isinstance(x, str)][:6],
            "unconfirmed": [x for x in (fc.get("unconfirmed") or []) if isinstance(x, str)][:4],
            "sources": src,
        }
    article["_model"] = model
    article["_image_brief"] = (data.get("image_brief") or "").strip()

    # ---- 발행 전 게이트: 자리표시자·자료 번호·무관 링크·미래 날짜·수치 모순·깨진 문장
    #      (시험용 고정 원고는 파이프라인 점검용이므로 그대로 통과시킨다)
    if model != "fake":
        blocks = content_gate(article, cfg, today, "ko")
        if blocks:
            raise QualityHold("; ".join(blocks[:6]))
        # 근거 자료 대조 팩트체크 패스 — 근거 없는 수치·미래 시점이면 발행 보류
        holds = fact_check_pass(article, pool, today)
        if holds:
            raise QualityHold("팩트체크: " + " | ".join(holds[:6]))
    return article


# ---------------------------------------------------------------- 이미지(표지)
COVER_STATE = ROOT / "tools" / "cover_state.json"


def _cover_dhash(path: str, n: int = 16) -> int | None:
    """표지 그림의 지각 해시(밝기 차이 16×16 = 256비트). 같은 구도인지 재는 데 쓴다."""
    try:
        from PIL import Image
        im = Image.open(path).convert("L").resize((n + 1, n), Image.LANCZOS)
        px = list(im.getdata())
        bits = 0
        k = 0
        for r in range(n):
            row = r * (n + 1)
            for c in range(n):
                if px[row + c] > px[row + c + 1]:
                    bits |= 1 << k
                k += 1
        return bits
    except Exception:  # noqa: BLE001
        return None


def _cover_state() -> dict:
    try:
        return json.loads(COVER_STATE.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def _cover_note(article: dict, hero: str, path: str) -> None:
    """최근 표지의 주 정물(hero)과 지각 해시를 남긴다 — 다음 회차가 같은 구도를 피한다."""
    st = _cover_state()
    heroes = [h for h in (st.get("recent_heroes") or []) if isinstance(h, str)]
    heroes.append(hero)
    covers = [c for c in (st.get("covers") or []) if isinstance(c, dict)]
    covers.append({"id": article.get("id"), "hero": hero, "hash": _cover_dhash(path),
                   "at": (article.get("publishedAt") or "")[:10]})
    st["recent_heroes"] = heroes[-12:]
    st["covers"] = covers[-60:]
    try:
        COVER_STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass


def make_cover_art(article: dict) -> str | None:
    """표지 일러스트(고전 유화·판화풍)를 그린다. 실패하면 기존 글자 카드로 넘어간다.

    `tools/editorial_art.py` 는 외부 API 없이 Pillow 로만 그리므로 GitHub Actions 무료
    러너에서도 0원으로 돈다. 그림에 글자가 없으니 언어별 카드를 따로 그릴 필요도 없다
    (coverCard 표시를 남기지 않는다 → i18n_data 가 외국어판 카드를 만들지 않는다).
    """
    out = ROOT / "assets" / "img" / "articles" / f"{article['id']}.jpg"
    try:
        import editorial_art
        st = _cover_state()
        recent = [h for h in (st.get("recent_heroes") or []) if isinstance(h, str)][-8:]
        seen = [c.get("hash") for c in (st.get("covers") or [])[-40:]
                if isinstance(c, dict) and isinstance(c.get("hash"), int)]
        avoid = list(recent)
        got = None
        for attempt in range(4):
            got = editorial_art.render(str(out), article, avoid=avoid)
            if not got:
                break
            hero = editorial_art.decide(article, avoid=avoid).get("hero") or ""
            h = _cover_dhash(str(out))
            near = [c for c in (st.get("covers") or [])[-40:]
                    if isinstance(c, dict) and isinstance(c.get("hash"), int) and h is not None
                    and bin(h ^ c["hash"]).count("1") <= 24]
            if not near:
                _cover_note(article, hero, str(out))
                article.pop("coverCard", None)
                return got
            # 최근 표지와 구도가 겹친다 — 주 정물을 바꿔 다시 그린다(같은 그림 반복 방지)
            log(f"  · 표지 구도가 최근 '{near[-1].get('id')}' 와 비슷해 다시 그립니다(hero={hero})")
            if hero:
                avoid.append(hero)
        if got:
            _cover_note(article, editorial_art.decide(article, avoid=avoid).get("hero") or "", str(out))
            article.pop("coverCard", None)
            return got
        log("  ! 일러스트를 그리지 못했습니다 — 글자 카드로 대체")
    except Exception as exc:  # noqa: BLE001
        log(f"  ! 일러스트 모듈 오류({exc}) — 글자 카드로 대체")
    return make_cover_card(article)


def make_cover_card(article: dict) -> str | None:
    """1,600×900 편집 커버 카드(한국어). 그렸으면 article["coverCard"]=True.

    카드에는 기사 제목·부제가 글자로 들어갑니다. 그래서 이 표시가 있는 기사는
    tools/i18n_data.py 가 번역 후 en·zh·ja 카드를 따로 그려 {ID}.{lang}.jpg 로 씁니다
    (한국어 카드가 외국어판에 그대로 걸리는 일을 막는 장치).
    """
    try:
        import cover_card
    except Exception as e:  # noqa: BLE001
        log(f"  ! 커버 카드 모듈 없음 — 커버 카드 생략({e})")
        return None
    out = ROOT / "assets" / "img" / "articles" / f"{article['id']}.jpg"
    done = cover_card.render(str(out), article.get("title", ""), article.get("deck", ""),
                             article.get("category", ""), (article.get("publishedAt") or "")[:10], lang="ko")
    if not done:
        log("  ! 커버 카드를 그리지 못했습니다(Pillow·CJK 폰트 확인)")
        return None
    article["coverCard"] = True
    return done


# ---------------------------------------------------------------- 발행
def run(cmd: list[str]) -> int:
    log("$ " + " ".join(cmd))
    return subprocess.call(cmd, cwd=str(ROOT))


def git(*args: str) -> int:
    return run(["git", *args])


def write_variant_files(articles_today: list[dict]) -> int:
    """국가별 원고를 data/i18n-articles/{기사ID}.json 에 쓴다(빌드 입력).

    브라우저가 받는 data/articles.json 은 한국어 그대로 두고, 번역 대신 쓸 원고만
    기사별 파일로 떼어 둔다. 한국어판이 나중에 고쳐지면 sourceHash 가 달라져
    auto_publish 는 그 원고를 버리고 기계번역으로 돌아간다(i18n_data.py).
    """
    if not articles_today:
        return 0
    NATIVE_DIR.mkdir(parents=True, exist_ok=True)
    n = 0
    for a in articles_today:
        variants = a.get("_variants") or {}
        if not variants:
            continue
        doc = {
            "articleId": a["id"],
            "lang": "ko",
            "sourceHash": hashlib.sha1(((a.get("title") or "") + "\n" + (a.get("body") or ""))
                                       .encode("utf-8")).hexdigest()[:12],
            "generatedAt": kst_now().strftime("%Y-%m-%dT%H:%M:%S+09:00"),
            "note": "이 기사의 국가별 원고(기계번역 대신 사용). tools/i18n_data.py 가 읽는다.",
        }
        doc.update(variants)
        with open(NATIVE_DIR / f"{a['id']}.json", "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
        n += 1
    return n


def translation_report(article_ids: list[str]) -> dict:
    """방금 빌드한 기사의 외국어판(en·zh·ja) 번역 품질을 점검하고 기록을 남깁니다.

    잡는 것: 외국어판에 남은 한국어, 대표 오역(유가→儒家思想·有価).
    발행 자체는 막지 않습니다 — 한 언어의 번역 사고로 네 언어 발행이 밀리면 손실이 더 큽니다.
    대신 data/i18n/quality-log.json 에 남겨 다음 실행·사람이 바로 고칠 수 있게 합니다.
    """
    try:
        import i18n_quality as Q
    except Exception as exc:  # noqa: BLE001
        log(f"· 번역 품질 점검을 건너뛰었습니다({exc})")
        return {}
    report: dict[str, list[str]] = {}
    for aid in article_ids or []:
        try:
            report.update(Q.check(article=aid))
        except Exception as exc:  # noqa: BLE001
            log(f"· 번역 품질 점검 실패({aid}): {exc}")
    if report:
        log(f"! 외국어판 번역 점검: 페이지 {len(report)}곳에서 문제")
        for path, probs in list(report.items())[:6]:
            log(f"    {path}: {probs[0][:90]}")
    try:
        path = DATA / "i18n" / "quality-log.json"
        hist = []
        if path.exists():
            hist = (json.loads(path.read_text(encoding="utf-8")) or {}).get("recent") or []
        hist.append({
            "at": kst_now().strftime("%Y-%m-%dT%H:%M:%S+09:00"),
            "articles": list(article_ids or []),
            "problems": report,
        })
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"note": "외국어판 번역 품질 점검 기록(최근 50회). tools/i18n_quality.py 로 다시 검사할 수 있습니다.",
                                    "recent": hist[-50:]}, ensure_ascii=False, indent=1),
                        encoding="utf-8")
    except Exception as exc:  # noqa: BLE001
        log(f"· 번역 품질 기록을 쓰지 못했습니다: {exc}")
    return report


def publish(articles_today: list[dict], commit: bool = True, state: dict | None = None,
            slots: dict | None = None) -> bool:
    """기사 저장 → 빌드·점검 → (커밋) → 푸시.

    state·slots 를 주면 "이 슬롯은 끝났다" 기록을 **커밋 직전에** 같이 써 넣는다.
    (예전에는 커밋 뒤에 state 를 저장해서 워크플로 러너가 사라지면 기록이 통째로
    사라졌고, 매회 같은 앞슬롯을 다시 집어 같은 사건을 두 번 쓰게 됐다.)
    """
    # 국가별 원고를 먼저 써 둔다(i18n_data.py 가 기계번역 대신 읽는다).
    nvar = write_variant_files(articles_today)
    if nvar:
        log(f"· 국가별 원고 파일 {nvar}개 — data/i18n-articles/")

    articles = load_json(ARTICLES, [])
    ids = [a["id"] for a in articles_today]
    fake = any(a.get("_fake") for a in articles_today)
    if fake and commit:
        log("! IB_FAKE_GEMINI 시험 원고는 커밋하지 않습니다(--dry-run 으로만 쓰세요)")
        return False
    for a in reversed(articles_today):
        for k in ("_model", "_slot", "_fake", "_variants", "_image_brief"):
            a.pop(k, None)
    articles = articles_today + [a for a in articles if a.get("id") not in ids]
    save_json(ARTICLES, articles)

    # 속보 줄 갱신(최대 6개, 기사 번역과 어긋나지 않게 articleId 로만 연결)
    site = load_json(SITE, {})
    ticker = [{"text": a["title"], "articleId": a["id"]} for a in reversed(articles_today)]
    site["ticker"] = ticker + [t for t in (site.get("ticker") or []) if t.get("articleId") not in ids][:3]
    save_json(SITE, site)

    if run([sys.executable, "tools/build.py"]) != 0:
        log("! build.py 실패 — articles.json 을 되돌립니다")
        git("checkout", "--", "data/articles.json", "data/site.json")
        return False
    if run([sys.executable, "tools/seo_audit.py", "--quiet"]) != 0:
        log("! seo_audit.py 경고/오류 — 커밋하지 않고 멈춥니다")
        return False

    # 번역 품질 점검(2026-12-15) — 방금 발행한 기사의 en·zh·ja 페이지에 한국어가 남거나
    # 대표 오역(유가→儒家·有価)이 있으면 로그와 기록 파일에 남깁니다. 발행을 막지는 않습니다
    # (막으면 한 언어의 번역 사고로 네 언어 발행이 통째로 밀립니다). 기록은 커밋에 포함됩니다.
    translation_report(ids)

    if not commit:
        log("· --dry-run: 커밋·푸시 생략(로컬 산출물만 확인)")
        return True

    git("config", "user.name", "insightbrief-bot")
    git("config", "user.email", "bot@insightbriefnews.com")
    # 슬롯 기록은 커밋 안에 들어가야 다음 회차가 이어받는다(러너가 끝나면 디스크는 사라진다).
    if state is not None and slots:
        for aid, key in slots.items():
            if key:
                state.setdefault("done", {})[key] = aid
        state["last_run"] = kst_now().isoformat(timespec="seconds")
        save_json(STATE, state)
    git("add", "-A")
    git("commit", "-m", "Publish: " + ", ".join(ids))
    if git("push", "origin", "HEAD:main") == 0:
        return True

    # 다른 워크플로(색인·로또·시세·다른 발행)가 먼저 밀어 올렸다.
    # 리베이스는 data/articles.json 에서 충돌나기 쉬우므로(둘 다 맨 앞에 기사를 넣는다),
    # 원격 파일을 그대로 받은 뒤 새 기사만 다시 얹고 다시 빌드해 올린다.
    log("· push 충돌 — 원격을 받아 새 기사만 다시 얹고 재빌드한다")
    import shutil
    import tempfile
    keep = Path(tempfile.mkdtemp(prefix="ib-keep-"))
    saved: list[str] = []
    for a in articles_today:
        for p in (ROOT / "assets" / "img" / "articles").glob(a["id"] + "*"):
            shutil.copy2(p, keep / p.name)
            saved.append(p.name)
    if git("fetch", "origin", "main") != 0 or git("reset", "--hard", "FETCH_HEAD") != 0:
        log("! 원격을 받지 못했습니다 — 다음 실행이 이어받습니다")
        shutil.rmtree(keep, ignore_errors=True)
        return False
    for name in saved:
        shutil.copy2(keep / name, ROOT / "assets" / "img" / "articles" / name)
    shutil.rmtree(keep, ignore_errors=True)

    remote_arts = [a for a in load_json(ARTICLES, []) if a.get("id") not in ids]
    save_json(ARTICLES, articles_today + remote_arts)
    site = load_json(SITE, {})
    ticker = [{"text": a["title"], "articleId": a["id"]} for a in reversed(articles_today)]
    site["ticker"] = ticker + [t for t in (site.get("ticker") or []) if t.get("articleId") not in ids][:3]
    save_json(SITE, site)
    if run([sys.executable, "tools/build.py"]) != 0:
        log("! 재빌드 실패 — 다음 실행이 이어받습니다")
        return False
    run([sys.executable, "tools/seo_audit.py", "--quiet"])
    git("add", "-A")
    git("commit", "-m", "Publish: " + ", ".join(ids))
    if git("push", "origin", "HEAD:main") != 0:
        log("! push 실패 — 다음 실행이 이어받습니다")
        return False
    return True


def commit_state_only(state: dict, note: str) -> None:
    """발행 보류만 있던 회차 — 쓴 자료·보류 기록만 커밋한다.

    이걸 커밋해 두지 않으면 러너가 사라질 때 기록도 사라져, 다음 회차가 같은(문제 있는)
    자료를 다시 집어 또 보류되는 일을 반복한다.
    """
    try:
        state["last_run"] = kst_now().isoformat(timespec="seconds")
        save_json(STATE, state)
        git("config", "user.name", "insightbrief-bot")
        git("config", "user.email", "bot@insightbriefnews.com")
        git("add", "tools/auto_publish_state.json")
        if git("commit", "-m", f"Auto-publish: {note}") == 0:
            if git("push", "origin", "HEAD:main") != 0:
                log("  · 보류 기록 푸시 실패 — 다음 회차가 다시 시도합니다")
    except Exception as exc:  # noqa: BLE001
        log(f"  · 보류 기록 저장 생략: {exc}")


def due_slots(state: dict, now: datetime) -> list[tuple[str, str]]:
    """오늘 아직 안 끝난, 시간이 지난 슬롯(키는 'YYYY-MM-DD#HH:MM')."""
    done = state.get("done", {})
    today = now.strftime("%Y-%m-%d")
    out = []
    for hhmm, cat in slots_today(now):
        key = f"{today}#{hhmm}"
        if key in done:
            continue
        slot_dt = datetime.strptime(f"{today} {hhmm}", "%Y-%m-%d %H:%M").replace(tzinfo=KST)
        if slot_dt <= now:
            out.append((key, cat))
    return out


def _hand_off_to_sections(args) -> int | None:
    """2026-12-03 — 섹션별 매일 발행(tools/section_daily.py)으로 넘깁니다.

    매시 크론이 이 스크립트를 그대로 깨우므로, 워크플로 파일을 새로 만들지 않고(깃허브 앱
    workflows 권한 없이) 섹션별 발행을 0원으로 돌리는 길입니다. 여기서 넘기는 경우:
      · 인자 없이 도는 크론(파이썬 auto_publish_webzine.py) → 섹션 auto(밀린 것 1편)
      · 워크플로 수동 실행에서 category 가 섹션 이름(경제·무역·AI·소방) → 그 섹션 1편
    그 밖의 카테고리(culture 등)는 예전 슬롯 발행 그대로 돕니다.
    IB_SECTION_DAILY=0 을 주면 이 위임을 끄고 예전 하루 15편 슬롯 발행으로 돌아갑니다.
    """
    if (os.environ.get("IB_SECTION_DAILY") or "1").strip() in ("0", "off", "false", "no"):
        return None
    cat = (args.category or "").strip()
    aliases = {"economy": "economy", "trade": "trade", "ai": "ai",
               "safety": "safety", "fire": "safety"}
    argv = ["--max", "1"]
    if args.dry_run or args.no_commit:
        argv.append("--dry-run")
    if cat:
        if cat not in aliases:
            return None
        argv += ["--section", aliases[cat]]
        log(f"· 섹션별 발행으로 넘깁니다 — {cat} → section_daily --section {aliases[cat]}")
    else:
        argv += ["--section", "auto"]
        log("· 섹션별 발행으로 넘깁니다 — section_daily --section auto")
    try:
        import section_daily  # 같은 폴더 — apw 가 이미 올라온 뒤라 순환 임포트가 아니다
    except Exception as exc:  # noqa: BLE001
        log(f"! section_daily 를 불러오지 못했습니다({exc}) — 예전 발행으로 계속합니다")
        return None
    return section_daily.run_cli(argv)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--category", help="특정 카테고리 1편만 발행(슬롯 무시)")
    ap.add_argument("--count", type=int, default=None, help="한 번에 발행할 편수")
    ap.add_argument("--dry-run", action="store_true", help="생성·빌드·검증만(커밋 없음)")
    ap.add_argument("--no-commit", action="store_true", help="빌드·검증 후 커밋 생략")
    ap.add_argument("--langs", default=None, help="국가별 원고를 쓸 언어(기본 ko,en,zh,ja · ko 만이면 한국어만)")
    args = ap.parse_args()
    handed = _hand_off_to_sections(args)
    if handed is not None:
        return handed
    dry = args.dry_run or args.no_commit or os.environ.get("IB_SKIP_PUSH") == "1"
    if os.environ.get("IB_FAKE_GEMINI") == "1" and not dry:
        log("! IB_FAKE_GEMINI 시험 모드는 --dry-run 에서만 돕니다.")
        return 2
    langs = [l.strip() for l in (args.langs or os.environ.get("AUTO_PUBLISH_LANGS") or "ko,en,zh,ja").split(",") if l.strip()]
    langs = [l for l in langs if l in LANGS] or ["ko"]
    now = kst_now()
    state = load_json(STATE, {"done": {}})
    # 오래된 기록 정리(7일)
    cutoff = (now - timedelta(days=7)).strftime("%Y-%m-%d")
    state["done"] = {k: v for k, v in (state.get("done") or {}).items() if k.split("#")[0] >= cutoff}
    used_cut = (now - timedelta(days=2)).strftime("%Y-%m-%d")
    state["used"] = {d: v for d, v in (state.get("used") or {}).items() if d >= used_cut}

    if args.category:
        queue = [(args.category, args.category)]
    else:
        due = due_slots(state, now)
        if not due:
            log(f"· {now:%Y-%m-%d %H:%M} KST — 지금 발행할 슬롯이 없습니다.")
            nxt = [h for h, c in slots_today(now)
                   if f"{now:%Y-%m-%d}#{h}" not in (state.get("done") or {})
                   and datetime.strptime(f"{now:%Y-%m-%d} {h}", "%Y-%m-%d %H:%M").replace(tzinfo=KST) > now]
            log(f"  다음 슬롯: {nxt[0]} KST" if nxt else "  오늘 슬롯은 모두 지났습니다(내일 00:20부터)")
            return 0
        limit = args.count or int(os.environ.get("AUTO_PUBLISH_MAX", "3"))
        queue = due[:max(1, min(limit, 6))]
        log(f"· 밀린 슬롯 {len(due)}개 중 {len(queue)}편 발행: " + ", ".join(c for _, c in queue))

    log(f"· 국가별 원고 언어: {', '.join(langs)}")
    started = time.time()
    try:
        budget_min = float(os.environ.get("IB_RUN_BUDGET_MIN", "19"))
    except ValueError:
        budget_min = 19.0
    articles = load_json(ARTICLES, [])
    made: list[dict] = []
    quota_out = False
    held = 0
    for key, cat in queue:
        if cat not in CATEGORIES:
            log(f"! 알 수 없는 카테고리 {cat} — 건너뜀")
            continue
        # 워크플로 제한(30분)에서 빌드·커밋 시간을 남기려고 새 기사 시작 전에 여유를 본다.
        # 남은 슬롯은 건드리지 않으므로 다음 회차가 그대로 이어받는다.
        if made and (time.time() - started) / 60 > budget_min:
            log(f"· {budget_min:.0f}분 경과 — 남은 슬롯은 다음 회차로 넘깁니다.")
            break
        today = now.strftime("%Y-%m-%d")
        # 오늘 이미 다른 섹션에서 쓴 자료까지 뺀다(같은 사건이 두 섹션에 나오는 일 방지).
        used = set()
        for urls in (((state.get("used") or {}).get(today, {}) or {}).values()):
            used.update(urls or [])
        used.update(((state.get("used") or {}).get(today, {}) or {}).get(cat) or [])
        log(f"\n[{cat}] 근거 자료 수집…")
        pool = build_source_pool(cat, exclude=used)
        if len(pool) < 2:
            log(f"! {cat}: 근거 자료가 2건 미만 — 이번 슬롯은 건너뜁니다(자료 없는 기사는 쓰지 않는다).")
            continue
        log(f"  자료 {len(pool)}건 — {pool[0]['title'][:60]}")
        try:
            article = make_article(cat, pool, articles + made)
        except QuotaExhausted as exc:
            log(f"! 할당량 소진 — 이번 회차는 여기서 멈춥니다: {exc}")
            quota_out = True
            break
        except QualityHold as exc:
            # 발행하지 않고 넘어갑니다. 같은 자료를 다음 회차가 다시 집지 않도록 쓴 자료로 기록합니다.
            log(f"! {cat} 발행 보류(품질 게이트) — 이 원고는 싣지 않습니다: {exc}")
            held += 1
            hold_used = state.setdefault("used", {}).setdefault(today, {}).setdefault(cat, [])
            for s in pool[:4]:
                if s.get("url") and s["url"] not in hold_used:
                    hold_used.append(s["url"])
            continue
        except Exception as exc:  # noqa: BLE001
            log(f"! {cat} 기사 생성 실패: {exc}")
            continue
        article["_fake"] = article.get("_model") == "fake"
        log(f"  제목: {article['title']}")
        log(f"  본문 {count_chars_no_space(article['body'])}자 · 출처 {len(article.get('sources') or [])}건 · 모델 {article.get('_model')}")
        if len(langs) > 1 and str(article.get("_model") or "").startswith("groq:"):
            # Groq 무료 플랜은 모델별 8,000 TPM · 200,000 TPD 라서, 원고 한 편에 en·zh·ja 까지
            # 쓰면 하루 발행 가능 편수가 8편 안쪽으로 줄어든다. 무료 엔진으로 도는 동안은
            # 한국어 원고만 싣고(다른 언어는 기존 기계번역으로 매움) 하루 15편 발행을 지키다.
            # Gemini 크레딧이 돌아오면 자동으로 다시 4개국어 원고를 쓴다.
            log("  · Groq 무료 엔진 — 분당 토큰 한도 때문에 한국어 원고만 씁니다(다른 언어는 기계번역)")
            variants = {}
        else:
            if len(langs) > 1:
                log(f"  국가별 원고 {', '.join(l for l in langs if l != 'ko')} 병렬 작성…")
            try:
                variants = attach_variants(article, cat, pool, langs)
            except QuotaExhausted as exc:
                log(f"! 국가별 원고 중 할당량 소진 — 원고 있는 언어만 싣고 멈춥니다: {exc}")
                variants = {}
                quota_out = True
        article["_variants"] = variants
        missing = [l for l in langs if l != "ko" and l not in variants]
        if missing:
            log(f"  · {', '.join(missing)}: 원고 없음 — 기존 기계번역으로 매웁니다")
        make_cover_art(article)
        made.append(article)
        article["_slot"] = key
        # 오늘 같은 섹션에서 다시 쓰지 않도록 쓴 자료를 기록한다.
        slot_used = state.setdefault("used", {}).setdefault(today, {}).setdefault(cat, [])
        for s in pool[:4]:
            if s.get("url") and s["url"] not in slot_used:
                slot_used.append(s["url"])
        if quota_out:
            break

    if not made:
        log("· 생성된 기사가 없습니다.")
        if quota_out:
            log("· 엔진·할당량이 없어 이번 회차는 건너뜁니다 — 다음 회차가 같은 슬롯을 다시 시도합니다(실패 알림 없음).")
            save_json(STATE, state)  # 쓴 자료·슬롯 기록만 남기고 다음 회차로
            return 0
        if held:
            # 발행 보류만 있던 회차 — 쓴 자료 기록을 커밋해 두어야 다음 회차가 같은 자료를 다시 집지 않는다.
            log(f"· 발행 보류 {held}건 — 보류 기록만 커밋하고 끝냅니다.")
            commit_state_only(state, f"hold x{held}")
            return 1
        return 1

    vmap = {a["id"]: list((a.get("_variants") or {}).keys()) for a in made}
    slots = {a["id"]: a.get("_slot") for a in made}  # publish() 가 _slot 을 지우기 전에 붙잡아 둔다
    ok = publish(made, commit=not dry, state=state, slots=slots)
    for a in made:
        tag = "발행 완료" if ok else ("(dry-run) 발행 예정" if dry else "발행 실패")
        extra = f" — https://insightbriefnews.com/a/{a['id']}.html" if ok else ""
        log(f"· {tag}: {a['id']} · 국가별 원고 {', '.join(vmap.get(a['id']) or []) or '없음'}{extra}")
    if not ok and not dry:
        log("· 슬롯 기록은 커밋되지 않았습니다 — 다음 회차가 같은 슬롯을 다시 시도합니다")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
