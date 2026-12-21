"""英国研究所 / 学校自己的博士招聘页适配器，由 collect_postings.py 注册（ADAPTERS / VIA_RANK）。
用来替代被 Cloudflare 拦截的 FindAPhD（路线图第 5 项“原始出处”）。

- Francis Crick Institute：“PhD student positions” 列表（?page=N 翻页）列出当年每个博士课题，课题页有
  “Application close date 03 November 2026, 12:00 GMT”。资助与资格写在招生总页（PhD student recruitment）上，
  对全部课题适用：“Candidates of all nationalities can apply”、学费（含国际生）与免税生活费；少数课题另有资格限制时
  写在课题页顶部（按课题页正文判断限本土）。robots.txt 只禁止 /admin/、/search/、/user/ 等后台路径。
- MRC Laboratory of Medical Sciences（LMS）：“LMS 4-year PhD studentships” 招生页列出当年每个资助课题（课题介绍是 .docx 附件），
  截止日期、资助与资格对全部课题适用，都写在同一页上，所以列表与详情都读这一页（每个课题读一次，同页带 #锚点区分）。
  robots.txt 只禁止 /wp-admin/。
- Babraham Institute（剑桥）：“PhD Opportunities”页列出当年全部博士课题（<h3>Project Title: …</h3>），按资助分节：
  BioSCaPe iDLA（课题下写 “Fully funded BioSCaPe iDLA Studentship”）、Cambridge Biosciences DTP（节首写
  “a 4-year Targeted Research Studentship will be available”）、“PhD in Biological Science” 节是自费竞争名额（unfunded，不收）。
  页面写统一截止 “The applications deadline for all PhD studentships: 8th December 2026”，个别课题另写 closing date 时以课题为准。
  页面没写国籍资格与金额，cn 按正文判断（多为 check），金额留空。robots.txt 只禁止 /core/、/admin/、/search/、/user/ 等后台路径。
"""
from __future__ import annotations

import re

import collect_postings as cp
from collect_postings import Fetcher, page_text, parse_day

# ───────────────────────── Francis Crick Institute ─────────────────────────

CRICK = "https://www.crick.ac.uk"
CRICK_LIST = CRICK + "/careers-and-study/students/phd-students/phd-student-positions?page={page}"
CRICK_TERMS = CRICK + "/careers-study/students/phd-student-recruitment"
_CRICK: dict[str, str] = {}  # 招生总页上对全部课题适用的资助与资格原句


def crick_terms(raw: str) -> dict[str, str]:
    """从招生总页摘出资助金额、学费与国籍原句；页面上没写的就留空（不猜）。"""
    text = page_text(raw)
    stipend = re.search(r"£[\d,]+ tax-free student stipend[^.]{0,80}?per year for \w+ years", text)
    fees = re.search(r"Tuition fees \(including for international students\)", text)
    who = re.search(r"Candidates of all nationalities can apply[^.]{0,80}", text)
    return {"amount": stipend.group(0) if stipend else "", "fees": fees.group(0) if fees else "",
            "who": who.group(0).strip() if who else ""}


def crick_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    _CRICK.clear()
    _CRICK.update(crick_terms(f.get(CRICK_TERMS).text))
    # 列表每次打开的排序不固定（同一课题会出现在不同页、有的页轮不到），所以按翻页栏的最后一页把每页都读一遍，
    # 再读第二遍补上第一遍漏掉的；不能在“某页没有新课题”时提前停
    seen: dict[str, str] = {}
    first = f.get(CRICK_LIST.format(page=0)).text
    last = min(max([int(n) for n in re.findall(r"[?&]page=(\d+)", first)] or [0]), 30)
    for rnd in range(2):
        for page in range(last + 1):
            raw = first if rnd == 0 and page == 0 else f.get(CRICK_LIST.format(page=page)).text
            for path, slug in re.findall(r'href="(/careers-study/vacancies/([a-z0-9-]+))"', raw):
                seen.setdefault(slug, CRICK + path)
    return list(seen.items())


