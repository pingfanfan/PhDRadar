"""大学招聘系统适配器（scripts/ats.py）的离线测试：样例按各系统真实页面的结构精简而来。"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import ats  # noqa: E402
import collect_postings as cp  # noqa: E402

TODAY = "2026-10-19"


def test_registered_in_collect_postings():
    for name in ats.ADAPTERS:
        assert name in cp.ADAPTERS and name in cp.DEFAULT.split(",")


def test_deadline_phrasings():
    assert ats.deadline("Your complete online application must be submitted no later than 4 November 2026 (23:59).") == \
        ("2026-11-04", "application must be submitted no later than 4 November 2026")
    assert ats.deadline("The deadline for applications is 25th of October 2026 , but")[0] == "2026-10-25"
    assert ats.deadline("Open position Due Date: 21.10.2026 (23.59 Europe/Helsinki time)")[0] == "2026-10-21"
    assert ats.deadline("→ Apply before 30/10/2026 (DD/MM/YYYY) 23:59")[0] == "2026-10-30"
    assert ats.deadline("Applications Close Sunday 25 October 2026")[0] == "2026-10-25"
    # 开始日期不是截止日期
    assert ats.deadline("Deadline for the application for position starting on 1st January 2027") == (None, "")
    # 数字日期的日月顺序看同页其他日期：看不出就不收
    assert ats.deadline("Apply by 10/11/2026") == (None, "")
    assert ats.deadline("Job vacancy starting: 12/15/2026 | Application deadline: 02/01/2027")[0] == "2027-02-01"
    assert ats.deadline("Contract start 1/11/2026. Apply until 27/10/2026")[0] == "2026-10-27"
    # 只写日月：与系统里的下架日期相差 3 天内才借用其年份
    assert ats.deadline("Applications close: 1 November, 11:55 PM", end_date="2026-11-02") == \
        ("2026-11-01", "Applications close: 1 November")
    assert ats.deadline("Applications close: 1 November, 11:55 PM", end_date="2026-12-20") == (None, "")
    assert ats.deadline("Applications close: 1 November, 11:55 PM") == (None, "")
    ubc = "Posting End Date October 30, 2026 Note: Applications will be accepted until 11:59 PM on the Posting End Date."
    assert ats.deadline(ubc) == ("2026-10-30", "Posting End Date October 30, 2026")


WD_JOB = {"jobPostingInfo": {
    "title": "Doctoral Researcher in Trustworthy Machine Learning", "location": "Otaniemi", "country": {"descriptor": "Finland"},
    "endDate": "2026-11-01", "externalUrl": "https://aalto.wd3.myworkdayjobs.com/aalto/job/Otaniemi/Doctoral-Researcher_R48273",
    "jobDescription": "<p>We are looking for a doctoral researcher (PhD student).</p><p>The starting salary is 2900 € per month."
                      "</p><p>The deadline for applications is 31.10.2026 (23:59 EET).</p>"}}


def test_workday():
    url = "https://aalto.wd3.myworkdayjobs.com/aalto/job/Otaniemi/Doctoral-Researcher_R48273"
    assert ats.wd_api(url) == "https://aalto.wd3.myworkdayjobs.com/wday/cxs/aalto/aalto/job/Otaniemi/Doctoral-Researcher_R48273"
    assert ats.wd_api("https://wd1.myworkdaysite.com/recruiting/upenn/careers-at-penn/job/Philadelphia/Postdoc_JR1") == \
        "https://wd1.myworkdaysite.com/wday/cxs/upenn/careers-at-penn/job/Philadelphia/Postdoc_JR1"
    ats._WD_SCHOOL["aalto-R48273"] = ("Aalto University", "FI", url)
    row, why = ats.wd_detail("aalto-R48273", ats.wd_api(url), json.dumps(WD_JOB), TODAY)
    assert why == "收录" and row["deadline"] == "2026-10-31" and row["level"] == "phd" and row["country"] == "FI"
    assert row["url"] == url and row["org"] == "Aalto University" and row["via"] == "Workday" and row["cn"] == "check"
    assert row["quote"] == "deadline for applications is 31.10.2026"
    senior = json.loads(json.dumps(WD_JOB))
    senior["jobPostingInfo"]["title"] = "Senior Research Fellow"
    assert ats.wd_detail("aalto-R1", "u", json.dumps(senior), TODAY) == (None, "非博士/博后岗位")
    nopay = json.loads(json.dumps(WD_JOB))
    nopay["jobPostingInfo"]["jobDescription"] = "<p>PhD student wanted. The deadline for applications is 31.10.2026.</p>"
    assert ats.wd_detail("aalto-R2", "u", json.dumps(nopay), TODAY) == (None, "未写资助")
    assert ats.wd_detail("aalto-R3", "u", '{"widget":"redirect"}', TODAY) == (None, "页面无岗位数据")


def test_workday_sitemap_listing():
    xml = """<urlset><url><loc>https://ntu.wd3.myworkdayjobs.com/Careers/job/Singapore/Research-Fellow--AI-_R00012345-1</loc></url>
