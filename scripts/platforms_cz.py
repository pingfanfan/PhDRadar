"""捷克平台的岗位适配器，由 collect_postings.py 注册（ADAPTERS / VIA_RANK）。

Masaryk University（马萨里克大学，布尔诺）招聘页（www.muni.cz/en/about-us/careers）：学校官网自己的岗位列表，服务器渲染；
  robots.txt 对所有程序 Allow: /（只禁 facebookexternalhit 读 /system/）。2026-12 起 THE Unijobs 整站改成要运行 JavaScript 的人机验证页，
  原先经 THE 收到的马萨里克大学岗位改从这里的原始出处读取。
  列表页 find-the-right-job-for-you?page=N（每页 10 个，含标题、单位、截止）→ 岗位页 vacancies/<编号>：
  “Department … Deadline 31 Jan 2027 Start date … Job type full-time”。都是学校的雇用合同（博士生也是 “PhD employment contract”），
  薪资多写 “competitive salary”，只有写了金额（如 “30,000 CZK net”）才填 amount。只收标题是博士生 / 博后的岗位。
"""
from __future__ import annotations

import re

import collect_postings as cp
from collect_postings import Fetcher, page_text

MUNI = "https://www.muni.cz/en/about-us/careers/"
MUNI_LIST = MUNI + "find-the-right-job-for-you"
MUNI_LINK = re.compile(r'href="/en/about-us/careers/vacancies/(\d+)"[^>]*>(.*?)</a>', re.S)
MUNI_DEADLINE = re.compile(r"\bDeadline\s+(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})")
MUNI_PAY = re.compile(r"\b\d{1,3}(?:[ ,.]\d{3})+\s*(?:CZK|Kč|EUR|€)(?:\s+(?:net|gross|per month|monthly))*")


def muni_urls(f: Fetcher, max_pages: int) -> list[tuple[str, str]]:
    first = f.get(MUNI_LIST).text
    last = max([int(n) for n in re.findall(r"find-the-right-job-for-you\?page=(\d+)", first)] or [1])
    pages = [first] + [f.get(f"{MUNI_LIST}?page={p}").text for p in range(2, min(last, max_pages or 20) + 1)]
    seen: dict[str, str] = {}
    for h in pages:
        for jid, label in MUNI_LINK.findall(h):  # 列表上就能看出不是博士 / 博后的岗位（教职、行政）不去读岗位页
            if cp.level_of(re.sub(r"<[^>]+>|&#160;|\s+", " ", label)):
                seen.setdefault(jid, f"{MUNI}vacancies/{jid}")
    return list(seen.items())


def muni_detail(jid: str, url: str, raw: str, today: str) -> tuple[dict | None, str]:
    h = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    title = re.sub(r"\s+", " ", page_text(h.group(1))).strip() if h else ""
    level = cp.level_of(title)
    if not level:
        return None, "非博士/博后岗位"
    text = page_text(raw)
    m = MUNI_DEADLINE.search(text)
    if not m:
        return None, "页面无截止日期"
    deadline = cp.parse_day(f"{m.group(1)} {cp.MONTH3.get(m.group(2).lower(), m.group(2))} {m.group(3)}")
    if not deadline:
        return None, "页面无截止日期"
    if deadline < today:
        return None, "已截止"
    if cp._any(cp.NOT_FUNDED, text):
        return None, "未写资助或自费"
    pay = MUNI_PAY.search(text)
    return {
        "id": f"muni:{jid}", "title": title[:200], "url": url,
        "org": "Masaryk University",  # 不拼单位：跨平台去重按机构名前 30 个字符比对，拼了就和 THE 等平台上的同一岗位对不上
        "country": "CZ", "place": "Brno", "level": level, "deadline": deadline, "quote": m.group(0),
        "funding_for": "", "amount": (pay.group(0).strip() if pay else "")[:200],
        "cn": cp.cn_of(text), "flags": cp.flags_of(text), "via": "Masaryk University",
    }, "收录"


ADAPTERS = {"muni": (muni_urls, muni_detail)}
VIA_RANK = {"Masaryk University": 3}
