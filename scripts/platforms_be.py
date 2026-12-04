"""比利时平台的岗位适配器，由 collect_postings.py 注册（ADAPTERS / VIA_RANK）。

KU Leuven 招聘站（www.kuleuven.be/personeel/jobsite）：学校官方。
  列表由学校自己的搜索组件加载：招聘页里写明接口地址 filter_component_api_base_url，
  前端向 /api/projects/<项目>/search?page=N 发 POST（每页 15 条，页码从 0 开始），返回岗位编号、标题、applyBefore。
  我们读两个公开项目：Jobsite_phd（PhD 栏）和 Jobsite_academic（学术人员栏，含博后与部分博士岗位）。
  组件主机 robots.txt 为“Disallow:”（全部允许）；www.kuleuven.be 的 robots.txt 不禁 /personeel/jobsite。
  岗位页 /personeel/jobsite/jobs/<编号>?lang=en 是服务器渲染的全文：Profile / Offer 小节、
  “You can apply for this job no later than December 24, 2026”。
  只收标题或正文写明 PhD / doctoral / postdoc 的岗位（标题是教授 / 讲师 / docent 的教职不收）；Offer 小节没写资助（salary / scholarship / funding 等）的不收。
  有的 PhD 岗位只收欧洲高校硕士（“Master Degree from a European university”）或要求本人去申请 FWO 奖学金，
  前者标限本土，后者照抄 Offer 原文，由读者判断。
"""
from __future__ import annotations

import re

import collect_postings as cp
from collect_postings import Fetcher, page_text

KUL_API = "https://icts-p-fii-toep-component-filter2.cloud.icts.kuleuven.be/api/projects/{}/search?page={}"
KUL_JOB = "https://www.kuleuven.be/personeel/jobsite/jobs/{}?lang=en"
KUL_PROJECTS = ("Jobsite_phd", "Jobsite_academic")
MONTHS = {m: i for i, m in enumerate(("january", "february", "march", "april", "may", "june", "july", "august",
                                      "september", "october", "november", "december"), 1)}
KUL_DEADLINE = re.compile(r"apply for this job no later than\s+([A-Z][a-z]+)\s+(\d{1,2}),\s+(\d{4})")
KUL_FUNDED = re.compile(r"\b(?:salary|scholarship|fellowship|stipend|fully[\s-]funded|funding|funded|fund|"
                        r"employment contract|contract|remuneration|grant)\b", re.I)
KUL_EU_ONLY = re.compile(r"Master(?:'s)?\s+(?:Degree\s+|diploma\s+)?from\s+an?\s+European\s+universit", re.I)


def kul_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    ids: dict[str, None] = {}
    for project in KUL_PROJECTS:
        got = 0
        for page in range(max(max_pages, 1)):  # 页码从 0 开始（page=1 是第 2 页）
            d = f.post(KUL_API.format(project, page), json={"_locale": "en", "environment": "production"}).json()
            hits = d.get("hits") or []
            for h in hits:
                jid = str((h.get("_source") or {}).get("id") or h.get("_id") or "")
                if jid.isdigit():
                    ids[jid] = None
            got += len(hits)
            if not hits or got >= int(d.get("total_nb_hits") or 0):
                break
    return [(i, KUL_JOB.format(i)) for i in ids]


def _section(raw: str, name: str) -> str:
    """取 <h5>Offer</h5> 之后、下一个 <h5> 之前的正文。"""
    m = re.search(r"<h5[^>]*>\s*" + name + r"\s*</h5>(.*?)(?=<h5|You can apply for this job)", raw, re.S | re.I)
    return page_text(m.group(1)) if m else ""


def kul_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    h = re.search(r'<h2 class="jobsite">(.*?)</h2>', raw, re.S)
    title = re.sub(r"\s+", " ", page_text(h.group(1))).strip() if h else ""
    if not title:
        return None, "详情页失败"
    text = page_text(raw)
    head = text[: text.find("KU Leuven strives for")] if "KU Leuven strives for" in text else text
    if re.search(r"professor|lecturer|docent|tenure|\bZAP\b|onderzoeker", title, re.I):
        return None, "非博士/博后岗位"  # 教职：正文里的 PhD / postdoc 是资格要求
    if re.search(r"post-?doc", title, re.I):
        level = "postdoc"
    elif re.search(r"\bph\.?\s?d\b|doctoral|doctorate|\bdoctor(?:al)?\s+(?:researcher|candidate|student)", title, re.I):
        level = "phd"
    elif re.search(r"post-?doc(?:toral)?\s+(?:researcher|position|fellow)", head, re.I):
        level = "postdoc"
    elif re.search(r"\bph\.?\s?d\b (?:student|candidate|position|researcher|scholarship|project)|doctoral (?:researcher|candidate|student)", head, re.I):
        level = "phd"
    else:
        return None, "非博士/博后岗位"
    m = KUL_DEADLINE.search(text)
    if not m or m.group(1).lower() not in MONTHS:
        return None, "页面无截止日期"
    deadline = f"{m.group(3)}-{MONTHS[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    if deadline < today:
        return None, "已截止"
    offer = _section(raw, "Offer")
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", offer) if KUL_FUNDED.search(s)]
    if not sentences:
        return None, "未写资助或自费"
    profile = _section(raw, "Profile")
    cn = "no" if KUL_EU_ONLY.search(head) else cp.cn_of(head)
    loc = re.search(r"Location:\s*([A-Z][\w' -]{1,40}?)\s*(?:<|$)", raw, re.M)
    unit = re.search(r"(?:within|at) the (Department of [A-Z][\w&,' -]{2,80}?|Faculty of [A-Z][\w&,' -]{2,80}?)(?:[.,]| at | of KU)", head)
    return {
        "id": f"kuleuven:{jid}", "title": title[:200], "url": url,
        "org": ("KU Leuven – " + unit.group(1).strip() if unit else "KU Leuven")[:120],
        "country": "BE", "place": loc.group(1).strip() if loc else "", "level": level, "deadline": deadline, "quote": m.group(0),
        "funding_for": "", "amount": " ".join(sentences)[:200], "cn": cn, "flags": cp.flags_of(head + " " + profile),
        "via": "KU Leuven Jobsite",
    }, "收录"


ADAPTERS = {"kuleuven": (kul_urls, kul_detail)}
VIA_RANK = {"KU Leuven Jobsite": 3}