<url><loc>https://ntu.wd3.myworkdayjobs.com/Careers/job/Singapore/Research-Fellow--AI-_R00012345-2</loc></url>
<url><loc>https://ntu.wd3.myworkdayjobs.com/Careers/job/Singapore/Finance-Manager_R00099999</loc></url></urlset>"""

    class F:
        def get(self, url):
            return type("R", (), {"text": xml})()

    saved = ats.WORKDAY[:]
    ats.WORKDAY[:] = [("Nanyang Technological University", "https://ntu.wd3.myworkdayjobs.com/Careers/siteMap.xml", "SG")]
    try:
        out = ats.wd_urls(F(), 1)
    finally:
        ats.WORKDAY[:] = saved
    assert [jid for jid, _ in out] == ["ntu-R00012345"]  # 同一职位的多个发布只读一次，非学术岗不读
    assert out[0][1].startswith("https://ntu.wd3.myworkdayjobs.com/wday/cxs/ntu/Careers/job/")


SF_PAGE = """<html><body><span itemprop="title">PhD Position Chaotic Sampling for Secure Systems</span>
<span itemprop="description" class="jobdescription"><p>Doctoral candidate in cryptography.</p>
<p>Salary range: €3204 - €4051 per month. Are you interested? Please apply no later than 23 October 2026 via the button.</p>
</span><span itemprop="jobLocation"><meta itemprop="addressLocality" content="Delft"></span>
<div class="similar">Postdoc in X. Apply no later than 1 January 2026</div></body></html>"""


def test_successfactors():
    ats._SF_SCHOOL["tudelft-1373201357"] = ("Delft University of Technology", "NL")
    row, why = ats.sf_detail("tudelft-1373201357", "https://careers.tudelft.nl/job/Delft-PhD/1373201357/", SF_PAGE, TODAY)
    assert why == "收录" and row["deadline"] == "2026-10-23" and row["level"] == "phd" and row["place"] == "Delft"
    assert row["quote"] == "apply no later than 23 October 2026" and row["amount"].startswith("Salary range: €3204")
    # 同一岗位的另一语言版本（不同编号、同标题同截止）只收一次
    ats._SF_SCHOOL["tudelft-999"] = ("Delft University of Technology", "NL")
    assert ats.sf_detail("tudelft-999", "u", SF_PAGE, TODAY) == (None, "重复（另一语言版本）")


def test_oracle():
    ats._ORC["CX_1-efzu-8420"] = ("Technical University of Denmark (DTU)", "DK",
                                  "https://efzu.fa.em2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/8420")
    detail = {"items": [{"Title": "PhD scholarship in Resilient Distribution Grids - DTU Wind",
                         "PrimaryLocation": "Kgs. Lyngby, Denmark", "ExternalPostedEndDate": "2026-11-04T22:59:00+00:00",
                         "ExternalDescriptionStr": "<p>Salary and appointment terms: the salary is based on the collective "
                                                   "agreement.</p><p>Your complete online application must be submitted no "
                                                   "later than 4 November 2026 (23:59 Danish time).</p>"}]}
    row, why = ats.orc_detail("CX_1-efzu-8420", "api", json.dumps(detail), TODAY)
    assert why == "收录" and row["deadline"] == "2026-11-04" and row["url"].endswith("/sites/CX_1/job/8420")
    assert row["org"] == "Technical University of Denmark (DTU)" and row["via"] == "Oracle Recruiting"


