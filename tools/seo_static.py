#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""기사·홈의 정적 HTML 렌더 (기술 SEO 2026-12-07).

지금까지 기사 본문·홈 톱기사는 assets/js/app.js 가 실행된 뒤에야 화면에 그려졌습니다.
그래서 원본 HTML 을 읽는 네이버·다음·구글 크롤러와 미리보기 봇에게는
`리포트를 불러오는 중입니다…` 한 줄만 보였습니다.

이 모듈은 build.py(한국어)·i18n_pages.py(영·중·일)가 페이지를 쓸 때
같은 내용을 **원본 HTML 안에** 미리 그려 넣습니다. JS 가 켜지면 app.js 가
같은 내용으로 다시 그리므로(하이드레이션) 화면·기능은 그대로이고,
JS 가 없어도 제목·요약·본문 전체를 읽을 수 있습니다.

render_body() 는 assets/js/app.js 의 renderBody/inline/paragraphHTML/
articleTableHTML 을 파이썬으로 옮긴 것입니다. 마크다운 규칙이 바뀌면
두 곳을 함께 고쳐야 합니다.
"""
import html as _html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ("ko", "en", "zh", "ja")
LANG_FOLDER = {"ko": "", "en": "en", "zh": "zh", "ja": "ja"}

INTRO_START = "<!-- IB:SEO-INTRO -->"
INTRO_END = "<!-- /IB:SEO-INTRO -->"
HERO_START = "<!-- IB:SEO-HERO -->"
HERO_END = "<!-- /IB:SEO-HERO -->"

# ---------------------------------------------------------------- utilities


def esc(s):
    return (str("" if s is None else s)
            .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;").replace("'", "&#39;"))


attr = esc


def _base(site):
    return (site.get("baseUrl") or "").rstrip("/")


def _cat(site, cat_id):
    for c in site.get("categories") or []:
        if c.get("id") == cat_id:
            return c
    return {"id": cat_id, "label": cat_id, "en": str(cat_id).upper(), "desc": ""}


UI = {
    "ko": {"summary": "핵심 요약", "top": "TOP STORY", "read": lambda n: f"{n}분 읽기",
           "caption": "리포트", "investigate": "이어지는 단서가 있나요?",
           "tip": "기사에 대한 정정 요청이나 추가 제보를 보내 주세요. 제보자의 신원은 공개하지 않습니다.",
           "tip_cta": "제보하기", "toc": "기사 목차"},
    "en": {"summary": "Key points", "top": "TOP STORY", "read": lambda n: f"{n} min read",
           "caption": "report", "investigate": "Have a lead for us?",
           "tip": "Send corrections or additional tips about this story. We do not publish the identity of tipsters.",
           "tip_cta": "Send a tip", "toc": "Article contents"},
    "zh": {"summary": "核心摘要", "top": "TOP STORY", "read": lambda n: f"阅读 {n} 分钟",
           "caption": "报道", "investigate": "还有后续线索吗？",
           "tip": "关于本篇报道的更正请求或补充线索，欢迎发送给我们。举报者身份不予公开。",
           "tip_cta": "提交线索", "toc": "文章目录"},
    "ja": {"summary": "要点まとめ", "top": "TOP STORY", "read": lambda n: f"{n}分で読めます",
           "caption": "レポート", "investigate": "続く手がかりはありますか？",
           "tip": "この記事への訂正依頼や追加の情報提供はメールでお寄せください。提供者の身元は公開しません。",
           "tip_cta": "情報提供", "toc": "記事の目次"},
}

MONTHS_EN = ("January", "February", "March", "April", "May", "June", "July",
             "August", "September", "October", "November", "December")


def ui(lang):
    return UI.get(lang) or UI["ko"]


def fmt_date(lang, iso):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(iso or ""))
    if not m:
        return ""
    y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if lang == "ko":
        return f"{y}년 {mo}월 {d}일"
    if lang == "en":
        return f"{MONTHS_EN[mo - 1]} {d}, {y}"
    return f"{y}年{mo}月{d}日"


def read_label(lang, article):
    n = article.get("readMinutes") or max(1, round(len(article.get("body") or "") / 520))
    return ui(lang)["read"](n)


# ---------------------------------------------------------------- markdown

IMG_TAIL_LABEL_RE = re.compile(
    r"\s*(?:[—–-]\s*)?(?:이미지|사진|그림|image|photo|picture|画像|图片|图)?\s*[·ㆍ・]?\s*"
    r"AI\s*(?:일러스트레이션|일러스트|illustration|illustrations|イラスト|插画|插图)\s*$", re.I)
INLINE_IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
EM_RE = re.compile(r"(^|[^*])\*([^*\n]+)\*(?!\*)")
TABLE_SEP_CELL_RE = re.compile(r"^:?-{2,}:?$")
CARDNEWS_RE = re.compile(r"^:::\s*cardnews\s+(\d{4}-\d{2}-\d{2})\s*$")
QA_Q_RE = re.compile(r"^\*\*\s*Q\s*\d{0,2}\s*[.．)）:：]\s*([\s\S]+?)\s*\*\*\s*$")
SAFE_IMG_RE = re.compile(r"^(?:https?://|/|assets/)", re.I)
COVER_ALT_SUFFIX = {"ko": " 대표 이미지", "en": " cover image", "zh": " 封面图片", "ja": " アイキャッチ"}


def _strip_img_label(text):
    t = str(text or "")
    for _ in range(2):
        t = IMG_TAIL_LABEL_RE.sub("", t)
    return t.strip()


def _safe_img_src(src, base):
    s = str(src or "").strip()
    if not s or not SAFE_IMG_RE.match(s) or re.search(r"[\s\"'<>]", s):
        return ""
    if s.startswith("/") or re.match(r"^https?:", s, re.I):
        return s
    if s.lower().startswith("assets/"):
        return base + "/" + s
    return base + "/" + s


def fig_html(alt, src, base):
    s = _safe_img_src(src, base)
    cap = _strip_img_label(alt)
    if not s:
        return esc(cap)
    return ('<figure class="article-inline-img">'
            f'<img src="{attr(s)}" alt="{attr(cap)}" width="1600" height="900" '
            'loading="lazy" decoding="async">'
            + (f"<figcaption>{esc(cap)}</figcaption>" if cap else "")
            + "</figure>")


def inline(s, lang="ko", base="https://insightbriefnews.com"):
    raw = "" if s is None else str(s)
    figs = []

    def _img(m):
        figs.append(fig_html(m.group(1), m.group(2), base))
        return "\x00%d\x00" % (len(figs) - 1)

    raw = INLINE_IMG_RE.sub(_img, raw)
    out = esc(raw)

    def _link(m):
        label, url = m.group(1), m.group(2)
        if not re.match(r"^(https?://|/|#|mailto:)", url):
            return label
        ext = ' target="_blank" rel="noopener noreferrer"' if re.match(r"^https?://", url) else ""
        return f'<a href="{url}"{ext}>{label}</a>'

    out = LINK_RE.sub(_link, out)
    out = BOLD_RE.sub(r"<strong>\1</strong>", out)
    out = EM_RE.sub(r"\1<em>\2</em>", out)
    if figs:
        def _fig(m):
            i = int(m.group(1))
            return figs[i] if i < len(figs) else ""
        out = re.sub("\x00(\\d+)\x00", _fig, out)
    return out


def _paragraph_html(text, lang, base):
    parts = []
    last = 0
    for m in INLINE_IMG_RE.finditer(text):
        before = text[last:m.start()]
        if before.strip():
            parts.append("<p>" + inline(before, lang, base) + "</p>")
        fig = fig_html(m.group(1), m.group(2), base)
        if fig:
            parts.append(fig)
        last = m.end()
    if not parts:
        return "<p>" + inline(text, lang, base) + "</p>"
    rest = text[last:]
    if rest.strip():
        parts.append("<p>" + inline(rest, lang, base) + "</p>")
    return "\n".join(parts)


def _table_cells(line):
    s = str(line or "").strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def _is_table_sep(line):
    cells = [c for c in _table_cells(line) if c]
    if not cells:
        return False
    return all(TABLE_SEP_CELL_RE.match(re.sub(r"\s+", "", c)) for c in cells)


def _is_table_start(lines, i):
    if i + 1 >= len(lines):
        return False
    if not re.match(r"^\s*\|", lines[i] or ""):
        return False
    if not re.match(r"^\s*\|", lines[i + 1] or ""):
        return False
    return bool(_is_table_sep(lines[i + 1]))


def _table_html(lines, lang, base):
    rows = [_table_cells(l) for l in lines]
    head = rows.pop(0)
    rows.pop(0)
    cols = len(head)
    thead = "<thead><tr>" + "".join(
        f'<th scope="col">{inline(c, lang, base)}</th>' for c in head) + "</tr></thead>"
    body = []
    for r in rows:
        cells = []
        for k in range(cols):
            v = inline(r[k] if k < len(r) else "", lang, base)
            cells.append(f'<th scope="row">{v}</th>' if k == 0 else f"<td>{v}</td>")
        body.append("<tr>" + "".join(cells) + "</tr>")
    return ('<div class="table-wrap"><table class="article-table">' + thead +
            "<tbody>" + "".join(body) + "</tbody></table></div>")


BLOCK_RE = re.compile(r"^(##\s|###\s|>\s?|[-*]\s+|\d+\.\s+|\||:::)")


def render_body(md, lang="ko", base="https://insightbriefnews.com"):
    lines = str(md or "").replace("\r", "").split("\n")
    out, i, h2n = [], 0, 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("### "):
            out.append("<h3>" + inline(line[4:], lang, base) + "</h3>")
            i += 1
            continue
        if line.startswith("## "):
            h2n += 1
            out.append(f'<h2 id="sec-{h2n}">' + inline(line[3:], lang, base) + "</h2>")
            i += 1
            continue
        if re.match(r"^>\s?", line):
            q = []
            while i < len(lines) and re.match(r"^>\s?", lines[i]):
                q.append(re.sub(r"^>\s?", "", lines[i]))
                i += 1
            cite = ""
            if q and re.match(r"^—\s?", q[-1]):
                cite = re.sub(r"^—\s?", "", q.pop())
            out.append("<blockquote><p>" + inline(" ".join(q), lang, base) + "</p>" +
                       (f"<cite>{inline(cite, lang, base)}</cite>" if cite else "") + "</blockquote>")
            continue
        if re.match(r"^[-*]\s+", line):
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i]):
                items.append(re.sub(r"^[-*]\s+", "", lines[i]))
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(t, lang, base)}</li>" for t in items) + "</ul>")
            continue
        if re.match(r"^\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i]))
                i += 1
            out.append("<ol>" + "".join(f"<li>{inline(t, lang, base)}</li>" for t in items) + "</ol>")
            continue
        cm = CARDNEWS_RE.match(line)
        if cm:
            out.append('<div class="cn-mount" data-cn-date="' + attr(cm.group(1)) + '"></div>')
            i += 1
            continue
        qm = QA_Q_RE.match(line)
        if qm:
            qa = []
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r"^\*\*\s*Q\s*\d{0,2}\s*[.．)）:：]", lines[i]):
                qa.append(re.sub(r"^\s*A\s*\d{0,2}\s*[.．)）:：]\s*", "", lines[i]))
                i += 1
            out.append('<details class="qa"><summary>' + inline(qm.group(1), lang, base) + "</summary>"
                       '<div class="qa-body">' + _paragraph_html(" ".join(qa), lang, base) + "</div></details>")
            continue
        if _is_table_start(lines, i):
            trows = []
            while i < len(lines) and re.match(r"^\s*\|", lines[i]):
                if len(trows) > 1 and _is_table_start(lines, i):
                    break
                trows.append(lines[i])
                i += 1
            if len(trows) >= 3:
                out.append(_table_html(trows, lang, base))
            else:
                out.append("<p>" + inline(" ".join(trows), lang, base) + "</p>")
            continue
        p = []
        while i < len(lines) and lines[i].strip() and not BLOCK_RE.match(lines[i]):
            p.append(lines[i])
            i += 1
        if not p:
            p.append(line)
            i += 1
        out.append(_paragraph_html(" ".join(p), lang, base))
    return "\n".join(out)


# ---------------------------------------------------------------- pieces


def cover_html(site, a, lang="ko"):
    base = _base(site)
    c = _cat(site, a.get("category"))
    cov = a.get("cover") or {}
    photo = _safe_img_src(a.get("coverImage"), base)
    if photo:
        return ('<div class="cover cover--photo" data-theme="' + attr(a.get("category")) + '">'
                f'<img class="cover-img" src="{attr(photo)}" alt="{attr(str(a.get("title") or "") + COVER_ALT_SUFFIX.get(lang, COVER_ALT_SUFFIX["ko"]))}" '
                'loading="eager" fetchpriority="high" decoding="async" width="1600" height="900">'
                "</div>")
    return ('<div class="cover" data-theme="' + attr(a.get("category")) + '" role="img" '
            f'aria-label="{attr(c.get("label") or "")} 표지 이미지">'
            '<div class="cv-top"><span>' + esc(cov.get("label") or (c.get("en") or "") + " FILE") + "</span>"
            "<span>" + esc((site.get("brand") or {}).get("name") or "") + "</span></div>"
            '<span class="cv-tag">' + esc(c.get("en") or "") + "</span>"
            '<span class="cv-rule"></span>'
            '<span class="cv-word">' + esc(cov.get("word") or c.get("en") or "") + "</span>"
            '<span class="cv-num">01</span></div>')


def next_path_block(article, lang="ko"):
    """기사 하단 '이 기사 다음에 쓸 것' — 카테고리에 맞는 무료 도구 2개 + 스토어 1개.

    문안·연결은 tools/next_path.py 한 곳에서 4개국어로 만듭니다.
    JS 가 켜지면 assets/js/app.js 가 이 블록을 기사 발자취(article-foot) 뒤로 옮겨 씁니다.
    """
    try:
        import next_path
        return next_path.block(lang, str(article.get("category") or ""), "../")
    except Exception:
        return ""


# ---------------------------------------------------------------- 관련 기사 (2026-12-11)
# 기사에 "related": ["기사id", …] 를 적어 두면 그 순서대로, 모자라면 같은 섹션 → 최신 순으로
# 채워 기사 하단에 '관련 기사' 블록을 정적으로 그립니다(JS 가 켜지면 app.js 가 같은 내용을 다시 그림).
ARTICLES = []
RELATED_UI = {
    "ko": ("관련 기사", "같은 주제의 다른 리포트"),
    "en": ("Related stories", "More reports on this topic"),
    "zh": ("相关报道", "同一主题的其他报道"),
    "ja": ("関連記事", "同じテーマの他のレポート"),
}


def set_articles(articles):
    """관련 기사 블록이 참조할 기사 목록(그 언어로 번역된 목록)을 등록합니다."""
    global ARTICLES
    ARTICLES = list(articles or [])


_LOCAL_AUTHOR = {}


def localized_author(aid, lang, fallback=""):
    """외국어판 '관련 기사' 카드에 한국어 바이라인이 새지 않도록 그 언어 이름을 찾습니다.

    카드 목록은 한국어 기사 목록(ARTICLES)이라 제목·요약은 호출부에서 이미 번역본을 쓰지만
    필자 이름은 비어 있었습니다. data/articles.{lang}.json 의 같은 기사 필자를 우선 쓰고,
    없으면 그 언어 편집부 이름으로 대신합니다(2026-12-15, 외국어판 카드에 '인사이트 브리프 편집실'이
    남아 한 언어 안에 두 언어가 섮인 문제).
    """
    if lang == "ko":
        return fallback
    if lang not in _LOCAL_AUTHOR:
        table = {}
        try:
            path = os.path.join(ROOT, "data", f"articles.{lang}.json")
            with open(path, encoding="utf-8") as f:
                for it in json.load(f) or []:
                    if isinstance(it, dict) and it.get("id"):
                        table[it["id"]] = it.get("author") or ""
        except Exception:  # noqa: BLE001
            table = {}
        _LOCAL_AUTHOR[lang] = table
    name = _LOCAL_AUTHOR[lang].get(aid) or ""
    return name or HOUSE_DESK.get(lang, fallback)


HOUSE_DESK = {"en": "INSIGHT BRIEF Editorial Desk", "zh": "INSIGHT BRIEF 编辑部",
              "ja": "INSIGHT BRIEF 編集部"}


def pick_related(a, n=3):
    by_id = {x.get("id"): x for x in ARTICLES if isinstance(x, dict)}
    out = []
    for rid in (a.get("related") or []):
        x = by_id.get(rid)
        if x and x.get("id") != a.get("id") and x not in out:
            out.append(x)
    for x in ARTICLES:
        if len(out) >= n:
            break
        if x.get("id") != a.get("id") and x.get("category") == a.get("category") and x not in out:
            out.append(x)
    for x in ARTICLES:
        if len(out) >= n:
            break
        if x.get("id") != a.get("id") and x not in out:
            out.append(x)
    return out[:n]


def related_block(site, a, lang="ko"):
    items = pick_related(a)
    if not items:
        return ""
    head, sub = RELATED_UI.get(lang, RELATED_UI["ko"])
    cards = []
    for x in items:
        c = _cat(site, x.get("category"))
        href = esc(str(x.get("id")) + ".html")
        cards.append(
            '<article class="card"><div class="kicker">' + esc(c.get("label")) + '</div>'
            f'<h3><a href="{href}">{esc(x.get("title"))}</a></h3>'
            f'<p class="deck">{esc(x.get("deck") or "")}</p>'
            '<div class="meta"><span>' + esc(localized_author(x.get("id"), lang, x.get("author") or "")) + '</span><span class="dot"></span>'
            '<span>' + esc(fmt_date(lang, x.get("publishedAt"))) + '</span></div></article>')
    return ('<section class="related-inline" aria-label="' + attr(head) + '" style="margin-top:34px">'
            '<div class="section-head"><h2>' + esc(head) + '</h2><div class="sh-right">' + esc(sub) + '</div></div>'
            '<div class="grid grid-3">' + "".join(cards) + '</div></section>')


# 2026-12-31 애드센스 수동 배치 — 자동 광고 OFF 뒤 기사의 본문 하단(팩트체크·출처·작성자 박스 아래)에만
# 반응형 디스플레이 1개. 헤더·히어로·첫 화면과 겹치지 않습니다. app.js 의 manualAdHTML 과 같은 마크업.
AD_CLIENT = "ca-pub-7853253075143438"
AD_SLOT_ARTICLE = "5928943350"


def manual_ad_block(slot=AD_SLOT_ARTICLE):
    return ('<div class="ib-ad-slot" role="complementary" aria-label="Advertisement">'
            '<span class="ib-ad-label">ADVERTISEMENT</span>'
            f'<ins class="adsbygoogle" style="display:block" data-ad-client="{AD_CLIENT}" '
            f'data-ad-slot="{slot}" data-ad-format="auto" data-full-width-responsive="true"></ins>'
            '</div>')


# ---------------------------------------------------------------- 수익 연계 CTA 카드 (2027-01-02)
# 승인 시안(brief_cta_mockup_20270102.html)을 기사 템플릿에 그대로 반영합니다.
# · EN·JA 무역·원자재(trade): 네이비 카드 — Sponsor Inquiry(/en/ad.html) · PRO Report(/en/pro.html)
# · KO 경제·금융(economy)·리셀: 다크 잉크 카드 — 크몽 실전 키트(#1010798) · 전자책(upaper.kr)
# 기사 본문·작성자 박스(article-foot) 바로 아래, 관련 기사(related) 앞에 들어갑니다.
# ZH 기사에는 넣지 않습니다.
CTA_CARD_LINKS = {
    "trade": (("/en/ad.html", False), ("/en/pro.html", False)),
    "ko": (("https://kmong.com/gig/1010798", True),
           ("https://seojinhan.upaper.kr/content/1239679", True)),
}
CTA_CARD_COPY = {
    "en": {
        "aria": "Sponsor and PRO briefing for trade readers",
        "kick": "Sponsor · PRO Briefing",
        "side": "For Trade Readers",
        "title": ("Reach Global Trade &", "Commodity Readers"),
        "sub": "Sponsor our daily trade briefings or unlock PRO supply-chain alerts.",
        "btns": ("Sponsor Inquiry", "PRO Report"),
    },
    "ja": {
        "aria": "貿易・原材料の読者向けスポンサー・PROブリーフィング",
        "kick": "スポンサー · PRO ブリーフィング",
        "side": "貿易・原材料 読者向け",
        "title": ("世界の貿易・原材料", "リーダーに届ける"),
        "sub": "日刊の貿易ブリーフィングをスポンサーするか、PROのサプライチェーン速報をご覧ください。",
        "btns": ("スポンサー問い合わせ", "PROレポート"),
    },
    "ko": {
        "aria": "실전 자료 · 크몽 · 전자책",
        "kick": "실전 자료 · 크몽 · 전자책",
        "side": "1인 사업자 · 재테크",
        "title": ("바로 써먹는", "1인 사업자·재테크 실전 도구"),
        "sub": "서식 8종 + 계산기 13종 HTML 패키지(크몽)와 전자책을 확인하세요.",
        "btns": ("크몽 실전 키트", "전자책 보기"),
    },
}


def _resell_related(a):
    """리셀 관련 기사 — 태그·제목·id 에 리셀(resell)이 붙은 기사."""
    a = a or {}
    blob = " ".join([str(a.get("id") or ""), str(a.get("title") or ""), str(a.get("deck") or "")]
                    + [str(t) for t in (a.get("tags") or [])]).lower()
    return ("resell" in blob) or ("리셀" in blob)


def cta_card_kind(a, lang="ko"):
    """기사 하단 CTA 카드 종류 — 'trade'(EN·JA 무역·원자재) · 'ko'(KO 경제·금융·리셀) · ''(없음)."""
    cat = str((a or {}).get("category") or "")
    if lang in ("en", "ja") and cat == "trade":
        return "trade"
    if lang == "ko" and (cat == "economy" or _resell_related(a)):
        return "ko"
    return ""


def cta_card_block(a, lang="ko"):
    """기사 하단 수익 연계 CTA 카드 마크업. 대상 기사가 아니면 빈 문자열.

    assets/js/app.js 의 renderArticle 이 하이드레이션 때 이 정적 카드(.ib-cta)를 떼어 두었다가
    다시 작성자 박스(article-foot) 바로 아래에 되돌려 놓습니다.
    """
    kind = cta_card_kind(a, lang)
    if not kind:
        return ""
    c = CTA_CARD_COPY["ko" if kind == "ko" else lang]
    btns = []
    for i, (href, ext) in enumerate(CTA_CARD_LINKS[kind]):
        cls = "ib-cta-b ib-cta-b--pri" if i == 0 else "ib-cta-b ib-cta-b--sec"
        btns.append(
            f'<a class="{cls}" href="{attr(href)}"'
            + (' target="_blank" rel="noopener noreferrer"' if ext else '')
            + f'>{esc(c["btns"][i])} <span class="ib-cta-arr" aria-hidden="true">→</span></a>'
        )
    return (
        f'<aside class="ib-cta ib-cta--{kind}" aria-label="{attr(c["aria"])}">'
        f'<div class="ib-cta-k"><span class="ib-cta-kl">{esc(c["kick"])}</span>'
        f'<span class="ib-cta-kr">{esc(c["side"])}</span></div>'
        f'<h3 class="ib-cta-h">{esc(c["title"][0])}<br>{esc(c["title"][1])}</h3>'
        f'<p class="ib-cta-sub">{esc(c["sub"])}</p>'
        f'<div class="ib-cta-btns">{"".join(btns)}</div>'
        '</aside>'
    )


def article_html(site, a, lang="ko"):
    """#article-root 안에 미리 그려 둘 기사 본문(JS 없이도 읽히는 정적 HTML)."""
    base = _base(site)
    c = _cat(site, a.get("category"))
    t = ui(lang)
    summary = "".join(f"<li>{esc(s)}</li>" for s in (a.get("summary") or []))
    summary_block = (f'<div class="summary"><h2>{esc(t["summary"])}</h2><ol>{summary}</ol></div>'
                     if summary else "")
    fact = a.get("factCheck") or {}
    fact_block = ""
    if fact:
        srcs = "".join(f"<li><span>{esc(s.get('name'))}</span><span>{esc(s.get('note') or '')}</span></li>"
                       for s in (fact.get("sources") or []))
        fact_block = ('<section class="factcheck"><div class="fc-head"><span class="badge">FACT</span>'
                      f'<h2>{esc(fact.get("title") or "")}</h2></div>'
                      + (f'<p class="fc-note">{esc(fact.get("note"))}</p>' if fact.get("note") else "")
                      + (f"<ul>{srcs}</ul>" if srcs else "") + "</section>")
    tags = a.get("tags") or []
    tags_block = ('<div class="tags">' + "".join(
        f'<a href="../?q={esc(tg)}">#{esc(tg)}</a>' for tg in tags) + "</div>") if tags else ""
    cover_label = ((a.get("cover") or {}).get("label") or c.get("en") or "")
    return (
        '<header class="article-head"><div class="container"><div class="inner">'
        f'<span class="kicker">{esc(c.get("label"))} · {esc(c.get("en"))}</span>'
        f'<h1 class="article-title">{esc(a.get("title"))}</h1>'
        f'<p class="article-deck">{esc(a.get("deck"))}</p>'
        '<div class="article-byline">'
        f'<span class="who">{esc(a.get("author"))}</span><span class="sep"></span>'
        f'<span>{esc(a.get("authorRole") or "")}</span><span class="sep"></span>'
        f'<span>{esc(fmt_date(lang, a.get("publishedAt")))}</span><span class="sep"></span>'
        f'<span>{esc(read_label(lang, a))}</span>'
        "</div></div></div></header>"
        '<figure class="article-cover">' + cover_html(site, a, lang)
        + f'<figcaption class="caption"><span>{esc(cover_label)} — {esc(c.get("label"))} {esc(t["caption"])}</span></figcaption>'
        "</figure>"
        '<div class="article-layout"><div class="article-main">'
        + summary_block
        + '<div class="article-body" id="article-body">' + render_body(a.get("body"), lang, base) + "</div>"
        + fact_block + tags_block
        + '<div class="article-foot"><div class="author-box">'
        f'<div class="avatar">{esc(str(a.get("author") or "I")[:1])}</div>'
        f'<div><div class="ab-name">{esc(a.get("author"))}</div>'
        f'<div class="ab-role">{esc(a.get("authorRole") or "")}</div>'
        f'<p>{esc(a.get("disclaimer") or "")}</p></div></div>'
        f'<div class="tip-box"><p><b>{esc(t["investigate"])}</b> {esc(t["tip"])}</p>'
        f'<a class="btn btn-sm btn-ghost" href="../contact.html#tip">{esc(t["tip_cta"])}</a></div></div>'
        + cta_card_block(a, lang)
        + manual_ad_block()
        + next_path_block(a, lang)
        + related_block(site, a, lang)
        + "</div>"
        f'<aside class="article-side"><nav class="toc" id="toc" aria-label="{attr(t["toc"])}"></nav></aside>'
        "</div>")


