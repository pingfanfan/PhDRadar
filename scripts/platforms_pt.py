"""葡萄牙平台的岗位适配器，由 collect_postings.py 注册（ADAPTERS / VIA_RANK）。

INL（International Iberian Nanotechnology Laboratory，布拉加）：官网招聘页 careers.inl.int 的“JOB OPENINGS”
  指向 Jobvite 上的岗位列表 jobs.jobvite.com/inl/jobs（服务器渲染；jobs.jobvite.com 没有 robots.txt，不限制访问）。
  岗位页写 “Close Date for Applications: January 4, 2027, 23h59m (Lisbon Time)”，
  薪资写 “Salary Range: 37k – 40k annual gross” 或 “Gross Annual Base Salary Range: €25 K –€28 K”。
  只收标题写明 Postdoctoral / Doctoral Candidate / PhD student 的岗位；普通 Research Assistant 不收。
  有的页面把日期拆进好几个 <span>（“January 12 th , 202 7”），读之前先把被拆开的序数词和年份接回去。
"""
from __future__ import annotations

import re

import collect_postings as cp
from collect_postings import Fetcher, page_text

INL = "https://jobs.jobvite.com"
INL_LIST = INL + "/inl/jobs"
INL_LINK = re.compile(r'<a[^>]+href="(/inl/job/([A-Za-z0-9]+))"[^>]*>(.*?)</a>', re.S)
INL_LEVEL = re.compile(r"post-?doc|doctoral|ph\.?\s?d", re.I)
INL_CLOSE = re.compile(r"Close Date for Applications:\s*([A-Z][a-z]+\s+\d{1,2})(?:\s*(?:st|nd|rd|th))?\s*,\s*(\d{4})")
INL_PAY = re.compile(r"(?:Gross Annual Base )?Salary Range:\s*€?\s?\d+\s?k\s*[–-]\s*€?\s?\d+\s?k\b(?:\s+annual gross)?", re.I)


def inl_text(raw: str) -> str:
    """正文纯文本，并把被 <span> 拆开的“12 th , 202 7”接回“12th, 2027”。"""
    text = page_text(raw.replace('\\"', '"'))
    text = re.sub(r"(\d)\s+(st|nd|rd|th)\b", r"\1\2", text)
    text = re.sub(r"\b(20\d)\s+(\d)\b", r"\1\2", text)
    return re.sub(r"(\d(?:st|nd|rd|th)?)\s+,", r"\1,", text)


def inl_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    out: dict[str, str] = {}
    for m in INL_LINK.finditer(f.get(INL_LIST).text):
        if INL_LEVEL.search(page_text(m.group(3))):  # 列表上的标题看得出博士 / 博后才读岗位页
            out.setdefault(m.group(2), INL + m.group(1))
    return list(out.items())


def inl_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    h = re.search(r"<h2[^>]*>(.*?)</h2>", raw, re.S)
    title = re.sub(r"\s+", " ", page_text(h.group(1))).strip() if h else ""
    if re.search(r"post-?doc", title, re.I):
        level = "postdoc"
    elif re.search(r"doctoral (?:candidate|researcher|student)|ph\.?\s?d\.?\s+(?:student|candidate)", title, re.I):
        level = "phd"
    else:
        return None, "非博士/博后岗位"
    text = inl_text(raw)
    m = INL_CLOSE.search(text)
    day = cp.mg_day(f"{m.group(1)} {m.group(2)}") if m else None
    if not day:
        return None, "页面无截止日期"
    if day < today:
        return None, "已截止"
    pay = INL_PAY.search(text)
    if not pay:
        return None, "未写资助"
    return {
        "id": f"inl:{jid}", "title": title[:200], "url": url,
        "org": "International Iberian Nanotechnology Laboratory (INL)", "country": "PT", "place": "Braga",
        "level": level, "deadline": day, "quote": m.group(0)[:160], "funding_for": "",
        "amount": pay.group(0)[:200], "cn": cp.cn_of(text), "flags": cp.flags_of(text), "via": "INL",
    }, "收录"


ADAPTERS = {"inl": (inl_urls, inl_detail)}
VIA_RANK = {"INL": 3}
