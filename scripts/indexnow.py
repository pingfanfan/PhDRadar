#!/usr/bin/env python3
"""把公开站新增 / 改动的页面通知搜索引擎（IndexNow：Bing、Yandex、Naver、Seznam 等共用；Google 不用这个，靠 sitemap）。

    python scripts/indexnow.py /home/user/phdradar --since HEAD~1   # 公开仓库这次提交里新增的页面（加 --modified 连改动的也报）
    python scripts/indexnow.py /home/user/phdradar --all            # sitemap.xml 里的全部页面（首次）
    python scripts/indexnow.py /home/user/phdradar --since HEAD~1 --dry-run

密钥文件是站点根目录下的 <密钥>.txt（公开的，IndexNow 用它确认站点归属，不是机密）。
只在公开站推送、GitHub Pages 部署完之后运行；一次最多 10000 个网址。
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

SITE = "https://pingfanfan.github.io/PhDRadar/"
HOST = "pingfanfan.github.io"
ENDPOINT = "https://api.indexnow.org/indexnow"


def find_key(root: Path) -> str:
    for p in root.glob("*.txt"):
        if re.fullmatch(r"[0-9a-f]{32}", p.stem) and p.read_text(encoding="utf-8").strip() == p.stem:
            return p.stem
    raise SystemExit("站点根目录没有 IndexNow 密钥文件（<32 位十六进制>.txt）")


def changed_urls(paths: list[str]) -> list[str]:
    """git 改动的文件 → 页面网址：只要静态页与首页，不要数据文件。"""
    out = []
    for f in paths:
        if f == "index.html":
            out.append(SITE)
        elif f == "p/index.html":
            out.append(SITE + "p/")
        elif re.fullmatch(r"p/[^/]+\.html", f):
            out.append(SITE + f)
    return sorted(set(out))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--since", help="公开仓库的 git 提交（如 HEAD~1）：只报此后新增或改动的页面")
    g.add_argument("--all", action="store_true")
    ap.add_argument("--modified", action="store_true", help="连改动的页面也报（默认只报新增页面：每页的“最近核对”日期天天变，全报会被当成滥用）")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    root = Path(a.root)
    if a.all:
        urls = re.findall(r"<loc>([^<]+)</loc>", (root / "sitemap.xml").read_text(encoding="utf-8"))
    else:
        diff = subprocess.run(["git", "diff", "--name-only", "--diff-filter=" + ("AM" if a.modified else "A"), a.since, "HEAD"], cwd=root,
                              capture_output=True, text=True, check=True).stdout.split()
        urls = changed_urls(diff)
    urls = urls[:10000]
    key = find_key(root)
    print(f"IndexNow：{len(urls)} 个网址")
    if a.dry_run or not urls:
        return 0
    import requests

    r = requests.post(ENDPOINT, json={"host": HOST, "key": key, "keyLocation": f"{SITE}{key}.txt", "urlList": urls},
                      headers={"Content-Type": "application/json; charset=utf-8"}, timeout=60)
    print(f"IndexNow 返回 HTTP {r.status_code}（200/202 = 已接收）{(' ' + r.text[:200]) if r.status_code >= 300 else ''}")
    return 0 if r.status_code in (200, 202) else 1


if __name__ == "__main__":
    sys.exit(main())