# ---------------------------------------------------------------- home blocks

HOME_TEXT = {
    "ko": {
        "h1": "인사이트 브리프 — 숫자 뒤의 맥락을 읽는 독립 경제 웹진",
        "p": "경제·금융, 무역·원자재, AI·테크, 부동산·세제 현장을 공개 자료와 인터뷰로 추적하는 독립 리서치 웹진입니다. 모든 리포트에 기준일과 출처를 함께 적고, 기사에 쓰인 계산은 무료 도구로 직접 확인할 수 있게 열어 둡니다.",
        "read": "리포트 읽기",
    },
    "en": {
        "h1": "INSIGHT BRIEF — an independent economic webzine that reads the context behind the numbers",
        "p": "We track the economy, trade and commodities, AI and technology, property and tax through public records and interviews. Every report carries its sources and cut-off date, and the calculations behind each story stay open as free tools.",
        "read": "Read the report",
    },
    "zh": {
        "h1": "INSIGHT BRIEF — 读懂数字背后脉络的独立经济网络杂志",
        "p": "以公开资料与采访追踪经济金融、贸易与原材料、AI与技术、房地产与税务的独立研究媒体。每篇报道都标注基准日与来源，报道中使用的计算以免费工具开放，读者可以自行复核。",
        "read": "阅读报道",
    },
    "ja": {
        "h1": "INSIGHT BRIEF — 数字の向こう側を読み解く独立系経済ウェブマガジン",
        "p": "経済・金融、貿易・原材料、AI・テクノロジー、不動産・税制を公開資料と取材で追う独立系リサーチメディアです。すべてのレポートに基準日と出典を明記し、記事で使った計算は無料ツールとして公開しています。",
        "read": "レポートを読む",
    },
}


