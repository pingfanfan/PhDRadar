#!/usr/bin/env python3
"""给搜索引擎看的静态页面与站点地图（build_site.py 调用，不单独运行）。

首页是前端渲染的单页应用，搜索引擎只能看到一个空壳；这里把“现在可申请”的每个机会各写成一个纯 HTML 页面，
再按国家 / 地区分组列出，最后写 sitemap.xml，供 Google、Bing、百度等收录。

    p/index.html        全部现在可申请的机会，按国家 / 地区分组
    p/c-<地区>.html      某个国家 / 地区的全部机会
    p/<编号>.html        单个机会：名称、机构、截止、资助、中国学生资格、申请者简介、官网原句、申请须知，链到官网
    sitemap.xml         首页 + 以上全部页面（lastmod 取最近核对日）

页面上的内容全部来自 assets/catalog.json 里已有的字段（官网原句、程序校验过的简介与申请须知），不另写、不推测。
截止后的机会下次构建时自动消失（整个 p/ 目录每次重建）。
"""
from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

SITE = "https://pingfanfan.github.io/PhDRadar/"
AF = [("dg", "学位要求"), ("lg", "语言要求"), ("dc", "申请材料"), ("sd", "开始时间"), ("du", "资助 / 合同年限"),
      ("av", "申请方式"), ("sv", "导师"), ("na", "身份限制")]
CSS = """body{margin:0;font:16px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans SC","PingFang SC",sans-serif;
color:#1a1a1f;background:#fafafa}main{max-width:760px;margin:0 auto;padding:24px 16px 48px}a{color:#1d4ed8}
h1{font-size:1.45rem;line-height:1.35;margin:.4em 0}h2{font-size:1.1rem;margin:1.6em 0 .4em}nav{font-size:.9rem;color:#555}
.k{display:inline-block;margin:0 .4em .3em 0;padding:.05em .55em;border-radius:6px;background:#eef;font-size:.85rem}
dl{display:grid;grid-template-columns:7em 1fr;gap:.35em 1em;margin:1em 0}dt{color:#555}dd{margin:0}
blockquote{margin:.4em 0;padding:.2em .9em;border-left:3px solid #ccd;color:#444;font-size:.92rem}
.go{display:inline-block;margin:1.2em 0;padding:.55em 1.2em;border-radius:8px;background:#16161a;color:#fff;text-decoration:none}
ul.l{padding-left:1.1em}ul.l li{margin:.35em 0}small,.m{color:#666;font-size:.85rem}
@media (prefers-color-scheme:dark){body{background:#121214;color:#e6e6ea}a{color:#8ab4ff}.k{background:#24243a}
blockquote{border-color:#446;color:#bbb}.go{background:#e6e6ea;color:#121214}dt,nav,small,.m{color:#aaa}}"""


def esc(s) -> str:
    return html.escape(str(s or ""), quote=True)


