# 信源可访问性报告

更新于 2026-12-20 08:04 UTC，由 `scripts/access_report.py` 实际访问生成：从两个网络位置各访问一次（我们的服务器，以及 GitHub Actions，2026-12-20 07:01 UTC），任一处能打开即算能打开。

## 招聘平台：能否被程序接入

我们只用平台允许的方式读取（遵守 robots.txt 与访问频率要求），不绕过拦截。

| 平台 | 状态 | 接入方式 | 当前收录岗位 | robots.txt | 访问（本服务器 / Actions） | 说明 |
|---|---|---|---:|---|---|---|
| [jobs.ac.uk](https://www.jobs.ac.uk/) | ✅ 已接入 | 搜索列表 + 岗位页 | 722 | 允许 | HTTP 200 / HTTP 200 | — |
| [Nature Careers](https://www.nature.com/naturecareers/) | ✅ 已接入 | 站点地图 + 岗位页 | 292 | 允许 | HTTP 200 / HTTP 200 | — |
| [Varbi（瑞典高校）](https://lu.varbi.com/en/) | ✅ 已接入 | 各校列表页 + 岗位页 | 286 | 允许 | HTTP 200 / HTTP 200 | — |
| [AcademicTransfer（荷兰）](https://www.academictransfer.com/en/) | ✅ 已接入 | 站点地图 + 岗位页 | 271 | 允许，要求每 10 秒一次 | HTTP 200 / HTTP 200 | — |
| [学校自建招聘页（理大、剑桥、ANU、哥本哈根、RWTH、TUM、苏黎世大学等）](https://employment.ku.dk/all-vacancies/) | ✅ 已接入 | 各校列表页 / 站点地图 + 岗位页 | 227 | 无 robots.txt（HTTP 404） | HTTP 200 / HTTP 200 | — |
| [INSPIRE-HEP Jobs](https://inspirehep.net/jobs) | ✅ 已接入 | 官方公开接口 | 220 | 允许 | HTTP 200 / HTTP 200 | — |
| [CNRS Emploi（法国国家科研中心）](https://emploi.cnrs.fr/) | ✅ 已接入 | 站点地图 + 岗位页（博士合同与研究员 CDD） | 207 | 允许 | HTTP 200 / HTTP 200 | — |
| [Jobbnorge（挪威）](https://www.jobbnorge.no/) | ✅ 已接入 | 官方公开接口 | 182 | 无 robots.txt（HTTP 404） | HTTP 200 / HTTP 200 | — |
| [德国联邦劳动局职位搜索（Jobsuche）](https://jobsuche.api.bund.dev/) | ✅ 已接入 | 劳动局自己的搜索接口（文档公开的通用 clientId，无需申请密钥） | 156 | 无 robots.txt（HTTP 403） | HTTP 200 / HTTP 200 | 旧版 /pc/v4/jobs 已返回 403，改用文档里的 /pc/v6/jobs；截止日期从岗位描述原文取，取不到不收 |
| [THE Unijobs](https://www.timeshighereducation.com/unijobs/) | ✅ 已接入 | — | 141 | 允许 | HTTP 200 / HTTP 200 | 2026-12-17 起整站（包括 robots.txt 与 RSS）改成要运行 JavaScript 的人机验证页，按规则不绕过；原先经它收到最多的学校改读学校自己的招聘页（已接马萨里克大学） |
| [FindAPhD](https://www.findaphd.com/) | ✅ 已接入 | 站点地图 + 岗位页（在 GitHub Actions 上采集） | 122 | 无 robots.txt（HTTP 403） | HTTP 403 / HTTP 403 | 本报告所在服务器被拦截（403），采集改在 GitHub Actions 上运行 |
| [SAP SuccessFactors（大学招聘系统：EPFL、TU Delft、维也纳、赫尔辛基、根特等）](https://careers.epfl.ch/) | ✅ 已接入 | 各校站点地图 + 岗位页 | 121 | 允许 | HTTP 200 / HTTP 200 | — |
| [Academic Jobs Online](https://academicjobsonline.org/ajo/jobs) | ✅ 已接入 | RSS + 岗位页（每 5 秒一次） | 116 | 允许，要求每 5 秒一次 | HTTP 200 / HTTP 200 | — |
| [Oracle Recruiting（大学招聘系统：DTU、南丹麦大学）](https://efzu.fa.em2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/requisitions) | ✅ 已接入 | 候选人站点的公开接口 | 102 | 无 robots.txt（HTTP 404） | HTTP 200 / HTTP 200 | — |
| [MathJobs（美国数学会）](https://www.mathjobs.org/jobs) | ✅ 已接入 | RSS + 岗位页（每 5 秒一次） | 69 | robots.txt 取不到（ConnectionError） | HTTP 200 / HTTP 200 | — |
| [Science Careers](https://jobs.sciencecareers.org/) | ✅ 已接入 | 站点地图 + 岗位页 | 68 | 允许 | HTTP 200 / HTTP 200 | — |
| [FAPESP Oportunidades（巴西圣保罗州研究基金会）](https://oportunidades.fapesp.br/) | ✅ 已接入 | 列表页 + 公告页（博士 / 博后奖学金） | 65 | 无 robots.txt（HTTP 404） | HTTP 200 / HTTP 200 | — |
| [TAMU 自然资源招聘板（生态/林学）](https://jobs.rwfm.tamu.edu/) | ✅ 已接入 | 列表页 + 岗位页 | 58 | 无 robots.txt（HTTP 404） | HTTP 200 / HTTP 200 | — |
| [ReachMee（大学招聘系统：Chalmers）](https://www.chalmers.se/en/about-chalmers/work-with-us/vacancies/) | ✅ 已接入 | 外部招聘站列表页 + 岗位页 | 53 | 无 robots.txt（HTTP 404） | HTTP 200 / HTTP 200 | — |
| [EGU Jobs（欧洲地球科学联合会）](https://www.egu.eu/jobs/) | ✅ 已接入 | 列表页 + 岗位页（结构化截止字段） | 53 | 允许 | HTTP 200 / HTTP 200 | — |
| [Workday（大学招聘系统：Aalto、NTU、悉尼、墨尔本、UQ、UBC 等）](https://aalto.wd3.myworkdayjobs.com/aalto) | ✅ 已接入 | 各校站点地图 + 公开岗位接口 | 51 | 无 robots.txt（HTTP 429） | HTTP 200 / HTTP 429 | — |
| [EconJobMarket（经济学）](https://econjobmarket.org/) | ✅ 已接入 | 列表页 + 岗位页（只收博后） | 50 | 允许 | HTTP 200 / HTTP 200 | — |
| [DAAD PhDGermany](https://www.daad.de/en/studying-in-germany/phd-studies-research/phd-germany/) | ✅ 已接入 | 列表页 + 岗位页（链接需带 phd-id） | 49 | 无 robots.txt（HTTP 503） | HTTP 503 / HTTP 503 | — |
| [Inria Jobs](https://jobs.inria.fr/public/classic/en/offres) | ✅ 已接入 | 列表页 + 岗位页 | 45 | 允许 | HTTP 200 / HTTP 200 | — |
| [KU Leuven 招聘站（比利时）](https://www.kuleuven.be/personeel/jobsite/jobs/phd) | ✅ 已接入 | 学校搜索组件的公开列表 + 岗位页 | 39 | robots.txt 取不到（ConnectionError） | ConnectionError / HTTP 200 | — |
| [FENS Job Market（神经科学）](https://www.fens.org/careers/job-market) | ✅ 已接入 | 列表页 + 岗位页 | 38 | 允许 | HTTP 200 / HTTP 200 | — |
| [ETH Zurich Jobs](https://jobs.ethz.ch/) | ✅ 已接入 | 列表页 + 岗位页 | 36 | 允许 | HTTP 200 / HTTP 200 | — |
| [H-Net Job Guide（人文社科）](https://networks.h-net.org/jobs) | ✅ 已接入 | 列表页 + 岗位页（每 5 秒一次） | 31 | 允许，要求每 5 秒一次 | HTTP 404 / HTTP 404 | — |
| [Aarhus University（丹麦）](https://international.au.dk/about/profile/vacant-positions/) | ✅ 已接入 | 列表页内嵌数据 + 岗位页 | 31 | 无 robots.txt（HTTP 404） | HTTP 200 / HTTP 200 | — |
| [Masaryk University 招聘页（捷克）](https://www.muni.cz/en/about-us/careers/find-the-right-job-for-you) | ✅ 已接入 | 列表页 + 岗位页（THE Unijobs 被拦后改读原始出处） | 18 | 允许 | HTTP 200 / HTTP 200 | — |
| [Physics Today Jobs](https://jobs.physicstoday.org/) | ✅ 已接入 | 站点地图 + 岗位页 | 15 | 允许 | HTTP 200 / HTTP 200 | — |
| [马普学会（Max Planck）](https://www.mpg.de/stellenboerse) | ✅ 已接入 | RSS + 岗位页 | 15 | 允许 | HTTP 200 / HTTP 200 | — |
| [LINGUIST List（语言学）](https://linguistlist.org/) | ✅ 已接入 | RSS + 公告页 | 15 | 允许 | HTTP 200 / HTTP 200 | — |
| [PSI（瑞士保罗谢勒研究所）](https://www.psi.ch/en/hr/job-opportunities) | ✅ 已接入 | 列表页 + 岗位页 | 8 | 允许 | HTTP 200 / HTTP 200 | — |
| [INFN（意大利国家核物理研究院）](https://jobs.dsi.infn.it/) | ✅ 已接入 | 列表页 + 公告页（博后合同） | 8 | 无 robots.txt（HTTP 404） | HTTP 200 / HTTP 200 | — |
| [Institut Pasteur](https://research.pasteur.fr/en/jobs/) | ✅ 已接入 | 列表页 + 岗位页 | 8 | 允许 | HTTP 200 / HTTP 200 | — |
| [ELLIS Jobs（欧洲 AI 研究网络）](https://ellis.eu/research/jobs) | ✅ 已接入 | 列表页 + 岗位页 | 7 | 允许 | HTTP 200 / HTTP 200 | — |
| [PageUp（大学招聘系统：港大、La Trobe）](https://jobs.hku.hk/en/listing/) | ✅ 已接入 | 列表页 + 岗位页（每 4 秒一次） | 5 | 允许，要求每 5 秒一次 | HTTP 200 / HTTP 200 | 列表页能读，但岗位页对程序访问一律弹 AWS WAF 人机验证（HTTP 202）；不绕过，遇到就停 |
| [Universität Innsbruck 招聘门户](https://lfuonline.uibk.ac.at/public/karriereportal.home?rubrik_in=PSP) | ✅ 已接入 | 列表页 + 岗位页 | 5 | 允许 | HTTP 200 / HTTP 200 | — |
| [IBS（韩国基础科学研究院）](https://www.ibs.re.kr/prog/recruit/eng/sub04_01/list.do) | ✅ 已接入 | 列表页 + 岗位页（不下载附件，robots.txt 禁止） | 2 | 允许 | HTTP 200 / HTTP 200 | — |
| [ESO（欧洲南方天文台）](https://recruitment.eso.org/) | ✅ 已接入 | 列表页 + 岗位页 | 1 | 允许 | HTTP 200 / HTTP 200 | — |
| [EURAXESS](https://euraxess.ec.europa.eu/jobs/search) | ⏸ 未接入 | — | — | 允许 | HTTP 200 / HTTP 200 | robots.txt 禁止程序读取岗位页（Disallow: /jobs/*）；已起草数据合作申请 |
| [academics.de（德国）](https://www.academics.de/) | ⏸ 未接入 | — | — | 允许 | HTTP 200 / HTTP 200 | robots.txt 写明自动采集需书面许可；已起草数据合作申请 |
| [FindAPostdoc](https://www.findapostdoc.com/) | ⏸ 未接入 | — | — | 允许 | HTTP 200 / HTTP 200 | 所有程序访问返回 403 |
| [Academic Positions](https://academicpositions.com/) | ⛔ 不允许 | — | — | 允许 | HTTP 403 / HTTP 403 | 所有程序访问返回 403 |
| [ADUM（法国博士论文岗位）](https://adum.fr/) | ⛔ 不允许 | — | — | 禁止 | HTTP 200 / HTTP 200 | robots.txt 对所有程序 Disallow: / |
| [JREC-IN Portal（日本）](https://jrecin.jst.go.jp/) | ⏸ 未接入 | — | — | 允许 | HTTP 200 / HTTP 200 | robots.txt 允许，但使用条款第 3 条规定转载岗位信息需事先向 JST 申请许可；未申请前不收 |
| [PhilJobs（哲学）](https://philjobs.org/) | ⏸ 未接入 | — | — | 允许 | HTTP 200 / HTTP 200 | 使用条款禁止把内容录入数据库（个人使用除外） |
| [AEA JOE（经济学）](https://www.aeaweb.org/joe/) | ⏸ 未接入 | — | — | 允许 | HTTP 200 / HTTP 200 | 页面写明未经美国经济学会书面许可不得抓取 |
| [APS Careers（物理）](https://jobs.aps.org/) | ⛔ 不允许 | — | — | 禁止 | HTTP 200 / HTTP 200 | robots.txt 对所有程序 Disallow: / |
| [HiBrain（韩国）](https://www.hibrain.net/) | ⛔ 不允许 | — | — | 禁止 | HTTP 200 / HTTP 403 | robots.txt 对所有程序 Disallow: / |
| [Chronicle Jobs（美国）](https://jobs.chronicle.com/) | ⏸ 未接入 | — | — | 允许 | HTTP 200 / HTTP 200 | 允许访问，但抽查 40 个岗位页都不写截止日期 |
| [Inside Higher Ed Careers](https://careers.insidehighered.com/) | ⏸ 未接入 | — | — | 允许 | HTTP 200 / HTTP 200 | 允许访问，但岗位页只有广告下架日期，没有申请截止日期 |

## 核对过的高质量信源：能否打开

对 3966 条逐页核对过官网的信源实际访问一次：✅ 能打开 3698（93%）· ⚠️ 服务器拦截脚本或需登录 174 · ❌ 失效 94。

“拦截”多数是网站拒绝脚本访问（403、Cloudflare 验证、限制境外访问），用浏览器通常能正常打开；“失效”是 404/410 或域名解析失败，已排进核实队列优先处理。

### ❌ 失效（94）

<details><summary>展开清单</summary>

| 信源 | 结果 |
|---|---|
| [ABG（Association Bernard Gregory）](https://www.abg.asso.fr/en/candidatOffres) | HTTP 404 |
| [AD[A]PT AHRC Doctoral Focal Awards（牛津布鲁克斯大学，2027 年 10 月入学）](https://www.brookes.ac.uk/courses/research/ad-a-pt-studentships-ahrc-funded-doctoral-focal) | HTTP 404 |
| [Alberta Innovates 研究生奖学金（AI-GSS）](https://albertainnovates.ca/wp-content/uploads/2023/05/AI-GSS-PROGRAM-GUIDE_2025-2026-Oct-23-2024-FINAL.pdf) | HTTP 404 |
| [Alliance Paris Lumières 博士后合同（2027 批次）](https://www.univ-paris8.fr/Contrats-Post-doctoraux-2026-Paris-Lumieres-Alliance) | HTTP 404 |
| [CISPA 亥姆霍兹信息安全中心招聘门户（博士与博后岗位列表）](https://jobs.cispa.saarland/jobs/detail/phd-students-1) | HTTP 404 |
| [CISPA 博士后岗位（通用页）](https://jobs.cispa.saarland/jobs/detail/3) | HTTP 404 |
| [CITA 理论天体物理博后（多伦多大学，2027 入职）](https://www.cita.utoronto.ca/opportunities/post-docs/) | HTTP 404 |
| [CoBeNe 定期统一招生（pooled calls）](https://vds-cobene.univie.ac.at/how-to-apply/cobene-pooled-calls) | HTTP 404 |
| [ETH AI Center Doctoral Fellowships](https://cyber-valley.de/de/jobs/eth-ai-center-doctoral-fellowships) | HTTP 404 |
| [ETH Zürich 物理系 D-PHYS 博士/博后岗位入口页](https://www.phys.ethz.ch/the-department/about-us/jobs.html) | HTTP 404 |
| [Edinburgh Neuroscience 职位页](https://edinburghneuroscience.ed.ac.uk/opportunities/jobs) | HTTP 404 |
| [FWF Hertha Firnberg 女性博士后职业项目（奥地利）](https://projektservice-mathematik.univie.ac.at/news/news/call-fwf-hertha-firnberg-programme/) | HTTP 404 |
| [Fondazione Telethon 全球科学人才征集](https://www.fondazionetelethon.it/en/what-we-do/research/research-calls/global-call-for-scientific-talent-at-the-fondazione-telethon-institutes/) | HTTP 404 |
| [HITEC 亥姆霍兹能源与气候博士培训项目（Jülich）](https://www.hitec-graduate-school.de/call2025) | HTTP 404 |
| [Helmholtz Munich 计算健康中心博后项目](https://www.helmholtz-munich.de/en/chc-postdoc) | HTTP 404 |
| [IMPRS 量子科学与技术（慕尼黑）博士招生](https://www.quantum-munich.de/304819/research-positions) | HTTP 404 |
| [IMPRS-QD 海德堡量子动力学与凝聚态国际研究生院（申请页）](https://www.mpi-hd.mpg.de/imprs-qd/appladmiss1.html?&L=458) | HTTP 404 |
| [IST Austria 全额资助博士项目（OeAD 公告）](https://oead.at/en/news/article/2025/12/new-fully-funded-phd-positions-at-ista) | HTTP 404 |
| [ISTA 全额资助博士岗（奥地利留学门户）](https://studyinaustria.at/en/news/article/2025/12/new-fully-funded-phd-positions-at-ista) | HTTP 404 |
| [KAIST Sangsik Kim 课题组招生（博后/博士/硕士）](https://kimgroup.kaist.ac.kr/?p=26) | HTTP 404 |
| [KAIST 机器学习与视觉实验室（MLV）招聘页](https://mlv.kaist.ac.kr/openings) | HTTP 404 |
| [KCL EPSRC 成像博士培训中心（Imaging CDT）博士](https://www.kcl.ac.uk/study/postgraduate-research/areas/imaging-cdt) | HTTP 404 |
| [LSTM 与兰开斯特大学 MRC iCASE DTP（全球健康转化研究）](https://lstmed.ac.uk/study/research-degrees/mrc-case-dtp/) | HTTP 404 |
| [MIT EECS 研究生录取信（国际生资助说明）](https://www.eecs.mit.edu/graduate-admissions-information-letter) | HTTP 404 |
| [Manjana Milkoreit · OsloMet · CAMELOT（ERC CoG）长期气候治理博士岗](https://www.oslomet.no/en/work/job-openings/phd-position-in-long-term-climate-governance) | HTTP 404 |
| [Novo Nordisk Foundation 海外研究博后（Bioscience and Basic Biomedicine）](https://novonordiskfonden.dk/app/uploads/Postdoc-Fellowships-for-Research-Abroad-2026-Guidelines-Bioscience-and-Basic-Biomedicine.pdf) | HTTP 404 |
| [ONERA 法国航空航天研究院博士合同](https://w3.onera.fr/formationparlarecherche/node/4) | HTTP 404 |
| [OeAD 奥地利奖学金项目汇总](https://oead.at/en/news/article/2025/11/oead-scholarship-programmes-and-further-grants-to-austria-for-2026-2027) | HTTP 404 |
| [OsloMet 教育学与教师教育（LUI）博士招生](https://www.oslomet.no/en/study/lui/educational-sciences-teacher-education-phd) | HTTP 404 |
| [OsloMet 职位公告页](https://oslomet.no/en/work/job-openings) | HTTP 404 |
| [POSTECH 国际研究生招生指南（2026）](https://adm-g.postech.ac.kr/ENG/wp-content/uploads/2026/02/20260209111830_8CIIErRQu2.pdf) | HTTP 404 |
| [POSTECH 国际研究生资助政策](https://adm-g.postech.ac.kr/ENG/graduate-info/support-policy/) | HTTP 404 |
| [PSL / Institut Curie 免疫学博士后岗位（2026）](https://recrutement.psl.eu/en/node/9995) | HTTP 404 |
| [Queen's University Belfast / CSC 博士奖学金（2026 版）](https://www.qub.ac.uk/Study/international-students/international-scholarships/china/queens-university-china-scholarship-council-phd-scholarships-2026/) | HTTP 404 |
| [RIKEN AIP 博士后（26-548，可解释 AI 团队）](https://www.riken.jp/en/careers/researchers/20260609_2/index.html) | HTTP 404 |
| [RMIT Data61 博士奖学金](https://www.rmit.edu.au/students/careers-opportunities/scholarships/research/phd-data61) | HTTP 404 |
| [Strathclyde Diamond Jubilee 博士奖学金（人文与社会科学学院，国际生）](https://www.strath.ac.uk/studywithus/scholarships/diamondjubileeresearchscholarshipinternationalfacultyofhumanitiessocialsciences/) | HTTP 404 |
| [Swinburne 博士研究津贴奖学金](https://www.swinburne.edu.au/study/options/scholarships/510/swinburne-research-stipend-scholarships/) | HTTP 404 |
| [UKRI 博士 studentship 申请指南（含 MRC DTP）](https://www.ukri.org/what-we-do/developing-people-and-skills/find-studentships-and-doctoral-training/get-a-studentship-to-fund-your-doctorate/) | HTTP 404 |
| [UTS 国际研究训练计划奖学金（IRTP）](https://www.uts.edu.au/for-students/admissions-entry/scholarships/scholarships-search/international-research-training-program-scholarship-irtp) | HTTP 404 |
| [Umeå 大学产业博士学校资助入口](https://www.umu.se/en/research/research-with-us/research-schools/industrial-doctoral-school-for-research-and-innovation/call-for-applications) | HTTP 404 |
| [WUR 博士岗位：沿海泥炭地景观形成与洪水模拟（Re-Flex Zeeland）](https://www.wur.nl/en/vacancy/phd-position-modelling-formation-and-flooding-coastal-peat-landscapes) | HTTP 404 |
| [东京大学 MEXT 一般选拔指南（2027 年 10 月入学）](https://www.i.u-tokyo.ac.jp/edu/MEXT_General_Guidelines_E_Oct2027.pdf) | HTTP 404 |
| [丹麦 DFF 国际博士后资助](https://dff.dk/en/apply-for-funding/see-what-you-can-apply-for/current-funding-opportunities/instruments/2026/november/dff-international-postdoctoral-grant-e26/) | HTTP 404 |
| [伦敦 NERC 博士培训伙伴（London NERC DTP）](https://www.brunel.ac.uk/research/research-degrees/phd-studentships/the-london-nerc-doctoral-training-partnership) | HTTP 404 |
| [佛罗里达大西洋大学数学系博士助教](https://www.math.fau.edu/ta.php) | HTTP 404 |
| [剑桥 Kavli 宇宙学研究所研究员（Kavli Institute Fellowship）](https://www.kicc.cam.ac.uk/jobs/kavli-institute-fellowship) | HTTP 404 |
| [加州理工地震实验室主任博士后学者](https://www.gps.caltech.edu/about/positions-available/postdoctoral-positions/seismological-laboratory-directors-postdoctoral-scholar) | HTTP 404 |
| [北爱尔兰 DfE 博士奖学金（女王大学贝尔法斯特分校）](https://www.qub.ac.uk/Study/AHSS/phd/dfe/) | HTTP 404 |
| [卑尔根大学空缺岗位总页（指向 Jobbnorge）](https://www.uib.no/positions) | HTTP 404 |
| [南挪威大学（USN）CELECT 中心职位公告](https://www.usn.no/celect/stillingsutlysninger) | HTTP 404 |
| [哥德堡大学全校职位页（博士岗）](https://gu.se/en/work-at-the-university-of-gothenburg/vacancies) | HTTP 404 |
| [图宾根大学机器学习卓越集群岗位页](https://uni-tuebingen.de/en/research/core-research/cluster-of-excellence-machine-learning/home/open-positions/) | HTTP 404 |
| [圣安德鲁斯大学 EPSRC 博士奖学金](https://www.st-andrews.ac.uk/study/scholarships/scholarships-catalogue/postgraduate-scholarships/engineering-and-physical-sciences-research-council-studentship-funding/) | HTTP 404 |
| [多伦多大学 Dalla Lana 公共卫生学院博士资助政策](https://dlsph.utoronto.ca/academic-policies/phd-funding-policy-for-phs-students-2025-26) | HTTP 404 |
| [奥斯陆城市大学职位页](https://www.oslomet.no/no/om/ledige-stillinger) | HTTP 404 |
| [奥本大学化学工程博士（助研/助教资助）](https://eng.auburn.edu/chen/academics/graduate/graduate-faq) | HTTP 404 |
| [奥胡斯大学文学院 4+4 博士奖学金公开征集（含人类学）](https://phd.arts.au.dk/applicants/open-and-specific-calls/deadline/phd-open-call-e2026-uk) | HTTP 404 |
| [巴塞尔历史研究生院（BGSH）Starter Scholarship（2027 年 4 月开始）](https://jobs.unibas.ch/offene-stellen/starter-scholarships-of-the-basel-graduate-school-of-history/43646da9-a53a-4dba-86dc-b823a312cefb) | HTTP 404 |
| [布里斯托大学 CSC 联合奖学金（化学学院）](https://www.bristol.ac.uk/chemistry/postgraduate/pg-vacancies/phd-scholarships-and-overseas-applicants/china-scholarship-council-phd-scholarships/) | HTTP 404 |
| [延世大学 Yonsei Frontier Lab 博士后研究员（非韩国籍）](https://yfl.yonsei.ac.kr/yfl/programs/programs02.do) | HTTP 404 |
| [成均馆大学研究生国际生奖学金](https://admission-global.skku.edu/eng/grad/scholarship_grad.html) | HTTP 404 |
| [拉瓦尔大学 Goodman 药物研发博士奖学金](https://pha.ulaval.ca/en/research/translate-to-english-bourses-detudes-doctorales-goodman) | HTTP 404 |
| [斯威本科技大学研究生研究奖（SUPRA）](https://www.swinburne.edu.au/study/options/scholarships/221/swinburne-university-postgraduate-research-award/) | HTTP 404 |
| [斯洛伐克教育部双边奖学金（含中国名额）](https://www.minedu.sk/data/att/b40/34776.b2a337.pdf) | HTTP 404 |
| [普渡大学 Daniels 商学院博士资助](https://www.business.purdue.edu/phd/funding.php) | HTTP 404 |
| [曼彻斯特大学社会人类学博士](https://www.manchester.ac.uk/study/postgraduate-research/programmes/list/03205/phd-social-anthropology/programme-details/SOAN70652) | HTTP 404 |
| [曼海姆商学院运营管理全奖博士项目](https://www.bwl.uni-mannheim.de/news/fully-funded-phd-program-in-operations-management/) | HTTP 404 |
| [曼海姆大学 商业分析与运筹学 博士助研岗位](https://www.bwl.uni-mannheim.de/en/details/job-offer-research-and-teaching-assistant-phd-position-f-m-d-business-analytics-and-operations-research-2/) | HTTP 404 |
| [柏林自由大学（FU Berlin）CSC 博士合作项目 2026 岗位说明](https://www.fu-berlin.de/en/sites/china/foerdermoeglichkeiten/fuer_chinesen/csc-phd-program/PhD-positions-2026/diverse_own-research-proposal.pdf) | HTTP 404 |
| [格勒诺布尔阿尔卑斯大学 EDSTEP 博士经费类型说明（合同博士 / CIFRE）](https://edstep.univ-grenoble-alpes.fr/apply/financing-your-phd/) | HTTP 404 |
| [格罗宁根大学 NWO「人文学博士」项目（2026 轮）](https://www.rug.nl/research/icog/news/2025/2710-phd-in-the-humanities-nwo-2026) | HTTP 404 |
| [波鸿鲁尔大学 发展心理学博士研究助理（早期儿童情景记忆项目）](https://www.arbeitsagentur.de/jobsuche/jobdetail/10001-1003809215-S) | HTTP 410 |
| [港中大日本研究系 MPhil–PhD](https://www.jas.cuhk.edu.hk/programmes/mphil-phd-in-japanese-studies/) | HTTP 404 |
| [爱丁堡神经科学中心职位与博士机会汇总](https://edinburghneuroscience.ed.ac.uk/opportunities/jobs-internships-phds) | HTTP 404 |
| [牛津 OCIAM 研究人员公告列表](https://lists.maths.ox.ac.uk/mailman/listinfo/ociam-research-staff-announce) | HTTP 404 |
| [牛津大学经济系研究生资助](https://www.economics.ox.ac.uk/node/2201102) | HTTP 404 |
| [牛津工程科学系 Control and Engineering Biology 博士奖学金（2027 入学）](https://eng.ox.ac.uk/study/research-studentships/research-studentship-in-control-and-engineering-biology) | HTTP 404 |
| [牛津布鲁克斯大学研究生资助页](https://www.brookes.ac.uk/students/research-degrees-team/prospective-students/funding) | HTTP 404 |
| [牛津数学研究所 PDRA 岗位公告列表（pdra-announce）](https://lists.maths.ox.ac.uk/mailman/listinfo/pdra-announce) | HTTP 404 |
| [牛津数论博士/博后/初级研究员汇总公告列表](https://lists.maths.ox.ac.uk/mailman/listinfo/number-theory-junior-announce) | HTTP 404 |
| [牛津随机分析组博后公告列表（sa-postdoc-announce）](https://lists.maths.ox.ac.uk/mailman/listinfo/sa-postdoc-announce) | HTTP 404 |
| [犹他大学物理系博士申请指南（资助条款）](https://physics.utah.edu/wp-content/uploads/sites/65/2024/08/AppGuideF25.pdf) | HTTP 404 |
| [理研（RIKEN）研究员/博士后公开招聘 26-372](https://www.riken.jp/en/careers/researchers/20260520_4/index.html) | HTTP 404 |
| [维也纳 CoBeNe 认知与行为神经科学博士学院 申请入口](https://vds-cobene.univie.ac.at/how-to-apply/) | HTTP 404 |
| [考陶德艺术学院博士奖学金与资助](https://courtauld.ac.uk/study/postgraduate/ph-d-funding-and-scholarships) | HTTP 404 |
| [艾克斯-马赛大学 ED659 博士资助](https://ecole-doctorale-659.univ-amu.fr/en/futur-doctorant/funding) | HTTP 404 |
| [芝加哥大学社会科学 division 博士资助说明](https://socialsciences.uchicago.edu/node/22814) | HTTP 404 |
| [芝加哥大学社会科学部博士资助（Fellowship Support）](https://socialsciences.uchicago.edu/node/23458) | HTTP 404 |
| [英国国家档案馆 · 合作博士（Collaborative Doctoral Partnerships）指南](https://www.nationalarchives.gov.uk/professional-guidance-and-services/our-research-and-academic-collaboration/research-education-and-training/collaborative-phds/guidance-notes-collaborative-doctoral-partnerships) | HTTP 410 |
| [贝尔法斯特女王大学 DfE 全额博士奖学金（媒体与广播）](https://www.qub.ac.uk/home/courses/postgraduate-research/phd-opportunities/dfe-fully-funded-phd-studentships--media-and-broadcast.html) | HTTP 404 |
| [里尔大学 ENGSYS 博士资助征集汇总（2026）](https://edengsys.univ-lille.fr/en/welcome/news/news-detail/campagnes-de-financements-de-these-2026) | HTTP 404 |
| [马普社会研究所（MPIfG）博士后项目 2027](https://career.mpifg.de/jobposting/f1a23704941b57f4027f3ade1c690267f800ee0b0) | HTTP 410 |
| [魏玛包豪斯大学艺术与设计博士](https://uni-weimar.de/en/university/research-and-art/academic-careers/doctorate/doctoral-programmes) | HTTP 404 |

</details>

### ⚠️ 拦截脚本 / 需登录（174）

<details><summary>展开清单</summary>

| 信源 | 结果 |
|---|---|
| [ANRS MIE 博士/博后研究分配（Allocations de recherche，2026 规则）](https://anrs.fr/wp-content/uploads/2026/06/reglement-allocations-de-recherche-2027-1.pdf) | ProxyError |
| [ANU Taiyang and Loong 计算生物博士奖学金（JCSMR）](https://jcsmr.anu.edu.au/study/talo-program/taiyang-and-loong-phd-scholarships) | HTTP 403 |
| [Aalto 大学 MSCA 博士网络岗：电推进太阳风帆任务设计](https://www.aalto.fi/en/open-positions/doctoral-researcher-msca-doctoral-network-position-electric-solar-wind-sail-mission-design) | HTTP 403 |
| [CEA DAM 2026 博士后岗位手册](https://www-dam.cea.fr/dam/wp-content/uploads/2026/02/Livret-postdoctorats2026-DAM.pdf) | HTTP 503 |
| [CEA DAM 2026 博士课题手册](https://www-dam.cea.fr/dam/wp-content/uploads/2025/12/livret-theses-2026-CEA-DAM.pdf) | HTTP 503 |
| [CIFRE（法国企业联合培养博士）说明](https://static.psl.eu/sites/default/files/2026-07/Webinaire%20CIFRE%20COFRA%2007.04.26.pdf) | ConnectionError |
| [CISPA CRISTAL 实验室 可信 AI 博士与博后招聘](https://career.cispa.de/jobs/cristal-lab-26-146) | HTTP 403 |
| [CMU 土木与环境工程博士费用与资助](https://www.cmu.edu/cee/admissions/apply-now/costs-funding.html) | ConnectionError |
| [CMU 工程与公共政策（EPP）博士 FAQ](https://www.cmu.edu/epp/prospective/faq/ph.d.-program-faq.html) | ConnectionError |
| [CMU 机器人研究所博士项目（含学费与生活津贴）](https://www.ri.cmu.edu/education/academic-programs/doctoral-robotics-program/how-to-apply) | ConnectionError |
| [CMU 机器学习博士项目](https://ml.cmu.edu/academics/machine-learning-phd) | ConnectionError |
| [CMU 计算机科学系（CSD）博士招生与资助](https://csd.cmu.edu/academics/doctoral/admissions) | ConnectionError |
| [CSDMS 海岸职位百科（Coastal Jobs）](https://csdms.colorado.edu/wiki/Coastal_Jobs) | ConnectionError |
| [CSIRO AI for Missions 博士奖学金（澳大利亚）](https://www.csiro.au/en/careers/Scholarships-student-opportunities/Postgraduate-programs-and-Scholarships/AI-for-Missions-PhD-Program) | HTTP 403 |
| [CSIRO Postdoctoral Fellowships（含 CERC 研究员岗位）](https://www.csiro.au/en/careers/career-opportunities/postdoctoral-fellowships) | HTTP 403 |
| [CSIRO iPhD 工业博士项目（研究机会列表）](https://www.csiro.au/en/careers/scholarships-student-opportunities/postgraduate-programs-and-scholarships/industry-phd/iphd-news/iphd-program-research-opportunities) | HTTP 403 |
| [CSIRO 工业博士（iPhD）项目机会](https://research.csiro.au/iphd-opportunities) | HTTP 403 |
| [CSIRO 研究生奖学金计划](https://www.csiro.au/en/careers/Scholarships-student-opportunities/Postgraduate-programs-and-Scholarships/Postgrads) | HTTP 403 |
| [Census Fellowship in the Reception of Antiquity（洪堡大学 / 沃伯格 / Hertziana）](https://www.biblhertz.it/3807501/Census-of-the-Reception-of-Antique-Art-and-Architecture) | SSLError |
| [DAAD AInet 国际 AI 早期职业研究者项目（Postdoc-NeT-AI）](https://www.daad.de/en/the-daad/postdocnet/details-and-application/) | HTTP 503 |
| [DAAD IFI 研究奖学金（AI 与计算机科学国际流动项目，博后线）](https://static.daad.de/media/daad_de/im-ausland-studieren-forschen-lehren/forschen-im-ausland/250605_daad_ifi_flyer_a5_engl.pdf) | HTTP 503 |
| [DAAD International Programmes 数据库（英文博士项目筛选）](https://www2.daad.de/deutschland/studienangebote/international-programmes/en/) | HTTP 503 |
| [DAAD PRIME 博士后研究项目（德国）](https://www.daad.de/en/studying-in-germany/scholarships/daad-funding-programmes/prime/faq/) | HTTP 503 |
| [DAAD PhDGermany 数据库](https://www.daad.de/en/studying-in-germany/phd-studies-research/phd-germany/) | HTTP 503 |
| [DAAD PhDGermany 项目说明页](https://www.daad.de/de/in-deutschland-studieren/promovieren-forschen/phd-germany/?phd-p=4) | HTTP 503 |
| [DAAD 奖学金数据库](https://www2.daad.de/deutschland/stipendium/datenbank/en/21148-scholarship-database/) | HTTP 503 |
| [DAAD-DLR 研究奖学金（航空航天/能源/交通）](https://www.research-in-germany.org/en/research-funding/funding-programmes/daad-dlr-research-fellowships-in-space--aeronautics--energy-and-transportation-research.html) | HTTP 503 |
| [DLR 博士研究生培训计划（DLR Graduate Program）](https://www.daad.de/en/studying-in-germany/scholarships/daad-funding-programmes/dlr/) | HTTP 503 |
| [Dartmouth Leslie Center 梅隆博士后（Mellon Postdoctoral Fellowships）](https://leslie.dartmouth.edu/postdocs/mellon-postdoctoral-fellowships) | HTTP 403 |
| [ED3C 大脑·认知·行为博士学校 博士合同（PAC 竞争分配）条款](https://ed3c.sorbonne-universite.fr/en/financements/doctoral-contract-allocation-process-su-psl-upc/terms-and-conditions-doctoral-contract) | ConnectionError |
| [ENS Paris-Saclay · CSC 博士资助通知](https://ens-paris-saclay.fr/en/node/9926) | HTTP 503 |
| [ENS Paris-Saclay 特定博士合同（CDSN）](https://ens-paris-saclay.fr/en/node/447) | HTTP 503 |
| [ENS de Lyon CSC 博士资助](https://www.ens-lyon.fr/en/node/367640) | HTTP 403 |
| [ESRC SENSS 博士奖学金（埃塞克斯大学牵头的社会科学 DTP）](https://www.essex.ac.uk/postgraduate/research/doctoral-training-partnerships/senss) | SSLError |
| [EUROfusion 工程资助（Engineering Grants）](https://euro-fusion.org/eurofusion-news/applications-open-for-the-2027-eurofusion-engineering-grants/) | SSLError |
| [EUTOPIA 联合培养（co-tutelle）博士项目总页](https://eutopia-university.eu/opportunities/eutopia-phd-co-tutelle-programme/) | HTTP 503 |
| [FWO 博士研究员奖学金（基础研究，佛兰德）](https://fwo.be/en/support-programmes/all-calls/phd/phd-fellowship-fundamental-research) | SSLError |
| [FWO 比利时初级博士后奖学金（Junior Postdoctoral）](https://fwo.be/en/support-programmes/all-calls/postdoctoral-researchers/junior-postdoctoral-fellowship/) | SSLError |
| [FWO 比利时高级博士后奖学金（Senior Postdoctoral）](https://www.fwo.be/en/fellowships-funding/postdoctoral-fellowships/senior-postdoctoral-fellowship/) | SSLError |
| [FWO（Research Foundation – Flanders）](https://www.fwo.be/en/support-programmes/phd-fellowships/) | SSLError |
| [Federation University 研究生（HDR）奖学金总页](https://federation.edu.au/research/graduate-research-school/hdr-scholarships) | HTTP 403 |
| [Ford Foundation Predoctoral Fellowship（经高校页面介绍）](https://fellowships.sfsu.edu/ford-foundation-predoctoral-fellowships) | HTTP 403 |
| [Forrest 研究基金会博士后奖学金（西澳）](https://forrestresearch.org.au/2027-forrest-fellowships-applications-now-open/) | HTTP 401 |
| [Fraunhofer 个人博士项目（Individual Doctoral Projects）](https://research-in-germany.org/en/research-funding/funding-programmes/fraunhofer-individual-doctoral-projects-at-fraunhofer-institutes.html) | HTTP 503 |
| [Fred Hutch 与华盛顿大学联合分子与细胞生物学博士项目](https://fredhutch.org/en/education-training/graduate-program.html) | SSLError |
| [Fred Hutch 博士后项目总览](https://fredhutch.org/en/education-training/postdoctoral-fellows-programs.html) | SSLError |
| [G-Evol 开放博士岗位列表（明斯特大学）](https://g-evol.uni-muenster.de/?p=14) | ConnectionError |
| [G-Research 研究生奖学金（牛津数学所）](https://www.maths.ox.ac.uk/node/70633) | HTTP 403 |
| [GSI 亥姆霍兹重离子研究中心 HGS-HIRe for FAIR 研究生院](https://gsi.de/work/wissenschaftliche_netzwerke/hgs_hire.htm) | HTTP 503 |
| [HKU 计算与数据科学学院 PhD/MPhil 招生页](https://cs.hku.hk/programmes/research-based/mphil-phd-admission) | ConnectionError |
| [HKU 计算机科学系 2027 年研究型博士申请指南](https://cs.hku.hk/programmes/research-based/how-to-apply-2027) | ConnectionError |
| [Harvard GSAS 博士资助扩展公告](https://gsas.harvard.edu/news/harvard-griffin-gsas-expands-phd-financial-support) | HTTP 403 |
| [Harvard GSAS 博士资助页](https://gsas.harvard.edu/financial-support/funding-and-aid/financial-support-phd-students) | HTTP 403 |
| [Henri Lebesgue 数学中心博士资助（雷恩、南特、布雷斯特等实验室）](https://www.lebesgue.fr/phdgrants) | ConnectionError |
| [ICERM（布朗大学）博士后项目](https://icerm.brown.edu/about/jobs) | ConnectionError |
| [IEEE VIS Open Positions 邮件列表](https://listserv.uni-tuebingen.de/pipermail/ieee_vis_open_positions/) | ConnectionError |
| [IFOM 癌症生物学博士项目（米兰）](https://ifom.eu/en/training/phd-cancer-biology.php) | SSLError |
| [IGBMC 博士课题与实习页](https://www.igbmc.fr/en/training/internships-and-thesis) | ConnectionError |
| [IGBMC（斯特拉斯堡）招聘与职位页](https://www.igbmc.fr/en/igbmc/life-at-igbmc/job-offers) | ConnectionError |
| [IMCBio 国际博士项目（斯特拉斯堡大学研究生院，IGBMC 等实验室）](https://imcbio-phdprogram.unistra.fr/) | ConnectionError |
| [IMPRS Neurosciences（哥廷根）](https://www2.daad.de/deutschland/studienangebote/international-programmes/en/detail/3601) | HTTP 503 |
| [IMPRS Quantum Dynamics and Control（德累斯顿）](https://www2.daad.de/deutschland/studienangebote/international-programmes/en/detail/5512/) | HTTP 503 |
| [IMPRS-ML 分子生命科学国际研究生院（慕尼黑）](https://www2.daad.de/deutschland/studienangebote/international-programmes/en/detail/5336) | HTTP 503 |
| [INSA Lyon × UTT CSC 全额博士项目](https://fedora.insa-lyon.fr/en/page/ut-insacsc-program) | HTTP 503 |
| [IP Paris 与 CSC 联合博士资助项目](https://www.ip-paris.fr/en/education/international/cooperation-china) | HTTP 403 |
| [IZA 劳动经济研究所招聘平台](https://jobs.iza.org/) | ProxyError |
| [Inria AVIZ 可视化与人机交互团队招聘页](https://www.aviz.fr/Research/Jobs) | SSLError |
| [Institut Curie 国际博士项目（IC-PhD，巴黎）](https://training.institut-curie.org/landing/2) | ConnectionError |
| [KEMRI-Wellcome Trust 博士奖学金（Kilifi / Nairobi，官方招聘门户）](https://jobs.kemri-wellcome.org/article/phd-studentships) | ConnectionError |
| [KSU 沙特国王大学全职博士后](https://dsrs.ksu.edu.sa/en/Postdoc) | HTTP 403 |
| [Kantor 课题组 · 卡内基梅隆大学 · 机器人 招生](https://labs.ri.cmu.edu/kantorlab/current-openings/) | ConnectionError |
| [Kavli IPMU 博士后研究员（PD 计划）](https://www.ipmu.jp/en/node/9303) | HTTP 403 |
| [Kempner Research Fellowship（哈佛 Kempner 研究所）](https://kempnerinstitute.harvard.edu/kempner-institute-research-fellowship) | HTTP 403 |
| [LBNL ALS 合作博士后奖学金（Advanced Light Source）](https://als.lbl.gov/about/career-opportunities/als-collaborative-postdoctoral-fellowship-program/) | HTTP 403 |
| [Leibniz 个人博士项目（Individual Doctoral Projects）](https://www.research-in-germany.org/en/research-funding/funding-programmes/leibniz-individual-doctoral-projects-at-leibniz-institutes.html) | HTTP 503 |
| [Los Alamos National Laboratory 博士后项目 · 资格与聘任说明](https://lanl.gov/engage/collaboration/postdoctoral-research/becoming-a-postdoc/eligibility-and-appointments) | HTTP 403（GitHub Actions 上可访问；本服务器：HTTP 404） |
| [MIT 微生物学博士](https://oge.mit.edu/programs/microbiology/) | HTTP 403 |
| [MIT 斯隆管理学院博士项目（研究生教育办公室入口）](https://oge.mit.edu/programs/mit-sloan-phd-program/) | HTTP 403 |
| [MIT 生物工程博士](https://oge.mit.edu/programs/biological-engineering-2/) | HTTP 403 |
| [MIT 研究生 Fellowship 标准月薪（AY2027，2026-27 学年）](https://gue.mit.edu/?p=8344) | HTTP 403 |
| [MRC AIM 博士培训项目（伯明翰/莱斯特/诺丁汉）](https://more.bham.ac.uk/mrc-aim/) | ConnectionError |
| [Munich Aerospace 博士奖学金（TUM 与慕尼黑联邦国防军大学）](https://www.research-in-germany.org/en/research-funding/funding-programmes/munich-aerospace-doctoral-scholarships.html) | HTTP 503 |
| [NASA Postdoctoral Program（NPP，可派驻 JPL）](https://postdocs.jpl.nasa.gov/prospective-postdocs/postdoc-programs/) | ProxyError |
| [NBER 财富与收入不平等博士后](https://www.nber.org/calls-papers-and-proposals/post-doctoral-fellowship-wealth-and-income-inequality) | HTTP 403 |
| [NRC Research Associateship Programs（联邦实验室博士后）](https://www.nationalacademies.org/programs/PGA-FP-18-P-23/about) | HTTP 421 |
| [Nord 大学商学院博士项目（挪威）](https://www.nord.no/en/studies/phd-in-business-phd-programme) | HTTP 403 |
| [Ohio State ECE 博士资助](https://ece.osu.edu/funding-your-graduate-education) | HTTP 403 |
| [PSL 数学与应用研究生项目博士合同（2026 批次）](https://static.psl.eu/sites/default/files/2026-03/Contrats_doctoraux_PG-Mathematiques-et-applications-PSL%20%28FR%29%20Campagne%202026.pdf) | ConnectionError |
| [Paris Region PhD 大巴黎地区产学合作博士资助](https://www.iledefrance.fr/aides-et-appels-a-projets/paris-region-phd-2026) | HTTP 403（GitHub Actions 上可访问；本服务器：HTTP 404） |
| [Pasiphae 欧洲博士网络（6G 与 AI）](https://pasiphae.eu/phd/) | ConnectionError |
| [Penn State 哲学系博士资助与支持](https://philosophy.la.psu.edu/graduate/prospectivegrads/funding-and-support/) | HTTP 403 |
| [PolyU 张毅课题组 · 博士、MPhil 与博后招生](https://research.polyu.edu.hk/en/persons/yi-zhang-2/) | HTTP 403 |
| [PolyU 黄晓（AI 实验室）· 全奖博士与博后招生](https://web.comp.polyu.edu.hk/xiaohuang/lab.html) | HTTP 403 |
| [RIKEN 化学动力学研究组招聘页](https://www2.riken.jp/chromdyna/en/recruitment/index.html) | ConnectionError |
| [Research in Germany 博士岗位招聘门户汇总](https://www.research-in-germany.org/your-goal/phd/job-portals.html) | HTTP 503 |
| [Research in Germany：ERC Starting Grants 说明](https://research-in-germany.org/en/research-funding/funding-programmes/erc-starting-grants.html) | HTTP 503 |
| [SOAS 教学奖学金（博士）](https://www.soas.ac.uk/study/student-life/finance/scholarships/soas-teaching-scholarships) | HTTP 403 |
| [Schlumberger Foundation Faculty for the Future（女性 STEM 博士奖学金）](https://www.facultyforthefuture.net/applications/) | ConnectionError |
| [Scripps Research 研究生院博士资助](https://education.scripps.edu/graduate/financial-support/) | SSLError |
| [Technion International 博后研究岗位与资助汇总](https://int.technion.ac.il/programs/postdoctoral-fellowships/) | ConnectionError |
| [Technion Kaminer 组 Jülich 联合博士岗位](https://kaminer.technion.ac.il/open-positions/) | ConnectionError |
| [Technion 国际博士卓越项目](https://dds.technion.ac.il/he/tracks/phd/technion-international-ph-d-excellence-program/) | ConnectionError |
| [Technion 研究生卓越奖学金与奖项](https://graduate.technion.ac.il/en/excellence-scholarships-and-awards/) | ConnectionError |
| [Technion 航空工程博士项目](https://aerospace.technion.ac.il/studies/aerospace-phd-studies/) | ConnectionError |
| [UIUC 政治学博士招生 FAQ（五年资助）](https://pol.illinois.edu/admissions/graduate-admissions/graduate-admissions-faq) | HTTP 403 |
| [UNAM 研究生奖学金 PBEP 招生条款（硕博）](https://www.gaceta.unam.mx/wp-content/uploads/2026/08/260810-convocatorias.pdf) | SSLError |
| [ÖAW APART-GSK（奥地利科学院·人文社科博后）](https://stipendien.oeaw.ac.at/en/fellowships/apart-gsk) | HTTP 403 |
| [ÖAW APART-MINT（奥地利科学院·数理/自然/工程/医学早期博后）](https://stipendien.oeaw.ac.at/en/fellowships/apart-mint) | HTTP 403 |
| [ÖAW DOC 博士奖学金（奥地利科学院）](https://stipendien.oeaw.ac.at/en/fellowships/doc) | HTTP 403 |
| [中央大学博士奖学金（Study in Taiwan 页）](https://old.studyintaiwan.org/university/scholarship/29) | HTTP 525 |
| [伊利诺伊大学厄巴纳-香槟分校 地理与GIS系研究生资助页](https://ggis.illinois.edu/academics/graduate/funding) | HTTP 403 |
| [伯明翰大学空间研究与引力波博士招生页](https://www.sr.bham.ac.uk/phd/index.php) | ConnectionError |
| [俄亥俄州立大学 CSE 博士研究/教学助理资助](https://cse.osu.edu/graduate) | HTTP 403 |
| [利摩日大学 M2 阶段博士合同招募（2026）](https://www.unilim.fr/ced/wp-content/uploads/sites/35/2026/04/Appel-a-candidatures-contrats-doc-M2-2026.pdf) | SSLError |
| [利摩日大学博士合同征集](https://www.unilim.fr/ced/wp-content/uploads/sites/35/2026/03/Appel-a-candidature-contrats-doctoraux.pdf) | SSLError |
| [加拿大国家研究理事会（NRC）Luise and Gerhard Herzberg 博士后奖学金](https://cnrc.canada.ca/en/corporate/careers/postdoctoral-fellowship-program) | HTTP 403 |
| [匈牙利 Stipendium Hungaricum 博士项目（ELTE 页面）](https://wwwold.elte.hu/en/stipendium-hungaricum) | HTTP 403 |
| [卡内基梅隆大学人机交互研究所（HCII）PhD 招生与资助](https://hcii.cmu.edu/academics/phd-hci/admissions) | ConnectionError |
| [卡内基梅隆生物医学工程博士资助](https://www.cmu.edu/bme/Admissions/aid.html) | ConnectionError |
| [哈佛 GSAS 文理学院人文社科博士资助（含东亚语言文明 EALC）](https://gsas.harvard.edu/financial-support/funding-and-aid/financial-support-phd-students/fas-humanities-and-social-sciences) | HTTP 403 |
| [哈佛 GSAS 生物与生物医学科学博士项目（BBS）](https://gsas.harvard.edu/program/biological-and-biomedical-sciences) | HTTP 403 |
| [哈佛 GSAS 自然科学与工程博士资助保障](https://gsas.harvard.edu/natural-sciences-engineering-and-applied-sciences-and-medical-sciences-support) | HTTP 403 |
| [图宾根大学机器学习理论组（TML）职位页](https://www.tml.cs.uni-tuebingen.de/jobs/index.php) | ConnectionError |
| [埃塞克斯大学 AHRC 博士培训伙伴（DTP）奖学金](https://www.essex.ac.uk/postgraduate/research/doctoral-training-partnerships/ahrc) | SSLError |
| [埃塞克斯大学 Leverhulme 可持续转型博士中心奖学金](https://www.essex.ac.uk/-/media/documents/directories/fees-and-funding/pgr-terms/sustainable-transitions---leverhulme-doctoral-centre-phd-scholarship-26-27.pdf) | SSLError |
| [埃塞克斯大学政府系博士奖学金页](https://essex.ac.uk/departments/government/scholarships-and-funding) | SSLError |
| [埃塞克斯大学研究生奖学金总入口](https://www.essex.ac.uk/postgraduate/research/fees-and-funding/scholarships-and-funding) | SSLError |
| [塞尔维亚政府奖学金 World in Serbia](https://welcometoserbia.gov.rs/scholarships) | HTTP 503 |
| [多伦多大学 Daniels 学院 · 博士后资助机会列表](https://www.daniels.utoronto.ca/research-excellence-postdoctoral-fellowship-program) | HTTP 403 |
| [多伦多大学 EPIC 传染病与大流行博士奖](https://epic.utoronto.ca/?p=2538) | HTTP 403 |
| [奥地利科学院 Post-DocTrack](https://stipendien.oeaw.ac.at/en/fellowships/post-doctrack) | HTTP 403 |
| [奥胡斯大学 Perfusion PET 成像工具博士项目 · 招生](https://phd.health.au.dk/for-applicants/opencalls/phd-project-building-tools-for-perfusion-pet) | HTTP 403 |
| [奥胡斯大学 计算质谱成像与空间代谢组学博士 · 招生](https://phd.tech.au.dk/for-applicants/apply-here/saeropslag/phd-position-in-computational-mass-spectrometry-imaging-and-spatial-metabolomics) | HTTP 403 |
| [奥胡斯大学 轨道电子学与拓扑物理博士（2026 年 11 月征集）](https://phd.nat.au.dk/for-applicants/open-calls/november-2026/accessing-orbitronics-and-twistronics-with-microscopic-and-ultrafast-angle-resolved-photoemission-spectroscopy) | HTTP 403 |
| [奥胡斯大学数学系博士岗位（概率论与分析，2027 年 2 月起）](https://phd.nat.au.dk/for-applicants/open-calls/november-2026/phd-position-in-probability-theory-and-analysis) | HTTP 403 |
| [威尼斯 Ca' Foscari 大学 MSCA 博士后奖学金宿主页](https://www.unive.it/pag/47818/) | ConnectionError |
| [威尼斯卡福斯卡里大学第 42 周期博士招生](https://www.unive.it/web/fileadmin/user_upload/dottorati/doc/accesso/bando_42/Bando_42_e_allegato_A_ITA.pdf) | ConnectionError |
| [宾夕法尼亚大学教育学院博士资助](https://www.gse.upenn.edu/admissions-and-aid/financial-aid/phd-degree-funding) | HTTP 403 |
| [宾州州立大学政治学系资助](https://polisci.la.psu.edu/?p=373) | HTTP 403 |
| [密歇根大学总统博士后项目](https://presidentspostdoc.umich.edu/appointment.php) | HTTP 403 |
| [居里研究所国际博士项目 IC-PhD（巴黎）](https://enseignement.curie.fr/article/ic-phd) | ConnectionError |
| [巴塞罗那大学 CSC 博士项目](https://www.ub.edu/beques/3rcicle/altresajuts/CSC.html) | HTTP 403 |
| [巴塞罗那大学 PREDOCS-UB 预博士合同与研究停留](https://www.ub.edu/beques/3rcicle/PREDOCSUB/estades_conv.html) | HTTP 403 |
| [布法罗大学城市与区域规划 PhD](https://archplan.buffalo.edu/academics/graduate-degrees/phd/phd-in-urban-and-regional-planning-admissions.html) | HTTP 403 |
| [布法罗大学工学院带薪助理（Paid Assistantships）](https://engineering.buffalo.edu/home/academics/grad/new-students/paid-assistantships.html) | HTTP 403 |
| [布法罗大学经济系研究生资助与助理](https://arts-sciences.buffalo.edu/economics/graduate/financial-aid.html) | HTTP 403 |
| [布鲁诺·凯斯勒基金会（FBK）国际博士项目](https://phd.fbk.eu/calls/) | HTTP 403 |
| [希伯来大学 Mandel 学院奖学金与资助页](https://en.mandelschool.huji.ac.il/book/export/html/9411) | HTTP 403 |
| [帕尔马大学（UNIPR）XLII 周期博士公告新闻](https://www.unipr.it/notizie/dottorati-di-ricerca-pubblicato-il-bando-lammissione-al-xlii-ciclo) | HTTP 403 |
| [康奈尔 Kavli 研究所（KIC）纳米科学实验博士后奖学金](https://www.applykite.com/positions/kic-experimental-postdoctoral-fellowships-in-nanoscale-science-at-cornell-university-8hvcc4df0z) | HTTP 403 |
| [弗赖堡 Spemann 生物与医学研究生院（SGBM）](https://www2.daad.de/deutschland/studienangebote/international-programmes/en/detail/6883/) | HTTP 503 |
| [惠灵顿维多利亚大学 · 国家留学基金委（CSC）联合奖学金](https://www.wgtn.ac.nz/scholarships/current/china-scholarships-council-csc-victoria-university-scholarship-scheme) | HTTP 403 |
| [惠灵顿维多利亚大学博士奖学金](https://www.wgtn.ac.nz/scholarships/current/wellington-doctoral-scholarship) | HTTP 403 |
| [成功大学（NCKU）国际博士生奖学金（Study in Taiwan 页）](https://old.studyintaiwan.org/university/scholarship/434) | HTTP 525 |
| [杜克大学 Fuqua 商学院博士项目](https://www.fuqua.duke.edu/programs/phd) | ConnectionError |
| [柏林卫生研究院 BIH 英文博士项目（Translate to English PhD Programme）](https://bihealth.org/en/translation/innovation-enabler/academy/promotion-of-young-talents/translate-to-englisch-bih-phd-programm) | HTTP 403 |
| [波恩大学数学系 · 博士后岗位](https://www.mathematics.uni-bonn.de/hcm/opportunities/jobs/postdoc-positions) | HTTP 403 |
| [海洋生物实验室（MBL）Whitman 中心研究员计划](https://www.mbl.edu/research/funding-opportunities/whitman-center-fellowships) | HTTP 403 |
| [澳大利亚数学学会（AustMS）职位页](https://austms.org.au/resources/austms-careers/) | HTTP 401 |
| [爱尔兰 HCI 邮件列表（TCD SIGCHI 分部）](https://sigchi.scss.tcd.ie/mailing-list/) | ConnectionError |
| [理研（RIKEN）量子计算中心招聘页（含 IPA 国际项目）](https://rqc.riken.jp/en/recruit.html) | ConnectionError |
| [索邦大学 ED 515（复杂生命系统）博士合同](https://ed515.sorbonne-universite.fr/en/financements/doctoral-contract) | ConnectionError |
| [纽约州立大学布法罗分校运动与营养科学助教/助研岗位](https://publichealth.buffalo.edu/exercise-and-nutrition-sciences/education/financial-assistance/assistantships.html) | HTTP 403 |
| [耶拿微生物通讯研究生院（JSMC）](https://www2.daad.de/deutschland/studienangebote/international-programmes/en/detail/4005/) | HTTP 503 |
| [莱布尼茨研究生院（Leibniz Graduate Schools）奖学金](https://www.research-in-germany.org/en/research-funding/funding-programmes/leibniz-graduate-schools-and-leibniz-sciencecampi.html) | HTTP 503 |
| [西班牙 FPU 预博士合同（国家公告）](https://www.ciencia.gob.es/Noticias/2026/junio/novedades-convocatoria.fpu-2026.html) | ConnectionError |
| [西班牙 Juan de la Cierva 2026](https://www.ciencia.gob.es/Convocatorias/2026/JDC2026.html) | ConnectionError |
| [西班牙 Ramón y Cajal 2026](https://www.ciencia.gob.es/Convocatorias/2026/RYC26.html) | ConnectionError |
| [达特茅斯学院 Neukom 计算跨学科博士后研究员](https://neukom.dartmouth.edu/funding/faculty/postdoctoral-fellows) | HTTP 401 |
| [达特茅斯学院研究生资助概览](https://financialaid.dartmouth.edu/apply-aid/graduate-students/graduate-aid-overview) | HTTP 403 |
| [长庚大学博士奖学金（Study in Taiwan 页）](https://old.studyintaiwan.org/university/scholarship/339) | HTTP 525 |
| [阿斯顿大学博士项目（健康与生命科学，含资助岗位）](https://www.aston.ac.uk/study/courses/phd-health-and-life-sciences) | HTTP 403 |
| [马尔凯理工大学（UNIVPM）XLII 周期博士公告](https://www.univpm.it/Entra/Universita_Politecnica_delle_Marche_Home/Bando_Corsi_di_Dottorato_Di_Ricerca_XLII) | ConnectionError |
| [马普可持续材料研究所（MPI-SusMat）博士招生页](https://www.mpie.de/2928204/admission) | SSLError |

</details>