def test_pageup():
    page = """<div id="job-content"><h2 itemprop="title">Post-doctoral Fellow (several posts)</h2>
<p>Applicants should have a PhD degree. A highly competitive salary commensurate with qualifications will be offered.</p>
<p>Advertised: Oct 16, 2026 (HK Time) Applications close: Nov 30, 2026 (HK Time)</p></div>
<div id="search-results">Postdoctoral Fellow Dec 31, 2025</div>"""
    ats._PU["jobs.hku.hk-537680"] = ("The University of Hong Kong", "HK")
    row, why = ats.pu_detail("jobs.hku.hk-537680", "https://jobs.hku.hk/en/job/537680/postdoctoral-fellow", page, TODAY)
    assert why == "收录" and row["deadline"] == "2026-11-30" and row["level"] == "postdoc" and row["country"] == "HK"
    waf = '<html><script>window.awsWafCookieDomainList = [];</script></html>'
    try:
        ats.pu_detail("x", "u", waf, TODAY)
        raise AssertionError("WAF 验证页应当让适配器停下")
    except RuntimeError:
        pass


class _Page:
    def __init__(self, text):
        self.text = text


class _Fetch:
    def __init__(self, text):
        self.page = _Page(text)

    def get(self, url):
        return self.page


def test_reachmee():
    listing = """<tr><td>20260357</td><td><a href='https://web103.reachmee.com/ext/I003/304/job?site=5&lang=UK&validator=x&job_id=15133'
class='btn btn-link'>Doctoral student in Material Science</a></td><td><span class='show-mobile'>Application deadline:</span>
<span data-order="1" style="display:none">2026-11-20</span> 20/11/2026</td></tr><tr><td>20260495</td>
<td><a href='https://web103.reachmee.com/ext/I003/304/job?site=5&lang=UK&validator=x&job_id=15131' class='btn btn-link'>
Avdelningsadministratör</a></td></tr>"""
    saved = ats.REACHMEE[:]
    ats.REACHMEE[:] = [("Chalmers University of Technology", "https://web103.reachmee.com/ext/I003/304", "site=5", "SE")]
    try:
        out = ats.rm_urls(_Fetch(listing), 1)
    finally:
        ats.REACHMEE[:] = saved
    assert [jid for jid, _ in out] == ["I003-304-15133"]
    page = """<h1>Doctoral student in Material Science</h1><p>A starting salary of 35,725 SEK per month.</p>
<p>We welcome your application no later than November 20 For questions, please contact</p>"""
    row, why = ats.rm_detail("I003-304-15133", out[0][1], page, TODAY)
    # 原句没写年份：与列表上的结构化截止日期一致才借用年份
    assert why == "收录" and row["deadline"] == "2026-11-20" and row["quote"] == "application no later than November 20"
    assert row["org"] == "Chalmers University of Technology" and row["country"] == "SE" and row["level"] == "phd"


def test_university_list_page():
    listing = """<a href="/all-vacancies/?show=170609">PhD fellowship in Plant Nutrition</a>
<a href="/all-vacancies/?show=170610">Head of Section, Finance</a>"""
    out = ats.ls_urls(_Fetch(listing), 1)
    assert out == [("ku-170609", "https://employment.ku.dk/all-vacancies/?show=170609")]
    page = """<h1>PhD fellowship in Plant Nutrition</h1><p>The salary is in accordance with the collective agreement.</p>
<p>Application deadline: The deadline for applications is 23 October 2026, 23:59 CET.</p>"""
    row, why = ats.ls_detail("ku-170609", out[0][1], page, TODAY)
    assert why == "收录" and row["deadline"] == "2026-10-23" and row["via"] == "University of Copenhagen"


def test_deadline_long_apply_sentence_and_spaced_ordinal():
    text = ("You can apply for this vacancy through the University of Antwerp’s online job application platform until "
            "November 12 th 2026 . Click on the 'Apply' button")
    assert ats.deadline(text)[0] == "2026-11-12"


def test_german_wimi_level():
    phd = "<h1>Wissenschaftliche/r Mitarbeiter/in (w/m/d)</h1><p>Die Möglichkeit zur Promotion ist gegeben. Vergütung nach " \
          "TV-L E 13.</p><p>Bewerbungsfrist: 03.11.2026</p>"
    ats._LS["rwth-V000011469"] = ("RWTH Aachen University", "DE", r"<h1[^>]*>(.*?)</h1>")
    row, why = ats.ls_detail("rwth-V000011469", "u", phd, TODAY)
    assert why == "收录" and row["level"] == "phd" and row["deadline"] == "2026-11-03"
    postdoc = phd.replace("Die Möglichkeit zur Promotion ist gegeben.", "Voraussetzung ist eine abgeschlossene Promotion.") \
        .replace("03.11.2026", "04.11.2026")
    ats._LS["rwth-V2"] = ats._LS["rwth-V000011469"]
    assert ats.ls_detail("rwth-V2", "u", postdoc, TODAY)[0]["level"] == "postdoc"