def intro_html(lang):
    t = HOME_TEXT.get(lang) or HOME_TEXT["ko"]
    return (INTRO_START + "\n"
            '<section class="seo-intro" aria-label="' + attr(t["h1"]) + '">\n'
            f'  <h1 class="seo-intro-t">{esc(t["h1"])}</h1>\n'
            f'  <p class="seo-intro-p">{esc(t["p"])}</p>\n'
            "</section>\n" + INTRO_END)


def hero_html(site, articles, lang):
    t = ui(lang)
    txt = HOME_TEXT.get(lang) or HOME_TEXT["ko"]
    prefix = "" if lang == "ko" else "../"
    pool = [a for a in articles]
    if not pool:
        return HERO_START + "\n" + HERO_END
    pool.sort(key=lambda x: str(x.get("publishedAt") or ""), reverse=True)
    feat = next((a for a in pool if a.get("featured")), pool[0])
    c = _cat(site, feat.get("category"))
    briefs = []
    for cat in site.get("categories") or []:
        n = sum(1 for a in articles if a.get("category") == cat.get("id"))
        briefs.append(f'<a class="brief" href="?cat={esc(cat.get("id"))}">'
                      f'<h4>{esc(cat.get("label"))} <span style="color:var(--muted);font-weight:600">{n}</span></h4>'
                      f'<p>{esc(cat.get("desc") or "")}</p></a>')
    url = f'{prefix}a/{feat.get("id")}.html'
    return (HERO_START + "\n"
            '<div class="hero-cover"><a href="' + attr(url) + '">' + cover_html(site, feat, lang) + "</a></div>"
            '<div class="hero-body">'
            f'<span class="kicker">{esc(t["top"])} · {esc(c.get("label"))}</span>'
            f'<h2 class="hero-title"><a href="{attr(url)}">{esc(feat.get("title"))}</a></h2>'
            f'<p class="hero-deck">{esc(feat.get("deck"))}</p>'
            '<div class="hero-meta"><div class="meta">'
            f'<span class="who" style="color:var(--ink-2);font-weight:600">{esc(feat.get("author"))}</span>'
            '<span class="dot"></span>'
            f'<span>{esc(fmt_date(lang, feat.get("publishedAt")))}</span><span class="dot"></span>'
            f'<span>{esc(read_label(lang, feat))}</span></div>'
            f'<a class="read-link" href="{attr(url)}">{esc(txt["read"])} <span>→</span></a></div>'
            "</div>"
            '<div class="hero-aside">' + "".join(briefs) + "</div>\n" + HERO_END)


