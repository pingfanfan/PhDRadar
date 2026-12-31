"""新平台适配器（scripts/platforms_*.py）的离线测试（构造的详情页样例）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import collect_postings as cp  # noqa: E402,F401

TODAY = "2026-10-18"


def test_egu_ellis_fens_uibk_detail():
    import platforms_at as at
    import platforms_boards as b
    egu = ('<div class="col-md-3 mb-2 mb-md-0 strong text-md-right">Position</div>\n<div class="col-md-9">Postdoctoral researcher in '
           'aerosols</div><div class="col-md-3 mb-2 mb-md-0 strong text-md-right">Employer</div>\n<div class="col-md-9"><p>SLU</p>'
           '<p>About us</p></div><div class="col-md-3 mb-2 mb-md-0 strong text-md-right">Location</div>\n<div class="col-md-9">Umeå, '
           'Sweden</div><div class="col-md-3 mb-2 mb-md-0 strong text-md-right">Salary</div>\n<div class="col-md-9">ca. 39 000 SEK / '
           'month</div><div class="col-md-3 mb-2 mb-md-0 strong text-md-right">Application deadline</div>\n<div class="col-md-9">16 '
           'November 2026</div>')
    row, why = b.egu_detail("8661", "u", egu, TODAY)
    assert why == "收录" and row["deadline"] == "2026-11-16" and row["org"] == "SLU" and row["country"] == "SE"
    assert b.egu_detail("1", "u", egu.replace("16 \nNovember 2026".replace("\n", ""), "Open until the position is filled")
                        .replace("16 November 2026", "Open until the position is filled"), TODAY) == (None, "滚动招聘但发布超过 60 天")
    assert b.egu_detail("1", "u", egu.replace("16 November 2026", "Contact us"), TODAY) == (None, "页面无截止日期")
    ellis = ("<h1>PhD Position in Deep Learning at TU Darmstadt</h1><body>Apply by 22/10/26 Career Stage: PhD The position is "
             "fully funded (TV-L E13).</body>")
    row, why = b.ellis_detail("2026-10-22-phd", "u", ellis, TODAY)
    assert why == "收录" and row["deadline"] == "2026-10-22" and row["org"] == "TU Darmstadt" and row["level"] == "phd"
    fens = ("<body>Job ID: 128531 Postdoctoral Position – Sleep Position: Post-doctoral Position Deadline: 15 January 2027 "
            "Contract Length: 2 City: Strasbourg Country: France Institution: CNRS Department: LNCA Description: Join us.</body>")
    row, why = b.fens_detail("128531", "u", fens, TODAY)
    assert why == "收录" and row["deadline"] == "2027-01-15" and row["country"] == "FR" and row["org"] == "CNRS"
    assert b.fens_detail("1", "u", fens.replace("Join us.", "There is no deadline for the application."), TODAY) == \
        (None, "页面无截止日期")
    uibk = ("<h1>Universitätsassistent:in \x96 Postdoc</h1><body>Organisationseinheit: Geographie, Standort Innsbruck "
            "mindestens brutto € 5.014 / Monat (14 mal) Wir freuen uns auf Ihre Onlinebewerbung bis 21.10.2026 unter Angabe der Chiffre"
            "</body>")
    row, why = at.uibk_detail("15963", "u", uibk, TODAY)
    assert why == "收录" and row["deadline"] == "2026-10-21" and row["title"] == "Universitätsassistent:in – Postdoc"
    assert row["amount"] == "mindestens brutto € 5.014 / Monat (14 mal)" and row["org"] == "Universität Innsbruck – Geographie"


CRICK_TERMS = """<body>We offer successful applicants a place on the Crick PhD programme, and a PhD studentship that covers:
<li>£27,715 tax-free student stipend (living allowance) per year for four years</li>
<li>Tuition fees (including for international students) and research costs</li>
Candidates of all nationalities can apply for the Crick PhD programme and studentship.</body>"""
CRICK_POS = """<h1><span><span>Sateriale Lab | Host-pathogen interactions of the Cryptosporidium parasite</span></span></h1>
<div class="o-meta__block "><div class="o-meta__label">Application close date</div>
<div class="o-meta__value"><span class="c-date"> 03 November 2026, 12:00</span>
<span class="c-timezone o-small">GMT</span></div></div><p>A 2027 Crick PhD project with Adam Sateriale.</p>"""


def test_crick_detail():
    import platforms_uk as uk
    uk._CRICK.clear()
    uk._CRICK.update(uk.crick_terms(CRICK_TERMS))
    row, why = uk.crick_detail("x", "https://www.crick.ac.uk/careers-study/vacancies/x", CRICK_POS, TODAY)
    assert why == "收录" and row["deadline"] == "2026-11-03" and row["cn"] == "yes" and row["level"] == "phd"
    assert row["title"] == "Host-pathogen interactions of the Cryptosporidium parasite" and row["quote"] == "Application close date 03 November 2026, 12:00 GMT"
    assert "£27,715" in row["amount"] and "international students" in row["funding_for"]
    assert uk.crick_detail("x", "u", CRICK_POS, "2026-11-04") == (None, "已截止")
    # 少数课题因资助来源另有资格限制（写在课题页顶部）→ 按课题页判断
    uk_only = CRICK_POS + "<p>This position is restricted to applicants who are eligible for home fee status.</p>"
    assert uk.crick_detail("x", "u", uk_only, TODAY)[0]["cn"] == "no"
    # 招生总页没读到资助原句 → 不收
    uk._CRICK.clear()
    assert uk.crick_detail("x", "u", CRICK_POS, TODAY) == (None, "未写资助")



def test_crick_detail_closed_round():
    import platforms_uk as uk
    # 2026-12 实际页面：本轮截止后标签改成“Applications closed”，并有横幅
    closed = ('<h1>Sateriale Lab | Host-pathogen interactions</h1><div class="o-meta__archived"><div class="inner">'
              'Deadline for applications has passed.</div></div><div class="o-meta__block has-archived">'
              '<div class="o-meta__label">Applications closed</div>\n<div class="o-meta__value">\n'
              '<span class="c-date"> 03 November 2026, 12:00</span> <span>GMT</span></div></div>')
    assert uk.crick_detail("x", "u", closed, "2026-12-08") == (None, "已截止")

def test_crick_urls_reads_every_page_twice():
    # 列表排序不固定：第 1 页与第 0 页重复，不能因此提前停；第二遍能补上第一遍没轮到的课题
    import platforms_uk as uk

    class R:
        def __init__(self, text): self.text = text

    calls = {"n": 0}
    pages = {0: ["a", "b"], 1: ["a", "b"], 2: ["c"]}

    class F:
        def get(self, url):
            if "recruitment" in url:
                return R(CRICK_TERMS)
            calls["n"] += 1
            p = int(url.split("page=")[1])
            slugs = pages[p] + (["d"] if calls["n"] > 3 and p == 1 else [])  # 第二遍时第 1 页才轮到 d
            pager = "".join(f'<a href="?page={i}">' for i in range(3))
            return R(pager + "".join(f'<a href="/careers-study/vacancies/{s}">' for s in slugs))

    assert sorted(slug for slug, _ in uk.crick_urls(F(), 1)) == ["a", "b", "c", "d"]


def test_egu_urls_stops_at_missing_page():
    # 总数正好 100 条：第 1、2 页各 50 条，第 3 页 404 —— 保留前两页，不整份丢掉
    import platforms_boards as b

    class R:
        def __init__(self, text): self.text = text

    class F:
        def get(self, url):
            page = int(url.split("page=")[1])
            if page > 2:
                raise RuntimeError("404 Client Error")
            return R("".join(f'<a href="/jobs/{page * 100 + i}/phd-position-{i}/">' for i in range(50)))

    assert len(b.egu_urls(F(), 10)) == 100


LMS_PAGE = """<p>Successful applicants are awarded a PhD studentship that includes: A generous, tax-free stipend of £26,500 per year,
for four years</p><li>Full coverage of student tuition fees</li><li>Visa costs for overseas students</li>
<p>PhD positions available</p><a href="https://lms.mrc.ac.uk/wp-content/uploads/Brown-Project.docx">Engineered proteins to protect
plants and animals from parasites</a><a href="https://lms.mrc.ac.uk/wp-content/uploads/Russell-Project-1.docx">Reading tissue
history and exposures using spatial single-cell genomics</a>
<p>Our PhD programmes are open to applicants of all nationalities.</p>
<p>Application deadline: Wednesday 18 th November 2026 (9:00) Remote Panel Interviews: Wednesday 6th January 2027</p>"""


def test_lms_urls_and_detail():
    import platforms_uk as uk

    class R:
        text = LMS_PAGE

    class F:
        def get(self, url): return R()

    urls = uk.lms_urls(F(), 1)
    assert [j for j, _ in urls] == ["brown", "russell"] and urls[1][1].endswith("#russell")
    row, why = uk.lms_detail("russell", urls[1][1], LMS_PAGE, TODAY)
    assert why == "收录" and row["deadline"] == "2026-11-18" and row["cn"] == "yes"
    assert row["title"].startswith("Reading tissue history") and "£26,500" in row["amount"]
    assert row["quote"] == "Application deadline: Wednesday 18 th November 2026 (9:00)"
    assert uk.lms_detail("russell", "u", LMS_PAGE, "2026-11-19") == (None, "已截止")
    assert uk.lms_detail("nobody", "u", LMS_PAGE, TODAY)[0] is None


def test_lms_round_closed():
    import platforms_uk as uk

    class R:
        def __init__(self, text): self.text = text

    class F:
        def __init__(self, hub): self.hub = hub
        def get(self, url):
            if url == uk.LMS_PAGE:
                raise RuntimeError("404 Client Error: Not Found")
            return R(self.hub)

    closed = "<p>How to apply</p><p>Recruitment for our 2027 PhD programmes is now closed. For information about our 2028 PhD programme, please contact us.</p>"
    assert uk.lms_urls(F(closed), 1) == []
    try:
        uk.lms_urls(F("<p>How to apply</p>"), 1)
        raise AssertionError("改版时应报错")
    except RuntimeError:
        pass


SOTON_LIST_PAGE = """<header><span>238 Results</span></header>
<li><a href="/study/postgraduate-research/projects/realising-upconversion" class="card-link"><h3 class="card__title"> Realising upconversion </h3>
<span class="label field-label-above">Closing date:</span> <span>2027-01-31</span>
<span class="label field-label-above">Funding:</span> <span>Fully funded (UK and international)</span></a></li>
<li><a href="/study/postgraduate-research/projects/lanthanide-complexes" class="card-link"><h3 class="card__title"> Lanthanide </h3>
<span class="label field-label-above">Closing date:</span> <span>2027-07-31</span>
<span class="label field-label-above">Funding:</span> <span>Competition funded</span></a></li>
<li><a href="/study/postgraduate-research/projects/macroevolution-of-seastars" class="card-link"><h3 class="card__title"> Seastars </h3>
<span class="label field-label-above">Closing date:</span> <span>2026-11-15</span>
<span class="label field-label-above">Funding:</span> <span>Fully funded (UK only)</span></a></li>"""


def soton_page(funding: str, closing: str, body: str = "") -> str:
    return (f"<h1>Realising upconversion luminescence in supramolecular [d-f] complexes</h1>"
            f"<div>Funding</div><div>{funding}</div><div>Type of degree</div><div>Doctor of Philosophy</div>"
            f"<div>Closing date</div><div>{closing}</div><p>{body}</p>")


def test_soton_urls_keep_only_fully_funded():
    import platforms_uk

    class F:
        def get(self, url):
            return type("R", (), {"text": SOTON_LIST_PAGE if url.endswith("page=0") else "<p>no cards</p>"})()

    urls = platforms_uk.soton_urls(F(), 30)
    assert [j for j, _ in urls] == ["realising-upconversion", "macroevolution-of-seastars"]  # 竞争性资助不读
    assert urls[0][1] == "https://www.southampton.ac.uk/study/postgraduate-research/projects/realising-upconversion"


def test_soton_urls_keep_pages_read_before_a_later_page_fails():
    import platforms_uk
    import pytest

    class F:
        def __init__(self, fail_at):
            self.fail_at = fail_at

        def get(self, url):
            if url.endswith(f"page={self.fail_at}"):
                raise RuntimeError("504 Server Error: Gateway Time-out")
            return type("R", (), {"text": SOTON_LIST_PAGE})()

    assert [j for j, _ in platforms_uk.soton_urls(F(2), 30)] == ["realising-upconversion", "macroevolution-of-seastars"]
    with pytest.raises(RuntimeError):  # 第 1 页就失败仍按列表失败处理（旧记录照旧保留）
        platforms_uk.soton_urls(F(0), 30)


def test_soton_detail():
    import platforms_uk

    row, why = platforms_uk.soton_detail("x", "https://u", soton_page("Fully funded (UK and international)", "31 Jan 2027"), "2026-11-04")
    assert why == "收录" and row["deadline"] == "2027-01-31" and row["cn"] == "yes"
    assert row["quote"] == "Closing date 31 Jan 2027" and row["funding_for"] == "Funding: Fully funded (UK and international)"
    assert row["amount"] == "" and row["title"].startswith("Realising upconversion") and row["via"] == "Southampton"
    row, _ = platforms_uk.soton_detail("x", "https://u", soton_page("Fully funded (UK only)", "15 November 2026"), "2026-11-04")
    assert row["cn"] == "no" and row["deadline"] == "2026-11-15"
    assert platforms_uk.soton_detail("x", "u", soton_page("Competition funded", "31 Jan 2027"), "2026-11-04")[1] == "自费或竞争性资助"
    assert platforms_uk.soton_detail("x", "u", soton_page("Fully funded (UK and international)", "31 Aug 2024"), "2026-11-04")[1] == "已截止"


COV_LIST_PAGE = """<h3><a href="https://www.coventry.ac.uk/research/research-opportunities/research-students/research-studentships/ai-twin/">AI twin</a></h3>
<a href="https://www.coventry.ac.uk/research/research-opportunities/research-students/research-studentships/non-funded-studentships/">Non-funded</a>
<a href="https://www.coventry.ac.uk/research/research-opportunities/research-students/research-studentships/?var1=1208">filter</a>
<h3><a href="/research/research-opportunities/research-students/research-studentships/battery-aging/">Battery</a></h3>"""


def cov_page(eligibility: str, deadline: str, funding: str | None) -> str:
    fund = f"<h3>Funding</h3> <p>{funding}</p>" if funding is not None else ""
    return (f"<h1>AI-Enhanced EMC Digital Twin for Automotive WBG Converters</h1>"
            f"<p><strong>Eligibility:</strong> {eligibility}</p>"
            f"<p><strong>Application deadline:</strong> <span>{deadline}</span></p>"
            f"<p><strong>Start date:</strong> <span>May 2027</span></p><h3>Introduction</h3><p>x</p>{fund}")


def test_coventry_urls_skip_non_funded_and_filters():
    import platforms_uk

    class F:
        def get(self, url):
            return type("R", (), {"text": COV_LIST_PAGE})()

    assert [j for j, _ in platforms_uk.cov_urls(F(), 1)] == ["ai-twin", "battery-aging"]


def test_coventry_detail():
    import platforms_uk

    ok = cov_page("UK/International (including EU) graduates with the required entry requirements", "15 November 2026",
                  "Tuition fees and bursary")
    row, why = platforms_uk.cov_detail("ai-twin", "https://u", ok, "2026-11-06")
    assert why == "收录" and row["deadline"] == "2026-11-15" and row["cn"] == "yes"
    assert row["quote"] == "Application deadline: 15 November 2026" and row["funding_for"] == "Funding: Tuition fees and bursary"
    assert row["amount"] == "" and row["id"] == "coventry:ai-twin" and row["via"] == "Coventry"
    row, _ = platforms_uk.cov_detail("x", "u", cov_page("UK only", "15 November 2026", "Tuition fees and stipend"), "2026-11-06")
    assert row["cn"] == "no"
    assert platforms_uk.cov_detail("x", "u", cov_page("UK/International", "15 November 2026", None), "2026-11-06")[1] == "自费或竞争性资助"
    assert platforms_uk.cov_detail("x", "u", cov_page("UK/International", "15 November 2026", "Self-funded"), "2026-11-06")[1] == "自费或竞争性资助"
    assert platforms_uk.cov_detail("x", "u", cov_page("UK/International", "1 May 2026", "Tuition fees"), "2026-11-06")[1] == "已截止"


def test_uibk_english_pages():
    # 2026-11 起门户默认返回英文页：职位名、截止与薪资写法都变了
    import platforms_at as at

    phd = ("<h1>\n\t\tUniversity Assistant (PhD position)</h1><h2>Administrative unit:</h2> Department of Ecology "
           "Extent of employment: 20 hours per week. The minimum gross salary (stipulated by collective agreement) for 20 hours per "
           "week amounts to € 1.888 per month (14 times)*. Application: We are looking forward to receiving your online application "
           "by 11.11.2026 stating the code BIO-15884")
    row, why = at.uibk_detail("15884", "u", phd, "2026-11-07")
    assert why == "收录" and row["level"] == "phd" and row["deadline"] == "2026-11-11"
    assert row["amount"] == "€ 1.888 per month (14 times)" and row["org"] == "Universität Innsbruck – Department of Ecology"
    assert row["quote"] == "application by 11.11.2026"
    lecturer = phd.replace("University Assistant (PhD position)", "Senior Lecturer (Doctorate/PhD)")
    assert at.uibk_detail("16013", "u", lecturer, "2026-11-07")[1] == "非博士/博后岗位"
    postdoc = phd.replace("(PhD position)", "(postdoc)")
    assert at.uibk_detail("15913", "u", postdoc, "2026-11-07")[0]["level"] == "postdoc"


LBORO_LIST_PAGE = "".join(
    f'<li class="list__item js-degree uk lboro studentship" data-keywords="x">'
    f'<a class="list__link" href="/study/postgraduate/research-degrees/phd-opportunities/{slug}/"><h3>PhD</h3>'
    f'<p><span class="list__text"><span class="visually-hidden">Funding status</span>\n\n        {status}\n      </span></p></a></li>'
    for slug, status in [("flow-boiling", "Funded"), ("self-paid", "Self-funded"), ("garden-ponds", "Funded")])


def lboro_page(intl: str, deadline: str, body: str) -> str:
    return (f'<span class="degree-info__heading-title">\n  Stochastic analysis of flow boiling\n</span>'
            f"<p>Qualification(s) available: PhD Entry requirements 2:1 Fees for 2027-28 (per academic year) (Funded) "
            f"UK: Fully funded International: {intl} Full-time 3 years Start date October 2027 Application deadline {deadline} "
            f"Project reference FP-HZ-2026R</p><p>{body}</p>")


def test_lboro_urls_keep_only_funded():
    import platforms_uk

    class F:
        def get(self, url):
            return type("R", (), {"text": LBORO_LIST_PAGE})()

    assert [j for j, _ in platforms_uk.lboro_urls(F(), 1)] == ["flow-boiling", "garden-ponds"]



def test_lboro_new_layout_2026_12():
    import platforms_uk as uk
    card = ('<li\n  class="list__item js-degree uk studentship lboro"\n  data-keywords="x"\n>\n'
            '<a class="list__link" href="/study/postgraduate/research-degrees/phd-opportunities/{s}/"><h3>T</h3>'
            '<span class="list__text"><span class="visually-hidden">Funding status</span>\n\n'
            '<span class="list__text">\n\n  {st}\n\n</span></span></a></li>')
    page = card.format(s="scour", st="Funding available") + card.format(s="own", st="Self-funded")

    class F:
        def get(self, url):
            return type("R", (), {"text": page})()

    assert [j for j, _ in uk.lboro_urls(F(), 1)] == ["scour"]
    raw = ('<h1>3D Concrete-Printed Scour Protection</h1><p>Application deadline 15 January 2027 Start date October 2027 '
           'Project reference AURA27-ABA Funding status Funding available Fees and funding Fees for 2027-28 (per academic year) '
           'UK: Fully funded International: Not applicable Fees and funding Explore this degree</p>'
           '<p>scholarships that cover fees plus a stipend set at the UKRI nationally agreed rates. This is £21,805 per annum at 2026/27 rates</p>')
    row, why = uk.lboro_detail("scour", "u", raw, "2026-12-09")
    assert why == "收录" and row["deadline"] == "2027-01-15" and row["cn"] == "no"
    assert row["funding_for"] == "UK: Fully funded; International: Not applicable"
    assert row["amount"].endswith("£21,805 per annum")
    assert uk.lboro_detail("x", "u", raw.replace("Funding status Funding available", "Funding status Self-funded"), "2026-12-09")[1] == "自费或竞争性资助"

def test_lboro_detail():
    import platforms_uk as uk

    body = "The studentship provides an enhanced tax-free stipend of £22,437 per year, for a minimum of 3 years."
    row, why = uk.lboro_detail("flow-boiling", "https://u", lboro_page("Fully funded", "10 December 2026", body), "2026-11-08")
    assert why == "收录" and row["cn"] == "yes" and row["deadline"] == "2026-12-10"
    assert row["title"] == "Stochastic analysis of flow boiling" and row["quote"] == "Application deadline 10 December 2026"
    assert row["funding_for"] == "UK: Fully funded; International: Fully funded"
    assert row["amount"] == "stipend of £22,437 per year" and row["id"] == "lboro:flow-boiling" and row["via"] == "Loughborough"
    # 国际生只给本土学费（需自付差额）或不适用 → 按规则算限本土
    assert uk.lboro_detail("x", "u", lboro_page("Part funded", "15 January 2027", body), "2026-11-08")[0]["cn"] == "no"
    assert uk.lboro_detail("x", "u", lboro_page("Not applicable", "15 January 2027", body), "2026-11-08")[0]["cn"] == "no"
    # CENTA 等培训项目的课题（课题多于名额）不逐条收
    centa = lboro_page("Fully funded", "6 January 2027", "The studentship is offered on a competitive basis. " + body)
    assert uk.lboro_detail("x", "u", centa, "2026-11-08")[1].startswith("培训项目课题")
    assert uk.lboro_detail("x", "u", lboro_page("Fully funded", "1 May 2026", body), "2026-11-08")[1] == "已截止"
    self_funded = lboro_page("Fully funded", "1 May 2027", body).replace("(Funded) ", "(Self-funded) ")
    assert uk.lboro_detail("x", "u", self_funded, "2026-11-08")[1] == "自费或竞争性资助"


HW_P = "/about/our-schools/energy-geoscience-infrastructure-and-society/study-with-us/postgraduate-research/funded-research-opportunities"
HW_LIST_PAGE = ('<table><caption>Current PhD opportunities</caption><tbody>'
                f'<tr><td>EGIS2026-KS</td><td><a class="link" href="{HW_P}/multiphase-flow">Multiphase Flow</a></td><td>17-01-27</td></tr>'
                f'<tr><td>EGIS2026DLA-NW</td><td><a class="link" href="{HW_P}/geological-ai">Geological AI</a></td><td>31-01-27</td></tr>'
                '</tbody></table>')


def hw_page(who: str, closing: str, stipend: str = "provide an annual stipend (£21,685 in 2026-27) for up to 42 months") -> str:
    return (f'<h1 class="heading">PhD Multiscale X-ray Imaging of Multiphase Flow</h1>'
            f"<p>Code EGIS2026-KS Funding {who} School Energy, Geoscience, Infrastructure and Society Location Edinburgh "
            f"Award PhD Supervisor Kamaljit Singh Start date May, January Closing date {closing} Duration 48 months</p>"
            f"<h2>Funding information</h2><p>The studentship will cover tuition fees and {stipend}.</p>")


def test_hw_urls_read_table():
    import platforms_uk

    class F:
        def get(self, url):
            return type("R", (), {"text": HW_LIST_PAGE})()

    got = platforms_uk.hw_urls(F(), 1)
    assert [j for j, _ in got] == ["multiphase-flow", "geological-ai"]
    assert got[0][1] == "https://www.hw.ac.uk" + HW_P + "/multiphase-flow"


def test_hw_detail():
    import platforms_uk as uk

    row, why = uk.hw_detail("multiphase-flow", "https://u", hw_page("Fully funded (Students worldwide)", "Sunday, 17 January 2027"), "2026-11-11")
    assert why == "收录" and row["cn"] == "yes" and row["deadline"] == "2027-01-17"
    assert row["title"] == "Multiscale X-ray Imaging of Multiphase Flow" and row["quote"] == "Closing date 17 January 2027"
    assert row["funding_for"] == "Funding: Fully funded (Students worldwide)"
    assert row["amount"] == "stipend (£21,685 in 2026-27) for up to 42 months"
    assert row["id"] == "hw:multiphase-flow" and row["via"] == "Heriot-Watt" and row["place"] == "Edinburgh"
    assert uk.hw_detail("x", "u", hw_page("Fully funded (UK students only)", "Sunday, 31 January 2027"), "2026-11-11")[0]["cn"] == "no"
    assert uk.hw_detail("x", "u", hw_page("Fully funded (UK students only)", "Friday, 30 October 2026"), "2026-11-11") == (None, "已截止")
    assert uk.hw_detail("x", "u", hw_page("Self-funded", "Sunday, 31 January 2027"), "2026-11-11") == (None, "自费或竞争性资助")
    assert uk.hw_detail("x", "u", hw_page("Fully funded (Students worldwide)", "TBC"), "2026-11-11") == (None, "页面无截止日期")


QM_P = "/eecs/phd/phd-studentships"
QM_LIST_PAGE = ('<p>Applications are invited</p><a href="/eecs/phd/closed-phd-studentships/old-one/">closed</a>'
                '<table><tbody><tr><th>PhD Title</th><th>Supervisor</th><th>Closing date</th></tr>'
                f'<tr><td><a href="https://www.qmul.ac.uk{QM_P}/power-systems/#d.en.1"><span><a href="{QM_P}/power-systems/#d.en.2">Power</a></span></a></td>'
                '<td>Dr A</td><td>30 November 2026</td></tr>'
                f'<tr><td><a href="{QM_P}/csc-phd-studentships/#d.en.3">CSC</a></td><td></td><td>27th January 2027</td></tr>'
                '</tbody></table><a href="/eecs/phd/phd-studentships/">self</a>')


def qm_page(body: str) -> str:
    return f'<h1>Intelligent optimisation and control for future power systems</h1><p>About the Project {body}</p>'


def test_qm_urls_read_table():
    import platforms_uk

    class F:
        def get(self, url):
            return type("R", (), {"text": QM_LIST_PAGE})()

    got = platforms_uk.qm_urls(F(), 1)
    assert [j for j, _ in got] == ["power-systems", "csc-phd-studentships"]
    assert got[0][1] == "https://www.qmul.ac.uk/eecs/phd/phd-studentships/power-systems/"


def test_qm_detail():
    import platforms_uk as uk

    home = ("The PhD student will receive tuition fees at the home rate and a London stipend at QMUL stipend rates "
            "(currently in 2026/27 of £22,618 per year, to be confirmed for subsequent years) annually. Non-home/non-UK students "
            "may apply, but if accepted, they will be responsible for the substantial difference in tuition fees. "
            "Application Deadline The deadline for applications is 30th November 2026, Monday.")
    row, why = uk.qm_detail("power-systems", "https://u", qm_page(home), "2026-11-13")
    assert why == "收录" and row["deadline"] == "2026-11-30" and row["cn"] == "check"
    assert row["amount"] == "£22,618 per year" and row["id"] == "qmul:power-systems"
    assert row["quote"] == "Application Deadline The deadline for applications is 30th November 2026"

    csc = ("PhD Studentships co-funded by the China Scholarship Council (CSC). CSC is offering a monthly stipend to cover "
           "living expenses and QMUL is waiving fees and hosting the student. These scholarships are available only for Chinese "
           "candidates. Application Deadline The deadline for applications is the 27th January 2027, 4pm.")
    row, _ = uk.qm_detail("csc", "https://u", qm_page(csc), "2026-11-13")
    assert row["cn"] == "yes" and row["deadline"] == "2027-01-27" and row["funding_for"].startswith("CSC is offering")

    ukri = ("Awards are tenable for up to 3.5 years, and cover tuition fees and a maintenance stipend at the UKRI rate "
            "(c. £23,805 p.a. full-time). Application Deadline : The deadline for applications is 16:00 GMT , 27 th January 2027.")
    row, _ = uk.qm_detail("x", "https://u", qm_page(ukri), "2026-11-13")
    assert row["deadline"] == "2027-01-27" and row["amount"] == "£23,805 p.a." and "Awards are tenable for up to 3.5 years" in row["funding_for"]

    assert uk.qm_detail("x", "u", qm_page("There is no fixed application deadline."), "2026-11-13") == (None, "未写资助")
    rolling = "A stipend of £20,000 per year. There is no fixed application deadline, and the position may be filled."
    assert uk.qm_detail("x", "u", qm_page(rolling), "2026-11-13")[0]["deadline"] == "rolling"
    assert uk.qm_detail("x", "u", qm_page(home), "2026-12-01") == (None, "已截止")


MI_APP = ("<p>Applications for the MIBTP programme to start in October 2027 are now OPEN . Please submit your application "
          "before Monday 23 rd November , making sure that you follow all of the guidance below.</p><p>Awards for both UK "
          "residents and International applicants cover UK tuition fees and provide a stipend at the standard UKRI rate to "
          "support living costs. UKRI funding will not cover the difference.</p>")
MI_SUP = "https://warwick.ac.uk/fac/cross_fac/mibtp/phd/supervisors"
MI_THEME = ('<a href="https://warwick.ac.uk/fac/cross_fac/mibtp/phd/understanding_the_rules_of_life/#IMM">Immunology</a>'
            f'<table><tr><td><a href="{MI_SUP}/GAshdown/#delivery_systems">Targeting bacteria</a></td>'
            f'<td><a href="{MI_SUP}/gashdown/">Dr George Ashdown</a></td></tr>'
            f'<tr><td><a href="{MI_SUP}/gashdown/#delivery_systems">Targeting bacteria</a></td></tr></table>')
MI_PAGE = ('<button id="delivery_systems" role="tab">Targeting bacteria</button>'
           '<section aria-hidden="true" class="tabs-component--panel" role="tabpanel" aria-label="Targeting intracellular '
           'bacteria with novel lipid-based drug delivery systems" id="delivery_systems-tab"><h4>Project Outline</h4>'
           '<p><strong>University of Registration: </strong>Aston University</p></section>')


def test_mibtp_round_and_urls(monkeypatch):
    import datetime
    import platforms_uk as uk
    # mi_urls 用当天日期判断这一轮是否已截止：固定成样例截止前的一天，测试不随真实日期过期
    monkeypatch.setattr(uk.cp, "date", type("D", (), {"today": staticmethod(lambda: datetime.date(2026, 11, 14))}))
    r = uk.mi_round(MI_APP, "2026-11-14")
    assert r["deadline"] == "2026-11-23" and r["quote"].startswith("Applications for the MIBTP programme")
    assert r["funding_for"].endswith("to support living costs.")
    assert uk.mi_round(MI_APP, "2026-11-24") == {}  # 已过截止
    assert uk.mi_round(MI_APP.replace("now OPEN", "now CLOSED"), "2026-11-14") == {}

    class F:
        def get(self, url):
            return type("R", (), {"text": MI_APP if url.endswith("application/") else MI_THEME})()

    got = uk.mi_urls(F(), 1)  # 4 个主题页内容相同：同一课题只留一条，主题页里不在表格内的链接不算
    assert got == [("gashdown-delivery_systems", f"{MI_SUP}/GAshdown/#delivery_systems")]


def test_mibtp_detail():
    import platforms_uk as uk
    uk.MI_ROUND.clear()
    assert uk.mi_detail("x", f"{MI_SUP}/GAshdown/#delivery_systems", MI_PAGE, "2026-11-14") == (None, "申请未开放")
    uk.MI_ROUND.update(uk.mi_round(MI_APP, "2026-11-14"))
    row, why = uk.mi_detail("gashdown-delivery_systems", f"{MI_SUP}/GAshdown/#delivery_systems", MI_PAGE, "2026-11-14")
    assert why == "收录" and row["title"].startswith("Targeting intracellular bacteria") and row["org"] == "Aston University"
    assert row["cn"] == "check" and row["amount"] == "" and row["deadline"] == "2026-11-23" and row["place"] == "Birmingham"
    assert uk.mi_detail("y", f"{MI_SUP}/GAshdown/#other", MI_PAGE, "2026-11-14") == (None, "导师页无此课题")
    uk.MI_ROUND.clear()


SNI_PAGE = (
    "<h2>Apply now for the new SNI PhD School projects!</h2><p>The projects will begin in January 2027 at the earliest. "
    "Positions will be filled as suitable candidates are found — early applications are encouraged.</p>"
    '<table class="contenttable"><tbody><tr><td><strong>Ref. Nr.</strong></td><td><strong>Project</strong></td>'
    "<td><strong>Principal Investigator</strong></td><td><strong>Co-PI(s)</strong></td></tr>"
    '<tr><td>P2601</td><td>Circuit quantum electrodynamics in atomically thin devices (<a href="/fileadmin/a.pdf">pdf</a>)</td>'
    '<td><a href="#">Andreas Baumgartner</a> (University of Basel)</td><td>Alexander Grimm (PSI)</td></tr>'
    '<tr><td>P2603</td><td>Rationally engineered hydrogels (<a href="/fileadmin/b.pdf">pdf</a>) (Please don\'t apply anymore.)</td>'
    "<td>Géraldine Guex (UZB)</td><td>Zarah Walsh-Korb</td></tr>"
    "<tr><td>P2604</td><td>Mechano-control of the Nuclear Pore Complex</td><td>Roderick Lim</td><td>Benjamin Engel</td></tr>"
    "<tr><td>P2606</td><td>Nanopore Detection (pdf) (A candidate has been selected. Please don't apply to this project anymore.)</td>"
    "<td>Sonja Schmid</td><td>Florian Seebeck</td></tr></tbody></table>"
    "<p>Apply now!</p><p>Timeline 2026/2027</p><p>1 January 2027 Earliest project start</p><p>1 July 2027 Latest project start</p>"
)


def test_sni_urls_and_detail():
    import platforms_ch as ch

    class F:
        def get(self, url):
            assert url == ch.SNI
            return type("R", (), {"text": SNI_PAGE})()

    urls = ch.sni_urls(F(), 1)
    assert [j for j, _ in urls] == ["p2601", "p2603", "p2604", "p2606"]
    row, why = ch.sni_detail("p2601", urls[0][1], SNI_PAGE, "2026-11-16")
    assert why == "收录" and row["id"] == "sni:p2601" and row["deadline"] == "rolling"
    assert row["title"] == "Circuit quantum electrodynamics in atomically thin devices"
    assert row["quote"].startswith("Positions will be filled") and row["url"].endswith("#P2601")
    assert row["country"] == "CH" and row["cn"] == "check" and row["amount"] == ""
    assert ch.sni_detail("p2604", "u", SNI_PAGE, "2026-11-16")[1] == "收录"
    assert ch.sni_detail("p2603", "u", SNI_PAGE, "2026-11-16") == (None, "已停止招收")
    assert ch.sni_detail("p2606", "u", SNI_PAGE, "2026-11-16") == (None, "已停止招收")
    assert ch.sni_detail("p2699", "u", SNI_PAGE, "2026-11-16") == (None, "课题表无此课题")
    assert ch.sni_detail("p2601", "u", SNI_PAGE, "2027-07-02") == (None, "已截止")
    assert ch.sni_detail("p2601", "u", SNI_PAGE.replace("Positions will be filled", "Positions were filled"), "2026-11-16")[1] == "申请未开放"


BAB_PAGE = (
    "<h2>PhD opportunities</h2><p>The applications deadline for all PhD studentships: 8th December 2026</p>"
    "<h3>Bioscience South Cambridge doctoral training Partnership (BioSCaPe) </h3><p>Projects in the labs below.</p>"
    "<h3>Project Title: The dark side of DNA</h3><p>Project Outline ...</p><p>Fully funded BioSCaPe iDLA Studentship</p>"
    "<h3>The Cambridge Biosciences Doctoral Training Partnership (DTP) </h3>"
    "<p><strong>Starting October 2027, a 4-year Targeted Research Studentship will be available, leading to a "
    "University of Cambridge PhD degree.</strong></p>"
    "<h3>Project title: Poised Chromatin and the Epigenetic Control of Development</h3><p>Project outline ...</p>"
    "<h3>PhD in Biological Science (Babraham Institute)</h3><p>These studentships are competition funded "
    "studentships (unfunded) and so you will need to apply for your own funding.</p>"
    "<h3>Project Title: &nbsp;Spatial Control of Wnt Signalling</h3><p>Glypicans ...</p>"
    "<h3>Project Title: Trophectoderm specification</h3><p>Competition funded studentship (unfunded)</p>"
    "<p>Please note the application closing date for this studentship is the 3rd November 2026</p>"
    "<h3> Application Portal </h3>"
)


def test_babraham_urls_and_detail():
    import platforms_uk as uk

    class F:
        def get(self, url):
            assert url == uk.BAB
            return type("R", (), {"text": BAB_PAGE})()

    urls = uk.bab_urls(F(), 1)
    assert [j for j, _ in urls] == ["the-dark-side-of-dna", "poised-chromatin-and-the-epigenetic-control-of-development",
                                    "spatial-control-of-wnt-signalling", "trophectoderm-specification"]
    row, why = uk.bab_detail("the-dark-side-of-dna", urls[0][1], BAB_PAGE, "2026-11-19")
    assert why == "收录" and row["id"] == "babraham:the-dark-side-of-dna" and row["deadline"] == "2026-12-08"
    assert row["funding_for"] == "Fully funded BioSCaPe iDLA Studentship" and row["url"].endswith("#the-dark-side-of-dna")
    assert row["quote"].startswith("applications deadline for all PhD studentships") and row["cn"] == "check"
    row, why = uk.bab_detail(urls[1][0], "u", BAB_PAGE, "2026-11-19")
    assert why == "收录" and "Targeted Research Studentship will be available" in row["funding_for"]
    assert uk.bab_detail("spatial-control-of-wnt-signalling", "u", BAB_PAGE, "2026-11-19") == (None, "未写资助或自费")
    assert uk.bab_detail("trophectoderm-specification", "u", BAB_PAGE, "2026-11-19") == (None, "未写资助或自费")
    assert uk.bab_detail("nope", "u", BAB_PAGE, "2026-11-19") == (None, "页面无此课题")
    assert uk.bab_detail("the-dark-side-of-dna", "u", BAB_PAGE, "2026-12-09") == (None, "已截止")
    assert uk.bab_detail("the-dark-side-of-dna", "u", BAB_PAGE.replace("Fully funded", "Funded"), "2026-11-19") == (None, "未写资助")


CRAN_MAP_XML = (
    "<urlset><url><loc>https://www.cranfield.ac.uk/research/phd/robotic-additive-manufacturing</loc></url>"
    "<url><loc>https://www.cranfield.ac.uk/research/phd/msc-by-research-aerospace</loc></url>"
    "<url><loc>https://www.cranfield.ac.uk/som/research-projects/other</loc></url></urlset>"
)


def cran_page(due="28 Apr 2027", award="PhD", who="UK, Rest of world", funding=None):
    funding = funding or ("Sponsored by EPSRC and Cranfield University, this studentship will provide a bursary of up to "
                          "&pound;24,500 per annum (tax free) plus fees for 3.5 years. This studentship is open to Home and "
                          "international applicants.")
    return (f'<h1 class="no-underline">Robotic Additive Manufacturing PhD</h1><h3>At a glance</h3><ul>'
            f"<li>Application deadline</li><li>{due}</li><li>Award type(s)</li><li>{award}</li>"
            f"<li>Start date</li><li>07 Jun 2027</li><li>Eligibility</li><li>{who}</li>"
            f"<li>Reference number</li><li>CRAN-0113</li></ul><h2>Entry requirements</h2><p>A first degree.</p>"
            f'<div id="Funding" class="tc"><h2>Funding</h2><p>{funding}</p></div>')


def test_cranfield_urls_and_detail():
    import platforms_uk as uk

    class F:
        def get(self, url):
            assert url == uk.CRAN_MAP
            return type("R", (), {"text": CRAN_MAP_XML})()

    assert uk.cran_urls(F(), 1) == [("robotic-additive-manufacturing",
                                     "https://www.cranfield.ac.uk/research/phd/robotic-additive-manufacturing")]
    row, why = uk.cran_detail("robotic-additive-manufacturing", "u", cran_page(), "2026-11-20")
    assert why == "收录" and row["id"] == "cranfield:robotic-additive-manufacturing" and row["deadline"] == "2027-04-28"
    assert row["quote"] == "Application deadline 28 Apr 2027" and row["cn"] == "yes"
    assert row["funding_for"].startswith("Sponsored by EPSRC") and row["title"] == "Robotic Additive Manufacturing PhD"
    gap = ("This studentship will provide a bursary of up to &pound;21,805 plus fees. International applicants are therefore "
           "responsible for covering the difference between the Home and international tuition fee rates.")
    assert uk.cran_detail("x", "u", cran_page(funding=gap), "2026-11-20")[0]["cn"] == "no"
    assert uk.cran_detail("x", "u", cran_page(who="UK"), "2026-11-20")[0]["cn"] == "check"  # 顶部只写 UK、正文又提国际生：不猜
    home = ("This studentship will provide a bursary of &pound;23,805 plus fees for four years. Further advice can be found on "
            "the UK Council for International Student Affairs (UKCISA) website. Diversity and Inclusion at Cranfield We welcome "
            "students from over 100 countries.")
    assert uk.cran_detail("x", "u", cran_page(who="UK", funding=home), "2026-11-20")[0]["cn"] == "no"
    assert uk.cran_detail("x", "u", cran_page(funding="Self-funded"), "2026-11-20") == (None, "自费或竞争性资助")
    led = "Applicants will develop a proposal for the student-led competition. Successful studentships cover a stipend."
    assert uk.cran_detail("x", "u", cran_page(funding=led), "2026-11-20") == (None, "自费或竞争性资助")
    assert uk.cran_detail("x", "u", cran_page(award="MSc by Research"), "2026-11-20") == (None, "非博士课题")
    assert uk.cran_detail("x", "u", cran_page(due="Ongoing"), "2026-11-20") == (None, "页面无截止日期")
    assert uk.cran_detail("x", "u", cran_page(), "2027-04-29") == (None, "已截止")
    assert uk.cran_detail("x", "u", cran_page(funding="Fees are covered."), "2026-11-20") == (None, "未写资助")


def kul_page(title="PhD Position in Operations Management", offer="We offer a full-time contract initially for 1 year.",
             desc="You will work within the Department of Mechanical Engineering. We seek a PhD candidate.",
             due="December 24, 2026", loc="Leuven"):
    return (f'<div class="card-body"><h2 class="jobsite">{title}</h2></div><div id="description">{desc}</div>'
            f'<h5 class="ng-binding m-t-1">\n Profile\n </h5><div><pre><ul><li><span>Master\'s degree.</span></li></ul></div>'
            f'<h5 class="ng-binding m-t-1">\n Offer\n </h5><div>{offer}</div>'
            f'<h5 class="ng-binding m-t-1">\n Interested?\n </h5><div>Contact us.</div>'
            f'<div class="m-t-1">You can apply for this job no later than {due} via the <a href="x">online application tool</a></div>'
            f'<p>KU Leuven strives for an inclusive environment.</p>'
            f'<p><span>location_city</span> Location: {loc}\n</p>')


def test_kuleuven_detail():
    import platforms_be as be
    row, why = be.kul_detail("60769567", "u", kul_page(), "2026-12-04")
    assert why == "收录" and row["id"] == "kuleuven:60769567" and row["level"] == "phd"
    assert row["deadline"] == "2026-12-24" and row["quote"] == "apply for this job no later than December 24, 2026"
    assert row["amount"] == "We offer a full-time contract initially for 1 year."
    assert row["org"] == "KU Leuven – Department of Mechanical Engineering" and row["place"] == "Leuven" and row["cn"] == "check"
    eu = kul_page(offer="We can fund the first year. Candidates need a Master Degree from a European university.")
    assert be.kul_detail("1", "u", eu, "2026-12-04")[0]["cn"] == "no"
    pd = kul_page(title="Algorithms for eigenvalue problems", offer="We offer a fully funded postdoc position for one year.",
                  desc="A PhD in mathematics is required. We offer a postdoc position.")
    assert be.kul_detail("2", "u", pd, "2026-12-04")[0]["level"] == "postdoc"
    assert be.kul_detail("3", "u", kul_page(title="Postdoc position in geometry"), "2026-12-04")[0]["level"] == "postdoc"
    assert be.kul_detail("4", "u", kul_page(title="Professor position in cancer biology"), "2026-12-04") == (None, "非博士/博后岗位")
    assert be.kul_detail("5", "u", kul_page(title="Data steward", desc="Support research data."), "2026-12-04") == (None, "非博士/博后岗位")
    assert be.kul_detail("6", "u", kul_page(offer="Supervision and bench fees."), "2026-12-04") == (None, "未写资助或自费")
    assert be.kul_detail("7", "u", kul_page(), "2027-01-01") == (None, "已截止")
    assert be.kul_detail("8", "u", kul_page(due="as soon as possible"), "2026-12-04") == (None, "页面无截止日期")


def test_kuleuven_urls_pages_both_projects():
    import platforms_be as be

    class R:
        def __init__(self, d):
            self.d = d

        def json(self):
            return self.d

    calls = []

    class F:
        def post(self, url, json):
            calls.append(url)
            assert json["environment"] == "production"
            if "Jobsite_phd" in url:
                return R({"hits": [{"_source": {"id": "11"}}, {"_source": {"id": "12"}}], "total_nb_hits": 2})
            page = int(url.rsplit("=", 1)[1])
            hits = [{"_source": {"id": "12"}}, {"_source": {"id": "13"}}] if page == 0 else [{"_source": {"id": "14"}}]
            return R({"hits": hits, "total_nb_hits": 3})

    urls = be.kul_urls(F(), 5)
    assert [i for i, _ in urls] == ["11", "12", "13", "14"]
    assert urls[0][1] == "https://www.kuleuven.be/personeel/jobsite/jobs/11?lang=en"
    assert len(calls) == 3 and calls[0].endswith("Jobsite_phd/search?page=0")


def test_ethz_links_new_and_old_ids():
    # 2026-12 起 jobs.ethz.ch 的岗位编号改成 JOPG_ethz_…（旧的纯数字编号仍有少量）
    urls, _ = cp.ADAPTERS["ethz"]

    class F:
        def get(self, url):
            class R:
                text = ('<a href="/job/view/12279">a</a><a href="/job/view/JOPG_ethz_1RQKq1dzfZNS9kPv0E">b</a>'
                        '<a href="/job/view/JOPG_ethz_1RQKq1dzfZNS9kPv0E">dup</a>')
            return R()

    got = urls(F(), 1)
    assert got == [("12279", "https://jobs.ethz.ch/job/view/12279"),
                   ("JOPG_ethz_1RQKq1dzfZNS9kPv0E", "https://jobs.ethz.ch/job/view/JOPG_ethz_1RQKq1dzfZNS9kPv0E")]


def test_mpg_reads_english_feed_both_link_forms():
    # 2026-12：德文订阅源几乎只有行政岗，改读英文 jobs.rss；链接有 /job-<hex> 和 /<编号>/<标题> 两种
    urls, detail = cp.ADAPTERS["mpg"]
    seen = []

    class F:
        def get(self, url):
            seen.append(url)

            class R:
                text = ("<link>https://www.mpg.de/feeds/jobs.rss</link>"
                        "<link>https://www.mpg.de/27120555/postdoctoral-researcher-sex-determination</link>"
                        "<link>https://www.mpg.de/job-f049cc74aa168451887428d762969662</link>")
            return R()

    got = urls(F(), 1)
    assert seen == ["https://www.mpg.de/feeds/jobs.rss"]
    assert got == [("27120555", "https://www.mpg.de/27120555/postdoctoral-researcher-sex-determination"),
                   ("f049cc74aa168451887428d762969662", "https://www.mpg.de/job-f049cc74aa168451887428d762969662")]
    raw = ("<h1>Postdoctoral Researcher (m/f/d) | Molecular mechanisms of sex determination in insects</h1>"
           "<p>Applicants should hold a PhD.</p><p>Application deadline: 31 December 2026</p>")
    p, why = detail("27120555", got[0][1], raw, "2026-12-06")
    assert why == "收录" and p["level"] == "postdoc" and p["deadline"] == "2026-12-31"
    assert p["quote"] == "Application deadline: 31 December 2026"


def test_egu_rolling_2026_12():
    """EGU 页头写“Open until the position is filled”：60 天内发布按滚动截止收；正文写了截止以正文为准；页头的 Posted 日期不能当截止。"""
    import platforms_boards as b
    row = lambda label, val: (f'<div class="col-md-3 mb-2 mb-md-0 strong text-md-right">{label}</div>\n'
                              f'<div class="col-md-9">{val}</div>')
    head = (row("Position", "PhD position in peatland hydrology") + row("Employer", "<p>Uni X</p>") + row("Location", "Bern, Switzerland")
            + row("Salary", "25000 €/year") + row("Application deadline", "Open until the position is filled"))
    page = lambda posted, desc: head + row("Posted", posted) + row("Job description", f"<p>{desc}</p>")
    r, why = b.egu_detail("9", "u", page("8 December 2026", "A funded PhD project on peatlands."), "2026-12-13")
    assert why == "收录" and r["deadline"] == "rolling" and r["quote"] == "Application deadline Open until the position is filled"
    r, why = b.egu_detail("9", "u", page("8 December 2026", "The deadline for applications is 15 January 2027."), "2026-12-13")
    assert why == "收录" and r["deadline"] == "2027-01-15" and r["quote"] == "deadline for applications is 15 January 2027"
    assert b.egu_detail("9", "u", page("1 December 2026", "Application deadline: 10 December 2026."), "2026-12-13") == (None, "已截止")
    assert b.egu_detail("9", "u", page("26 September 2026", "A funded PhD."), "2026-12-13") == (None, "滚动招聘但发布超过 60 天")


def test_muni_masaryk_2026_12():
    """马萨里克大学官网招聘页（THE Unijobs 被拦后改读原始出处）：列表只挑博士 / 博后，岗位页取截止与写了金额的薪资。"""
    import platforms_cz as cz

    class F:
        pages = {
            cz.MUNI_LIST: '<a href="/en/about-us/careers/vacancies/82193" class="x"><h3>PhD Candidate in Metallodrugs</h3></a>'
                          '<a href="/en/about-us/careers/vacancies/82158">Head of the Department of Civil Law</a>'
                          '<a href="?page=2">2</a><a href="/en/about-us/careers/find-the-right-job-for-you?page=2">2</a>',
            cz.MUNI_LIST + "?page=2": '<a href="/en/about-us/careers/vacancies/82074">POSTDOC POSITION in Stem Cell Biology</a>'
                                      '<a href="/en/about-us/careers/vacancies/82193">PhD Candidate in Metallodrugs</a>',
        }

        def get(self, url):
            return type("R", (), {"text": self.pages[url]})()

    assert cz.muni_urls(F(), 0) == [("82193", cz.MUNI + "vacancies/82193"), ("82074", cz.MUNI + "vacancies/82074")]
    page = ("<h1>Fully Funded PhD Position in Structural Biology of Eukaryotic Translation Control</h1><body>Department Petr Těšina "
            "Research Group – Central European Institute of Technology Deadline 8 Jan 2027 Start date Q1 2027 (negotiable) Job type "
            "full-time This position comes with an attractive ERC-funded salary (starting at 30,000 CZK net, with yearly increase).</body>")
    row, why = cz.muni_detail("81701", "u", page, "2026-12-17")
    assert why == "收录" and row["id"] == "muni:81701" and row["level"] == "phd" and row["deadline"] == "2027-01-08"
    assert row["org"] == "Masaryk University" and row["amount"] == "30,000 CZK net" and row["quote"] == "Deadline 8 Jan 2027"
    assert cz.muni_detail("1", "u", page, "2027-01-09") == (None, "已截止")
    assert cz.muni_detail("2", "u", page.replace("Deadline 8 Jan 2027 ", ""), "2026-12-17") == (None, "页面无截止日期")
    assert cz.muni_detail("3", "u", "<h1>Head of the Department of Civil Law</h1>Deadline 3 Jan 2027", TODAY) == (None, "非博士/博后岗位")


AALTO_LIST = ('<a href="/en/open-positions/doctoral-researcher-in-theoretical-quantum-materials-0">x</a>'
              '<a href="/en/open-positions/project-controller-10">y</a><a href="?page=1">2</a>')
AALTO_POS = ("<main><h1>Doctoral Researcher in Theoretical Quantum Materials</h1><p>25.11.2026 Application closes on 10.1.2027</p>"
             "<p>Unit School of Science Job category Doctoral Researchers</p><p>What we offer The starting salary is approximately "
             "3142 €/month (gross), and it increases as the Doctoral Researcher progresses. Travel funding for conferences.</p></main>")


def test_aalto_urls_and_detail():
    import platforms_fi as fi

    class F:
        def __init__(self):
            self.asked = []

        def get(self, url):
            self.asked.append(url)
            return type("R", (), {"text": AALTO_LIST if url.endswith("positions") else "<p>none</p>"})()

    f = F()
    urls = fi.aalto_urls(f, 5)
    assert [u for _, u in urls][0] == "https://www.aalto.fi/en/open-positions/doctoral-researcher-in-theoretical-quantum-materials-0"
    assert len(urls) == 2 and f.asked[-1].endswith("?page=1") and len(f.asked) == 2
    row, why = fi.aalto_detail("q", "u", AALTO_POS, TODAY)
    assert why == "收录" and row["level"] == "phd" and row["deadline"] == "2027-01-10" and row["country"] == "FI"
    assert row["org"] == "Aalto University – School of Science" and row["quote"] == "Application closes on 10.1.2027"
    assert row["amount"].startswith("The starting salary is approximately 3142 €/month (gross)")
    assert fi.aalto_detail("p", "u", AALTO_POS.replace("Doctoral Researcher in", "Project controller in"), TODAY) == \
        (None, "非博士/博后岗位")
    nopay = AALTO_POS.replace("3142 €/month (gross)", "competitive").replace("Travel funding", "Travel support")
    assert fi.aalto_detail("q", "u", nopay, TODAY) == (None, "未写资助")
    assert fi.aalto_detail("q", "u", AALTO_POS.replace("10.1.2027", "10.1.2026"), TODAY) == (None, "已截止")


INL_LIST_HTML = ('<a class="jv-job-list-name" href="/inl/job/odr7Afw5">Postdoctoral Researcher - Development and application of '
                 'diamond-based magnetometry</a><a href="/inl/job/ovfbBfwg">Doctoral Candidate – PHOTONIQC MSCA Doctoral Network'
                 '</a><a href="/inl/job/oSo9BfwK">Research assistant – Photonic Circuit Characterization and Integration</a>')
INL_POSTDOC = ('<h2 class="jv-header">\n  Postdoctoral Researcher - Development and application of diamond-based magnetometry\n</h2>'
               '<p>Contract Duration: 24 months Expected Starting Date: February 2027 Salary Range: 37k – 40k annual gross '
               'Group: Nieder Research Group</p><p><b><span>Close Date for Applications:</span></b><span> January 4, 2027, '
               '23h59m (Lisbon Time)</span></p>')
# 实际页面把日期拆进好几个 <span>：“January 12 th , 202 7”
INL_DC = ('<h2>Doctoral Candidate – PHOTONIQC MSCA Doctoral Network</h2><p>Gross Annual Base Salary Range: €25 K –€28 K * '
          'Group/Unit: Novo Research Group</p><p><span>Close Date for Applications:</span><span> </span><span>January</span>'
          '<span> 12</span><sup> th</sup><span> , 202</span><span>7</span><span> , 23h59m (Lisbon Time)</span></p>')


def test_inl_urls_and_detail():
    import platforms_pt as pt

    f = type("F", (), {"get": lambda self, url: type("R", (), {"text": INL_LIST_HTML})()})()
    assert pt.inl_urls(f, 1) == [("odr7Afw5", "https://jobs.jobvite.com/inl/job/odr7Afw5"),
                                 ("ovfbBfwg", "https://jobs.jobvite.com/inl/job/ovfbBfwg")]
    row, why = pt.inl_detail("odr7Afw5", "u", INL_POSTDOC, "2026-12-31")
    assert why == "收录" and row["level"] == "postdoc" and row["deadline"] == "2027-01-04"
    assert row["quote"] == "Close Date for Applications: January 4, 2027"
    assert row["amount"] == "Salary Range: 37k – 40k annual gross" and row["country"] == "PT" and row["via"] == "INL"
    row, why = pt.inl_detail("ovfbBfwg", "u", INL_DC, "2026-12-31")
    assert why == "收录" and row["level"] == "phd" and row["deadline"] == "2027-01-12"
    assert row["amount"] == "Gross Annual Base Salary Range: €25 K –€28 K"
    assert pt.inl_detail("x", "u", INL_POSTDOC, "2027-01-05")[1] == "已截止"
    assert pt.inl_detail("x", "u", INL_POSTDOC.replace("Salary Range: 37k – 40k annual gross", ""), "2026-12-31")[1] == "未写资助"
    assert pt.inl_detail("x", "u", "<h2>Research assistant – Photonic Circuits</h2>", "2026-12-31")[1] == "非博士/博后岗位"