def test_hash_sitemap_reads_every_link():
    xml = "<urlset><url><loc>https://job-portal.lmu.de/jobposting/dc5b4c16a1</loc></url></urlset>"
    saved = ats.LISTS[:]
    ats.LISTS[:] = [("LMU Munich", "https://job-portal.lmu.de/sitemap.xml.gz",
                     r"(?#全部)<loc>https://job-portal\.lmu\.de(/jobposting/([0-9a-f]+))</loc>", "https://job-portal.lmu.de", "DE")]
    try:
        out = ats.ls_urls(_Fetch(xml), 1)
    finally:
        ats.LISTS[:] = saved
    assert out == [("lmu-dc5b4c16a1", "https://job-portal.lmu.de/jobposting/dc5b4c16a1")]


def test_romance_language_deadlines():
    assert ats.deadline("scadenza: 30 ottobre 2026, 12:00")[0] == "2026-10-30"
    assert ats.deadline("Publié le 16 oct. 2026 - Ouvert jusqu'au 13 nov. 2026")[0] == "2026-11-13"
    # 学校自己的页面（非美加）默认 日/月/年；没有提示时日月可互换就不收
    assert ats.deadline("Date limite : 07/10/2026") == (None, "")
    assert ats.deadline("Date limite : 07/10/2026", order_hint="DMY")[0] == "2026-10-07"


def test_start_date_is_not_deadline():
    text = ("We hope the person selected will be able to start as soon as possible, and no later than 1 January 2027. "
            "Join us! The application deadline is 30 October 2026.")
    assert ats.deadline(text) == ("2026-10-30", "application deadline is 30 October 2026")
    assert ats.deadline("The expected start date is 1 January 2027 or by agreement (no later than 1 March 2027).") == (None, "")
    assert ats.deadline("The position should be filled by no later than 1 March 2027.") == (None, "")


def test_workday_maintenance_page_keeps_old_rows():
    import ats
    row, why = ats.wd_detail("aalto-R1", "https://aalto.wd3.myworkdayjobs.com/aalto/job/x_R1",
                             "<html><title>Workday is currently unavailable.</title></html>", "2026-10-24")
    assert row is None and why == "详情页失败"


def test_pageup_listing_waf_is_reported_not_empty(capsys):
    f = _Fetch('<html><script>window.awsWafCookieDomainList = [];</script></html>')
    f.host_delay = {}
    assert ats.pu_urls(f, 3) == []
    assert "AWS WAF" in capsys.readouterr().out and f.host_delay["jobs.hku.hk"] == 15


def test_cambridge_studentships_list():
    entry = next(e for e in ats.LISTS if e[0] == "University of Cambridge")
    listing = ('<a href="/jobs/phd-studentship-comparative-innate-immune-sensing-of-zoonotic-viruses-pk51376">PhD Studentship: '
               'Comparative innate immune sensing of zoonotic viruses</a><a href="/jobs/term/studentships">Studentships</a>'
               '<a href="/jobs/how-to-apply">How to apply</a>')
    saved = ats.LISTS[:]
    ats.LISTS[:] = [entry]
    try:
        out = ats.ls_urls(_Fetch(listing), 1)
    finally:
        ats.LISTS[:] = saved
    assert out == [("cam-pk51376", "https://www.cam.ac.uk/jobs/"
                                   "phd-studentship-comparative-innate-immune-sensing-of-zoonotic-viruses-pk51376")]
    page = ("<h1>PhD Studentship: Comparative innate immune sensing of zoonotic viruses</h1><p>The studentships are available "
            "to students who qualify for UK HOME FEES ONLY.</p><p>Funding will cover the student's stipend at the current "
            "Research Council rate and Home University Fees.</p><p>Closing date: 2nd December 2026</p>")
    row, why = ats.ls_detail("cam-pk51376", out[0][1], page, TODAY)
    assert why == "收录" and row["deadline"] == "2026-12-02" and row["quote"] == "Closing date: 2nd December 2026"
    assert row["org"] == "University of Cambridge" and row["level"] == "phd" and row["cn"] == "no"