def crick_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    # 标题形如“Sateriale Lab | Host-pathogen interactions …”：去掉课题组前缀，与其他平台上的同一课题能去重
    title = re.sub(r"^.{0,80}?\bLabs?\s*\|\s*", "", page_text(h1.group(1)) if h1 else "")
    # 截止后课题页不撤，标签改成“Applications closed”并加横幅“Deadline for applications has passed.”：记为已截止
    m = re.search(r"(?:Application close date|Applications closed)</div>\s*<div[^>]*>\s*<span[^>]*>\s*([^<]+?)\s*</span>\s*"
                  r"(?:<span[^>]*>\s*([A-Z]{2,4})\s*</span>)?", raw)
    if "Deadline for applications has passed" in raw or (m and "Applications closed</div>" in m.group(0)):
        return None, "已截止"
    if not m:
        return None, "页面无截止日期"
    deadline = parse_day(m.group(1).split(",")[0])
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    if not (_CRICK.get("amount") or _CRICK.get("fees")):
        return None, "未写资助"  # 招生总页没读到资助原句：不收，不猜
    text = page_text(raw)
    cn = "no" if cp.cn_of(text) == "no" else "yes" if _CRICK.get("who") else "check"
    return {
        "id": f"crick:{jid}", "title": title[:200], "url": url, "org": "The Francis Crick Institute",
        "country": "UK", "place": "London", "level": "phd", "deadline": deadline,
        "quote": "Application close date " + " ".join(g for g in m.groups() if g),
        "funding_for": _CRICK.get("fees", ""), "amount": _CRICK.get("amount", ""),
        "cn": cn, "flags": cp.flags_of(text), "via": "Crick",
    }, "收录"


# ───────────────────────── MRC Laboratory of Medical Sciences ─────────────────────────

LMS_PAGE = "https://lms.mrc.ac.uk/work-and-study/studentships/lms-4-year-phd-studentships/"
LMS_PROJECT = re.compile(r'href="https://lms\.mrc\.ac\.uk/wp-content/uploads/([A-Za-z0-9-]+)-Project[^"]*\.docx"[^>]*>([^<]{5,200})<')


LMS_HUB = "https://lms.mrc.ac.uk/work-and-study/studentships/"
LMS_CLOSED = re.compile(r"Recruitment for our \d{4} PhD programmes? is now closed", re.I)


def lms_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    # 一年一轮：本轮截止后招生页会撤下（404），招生总页改写“Recruitment for our 2027 PhD programmes is now closed”。
    # 总页写明已关闭时当作“本轮无在招”返回空，不报错；总页没写关闭则照常报错，以免漏看改版。
    try:
        raw = f.get(LMS_PAGE).text
    except Exception:
        hub = page_text(f.get(LMS_HUB).text)
        m = LMS_CLOSED.search(hub)
        if not m:
            raise
        print(f"[lms] 招生页已撤下，总页写“{m.group(0)}”，本轮无在招")
        return []
    return [(slug.lower(), f"{LMS_PAGE}#{slug.lower()}") for slug, _ in dict(LMS_PROJECT.findall(raw)).items()]


def lms_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    title = next((page_text(t) for slug, t in LMS_PROJECT.findall(raw) if slug.lower() == jid), "")
    if not title:
        return None, "非博士/博后岗位"
    text = page_text(raw)
    m = re.search(r"Application deadline:?\s*(?:\w+day\s+)?(\d{1,2})\s*(?:st|nd|rd|th)?\s+([A-Z][a-z]+\s+\d{4})(?:\s*\(([\d:]+)\))?", text)
    deadline = parse_day(f"{m.group(1)} {m.group(2)}") if m else None
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    stipend = re.search(r"tax-free stipend of £[\d,]+ per year, for \w+ years", text)
    fees = re.search(r"Full coverage of student tuition fees", text)
    if not (stipend or fees):
        return None, "未写资助"
    cn = "no" if cp.cn_of(text) == "no" else "yes" if re.search(r"open to applicants of all nationalities", text) else "check"
    return {
        "id": f"lms:{jid}", "title": title[:200], "url": url, "org": "MRC Laboratory of Medical Sciences (LMS)",
        "country": "UK", "place": "London", "level": "phd", "deadline": deadline, "quote": m.group(0).strip(),
        "funding_for": fees.group(0) if fees else "", "amount": stipend.group(0) if stipend else "",
        "cn": cn, "flags": cp.flags_of(text), "via": "MRC LMS",
    }, "收录"


# ───────────────────────── University of Southampton ─────────────────────────
# 学校自己的“当前在招博士课题”列表（/study/postgraduate-research/projects?page=N，约 24 页），每张卡片写明
# Closing date 与 Funding（Competition funded / Fully funded (UK only) / Fully funded (UK and international)）。
# 竞争性资助按本库规则不收，所以列表阶段只挑“Fully funded”的课题去读详情页；详情页顶部同样写着 Funding 与 Closing date，
# 以详情页为准。robots.txt 只禁止 /research/search/、/profileview/ 等，不禁止 /study/postgraduate-research/projects。
# 详情页“Fees and funding”一节多是学校通用说明，没有写具体金额 → amount 留空，不猜。

