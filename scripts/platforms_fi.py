"""芬兰平台的岗位适配器，由 collect_postings.py 注册（ADAPTERS / VIA_RANK）。

Aalto University 官方岗位页（www.aalto.fi/en/open-positions）：学校自己的网站、服务器渲染，列表按 ?page=N 翻页；
  robots.txt 只禁 /core/、/profiles/ 等后台路径，岗位页允许抓取。这些岗位原本走 Workday（aalto.wd3），
  但 2026-12-24 起 wd3 节点对第一次请求就返回 Cloudflare 429，改从学校自己的页面读（原始出处，合规渠道）。
  详情页顶部写 “Application closes on 10.1.2027”；只收标题写明 Doctoral Researcher / Postdoctoral 的岗位，
  资助只摘页面原句（“starting salary is approximately 3142 €/month”“4220 EUR / month”或“PhD funding through …”），
  一句都没有就不收。
"""
from __future__ import annotations

import re

import collect_postings as cp
from collect_postings import Fetcher, page_text

AALTO = "https://www.aalto.fi"
AALTO_LIST = AALTO + "/en/open-positions"
AALTO_CLOSES = re.compile(r"Application closes on\s+(\d{1,2})\.(\d{1,2})\.(\d{4})")
AALTO_SALARY = re.compile(r"\d[\d ,.]*\s*(?:€|EUR|e)\s*/\s*month|(?:€|EUR)\s?\d[\d ,.]*\s*(?:per|/)\s*month", re.I)
AALTO_FUNDED = re.compile(r"\b(?:fully|PhD|doctoral)\s+funded\b|\bPhD funding\b|\bfunded by\b|\bFunding is available\b", re.I)


def aalto_pay(text: str) -> str:
    """资助原句：先找写了月薪的句子，没有再找写明有资助的句子（整句摘录，不截半个词）。"""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    for pat in (AALTO_SALARY, AALTO_FUNDED):
        for s in sentences:
            m = pat.search(s)
            if m:
                s = re.sub(r"^.*\bWhat we offer\b\s*", "", s)
                return s.strip()[:200]
    return ""


def aalto_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    out: dict[str, str] = {}
    for page in range(max_pages):
        raw = f.get(AALTO_LIST + (f"?page={page}" if page else "")).text
        slugs = [s for s in re.findall(r'href="/en/open-positions/([a-z0-9-]+)"', raw) if s not in out]
        for s in slugs:
            out[s] = f"{AALTO_LIST}/{s}"
        if not slugs or f'href="?page={page + 1}"' not in raw:
            break
    return list(out.items())


def aalto_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    h = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    title = re.sub(r"\s+", " ", page_text(h.group(1))).strip() if h else ""
    if re.search(r"post-?doc", title, re.I):
        level = "postdoc"
    elif re.search(r"doctoral (?:researcher|candidate|student)|\bph\.?d\b", title, re.I):
        level = "phd"
    else:
        return None, "非博士/博后岗位"
    text = page_text(raw)
    m = AALTO_CLOSES.search(text)
    if not m:
        return None, "页面无截止日期"
    deadline = f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    if deadline < today:
        return None, "已截止"
    pay = aalto_pay(text)
    if not pay:
        return None, "未写资助"
    unit = re.search(r"\bUnit\s+(.{3,80}?)\s+Job category\b", text)
    return {
        "id": f"aalto:{jid}", "title": title[:200], "url": url,
        "org": ("Aalto University – " + unit.group(1) if unit else "Aalto University")[:120],
        "country": "FI", "place": "Espoo", "level": level, "deadline": deadline, "quote": m.group(0),
        "funding_for": "", "amount": pay, "cn": cp.cn_of(text),
        "flags": cp.flags_of(text), "via": "Aalto University",
    }, "收录"


ADAPTERS = {"aalto": (aalto_urls, aalto_detail)}
VIA_RANK = {"Aalto University": 3}
