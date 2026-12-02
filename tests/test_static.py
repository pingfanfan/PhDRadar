import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_static as bs  # noqa: E402

LABELS = {"region": {"UK": "英国"}, "level": {"phd": "博士"}, "cn": {"yes": ["中国学生可申请", "p-ok"], "check": ["资格待核实", "p-warn"]},
          "coverage": {"full": "全奖（学费＋生活费）"}, "deadline": {"rolling": "滚动截止"}}


def test_static_pages_and_sitemap(tmp_path):
    rows = [
        {"id": "jobs-ac-uk:DT1", "n": "PhD in <Graph> Learning", "org": "UCL", "u": "https://example.ac.uk/a?b=1&c=2", "r": ["UK"],
         "l": ["phd"], "c": "full", "e": "yes", "in": "伦敦大学学院的全奖博士。", "o": {"st": "open", "dl": "2027-01-10", "q": "Closes: 10th January 2027", "ck": "2026-12-01"},
         "af": {"dg": ["硕士学位", "A Master's degree"], "na": ["不限国籍", "open to all nationalities"]}},
        {"id": "old", "n": "已截止的", "u": "https://x", "r": ["UK"], "l": ["phd"]},  # 没有 o：不生成
    ]
    (tmp_path / "p").mkdir()
    (tmp_path / "p" / "stale.html").write_text("x", encoding="utf-8")  # 上次的旧页面要被清掉
    assert bs.write_static(rows, LABELS, tmp_path, "2026-12-02") == 1
    page = (tmp_path / "p" / "jobs-ac-uk-DT1.html").read_text(encoding="utf-8")
    assert "PhD in &lt;Graph&gt; Learning" in page and "<Graph>" not in page  # 转义
    assert 'href="https://example.ac.uk/a?b=1&amp;c=2"' in page and "Closes: 10th January 2027" in page
    assert "身份限制" in page and "open to all nationalities" in page
    assert 'rel="canonical" href="https://pingfanfan.github.io/PhDRadar/p/jobs-ac-uk-DT1.html"' in page
    assert not (tmp_path / "p" / "stale.html").exists()
    assert (tmp_path / "p" / "c-UK.html").exists() and (tmp_path / "p" / "style.css").exists()
    sm = (tmp_path / "sitemap.xml").read_text(encoding="utf-8")
    assert "<loc>https://pingfanfan.github.io/PhDRadar/p/jobs-ac-uk-DT1.html</loc><lastmod>2026-12-01</lastmod>" in sm
    assert "old" not in sm and sm.count("<url>") == 4  # 首页、p/、单个机会、英国列表


def test_slug():
    assert bs.slug("jobs-ac-uk:DT1") == "jobs-ac-uk-DT1" and bs.slug("a b/c") == "a-b-c"


def test_indexnow_changed_urls():
    import indexnow
    got = indexnow.changed_urls(["index.html", "p/index.html", "p/aarhus-1.html", "assets/catalog.json", "p/style.css", "sources/x.md"])
    assert got == ["https://pingfanfan.github.io/PhDRadar/", "https://pingfanfan.github.io/PhDRadar/p/",
                   "https://pingfanfan.github.io/PhDRadar/p/aarhus-1.html"]


def test_indexnow_key(tmp_path):
    import indexnow
    (tmp_path / "notes.txt").write_text("hello", encoding="utf-8")
    (tmp_path / ("a" * 32 + ".txt")).write_text("a" * 32, encoding="utf-8")
    assert indexnow.find_key(tmp_path) == "a" * 32