SOTON = "https://www.southampton.ac.uk"
SOTON_LIST = SOTON + "/study/postgraduate-research/projects?page={page}"
SOTON_CARD = re.compile(r'<a href="(/study/postgraduate-research/projects/([a-z0-9-]+))" class="card-link">.*?'
                        r'Funding:</span>\s*<span>([^<]*)</span>', re.S)
_MON3 = {m[:3]: i + 1 for i, m in enumerate(cp.MONTHS)}


def soton_day(s: str) -> str | None:
    """'31 Jan 2027' / '31 January 2027' → ISO。"""
    from datetime import date
    m = re.search(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if not m or m.group(2).lower() not in _MON3:
        return parse_day(s)
    try:
        return date(int(m.group(3)), _MON3[m.group(2).lower()], int(m.group(1))).isoformat()
    except ValueError:
        return None


def soton_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    seen: dict[str, str] = {}
    for page in range(min(max_pages, 40)):
        # 翻到后面某页偶尔 504：第 1 页就失败才算列表失败，之后的页失败就停在已拿到的页
        try:
            raw = f.get(SOTON_LIST.format(page=page)).text
        except Exception as e:  # noqa: BLE001
            if not page:
                raise
            print(f"[soton] 第 {page + 1} 页失败（{type(e).__name__}），保留前 {page} 页的 {len(seen)} 个")
            break
        cards = SOTON_CARD.findall(raw)
        if not cards:
            break
        for path, slug, funding in cards:
            if funding.strip().lower().startswith("fully funded"):
                seen.setdefault(slug, SOTON + path)
    return list(seen.items())


def soton_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    text = page_text(raw)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    title = page_text(h1.group(1)) if h1 else ""
    fund = re.search(r"Funding\s+(Fully funded \([^)]*\)|Competition funded|Self[- ]funded[^.]{0,40}?)\s+Type of degree", text)
    if not fund or not fund.group(1).lower().startswith("fully funded"):
        return None, "自费或竞争性资助"
    m = re.search(r"Closing date\s+(\d{1,2}\s+[A-Za-z]{3,9}\.?\s+\d{4})", text)
    deadline = soton_day(m.group(1)) if m else None
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    who = fund.group(1)
    cn = "yes" if re.search(r"international", who, re.I) else "no" if re.search(r"UK only", who, re.I) else "check"
    if cn == "yes" and cp.cn_of(text) == "no":
        cn = "check"  # 页面正文另写了限本土：不凭标签判断
    level = "postdoc" if cp.POSTDOC.search(title) and not cp.PHD.search(title) else "phd"
    return {
        "id": f"soton:{jid}", "title": title[:200], "url": url, "org": "University of Southampton",
        "country": "UK", "place": "Southampton", "level": level, "deadline": deadline,
        "quote": "Closing date " + m.group(1), "funding_for": "Funding: " + who, "amount": "",
        "cn": cn, "flags": cp.flags_of(text), "via": "Southampton",
    }, "收录"


# ───────────────────────── Coventry University ─────────────────────────
# 学校自己的“Research studentships”列表（一页，列出当前在招的带资助课题；无资助的课题另放在 non-funded-studentships 页，不读）。
# 课题页顶部是固定字段：Eligibility / Duration / Application deadline / Start date；资助写在“Funding”小节
# （如 “Tuition fees and bursary”，多不写金额 → amount 留空，不猜）。robots.txt 只禁 /episerver、/shared-content、站内搜索等。

COV = "https://www.coventry.ac.uk"
COV_LIST = COV + "/research/research-opportunities/research-students/research-studentships/"
COV_LINK = re.compile(r'href="(?:https://www\.coventry\.ac\.uk)?(/research/research-opportunities/research-students/'
                      r'research-studentships/([a-z0-9-]+)/)"')


def cov_field(raw: str, label: str) -> str:
    m = re.search(rf"<strong>\s*{label}:?\s*</strong>(.*?)</p>", raw, re.S | re.I)
    return page_text(m.group(1)) if m else ""


def cov_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    seen: dict[str, str] = {}
    for path, slug in COV_LINK.findall(f.get(COV_LIST).text):
        if "non-funded" not in slug:
            seen.setdefault(slug, COV + path)
    return list(seen.items())


def cov_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    title = page_text(h1.group(1)) if h1 else ""
    fund = re.search(r"<h3>\s*Funding\s*</h3>\s*<p>(.*?)</p>", raw, re.S | re.I)
    fund_text = page_text(fund.group(1)) if fund else ""
    if not fund_text or re.search(r"self[- ]fund|non[- ]funded|no funding", fund_text, re.I):
        return None, "自费或竞争性资助"
    when = cov_field(raw, "Application deadline")
    deadline = soton_day(when) if when else None
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    who = cov_field(raw, "Eligibility")
    cn = ("yes" if re.search(r"international", who, re.I) else
          "no" if re.search(r"\bUK only\b|home (fee|student)s? only", who, re.I) else "check")
    text = page_text(raw)
    if cn == "yes" and cp.cn_of(text) == "no":
        cn = "check"  # 正文另写了限本土：不凭顶部字段判断
    return {
        "id": f"coventry:{jid}", "title": title[:200], "url": url, "org": "Coventry University",
        "country": "UK", "place": "Coventry", "level": "phd", "deadline": deadline,
        "quote": "Application deadline: " + when, "funding_for": "Funding: " + fund_text, "amount": "",
        "cn": cn, "flags": cp.flags_of(text), "via": "Coventry",
    }, "收录"


# ───────────────────────── Loughborough University ─────────────────────────
# 学校自己的“PhD opportunities”列表（一页，约 100 个课题），每张卡片写明 Funding status（Funded / Self-funded）；
# 列表阶段只挑 Funded 的读详情页。详情页顶部固定写 “Fees for 2027-28 (per academic year) (Funded) UK: … International: …”
# 与 Application deadline；国际生一栏 Fully funded → 可申，Part funded / Not applicable → 国际生要自付学费差额，按本库规则算限本土。
# 写着 “offered on a competitive basis” 的是 CENTA 等培训项目的课题（课题多于名额、统一择优），按规则不逐条收，
# 由项目级信源 centa-nerc-studentships 覆盖。robots.txt 不禁止 /study/postgraduate/research-degrees/。

LBORO = "https://www.lboro.ac.uk"
LBORO_LIST = LBORO + "/study/postgraduate/research-degrees/phd-opportunities/"
# 2026-12-09 改版：<li 后换行、资助状态多套一层 <span>，“Funded”改写为“Funding available”；详情页的
# “(Funded)”标记改成顶部字段“Funding status Funding available”。新旧两种写法都认
LBORO_CARD = re.compile(r'<li\s+class="list__item js-degree[^"]*".*?href="(/study/postgraduate/research-degrees/phd-opportunities/'
                        r'([^"/]+)/)".*?Funding status</span>\s*(?:<span[^>]*>\s*)?([^<]*?)\s*</span>', re.S)
LBORO_FUNDED = ("funded", "funding available")
LBORO_FEES = re.compile(r"Fees for \d{4}-\d{2} \(per academic year\) (?:\(Funded\) )?UK: (.{3,30}?) International: (.{3,30}?)"
                        r" (?:(?:Full|Part)-time|Fees and funding)")


def lboro_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    seen: dict[str, str] = {}
    for path, slug, status in LBORO_CARD.findall(f.get(LBORO_LIST).text):
        if status.strip().lower() in LBORO_FUNDED:
            seen.setdefault(slug, LBORO + path)
    return list(seen.items())


def lboro_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    text = page_text(raw)
    h = re.search(r'degree-info__heading-title">(.*?)</span>', raw, re.S) or re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    title = re.sub(r"\s+", " ", page_text(h.group(1))).strip() if h else ""
    fees = LBORO_FEES.search(text)
    if not fees or not ("(Funded) UK:" in text or re.search(r"Funding status Funding available\b", text)):
        return None, "自费或竞争性资助"
    if re.search(r"offered on a competitive basis", text, re.I):
        return None, "培训项目课题（课题多于名额，按项目级信源收）"
    m = re.search(r"Application deadline (\d{1,2} [A-Za-z]+ \d{4})", text)
    deadline = soton_day(m.group(1)) if m else None
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    intl = fees.group(2).strip()
    cn = "yes" if intl.lower() == "fully funded" else "no" if re.match(r"part funded|not applicable", intl, re.I) else "check"
    if cn == "yes" and cp.cn_of(text) == "no":
        cn = "check"  # 正文另写了限本土：不凭顶部字段判断
    pay = re.search(r"stipend[^£]{0,80}?£[\d,]+\s+per\s+(?:annum|year)", text)
    return {
        "id": f"lboro:{jid}", "title": title[:200], "url": url, "org": "Loughborough University",
        "country": "UK", "place": "Loughborough", "level": "phd", "deadline": deadline,
        "quote": "Application deadline " + m.group(1),
        "funding_for": f"UK: {fees.group(1)}; International: {intl}", "amount": (pay.group(0) if pay else "")[:200],
        "cn": cn, "flags": cp.flags_of(text), "via": "Loughborough",
    }, "收录"


# ───────────────────────── Heriot-Watt University（EGIS 学院） ─────────────────────────
# 全校没有统一的在招课题列表（总页“Current opportunities”只链到各学院）；只有 Energy, Geoscience, Infrastructure and Society
# 学院有一张“Funded Research Opportunities”表（编号 / 课题 / 截止），每个课题页顶部是固定字段：
# Code / Funding（如 “Fully funded (UK students only)”“Fully funded (Students worldwide)”）/ Supervisor / Start date / Closing date，
# 资助金额写在“Funding information”小节（如 “stipend (£21,805 in 2026-27) for 42 months”）。robots.txt 只禁站内搜索与 /testing/。

HW = "https://www.hw.ac.uk"
HW_PATH = "/about/our-schools/energy-geoscience-infrastructure-and-society/study-with-us/postgraduate-research/funded-research-opportunities"
HW_LIST = HW + HW_PATH
HW_ROW = re.compile(r'<tr><td>([^<]+)</td><td><a[^>]*href="(?:https://www\.hw\.ac\.uk)?(' + re.escape(HW_PATH) + r'/([a-z0-9-]+))"')


def hw_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    seen: dict[str, str] = {}
    for _code, path, slug in HW_ROW.findall(f.get(HW_LIST).text):
        seen.setdefault(slug, HW + path)
    return list(seen.items())


def hw_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    text = page_text(raw)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    title = re.sub(r"\s+", " ", page_text(h1.group(1))).strip() if h1 else ""
    title = re.sub(r"^(?:PhD|EngD|MPhil)\s+", "", title)  # 标题前缀是学位名（页面自带），去掉
    fund = re.search(r"Funding\s+(.{3,60}?)\s+School\s", text)
    who = fund.group(1).strip() if fund else ""
    if not who.lower().startswith("fully funded"):
        return None, "自费或竞争性资助"
    m = re.search(r"Closing date\s+(?:[A-Z][a-z]+day,\s+)?(\d{1,2}\s+[A-Za-z]+\s+\d{4})", text)
    deadline = soton_day(m.group(1)) if m else None
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    cn = ("yes" if re.search(r"worldwide|international", who, re.I)
          else "no" if re.search(r"UK (?:students )?only|home", who, re.I) else "check")
    if cn == "yes" and cp.cn_of(text) == "no":
        cn = "check"  # 正文另写了限本土：不凭顶部字段判断
    pay = re.search(r"stipend \(?[^£]{0,60}?£[\d,]+[^)]{0,30}\)? for (?:up to )?\d+ months", text)
    level = "postdoc" if cp.POSTDOC.search(title) and not cp.PHD.search(title) else "phd"
    return {
        "id": f"hw:{jid}", "title": title[:200], "url": url, "org": "Heriot-Watt University",
        "country": "UK", "place": "Edinburgh", "level": level, "deadline": deadline,
        "quote": "Closing date " + m.group(1), "funding_for": "Funding: " + who,
        "amount": (pay.group(0) if pay else "")[:200], "cn": cn, "flags": cp.flags_of(text), "via": "Heriot-Watt",
    }, "收录"


QM = "https://www.qmul.ac.uk"
QM_LIST = QM + "/eecs/phd/phd-studentships/"
QM_LINK = re.compile(r'href="(?:https://www\.qmul\.ac\.uk)?(/eecs/phd/phd-studentships/([a-z0-9-]+)/)')
QM_DAY = re.compile(r"(\d{1,2})\s*(?:st|nd|rd|th)?\s+([A-Z][a-z]+),?\s+(\d{4})")


def qm_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    """EECS 学院“PhD studentships”页的在招表格（已截止的课题在另一页 closed-phd-studentships）。"""
    raw = f.get(QM_LIST).text
    i = raw.find("<table")
    table = raw[i:raw.find("</table>", i)] if i >= 0 else ""
    seen: dict[str, str] = {}
    for path, slug in QM_LINK.findall(table):
        seen.setdefault(slug, QM + path)
    return list(seen.items())


def qm_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    text = page_text(raw)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    title = re.sub(r"\s+", " ", page_text(h1.group(1))).strip() if h1 else ""
    csc = re.search(r"available only for Chinese candidates|co-funded by the China Scholarship Council", text)
    pay = re.search(r"(?:[^.]|\.\d){0,90}stipend[^£]{0,140}£[\d,]+(?:\.\d+)?(?: per (?:year|annum)| p\.a\.)?", text)
    if not (pay or csc):
        return None, "未写资助"
    if re.search(r"no fixed application deadline", text, re.I):
        deadline, quote = "rolling", "There is no fixed application deadline"
    else:
        m = re.search(r"Application Deadline\s*:?\s*(.{0,90})", text)
        d = QM_DAY.search(m.group(1)) if m else None
        deadline = soton_day(" ".join(d.groups())) if d else None
        if not deadline:
            return None, "页面无截止日期"
        if deadline < today:
            return None, "已截止"
        quote = re.sub(r"\s+", " ", "Application Deadline " + m.group(1)[:d.end()]).strip()
    if csc:
        cn = "yes"  # CSC 联合资助：页面写明只面向中国学生
    elif re.search(r"responsible for the (?:substantial )?difference in tuition fees", text):
        cn = "check"  # 国际生可申请但要自付学费差额
    else:
        cn = cp.cn_of(text)
    level = "postdoc" if cp.POSTDOC.search(title) and not cp.PHD.search(title) else "phd"
    offer = re.search(r"CSC is offering[^.]{0,150}", text)
    funding = (offer.group(0) if offer else csc.group(0)) if csc and not pay else pay.group(0).strip()
    amount = re.search(r"£[\d,]+(?:\.\d+)?(?: per (?:year|annum)| p\.a\.)?", funding) if pay else None
    return {
        "id": f"qmul:{jid}", "title": title[:200], "url": url, "org": "Queen Mary University of London",
        "country": "UK", "place": "London", "level": level, "deadline": deadline,
        "quote": quote[:200], "funding_for": funding[:200],
        "amount": (amount.group(0).strip() if amount else "")[:200], "cn": cn, "flags": cp.flags_of(text), "via": "Queen Mary",
    }, "收录"


# ---- MIBTP（Midlands Integrative Biosciences Training Partnership，BBSRC 博士培训项目）----
# 6 所成员校的课题都列在 Warwick 托管的 MIBTP 站点：4 个研究主题页各有“Project Title / Primary Supervisor”表，
# 课题链接指向导师页里的锚点（导师页写着 University of Registration）。截止与资助是全项目统一的，写在申请页。
MI = "https://warwick.ac.uk/fac/cross_fac/mibtp/phd/"
MI_THEMES = ("sustainable_agriculture_and_food", "renewable_resources_and_clean_growth",
             "understanding_the_rules_of_life", "integrated_understanding_of_health")
MI_LINK = re.compile(r'href="(https://warwick\.ac\.uk/fac/cross_fac/mibtp/phd/supervisors/([A-Za-z0-9_-]+)/?)#([A-Za-z0-9_-]+)"')
MI_OPEN = re.compile(r"(?:Applications for the MIBTP programme to )?start in ([A-Z][a-z]+) (\d{4}) are now OPEN.{0,200}?before (?:[A-Z][a-z]+day )?"
                     r"(\d{1,2})\s*(?:st|nd|rd|th)?\s+([A-Z][a-z]+)(?:,?\s+(\d{4}))?", re.S)
MI_PAY = re.compile(r"Awards for both UK residents and International applicants cover UK tuition fees and provide a stipend[^.]{0,80}\.")
MI_PLACE = {"Aston University": "Birmingham", "University of Birmingham": "Birmingham", "Coventry University": "Coventry",
            "Harper Adams University": "Newport, Shropshire", "University of Leicester": "Leicester",
            "University of Warwick": "Coventry"}
MI_ROUND: dict[str, str] = {}  # 本轮的截止、原文、资助：由 mi_round() 从申请页读出


def mi_round(raw: str, today: str) -> dict[str, str]:
    """申请页：只有写明“now OPEN”且读得出截止日的才算在招；年份没写时按“截止在入学前”推算。"""
    text = page_text(raw)
    m, pay = MI_OPEN.search(text), MI_PAY.search(text)
    if not (m and pay) or m.group(4).lower()[:3] not in _MON3 or m.group(1).lower()[:3] not in _MON3:
        return {}
    start_m, start_y = _MON3[m.group(1).lower()[:3]], int(m.group(2))
    mon = _MON3[m.group(4).lower()[:3]]
    year = int(m.group(5)) if m.group(5) else (start_y if mon < start_m else start_y - 1)
    deadline = soton_day(f"{m.group(3)} {m.group(4)} {year}")
    if not deadline or deadline < today:
        return {}
    quote = re.sub(r"\s+", " ", m.group(0)).strip()
    return {"deadline": deadline, "quote": quote[:200], "funding_for": pay.group(0)[:200]}


def mi_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    MI_ROUND.clear()
    MI_ROUND.update(mi_round(f.get(MI + "application/").text, cp.date.today().isoformat()))
    if not MI_ROUND:
        return []  # 申请未开放或读不出截止：不收，不猜
    seen: dict[str, str] = {}
    for theme in MI_THEMES:
        raw = f.get(MI + theme + "/").text
        for table in re.findall(r"<table.*?</table>", raw, re.S):
            for url, sup, anchor in MI_LINK.findall(table):
                seen.setdefault(f"{sup.lower()}-{anchor.lower()}", f"{url.rstrip('/')}/#{anchor}")
    return list(seen.items())


def mi_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    if not MI_ROUND:
        return None, "申请未开放"
    if MI_ROUND["deadline"] < today:
        return None, "已截止"
    anchor = url.rsplit("#", 1)[-1]
    sec = re.search(rf'<section[^>]*id="{re.escape(anchor)}-tab".*?</section>', raw, re.S)
    if not sec:
        return None, "导师页无此课题"
    label = re.search(r'aria-label="([^"]*)"', sec.group(0)[:sec.group(0).find(">") + 1])
    title = page_text(label.group(1)) if label else ""
    uni = re.search(r"University of Registration:\s*</strong>\s*([^<]+)", sec.group(0))
    org = re.sub(r"\s+", " ", uni.group(1)).strip() if uni else ""
    if not (title and org):
        return None, "课题信息不全"
    return {
        "id": f"mibtp:{jid}", "title": title[:200], "url": url, "org": org,
        "country": "UK", "place": MI_PLACE.get(org, ""), "level": "phd", "deadline": MI_ROUND["deadline"],
        "quote": MI_ROUND["quote"], "funding_for": MI_ROUND["funding_for"], "amount": "",
        "cn": "check",  # 申请页：国际生最多占 30%，UKRI 不负担国际生学费差额
        "flags": cp.flags_of(page_text(sec.group(0))), "via": "MIBTP",
    }, "收录"


# ───────────────────────── Babraham Institute ─────────────────────────

BAB = "https://www.babraham.ac.uk/work-and-study/phd-opportunities"
BAB_H3 = re.compile(r"<h3[^>]*>(.*?)</h3>", re.S)
BAB_TITLE = re.compile(r"Project title:\s*(.+)", re.I)
BAB_ALL_DUE = re.compile(r"applications deadline for all PhD studentships:?\s*(\d{1,2}(?:st|nd|rd|th)?\s+[A-Z][a-z]+\s+\d{4})")
BAB_OWN_DUE = re.compile(r"closing date for this studentship is (?:the )?(\d{1,2}(?:st|nd|rd|th)?\s+[A-Z][a-z]+\s+\d{4})")
BAB_FUNDED = re.compile(r"Fully funded [^.]{0,80}?Studentship|[^.]{0,160}\bStudentship will be available[^.]*\.")
BAB_UNFUNDED = re.compile(r"\(unfunded\)|apply for your own funding", re.I)


def bab_projects(raw: str) -> list[tuple[str, str, str, str]]:
    """[(slug, 标题, 所在资助节的说明, 课题正文)]：按 <h3> 切块，非课题的 <h3> 是资助节标题。"""
    heads = list(BAB_H3.finditer(raw))
    out, section = [], ""
    for i, h in enumerate(heads):
        body = page_text(raw[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(raw)])
        m = BAB_TITLE.match(page_text(h.group(1)))
        if not m:
            section = body
            continue
        title = m.group(1).strip()
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60].rstrip("-")
        out.append((slug, title, section, body))
    return out