def slug(rid: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", rid).strip("-")[:120] or "x"


def label(labels: dict, kind: str, key: str) -> str:
    v = labels.get(kind, {}).get(key, key)
    return v[0] if isinstance(v, list) else v


def page(title: str, desc: str, path: str, body: str) -> str:
    url = SITE + path
    return (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{esc(title)}</title><meta name=\"description\" content=\"{esc(desc[:160])}\">"
            f'<link rel="canonical" href="{esc(url)}"><meta property="og:type" content="website">'
            f'<meta property="og:site_name" content="PhDRadar"><meta property="og:title" content="{esc(title)}">'
            f'<meta property="og:description" content="{esc(desc[:160])}"><meta property="og:url" content="{esc(url)}">'
            f'<link rel="stylesheet" href="{"" if path.startswith("p/") else "p/"}style.css"></head><body><main>{body}</main></body></html>')


def opportunity(r: dict, labels: dict, today: str) -> tuple[str, str]:
    o = r.get("o") or {}
    dl = o.get("dl") or r.get("dl") or ""
    dl_txt = label(labels, "deadline", dl) if dl in ("rolling", "varies", "unknown") else dl
    level = "、".join(label(labels, "level", x) for x in r.get("l") or [])
    region = "、".join(label(labels, "region", x) for x in r.get("r") or [])
    cn = label(labels, "cn", r.get("e") or "check")
    org = r.get("org") or ""
    head = " · ".join(x for x in (org, region, level) if x)
    title = f"{r['n']}｜{org + '｜' if org else ''}截止 {dl_txt}"
    desc = r.get("in") or f"{head}。截止 {dl_txt}。{cn}。"
    facts = [("截止", dl_txt), ("机构", org), ("国家 / 地区", region), ("层次", level),
             ("资助", label(labels, "coverage", r["c"]) if r.get("c") else ""), ("金额（官网原文）", r.get("s") or ""),
             ("中国学生", cn), ("最近核对", o.get("ck") or r.get("vd") or "")]
    body = [f'<nav><a href="../">PhDRadar 首页</a> › <a href="index.html">现在可申请</a>'
            + (f' › <a href="c-{esc((r.get("r") or [""])[0])}.html">{esc(region)}</a>' if r.get("r") else "") + "</nav>",
            f"<h1>{esc(r['n'])}</h1>",
            "".join(f'<span class="k">{esc(x)}</span>' for x in (level, region, cn) if x)]
    if r.get("in"):
        body.append(f"<p>{esc(r['in'])}</p>")
    body.append("<dl>" + "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in facts if v) + "</dl>")
    if o.get("q"):
        body.append(f"<h2>截止日期（官网原句）</h2><blockquote>{esc(o['q'])}</blockquote>")
    af = r.get("af") or {}
    items = [(name, af[k]) for k, name in AF if af.get(k)]
    if items:
        body.append("<h2>申请须知</h2><dl>" + "".join(
            f"<dt>{esc(name)}</dt><dd>{esc(v[0])}" + (f"<blockquote>{esc(v[1])}</blockquote>" if len(v) > 1 and v[1] else "") + "</dd>"
            for name, v in items) + "</dl>")
    if r.get("rq"):
        body.append(f"<h2>要求</h2><p>{esc(r['rq'])}</p>")
    body.append(f'<a class="go" href="{esc(r["u"])}" rel="nofollow noopener">去官网申请</a>')
    body.append(f'<p class="m">信息以官网为准，截止后本页自动下架。<a href="../#/p/{esc(r["id"])}">在 PhDRadar 里查看与筛选更多机会</a> · 页面生成于 {today}</p>')
    return title + "｜PhDRadar", page(title + "｜PhDRadar", desc, f"p/{slug(r['id'])}.html", "".join(body))


def listing(rows: list[dict], labels: dict) -> str:
    def dl(r):
        d = (r.get("o") or {}).get("dl") or r.get("dl") or ""
        return d if re.match(r"\d{4}-", d) else "9999"
    out = []
    for r in sorted(rows, key=lambda r: (dl(r), r["n"])):
        d = (r.get("o") or {}).get("dl") or r.get("dl") or ""
        d = label(labels, "deadline", d) if d in ("rolling", "varies", "unknown") else d
        lv = "、".join(label(labels, "level", x) for x in r.get("l") or [])
        out.append(f'<li><a href="{slug(r["id"])}.html">{esc(r["n"])}</a><br><small>{esc(r.get("org") or "")}'
                   f'{" · " if r.get("org") else ""}{esc(lv)} · 截止 {esc(d)}</small></li>')
    return '<ul class="l">' + "".join(out) + "</ul>"


def write_static(rows: list[dict], labels: dict, root: Path, today: str) -> int:
    live = [r for r in rows if r.get("o") and r.get("u")]
    out = root / "p"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / "style.css").write_text(CSS, encoding="utf-8")
    urls = [(SITE, today)]
    for r in live:
        _, text = opportunity(r, labels, today)
        (out / f"{slug(r['id'])}.html").write_text(text, encoding="utf-8")
        urls.append((f"{SITE}p/{slug(r['id'])}.html", (r.get("o") or {}).get("ck") or today))
    by: dict[str, list[dict]] = {}
    for r in live:
        for c in r.get("r") or ["其他"]:
            by.setdefault(c, []).append(r)
    order = sorted(by, key=lambda c: -len(by[c]))
    for c in order:
        name = label(labels, "region", c) if c != "其他" else "其他 / 未注明"
        t = f"{name}现在可申请的带奖博士 / 博后（{len(by[c])} 个）｜PhDRadar"
        body = (f'<nav><a href="../">PhDRadar 首页</a> › <a href="index.html">现在可申请</a></nav><h1>{esc(t.split("｜")[0])}</h1>'
                f"<p>每条都打开官网核对过，附官网原句；截止后自动下架。按截止日期排序。</p>{listing(by[c], labels)}")
        (out / f"c-{slug(c)}.html").write_text(page(t, f"{name}带奖博士、博士后机会：资助、截止日期、中国学生能否申请。", f"p/c-{slug(c)}.html", body),
                                               encoding="utf-8")
        urls.append((f"{SITE}p/c-{slug(c)}.html", today))
    t = f"现在可申请的海外带奖博士 / 博后（{len(live)} 个）｜PhDRadar"
    nav = " · ".join(f'<a href="c-{slug(c)}.html">{esc(label(labels, "region", c) if c != "其他" else "其他")}</a> {len(by[c])}' for c in order)
    body = (f'<nav><a href="../">PhDRadar 首页</a></nav><h1>{esc(t.split("｜")[0])}</h1>'
            f"<p>为中国学生整理的海外带奖博士与博士后机会。每条都打开官网核对过，附官网原句，截止后自动下架。"
            f'想按学科、层次、语言筛选，请用 <a href="../">PhDRadar 首页</a>。</p><h2>按国家 / 地区</h2><p>{nav}</p>'
            f"<h2>全部（按截止日期）</h2>{listing(live, labels)}")
    (out / "index.html").write_text(page(t, "海外带奖博士、博士后机会汇总：资助、截止日期、中国学生能否申请，每条附官网原句。", "p/", body),
                                    encoding="utf-8")
    urls.insert(1, (f"{SITE}p/", today))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"<url><loc>{esc(u)}</loc><lastmod>{esc(d)}</lastmod></url>" for u, d in urls]
    xml.append("</urlset>")
    (root / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
    return len(live)