def test_aston_rss_list():
    entry = next(e for e in ats.LISTS if e[0] == "Aston University")
    feed = ("<rss><channel><title>Jobs at Aston</title>"
            "<item><title><![CDATA[Research Associate / Postdoctoral Research Associate (1847-26)]]></title>"
            "<link>https://jobs.aston.ac.uk/rss/click.aspx?ref=1847-26</link></item>"
            "<item><title><![CDATA[MRI Radiographer (1901-26)]]></title>"
            "<link>https://jobs.aston.ac.uk/rss/click.aspx?ref=1901-26</link></item></channel></rss>")
    saved = ats.LISTS[:]
    ats.LISTS[:] = [entry]
    try:
        out = ats.ls_urls(_Fetch(feed), 1)
    finally:
        ats.LISTS[:] = saved
    assert out == [("aston-1847-26", "https://jobs.aston.ac.uk/Vacancy.aspx?ref=1847-26")]
    page = ("<h1>Research Associate / Postdoctoral Research Associate</h1><p>Salary: £34,630 to £41,885 per annum</p>"
            "<p>Contract Type: Fixed Term (36 months)</p><p>Closing Date: 23.59 hours GMT on Sunday 13 December 2026</p>"
            "<p>Interview Date: Monday 25 January 2027</p><p>You will need a PhD.</p>")
    row, why = ats.ls_detail("aston-1847-26", out[0][1], page, TODAY)
    assert why == "收录" and row["deadline"] == "2026-12-13"
    assert row["quote"] == "Closing Date: 23.59 hours GMT on Sunday 13 December 2026"
    assert row["org"] == "Aston University" and row["level"] == "postdoc"


def test_deadline_gap_allows_clock_time():
    assert ats.deadline("Closing date 15:00 on 5 January 2027", "", "DMY")[0] == "2027-01-05"
    assert ats.deadline("Deadline 12.10.2026 x", "", "DMY")[0] == "2026-10-12"


def test_bath_rss_list_and_negated_sponsorship():
    entry = next(e for e in ats.LISTS if e[0] == "University of Bath")
    feed = ("<rss><channel><item><title><![CDATA[Research Associate in Statistics (SS14110)]]></title>"
            "<link>https://www.bath.ac.uk/jobs/rss/click.aspx?ref=SS14110</link>"
            "<description><![CDATA[Applications are invited for a postdoctoral research associate.]]></description></item>"
            "<item><title><![CDATA[Team Supervisor (KD14094)]]></title>"
            "<link>https://www.bath.ac.uk/jobs/rss/click.aspx?ref=KD14094</link></item></channel></rss>")
    saved = ats.LISTS[:]
    ats.LISTS[:] = [entry]
    try:
        out = ats.ls_urls(_Fetch(feed), 1)
    finally:
        ats.LISTS[:] = saved
    assert out == [("bath-SS14110", "https://www.bath.ac.uk/jobs/Vacancy.aspx?ref=SS14110")]
    page = ("<html><head><title>\n SS14110 Research Associate in Statistics - Jobs at Bath\n</title></head><body>"
            "<p>Salary Starting from £39,560, rising to £46,970</p><p>Closing date Friday 04 December 2026</p>"
            "<p>Applications are invited for a postdoctoral research associate. Applicants should have, or be close to completing, "
            "a PhD in a strongly quantitative discipline.</p>"
            "<p>Right to Work in the UK: We do not assess immigration or right to work status until offer stage. Being invited to "
            "interview does not guarantee you are eligible for visa sponsorship.</p></body></html>")
    row, why = ats.ls_detail("bath-SS14110", out[0][1], page, TODAY)
    assert why == "收录" and row["title"] == "Research Associate in Statistics"
    assert row["deadline"] == "2026-12-04" and row["quote"] == "Closing date Friday 04 December 2026"
    assert row["level"] == "postdoc" and row["cn"] == "check"