def bab_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    return [(slug, f"{BAB}#{slug}") for slug, *_ in bab_projects(f.get(BAB).text)]


def bab_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    proj = next((p for p in bab_projects(raw) if p[0] == jid), None)
    if proj is None:
        return None, "页面无此课题"
    _, title, section, body = proj
    if BAB_UNFUNDED.search(section + " " + body):
        return None, "未写资助或自费"
    fund = BAB_FUNDED.search(body) or BAB_FUNDED.search(section)
    if not fund:
        return None, "未写资助"
    due = BAB_OWN_DUE.search(body) or BAB_ALL_DUE.search(page_text(raw))
    deadline = parse_day(due.group(1)) if due else None
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    return {
        "id": f"babraham:{jid}", "title": title[:200], "url": url, "org": "Babraham Institute (Cambridge)",
        "country": "UK", "place": "Cambridge", "level": "phd", "deadline": deadline, "quote": due.group(0).strip(),
        "funding_for": fund.group(0).strip(), "amount": "", "cn": cp.cn_of(body), "flags": cp.flags_of(body),
        "via": "Babraham Institute",
    }, "收录"


# ───────────────────────── Cranfield University ─────────────────────────
# 学校站点地图（robots.txt 只禁 /CourseApiData/ 与 /CoursesApiData/）列出 /research/phd/<slug> 下全部研究机会，
# 详情页顶部 “At a glance” 固定写 Application deadline / Award type(s) / Eligibility，正文有独立的 Funding 节。
# 只收 Award type 为 PhD、Funding 节写明 stipend / bursary 且有具体截止日期的；自费（Self-funded）、
# MSc by Research、“Ongoing” 滚动招生、需另行竞争的学生主导申请（student-led competition）不收。
# 资格：Eligibility 只写 UK → 限本土；Funding 节写国际生自付学费差额 → 按本库规则算限本土；写 Rest of world 且没有限制 → 可申。
CRAN = "https://www.cranfield.ac.uk"
CRAN_MAP = CRAN + "/sitemap.xml"
CRAN_LOC = re.compile(r"<loc>(https://www\.cranfield\.ac\.uk/research/phd/([a-z0-9-]+))</loc>")
CRAN_DUE = re.compile(r"Application deadline\s+(.+?)\s+Award type\(s\)\s+(.+?)\s+(?:Start date|Duration of award|Eligibility)")
CRAN_WHO = re.compile(r"Eligibility\s+(.+?)\s+(?:Reference number|Supervisor|Explore research|Entry requirements)")
CRAN_FUND = re.compile(r'<div id="Funding"[^>]*>(.*?)</div>', re.S)
CRAN_PAID = re.compile(r"[^.]*\b(?:stipend|bursary)\b[^.]*\.", re.I)
CRAN_NOT = re.compile(r"self[- ]funded|student-led competition|successful competitive application", re.I)