HERO_SECTION_RE = re.compile(r'<section class="hero" id="hero"[^>]*>(.*?)</section>', re.S)
INTRO_BLOCK_RE = re.compile(re.escape(INTRO_START) + r".*?" + re.escape(INTRO_END), re.S)
HERO_BLOCK_RE = re.compile(re.escape(HERO_START) + r".*?" + re.escape(HERO_END), re.S)


def home_path(lang):
    return os.path.join(ROOT, LANG_FOLDER.get(lang, ""), "index.html")


def strip_home_seo(langs=LANGS):
    """이전 빌드가 홈에 넣어 둔 정적 h1·톱기사 블록을 걷어냅니다(멱등 빌드용)."""
    touched = []
    for lang in langs:
        p = home_path(lang)
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            src = f.read()
        out = INTRO_BLOCK_RE.sub("", src)
        out = HERO_BLOCK_RE.sub("", out)
        if out != src:
            with open(p, "w", encoding="utf-8") as f:
                f.write(out)
            touched.append(lang)
    return touched


def apply_home_seo(langs=LANGS, quiet=False):
    """홈(index.html · en/ · zh/ · ja/)에 정적 h1·소개문과 톱기사 블록을 넣습니다."""
    done = []
    for lang in langs:
        p = home_path(lang)
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            src = f.read()
        if INTRO_BLOCK_RE.search(src):
            src = INTRO_BLOCK_RE.sub("", src)
        if HERO_BLOCK_RE.search(src):
            src = HERO_BLOCK_RE.sub("", src)
        try:
            site_path = os.path.join(ROOT, "data", f"site.{lang}.json") if lang != "ko" \
                else os.path.join(ROOT, "data", "site.json")
            with open(site_path, encoding="utf-8") as f:
                site = json.load(f)
            arts_path = os.path.join(ROOT, "data", f"articles.{lang}.json") if lang != "ko" \
                else os.path.join(ROOT, "data", "articles.json")
            with open(arts_path, encoding="utf-8") as f:
                articles = json.load(f)
        except Exception as e:  # noqa: BLE001
            if not quiet:
                print(f"  ! {lang} 홈 정적 블록 데이터: {e}")
            continue
        articles = [a for a in articles if _article_has_lang(a, lang)]

        def _hero_repl(m):
            tag = m.group(0)[: m.group(0).index(">") + 1]
            return tag + hero_html(site, articles, lang) + "</section>"

        new_src = HERO_SECTION_RE.sub(_hero_repl, src, count=1)
        new_src = re.sub(r'(\n[ \t]*<section class="hero" id="hero")',
                         "\n    " + intro_html(lang) + r"\1", new_src, count=1)
        if new_src != src:
            with open(p, "w", encoding="utf-8") as f:
                f.write(new_src)
            done.append(lang)
    if not quiet and done:
        print("  홈 정적 h1·톱기사 블록: " + ", ".join(done))
    return done


def _article_has_lang(a, lang):
    try:
        import i18n_core as C
        return lang in C.article_locales(a)
    except Exception:
        return True


# ---------------------------------------------------------------- article pages

ARTICLE_ROOT_RE = re.compile(r'(<div id="article-root">)(.*?)(\n[ \t]*</div>)', re.S)


def inject_article_root(page, site, a, lang="ko"):
    """article.html 틀의 #article-root 안을 정적 본문으로 바꿉니다."""
    body = article_html(site, a, lang)
    new, n = ARTICLE_ROOT_RE.subn(
        lambda m: m.group(1) + "\n" + body + m.group(3), page, count=1)
    return new if n else page