def test_cardiff_eploy_sitemap():
    entry = next(e for e in ats.LISTS if e[0] == "Cardiff University")
    sitemap = ("<urlset><url><loc>https://cardiffuniweb.eploy.net/vacancies/1097/research-associate-in-computational-catalysis.html</loc></url>"
               "<url><loc>https://cardiffuniweb.eploy.net/vacancies/401/nursery-nurse-university-sector.html</loc></url>"
               "<url><loc>https://cardiffuniweb.eploy.net/vacancies/1173/marie-skłodowska-curie-actions-doctoral-candidate-dc14.html</loc></url></urlset>")
    saved = ats.LISTS[:]
    ats.LISTS[:] = [entry]
    try:
        out = dict(ats.ls_urls(_Fetch(sitemap), 1))
    finally:
        ats.LISTS[:] = saved
    assert out == {"cardiffuniweb-1097": "https://cardiffuniweb.eploy.net/vacancies/1097/research-associate-in-computational-catalysis.html",
                   "cardiffuniweb-1173": "https://cardiffuniweb.eploy.net/vacancies/1173/marie-skłodowska-curie-actions-doctoral-candidate-dc14.html"}
    page = ('<h1 id="ctl00_title" class="hero__title flush">Research Associate in Computational Catalysis</h1>'
            "<p>Salary Details: £41,885 - £46,970 per annum (Grade 6)</p><p>Contract Type: Fixed Term</p>"
            "<p>Applicants must hold a postgraduate degree at PhD level (or nearing completion / submission).</p>"
            "<p>Date advert posted: Friday, 20 November 2026 Closing date: Friday, 18 December 2026</p>")
    row, why = ats.ls_detail("cardiffuniweb-1097", out["cardiffuniweb-1097"], page, TODAY)
    assert why == "收录" and row["deadline"] == "2026-12-18"
    assert row["org"] == "Cardiff University" and row["level"] == "postdoc"
    assert row["title"] == "Research Associate in Computational Catalysis"


def test_workday_asks_each_throttled_node_once():
    import requests

    class F429:
        calls = 0

        def get(self, url):
            F429.calls += 1
            resp = requests.Response()
            resp.status_code = 429
            raise requests.HTTPError("429 Client Error: Too Many Requests", response=resp)

    nodes = len({__import__('re').search(r'(wd\d+)\.myworkday', u).group(1) for _, u, _ in ats.WORKDAY})
    # 每个节点第一次 429 后就不再请求它上面的其他学校；但其他节点照常问（不因几个节点限流就整体停）
    assert ats.wd_urls(F429(), 1) == [] and F429.calls == nodes


def test_workday_skips_single_blocked_school():
    # 11-30：只有 Aalto 一所 429（Cloudflare），其余学校正常——不能因为一所被拦就整天采 0 条
    import requests
    first = ats.WORKDAY[0][1]  # Aalto，wd3
    same = ats.WORKDAY[1][1]  # NTU，也在 wd3：跳过，不再请求
    other = ats.WORKDAY[2][1]  # NUS，wd1
    loc = other.rsplit("/", 1)[0] + "/job/Singapore/Research-Fellow_R0001"

    asked = []

    class F:
        def get(self, url):
            asked.append(url)
            if url == first:
                resp = requests.Response()
                resp.status_code = 429
                raise requests.HTTPError("429", response=resp)

            class R:
                text = f"<url><loc>{loc}</loc></url>" if url == other else "<urlset></urlset>"
            return R()

    got = ats.wd_urls(F(), 1)
    assert [j for j, _ in got] == ["nus-R0001"] and same not in asked


def test_workday_slows_down_per_host():
    class F:
        host_delay = {}

        def get(self, url):
            class R:
                text = "<urlset></urlset>"
            return R()

    f = F()
    ats.wd_urls(f, 1)
    host = ats.WORKDAY[0][1].split("/")[2]
    assert f.host_delay[host] == ats.WD_DELAY


def test_deadline_helsinki_basel_phrasings_2026_12():
    # 赫尔辛基英文正文与芬兰语字段、巴塞尔德语“Bewerbung … bis zum”，12-10 SuccessFactors 抽查时漏读
    assert ats.deadline("The deadline for applications is January the 6th of 2027. The selected") == \
        ("2027-01-06", "deadline for applications is January the 6th of 2027")
    assert ats.deadline("Avoin työpaikka Haku päättyy: 06.01.2027 (23.59 Eurooppa/Helsinki aika)")[0] == "2027-01-06"
    assert ats.deadline("Online-Bewerbung über das Bewerbungsportal der Universität Basel bis zum 8. Januar 2027 mit "
                        "folgenden Unterlagen")[0] == "2027-01-08"
    assert ats.deadline("Die Bewerbung ist bis zum Beginn des Semesters möglich. Start am 1. März 2027") == (None, "")