def cran_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    seen: dict[str, str] = {}
    for url, slug in CRAN_LOC.findall(f.get(CRAN_MAP).text):
        if "msc-by-research" not in slug:
            seen.setdefault(slug, url)
    return list(seen.items())


def cran_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    text = page_text(raw)
    due = CRAN_DUE.search(text)
    if not due or "PhD" not in due.group(2):
        return None, "非博士课题"
    fund = CRAN_FUND.search(raw)
    fund_text = re.sub(r"^Funding\s+", "", page_text(fund.group(1))) if fund else ""
    fund_text = re.split(r"\s(?:Sharing data|Diversity and Inclusion)\b", fund_text)[0]  # 节末是 UKRI 数据与多元化的通用段落
    if not fund_text or CRAN_NOT.search(fund_text):
        return None, "自费或竞争性资助"
    paid = CRAN_PAID.search(fund_text)
    if not paid:
        return None, "未写资助"
    deadline = soton_day(due.group(1))
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    who = CRAN_WHO.search(text)
    who = who.group(1) if who else ""
    cn = cp.cn_of(fund_text)
    if cn == "check":
        cn = ("yes" if "Rest of world" in who else
              "no" if who.strip() == "UK" and not re.search(r"international(?! Student Affairs)", fund_text, re.I) else "check")
    return {
        "id": f"cranfield:{jid}", "title": page_text(h1.group(1))[:200] if h1 else jid, "url": url,
        "org": "Cranfield University", "country": "UK", "place": "Cranfield", "level": "phd", "deadline": deadline,
        "quote": "Application deadline " + due.group(1), "funding_for": paid.group(0).strip(), "amount": "",
        "cn": cn, "flags": cp.flags_of(text), "via": "Cranfield",
    }, "收录"


ADAPTERS = {"crick": (crick_urls, crick_detail), "lms": (lms_urls, lms_detail), "soton": (soton_urls, soton_detail),
            "coventry": (cov_urls, cov_detail), "lboro": (lboro_urls, lboro_detail), "hw": (hw_urls, hw_detail),
            "qmul": (qm_urls, qm_detail), "mibtp": (mi_urls, mi_detail), "babraham": (bab_urls, bab_detail),
            "cranfield": (cran_urls, cran_detail)}
VIA_RANK = {"Crick": 3, "MRC LMS": 3, "Southampton": 3, "Coventry": 3, "Loughborough": 3, "Heriot-Watt": 3, "Queen Mary": 3, "MIBTP": 3, "Babraham Institute": 3, "Cranfield": 3}