def test_crg_list_and_detail():
    entry = next(e for e in ats.LISTS if e[0] == "Centre for Genomic Regulation (CRG)")
    base = "https://recruitment.crg.eu/content/jobs/position/"
    listing = (f'<ul><li><a href="{base}postdoc-%E2%80%93-decoding-genetics-young-onset-diabetes" target="_blank">'
               "Postdoc – Decoding the genetics of young-onset diabetes</a></li>"
               f'<li><a href="{base}postdoctoral-researcher-advanced-microscopy-and-subcellular-proteomics">Postdoctoral Researcher '
               "in Advanced Microscopy and Subcellular Proteomics</a></li>"
               f'<li><a href="{base}grants-manager-officer">Grants Manager Officer</a></li></ul>')
    saved = ats.LISTS[:]
    ats.LISTS[:] = [entry]
    try:
        out = ats.ls_urls(_Fetch(listing), 1)
    finally:
        ats.LISTS[:] = saved
    assert out == [("crg-decoding-genetics-young-onset-diabetes", base + "postdoc-%E2%80%93-decoding-genetics-young-onset-diabetes"),
                   ("crg-postdoctoral-researcher-advanced-microscopy-and-subcellular-proteomics",
                    base + "postdoctoral-researcher-advanced-microscopy-and-subcellular-proteomics")]
    page = ("<h1>Postdoc – Decoding the genetics of young-onset diabetes</h1><p>You have a PhD in statistical genetics.</p>"
            "<p>The Offer – Working Conditions · Contract duration : Technical and scientific activities contract linked to the "
            "project (estimated 24 months) · Estimated annual gross salary: Salary is commensurate with qualifications and "
            "consistent with our pay scales</p><p>Deadline : Please submit your application by 15/01/2027 Suggestions:</p>")
    row, why = ats.ls_detail(out[0][0], out[0][1], page, TODAY)
    assert why == "收录" and row["deadline"] == "2027-01-15" and row["level"] == "postdoc"
    assert row["quote"] == "Deadline : Please submit your application by 15/01/2027"
    assert row["org"] == "Centre for Genomic Regulation (CRG)" and row["country"] == "ES"
    assert ats.ls_detail(out[0][0], out[0][1], page.replace("15/01/2027", "15/12/2026"), "2026-12-30")[1] == "已截止"


def test_cnic_list_and_spanish_contract():
    entry = next(e for e in ats.LISTS if e[0].startswith("Centro Nacional de Investigaciones Cardiovasculares"))
    listing = ('<table><tr><td><a href="/es/convocatoria/investigadora-predoctoral-para-programa-nuevos-mecanismos-aterosclerosis">'
               "Investigador/a Predoctoral para el Programa de Nuevos mecanismos de aterosclerosis</a></td></tr>"
               '<tr><td><a href="/es/convocatoria/tecnicoa-contabilidad-junior">Técnico/a de Contabilidad junior</a></td></tr></table>')
    saved = ats.LISTS[:]
    ats.LISTS[:] = [entry]
    try:
        out = ats.ls_urls(_Fetch(listing), 1)
    finally:
        ats.LISTS[:] = saved
    assert out == [("cnic-investigadora-predoctoral-para-programa-nuevos-mecanismos-aterosclerosis",
                    "https://www.cnic.es/es/convocatoria/investigadora-predoctoral-para-programa-nuevos-mecanismos-aterosclerosis")]
    page = ("<h1>Investigador/a Predoctoral para el Programa de Nuevos mecanismos de aterosclerosis</h1>"
            "<p>Fin del plazo de presentación de solicitudes: Miércoles, 30 Diciembre, 2026</p><p>FUNCIONES : Realización de "
            "tesis doctoral.</p><p>SE OFRECE: Contrato de Investigador/a Predoctoral en formación de duración determinada, de 1 año "
            "de duración, prorrogable hasta el límite máximo de 4 años.</p>")
    row, why = ats.ls_detail(out[0][0], out[0][1], page, "2026-12-20")
    assert why == "收录" and row["level"] == "phd" and row["deadline"] == "2026-12-30" and row["country"] == "ES"
    assert ats.ls_detail(out[0][0], out[0][1], page, "2027-01-01")[1] == "已截止"
    assert ats.ls_detail(out[0][0], out[0][1], page.replace("de duración determinada", ""), "2026-12-20")[1] == "未写资助"
