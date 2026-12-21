# 信源可用性报告

生成时间：2026-12-21T11:14:22+00:00（由 `scripts/probe_sources.py` 在 GitHub Actions 中真实访问生成）

- 链接：4005 个，✅ 可访问 3330，⚠️ 被拦截/需登录 582，❌ 失效 93
- 抓取器：16 个，能拿到岗位 10 个

## 抓取器

| 信源 | 状态 | 样例岗位 | 耗时 | 错误 |
| --- | :-: | --- | --- | --- |
| `academictransfer` | ❌  |  | 136.1s | ConnectionError: HTTPSConnectionPool(host='www.academictransfer.com', port=443): Max retries exceeded with url: /sitemap-vacancies.xml (Caused by NewConnectionError("HTTPSConnection(host='www.academictransfer.com', po |
| `agu-careers` | ✅ 5 | Charles University, Faculty of Mathematics and Physics: PhD student positions in | 1.6s |  |
| `bluesky-phd-position` | ✅ 5 | PhD Position in Housing, Urban Politics, and Public Policy jobs.ethz.ch/job/view | 2.4s |  |
| `chemistry-world-jobs` | ⚠️ 0 条  |  | 1.6s |  |
| `cstheory-jobs` | ✅ 5 | PhD Fellow at University of Stavanger, Department of Electrical Engineering and  | 1.0s |  |
| `daad-phdgermany` | ❌  |  | 136.1s | ConnectTimeout: HTTPSConnectionPool(host='www.daad.de', port=443): Max retries exceeded with url: /en/studying-in-germany/phd-studies-research/phd-germany/?phd-p=1 (Caused by ConnectTimeoutError(<HTTPSConnection(host |
| `euraxess` | ✅ 5 | Postdoc (f/m/x) at the Johann Radon Institute for Computational and Applied Math | 2.2s |  |
| `inspire-jobs` | ✅ 5 | Doctoral INPhINIT fellowships | 2.8s |  |
| `jobbnorge` | ✅ 5 | PhD Research Fellow in salmonid evolutionary genomics | 2.3s |  |
| `jobrxiv` | ❌  |  | 1.1s | HTTPError: 403 Client Error: Forbidden for url: https://jobrxiv.org/feed/?post_type=job_listing |
| `jobs-ac-uk` | ✅ 5 | PhD Studentship: Measuring the Milky Way’s deforming dark matter halo with stell | 3.9s |  |
| `physics-today-jobs` | ✅ 1 | Institute of Science and Technology Austria (ISTA): Fully Funded PhD Positions | 1.6s |  |
| `science-careers` | ✅ 5 | Forschungszentrum Jülich GmbH: PHD FELLOWSHIPS | 1.4s |  |
| `sfn-neurojobs` | ❌  |  | 1.1s | HTTPError: 404 Client Error: Not Found for url: https://neurojobs.sfn.org/jobsrss/?keywords=phd |
| `the-unijobs` | ❌  |  | 1.0s | ParseError: syntax error: line 1, column 0 |
| `varbi` | ✅ 5 | Postdoctoral position in applied mathematics specialising in anomaly detection i | 16.7s |  |

## 需要关注的链接

⚠️ 多为网站拦截脚本访问（403/429）或需要登录，浏览器中通常可正常打开；❌ 需修复。

| 信源 | 状态 | 详情 |
| --- | :-: | --- |
| `abg` ABG（Association Bernard Gregory） | ❌ | HTTP 404 → https://abg.asso.fr/en/candidatOffres |
| `alberta-innovates-gss` Alberta Innovates 研究生奖学金（AI-GSS） | ❌ | HTTP 404 |
| `alliance-paris-lumieres-postdoc-2026` Alliance Paris Lumières 博士后合同（2027 批次） | ❌ | HTTP 404 |
| `amu-ed659-funding` 艾克斯-马赛大学 ED659 博士资助 | ❌ | HTTP 404 |
| `astar-national-science-scholarship-phd` A*STAR 国家科学奖学金（NSS PhD） | ❌ | HTTP 404 |
| `basel-bgsh-starter-scholarships-2027` 巴塞尔历史研究生院（BGSH）Starter Scholarship（2027 年 4 月开始） | ❌ | HTTP 404 |
| `bauhaus-weimar-doctorate` 魏玛包豪斯大学艺术与设计博士 | ❌ | HTTP 404 → https://www.uni-weimar.de/en/university/research-and-art/academic-careers/doctorate/doctoral-programmes |
| `bristol-csc-joint-scholarship` 布里斯托大学 CSC 联合奖学金（化学学院） | ❌ | HTTP 404 |
| `caltech-seismolab-postdoc` 加州理工地震实验室主任博士后学者 | ❌ | HTTP 404 |
| `chicago-social-sciences-phd-funding` 芝加哥大学社会科学 division 博士资助说明 | ❌ | HTTP 404 |
| `cispa-jobs-portal-phd-postdoc` CISPA 亥姆霍兹信息安全中心招聘门户（博士与博后岗位列表） | ❌ | HTTP 404 → https://career.cispa.de/jobs/jobs/detail/phd-students-1 |
| `cispa-postdoc-general` CISPA 博士后岗位（通用页） | ❌ | HTTP 404 → https://career.cispa.de/jobs/jobs/detail/3 |
| `cita-postdoc-2026` CITA 理论天体物理博后（多伦多大学，2027 入职） | ❌ | HTTP 404 |
| `cobene-pooled-calls` CoBeNe 定期统一招生（pooled calls） | ❌ | HTTP 404 |
| `cobene-vienna-how-to-apply` 维也纳 CoBeNe 认知与行为神经科学博士学院 申请入口 | ❌ | HTTP 404 |
| `courtauld-phd-funding-scholarships` 考陶德艺术学院博士奖学金与资助 | ❌ | HTTP 404 |
| `cuhk-japanese-studies-mphil-phd` 港中大日本研究系 MPhil–PhD | ❌ | HTTP 404 |
| `data61-phd-rmit` RMIT Data61 博士奖学金 | ❌ | HTTP 404 → https://www.rmit.edu.au/scholarships/research/phd-data61 |
| `dfe-qub-phd-funding` 北爱尔兰 DfE 博士奖学金（女王大学贝尔法斯特分校） | ❌ | HTTP 404 |
| `edinburgh-neuro-jobs-phds` 爱丁堡神经科学中心职位与博士机会汇总 | ❌ | HTTP 404 |
| `edinburgh-neuroscience-jobs` Edinburgh Neuroscience 职位页 | ❌ | HTTP 404 → https://edinburghneuroscience.ed.ac.uk/opportunities/jobs-internships-phds |
| `edstep-phd-financing` 格勒诺布尔阿尔卑斯大学 EDSTEP 博士经费类型说明（合同博士 / CIFRE） | ❌ | HTTP 404 |
| `ethz-dphys-open-positions` ETH Zürich 物理系 D-PHYS 博士/博后岗位入口页 | ❌ | HTTP 404 |
| `fau-math-phd-ta-stipend` 佛罗里达大西洋大学数学系博士助教 | ❌ | HTTP 404 → https://www.fau.edu/science/departments/math/ta.php |
| `fu-berlin-csc-phd-program-2026` 柏林自由大学（FU Berlin）CSC 博士合作项目 2026 岗位说明 | ❌ | HTTP 404 |
| `fwf-hertha-firnberg-postdoc` FWF Hertha Firnberg 女性博士后职业项目（奥地利） | ❌ | HTTP 404 |
| `helmholtz-munich-chc-postdoc` Helmholtz Munich 计算健康中心博后项目 | ❌ | HTTP 404 |
| `hitec-graduate-school` HITEC 亥姆霍兹能源与气候博士培训项目（Jülich） | ❌ | HTTP 404 |
| `imprs-qd-heidelberg-application` IMPRS-QD 海德堡量子动力学与凝聚态国际研究生院（申请页） | ❌ | HTTP 404 |
| `imprs-quantum-science-technology` IMPRS 量子科学与技术（慕尼黑）博士招生 | ❌ | HTTP 404 |
| `iza-jobs-portal` IZA 劳动经济研究所招聘平台 | ❌ | DNS 解析失败 |
| `jk-kaist-kim-group-openings` KAIST Sangsik Kim 课题组招生（博后/博士/硕士） | ❌ | HTTP 404 |
| `jpl-nasa-npp` NASA Postdoctoral Program（NPP，可派驻 JPL） | ❌ | DNS 解析失败 |
| `kaist-mlv-openings` KAIST 机器学习与视觉实验室（MLV）招聘页 | ❌ | HTTP 404 |
| `kavli-institute-cosmology-fellowship` 剑桥 Kavli 宇宙学研究所研究员（Kavli Institute Fellowship） | ❌ | HTTP 404 |
| `kcl-imaging-cdt` KCL EPSRC 成像博士培训中心（Imaging CDT）博士 | ❌ | HTTP 404 |
| `lancaster-funded-phd-opportunities` 兰卡斯特大学 Funded PhD Opportunities 总页 | ❌ | DNS 解析失败 |
| `lanl-postdoc-eligibility-appointments` Los Alamos National Laboratory 博士后项目 · 资格与聘任说明 | ❌ | HTTP 404 → https://www.lanl.gov:443/engage/collaboration/postdoctoral-research/becoming-a-postdoc/eligibility-and-appointments |
| `laval-goodman-doctoral-studentship` 拉瓦尔大学 Goodman 药物研发博士奖学金 | ❌ | HTTP 404 |
| `london-nerc-dtp` 伦敦 NERC 博士培训伙伴（London NERC DTP） | ❌ | HTTP 404 |
| `manchester-social-anthropology-phd` 曼彻斯特大学社会人类学博士 | ❌ | HTTP 404 → https://www.manchester.ac.uk/study/postgraduate-research/programmes/list/03205/phd-social-anthropology/SOAN70652#programme-details |
| `mannheim-baor-phd` 曼海姆大学 商业分析与运筹学 博士助研岗位 | ❌ | HTTP 404 |
| `mannheim-om-phd-programme` 曼海姆商学院运营管理全奖博士项目 | ❌ | HTTP 404 |
| `mpifg-postdoctoral-program-2027` 马普社会研究所（MPIfG）博士后项目 2027 | ❌ | HTTP 410 |
| `mrc-dtp` UKRI 博士 studentship 申请指南（含 MRC DTP） | ❌ | HTTP 404 |
| `nationalarchives-cdp-guidance` 英国国家档案馆 · 合作博士（Collaborative Doctoral Partnerships）指南 | ❌ | HTTP 410 |
| `nl-nwo-phd-humanities-rug` 格罗宁根大学 NWO「人文学博士」项目（2026 轮） | ❌ | HTTP 404 |
| `novo-research-abroad-postdoc-bioscience` Novo Nordisk Foundation 海外研究博后（Bioscience and Basic Biomedicine） | ❌ | HTTP 404 |
| `oead-ista-fully-funded-phd` IST Austria 全额资助博士项目（OeAD 公告） | ❌ | HTTP 404 |
| `oead-scholarships` OeAD 奥地利奖学金项目汇总 | ❌ | HTTP 404 |
| `onera-doctoral-training` ONERA 法国航空航天研究院博士合同 | ❌ | HTTP 404 |
| `oslomet-camelot-phd-climate-governance` Manjana Milkoreit · OsloMet · CAMELOT（ERC CoG）长期气候治理博士岗 | ❌ | HTTP 404 |
| `oslomet-job-openings` OsloMet 职位公告页 | ❌ | HTTP 404 → https://www.oslomet.no/en/work/job-openings |
| `oslomet-lui-educational-sciences-phd` OsloMet 教育学与教师教育（LUI）博士招生 | ❌ | HTTP 404 |
| `oslomet-vacancies` 奥斯陆城市大学职位页 | ❌ | HTTP 404 |
| `oxford-brookes-ad-a-pt-ahrc-2027` AD[A]PT AHRC Doctoral Focal Awards（牛津布鲁克斯大学，2027 年 10 月入学） | ❌ | HTTP 404 |
| `oxford-control-engineering-biology-studentship` 牛津工程科学系 Control and Engineering Biology 博士奖学金（2027 入学） | ❌ | HTTP 404 |
| `oxford-econ-graduate-funding` 牛津大学经济系研究生资助 | ❌ | HTTP 404 |
| `oxford-maths-number-theory-junior-announce` 牛津数论博士/博后/初级研究员汇总公告列表 | ❌ | HTTP 404 |
| `oxford-maths-ociam-research-staff-announce` 牛津 OCIAM 研究人员公告列表 | ❌ | HTTP 404 |
| `oxford-maths-pdra-announce` 牛津数学研究所 PDRA 岗位公告列表（pdra-announce） | ❌ | HTTP 404 |
| `oxford-maths-sa-postdoc-announce` 牛津随机分析组博后公告列表（sa-postdoc-announce） | ❌ | HTTP 404 |
| `paris-region-phd` Paris Region PhD 大巴黎地区产学合作博士资助 | ❌ | HTTP 404 |
| `physics-utah-phd-appguide` 犹他大学物理系博士申请指南（资助条款） | ❌ | HTTP 404 → https://www.physics.utah.edu/wp-content/uploads/sites/65/2024/08/AppGuideF25.pdf |
| `polyu-xiao-huang-ai-lab` PolyU 黄晓（AI 实验室）· 全奖博士与博后招生 | ❌ | HTTP 404 → https://www4.comp.polyu.edu.hk/~xiaohuang/lab.html |
| `postech-financial-aid` POSTECH 国际研究生资助政策 | ❌ | HTTP 404 |
| `postech-intl-admission-guide-2026` POSTECH 国际研究生招生指南（2026） | ❌ | HTTP 404 |
| `psl-curie-immunology-postdoc` PSL / Institut Curie 免疫学博士后岗位（2026） | ❌ | HTTP 404 |
| `purdue-daniels-phd-funding` 普渡大学 Daniels 商学院博士资助 | ❌ | HTTP 404 |
| `qub-dfe-media-broadcast-studentships` 贝尔法斯特女王大学 DfE 全额博士奖学金（媒体与广播） | ❌ | HTTP 404 → https://www.qub.ac.uk/courses/postgraduate-research/phd-opportunities/dfe-fully-funded-phd-studentships--media-and-broadcast.html |
| `riken-aip-postdoc-26-548-xai` RIKEN AIP 博士后（26-548，可解释 AI 团队） | ❌ | HTTP 404 |
| `riken-researcher-26-372` 理研（RIKEN）研究员/博士后公开招聘 26-372 | ❌ | HTTP 404 |
| `ruhr-bochum-developmental-psychology-phd` 波鸿鲁尔大学 发展心理学博士研究助理（早期儿童情景记忆项目） | ❌ | HTTP 410 |
| `sk-bilateral-scholarships-china` 斯洛伐克教育部双边奖学金（含中国名额） | ❌ | HTTP 404 |
| `skku-intl-grad-merit-scholarship` 成均馆大学研究生国际生奖学金 | ❌ | HTTP 404 |
| `st-andrews-epsrc-studentship` 圣安德鲁斯大学 EPSRC 博士奖学金 | ❌ | HTTP 404 |
| `swinburne-research-stipend` Swinburne 博士研究津贴奖学金 | ❌ | HTTP 404 |
| `swinburne-supra` 斯威本科技大学研究生研究奖（SUPRA） | ❌ | HTTP 404 |
| `telethon-global-call` Fondazione Telethon 全球科学人才征集 | ❌ | HTTP 404 → https://www.fondazionetelethon.org/global-call-for-scientific-talent-at-the-fondazione-telethon-institutes |
| `toronto-phs-phd-funding-policy` 多伦多大学 Dalla Lana 公共卫生学院博士资助政策 | ❌ | HTTP 404 → https://www.dlsph.utoronto.ca/academic-policies/phd-funding-policy-for-phs-students-2025-26 |
| `tuebingen-ml-cluster-open-positions` 图宾根大学机器学习卓越集群岗位页 | ❌ | HTTP 404 |
| `uchicago-social-sciences-fellowship-support` 芝加哥大学社会科学部博士资助（Fellowship Support） | ❌ | HTTP 404 |
| `uib-vacant-positions` 卑尔根大学空缺岗位总页（指向 Jobbnorge） | ❌ | HTTP 404 |
| `uk-2027-lstm-mrc-icase` LSTM 与兰开斯特大学 MRC iCASE DTP（全球健康转化研究） | ❌ | HTTP 404 |
| `uk-brookes-research-funding` 牛津布鲁克斯大学研究生资助页 | ❌ | HTTP 404 |
| `uk-qub-csc-phd-2026` Queen's University Belfast / CSC 博士奖学金（2026 版） | ❌ | HTTP 404 |
| `uk-strathclyde-diamond-jubilee-hass` Strathclyde Diamond Jubilee 博士奖学金（人文与社会科学学院，国际生） | ❌ | HTTP 404 |
| `umu-industrial-doctoral-school` Umeå 大学产业博士学校资助入口 | ❌ | HTTP 404 |
| `us-mit-eecs-admissions-letter` MIT EECS 研究生录取信（国际生资助说明） | ❌ | HTTP 404 |
| `usn-celect-stillingsutlysninger` 南挪威大学（USN）CELECT 中心职位公告 | ❌ | HTTP 404 |
| `utokyo-mext-general-guideline-oct2027` 东京大学 MEXT 一般选拔指南（2027 年 10 月入学） | ❌ | HTTP 404 |
| `uts-irtp-scholarship` UTS 国际研究训练计划奖学金（IRTP） | ❌ | HTTP 404 |
| `wur-coastal-peat-flooding-phd` WUR 博士岗位：沿海泥炭地景观形成与洪水模拟（Re-Flex Zeeland） | ❌ | HTTP 404 |
| `4eu-cotutelle-doctoral-contracts-sorbonne` 4EU+ 联合培养博士合同 · 索邦大学（2026 轮） | ⚠️ | HTTP 503 |
| `aalto-msca-solar-wind-sail-phd` Aalto 大学 MSCA 博士网络岗：电推进太阳风帆任务设计 | ⚠️ | HTTP 403 |
| `aarhus-arts-4plus4-phd` 奥胡斯大学文学院 4+4 博士奖学金公开征集（含人类学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aarhus-econ-vacancies` 奥胡斯大学经济系 ACE 岗位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aarhus-industrial-phd` Aarhus University 产业博士（Industrial PhD）说明页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aarhus-math-phd-2027` 奥胡斯大学数学系博士岗位（概率论与分析，2027 年 2 月起） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aarhus-phd-salary-employment-info` 奥胡斯大学文学院博士雇员薪资与合同说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `academicjobsonline` Academic Jobs Online | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `academicjobsonline-astrophysics` AcademicJobsOnline 天体物理分类 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `academictransfer` AcademicTransfer | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `academictransfer-job-alert` AcademicTransfer 博士岗位邮件提醒 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `acls-fellowships-competition` ACLS Fellowships（美国学术团体协会人文社科奖学金） | ⚠️ | HTTP 403 |
| `aei-max-planck-fellowship` 马普研究员基金（Max Planck Fellowship，AEI 引力物理所） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aerospace-illinois-5yr-funding` 伊利诺伊大学厄巴纳-香槟分校航空航天工程博士 5 年资助承诺 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `afd-cifre` 法国 CIFRE 企业联合培养博士说明 | ⚠️ | HTTP 403 |
| `aggregator-academicjobsonline-qc` AcademicJobsOnline 量子计算职位板 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aisg-phd-fellowship` AI Singapore（AISG）PhD Fellowship | ⚠️ | HTTP 403 |
| `ajo-condensed-matter-physics` Academic Jobs Online · 凝聚态物理分类 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ajo-kek-postdoc` KEK（日本高能加速器研究机构）AcademicJobsOnline 岗位列表 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ajo-quantum-information` Academic Jobs Online · 量子信息科学分类 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ajou-university-graduate-scholarship` 亚洲大学（Ajou University）研究生奖学金（BK21 与校内奖学金） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `alcf-margaret-butler-fellowship` ALCF Margaret Butler 计算科学奖学金 | ⚠️ | HTTP 403 |
| `almoa-dn-positions` ALMOA 博士网络（Klagenfurt 协调，13 个博士岗） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `anu-taiyang-loong-phd` ANU Taiyang and Loong 计算生物博士奖学金（JCSMR） | ⚠️ | HTTP 403 |
| `apecs-job-board` APECS 极地早期职业研究者职位板 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `arch-daniels-postdoc-funding` 多伦多大学 Daniels 学院 · 博士后资助机会列表 | ⚠️ | HTTP 403 → https://www.daniels.utoronto.ca/research/postdoctoral-funding-opportunities/research-excellence-postdoctoral-fellowship-program |
| `arch-sheffield-architecture-landscape-funding` 谢菲尔德大学建筑与景观学院 · PhD 资助机会 | ⚠️ | HTTP 503 |
| `arch-stockholm-human-geography-research` 斯德哥尔摩大学人文地理系 · 成为研究者（博士职位说明） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `archal-postdoc-2026` EUR ArChal 考古学博士后岗位（2026） | ⚠️ | HTTP 500 |
| `aston-phd-health-life-sciences` 阿斯顿大学博士项目（健康与生命科学，含资助岗位） | ⚠️ | HTTP 403 |
| `au-arts-open-calls` 奥胡斯大学人文学院（Arts）博士公开征集 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `au-health-open-calls` 奥胡斯大学健康学院博士公开征集（Ordinary open calls） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `au-health-perfusion-pet-phd` 奥胡斯大学 Perfusion PET 成像工具博士项目 · 招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `au-hudson-student-brochure` Hudson 研究所研究生手册（Monash 授位） | ⚠️ | HTTP 403 |
| `au-math-vacancies` 奥胡斯大学数学系空缺岗位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `au-phd-vacant-positions-hub` 奥胡斯大学（AU）博士岗位统一入口（Vacant PhD positions） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `au-physics-orbitronics-phd` 奥胡斯大学 轨道电子学与拓扑物理博士（2026 年 11 月征集） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `au-tech-apply-here` 奥胡斯大学工程与技术科学研究生院博士岗位入口 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `au-tech-mass-spec-imaging-phd` 奥胡斯大学 计算质谱成像与空间代谢组学博士 · 招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `auburn-chemeng-intl-assistantship` 奥本大学化学工程博士（助研/助教资助） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `auc-al-alfi-phd` AUC Al Alfi 博士奖学金（应用科学与工程） | ⚠️ | HTTP 403 |
| `austms-careers` 澳大利亚数学学会（AustMS）职位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aviz-inria-hci-jobs` Inria AVIZ 可视化与人机交互团队招聘页 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `be-vub-csc-phd` 布鲁塞尔自由大学 VUB CSC 博士项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `beatriz-galindo-2026` Beatriz Galindo 高层次人才合同（西班牙，2026） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `biblhertz-census-reception-antiquity` Census Fellowship in the Reception of Antiquity（洪堡大学 / 沃伯格 / Hertziana） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `bif` Boehringer Ingelheim Fonds PhD Fellowships | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `bih-phd-programme-en` 柏林卫生研究院 BIH 英文博士项目（Translate to English PhD Programme） | ⚠️ | HTTP 403 → https://www.bihealth.org/en/translation/innovation-enabler/academy/promotion-of-young-talents/translate-to-englisch-bih-phd-programm |
| `birmingham-sr-phd-admissions` 伯明翰大学空间研究与引力波博士招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `boeckler-promotionsstipendium` 汉斯·博克勒基金会（Hans-Böckler-Stiftung）博士奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `bonn-math-postdoc-positions` 波恩大学数学系 · 博士后岗位 | ⚠️ | HTTP 403 → https://www.mathematics.uni-bonn.de/login?came_from=/hcm/opportunities/jobs/postdoc-positions |
| `buffalo-econ-financial-aid` 布法罗大学经济系研究生资助与助理 | ⚠️ | HTTP 403 |
| `buffalo-exercise-nutrition-assistantships` 纽约州立大学布法罗分校运动与营养科学助教/助研岗位 | ⚠️ | HTTP 403 |
| `buffalo-urban-regional-planning-phd` 布法罗大学城市与区域规划 PhD | ⚠️ | HTTP 403 |
| `ca-ubc-okanagan-min-funding` UBC Okanagan 博士最低资助政策 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `cam-esrc-dtp-studentship` 剑桥 CAM-DTP ESRC 社科博士奖学金页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `capes-pipd-postdoc` CAPES 国内博士后计划（PIPD） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `cbs-economics-doctoral-fellowships-mpi` 马普集体物品研究所 × 科隆大学 经济学博士资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cea-dam-postdocs-2026-livret` CEA DAM 2026 博士后岗位手册 | ⚠️ | HTTP 503 |
| `cea-dam-theses-2026-livret` CEA DAM 2026 博士课题手册 | ⚠️ | HTTP 503 |
| `cea-drf-thesis-salary-info` CEA 论文博士合同说明（INSTN） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cees-uzh-fellowship` 苏黎世大学 CEES 东欧与欧亚研究员计划 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cemfi-phd-admissions` CEMFI 经济学博士项目 · 招生与奖学金（马德里） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cgu-studyintaiwan-scholarship-339` 长庚大学博士奖学金（Study in Taiwan 页） | ⚠️ | HTTP 525 |
| `che-intl-scholarship-programs` 以色列高教委（CHE）国际生奖学金项目总目录 | ⚠️ | HTTP 403 |
| `chem-imprs-ice-jena` IMPRS 生态系统化学通讯（马普化学生态所，耶拿） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cifre-anrt` CIFRE（法国企业联合培养博士）说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ciqus-vacancies` CiQUS 圣地亚哥大学化学研究中心招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cispa-cristal-lab-trustworthy-ai-phd-postdoc` CISPA CRISTAL 实验室 可信 AI 博士与博后招聘 | ⚠️ | HTTP 403 |
| `cmu-cee-phd-costs-funding` CMU 土木与环境工程博士费用与资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cmu-hcii-phd-fellowship` 卡内基梅隆大学人机交互研究所（HCII）PhD 招生与资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cmu-kantor-lab-openings` Kantor 课题组 · 卡内基梅隆大学 · 机器人 招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cmu-ml-phd-program` CMU 机器学习博士项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cmu-ri-doctoral-robotics` CMU 机器人研究所博士项目（含学费与生活津贴） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cnio-phd-programme` CNIO 博士项目（马德里国家癌症研究中心） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cnpq-pec-pg-chamada-16-2026` CNPq/CAPES/MRE 公共征集 16/2026 · PEC-PG 外国学生硕博奖学金（巴西） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `cnrs-cellule-sante` CNRS 健康跨学科博士合同 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cnrs-jobs` CNRS 招聘门户 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cocomo-strandburg-peshkin-phd-2027` Strandburg-Peshkin 组（CoCoMo）· 马普动物行为所/康斯坦茨大学 · 动物群体通讯与协调 招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cornell-kic-nanoscale-postdoc` 康奈尔 Kavli 研究所（KIC）纳米科学实验博士后奖学金 | ⚠️ | HTTP 403 |
| `csc-paris-cite-doctoral` 巴黎大学（Université Paris Cité）CSC 博士奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `csd-cmu-phd-admissions-2026` CMU 计算机科学系（CSD）博士招生与资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `csdms-coastal-jobs-wiki` CSDMS 海岸职位百科（Coastal Jobs） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cshl-bioai-phd` 冷泉港实验室 BioAI 博士项目（生物与人工智能） | ⚠️ | HTTP 403 |
| `cshl-fellows-program` 冷泉港实验室（CSHL）Fellows 独立研究员计划 | ⚠️ | HTTP 403 |
| `cshl-graduate-program` Cold Spring Harbor Laboratory 研究生项目（博士） | ⚠️ | HTTP 403 |
| `cshl-phd` Cold Spring Harbor Laboratory（CSHL）研究生博士项目 | ⚠️ | HTTP 403 |
| `cshl-sbs-phd-how-to-apply` 冷泉港实验室 CSHL 生物科学学院博士项目 · 申请与资助 | ⚠️ | HTTP 403 |
| `csiro-ai-for-missions-phd` CSIRO AI for Missions 博士奖学金（澳大利亚） | ⚠️ | HTTP 403 |
| `csiro-iphd-opportunities` CSIRO 工业博士（iPhD）项目机会 | ⚠️ | HTTP 403 |
| `csiro-iphd-program-research-opportunities` CSIRO iPhD 工业博士项目（研究机会列表） | ⚠️ | HTTP 403 |
| `csiro-postdoctoral-fellowships` CSIRO Postdoctoral Fellowships（含 CERC 研究员岗位） | ⚠️ | HTTP 403 |
| `csiro-postgraduate-studentships` CSIRO 研究生奖学金计划 | ⚠️ | HTTP 403 |
| `curie-ic-phd` Institut Curie 国际博士项目（IC-PhD，巴黎） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cyber-valley-jobs` Cyber Valley 职位总页（图宾根/斯图加特） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `daad-ainet-postdoc-network` DAAD AInet 国际 AI 早期职业研究者项目（Postdoc-NeT-AI） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `daad-china` DAAD 北京代表处 | ⚠️ | HTTP 503 |
| `daad-china-foerderprogramme-deutschland` DAAD 中国办公室 · 德国资助项目检索（面向中国学生） | ⚠️ | HTTP 503 → https://www.daad.org.cn/de/foerderung-finden/foerderprogramme-in-deutschland |
| `daad-dlr-research-fellowships` DAAD-DLR 研究奖学金（航空航天/能源/交通） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `daad-ifi-postdoc-ai-cs` DAAD IFI 研究奖学金（AI 与计算机科学国际流动项目，博后线） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `daad-international-programmes-db` DAAD International Programmes 数据库（英文博士项目筛选） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `daad-kc-wong-postdoc` DAAD-王宽诚博士后奖学金（中文页） | ⚠️ | HTTP 503 |
| `daad-phdgermany` DAAD PhDGermany 数据库 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `daad-phdgermany-programme-page` DAAD PhDGermany 项目说明页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `daad-prime-postdoc` DAAD PRIME 博士后研究项目（德国） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `daad-scholarship-db` DAAD 奖学金数据库 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `dan-david-society-tau` Dan David Society of Fellows（特拉维夫大学两年博后） | ⚠️ | HTTP 403 |
| `dartmouth-mellon-postdoc` Dartmouth Leslie Center 梅隆博士后（Mellon Postdoctoral Fellowships） | ⚠️ | HTTP 403 |
| `dartmouth-neukom-postdoc-fellows` 达特茅斯学院 Neukom 计算跨学科博士后研究员 | ⚠️ | HTTP 401 |
| `desy-doctoral-positions` DESY 博士研究主题与岗位（汉堡、采泽） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `desy-fellowship-exp-particle-physics` DESY Fellowships · 实验粒子物理博后（每年两轮） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `desy-fellowship-theoretical-particle-physics` DESY Fellowships · 理论粒子物理博后（每年一轮） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `desy-theory-phd-positions` DESY 理论物理组博士岗位（汉堡） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `dff-international-postdoc-grant` 丹麦 DFF 国际博士后资助 | ⚠️ | HTTP 406 |
| `dfk-paris-doctoral-contracts` 德国艺术史中心巴黎（DFK Paris）博士合同 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `dipc-severo-ochoa` DIPC Severo Ochoa 博士岗（圣塞巴斯蒂安） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `diw-graduate-center-phd` DIW Berlin Graduate Center 博士项目（经济学，柏林） | ⚠️ | HTTP 403 |
| `dlr-graduate-program` DLR 博士研究生培训计划（DLR Graduate Program） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `dsv-su-work-with-us` 斯德哥尔摩大学计算机与系统科学系（DSV）职位页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `duke-12-month-funding-news` 杜克大学研究生院博士 12 个月资助承诺 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-bme-phd-admissions` 杜克大学生物医学工程博士（BME PhD）招生与资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-chancellors-scholarship-biomed` Duke Chancellor's Scholarship（国际生生物医学博士） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-chemistry-phd-financial-support` Duke 化学系 · 博士生资助页（Financial Support） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-dmi-phd-funding` Duke Materials Institute(DMI)材料博士教育与资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-ece-phd-funding` 杜克大学电子与计算机工程（ECE）博士五年资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-econ-phd-funding` 杜克大学经济系博士资助页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-fuqua-phd` 杜克大学 Fuqua 商学院博士项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-math-phd-guaranteed-funding` 杜克大学数学系博士项目（五年保证资助） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-mems-phd-admissions` Duke Pratt MEMS(机械工程与材料科学)博士招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-phd-funding` 杜克大学博士五年资助保障 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-physics-phd-financial-support` Duke 物理系 · 博士生资助页（Financial Support） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `duke-seok-yong-lee-lab-postdoc` Seok-Yong Lee 课题组 · Duke University School of Medicine · 结构与膜生物学 博后招聘 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `eahn-fellowships-category` EAHN 欧洲建筑史网络奖学金公告 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `eco-n-leipzig-graduiertenkolleg` ECO-N 莱比锡博士培训组（Graduiertenkolleg） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ed261-paris-cite-3ch-cd` 巴黎西岱大学 ED 261（认知·行为）博士合同竞赛 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ed3c-doctoral-contract-terms` ED3C 大脑·认知·行为博士学校 博士合同（PAC 竞争分配）条款 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ed623-paris-cite-sse-cd` 巴黎西岱大学 ED 623（知识·科学·教育）博士合同 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ed624-paris-cite-sciences-societes-cd` 巴黎西岱大学 ED 624（社会科学）博士合同竞赛 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ehu-pifg-predoc` 巴斯克大学（UPV/EHU）研究组预博士合同 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `ehu-predoc-deialdiak` 巴斯克大学（UPV/EHU）博士前资助公告页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `eiffel-u-paris-2027` 法国 Eiffel 卓越奖学金 2027 校内申请说明（巴黎大学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `elte-stipendium-hungaricum` 匈牙利 Stipendium Hungaricum 博士项目（ELTE 页面） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ens-paris-saclay-cdsn` ENS Paris-Saclay 特定博士合同（CDSN） | ⚠️ | HTTP 503 |
| `eou-positions-opportunities` European Ornithologists' Union · 职位与机会公告（鸟类学博士/博后） | ⚠️ | HTTP 403 |
| `erc-repromech-mpi-heidelberg-phd` Max Planck Young Researchers Heidelberg ERC StG REPROMECH 博士岗位 | ⚠️ | HTTP 403 |
| `erc-research-in-germany-stg` Research in Germany：ERC Starting Grants 说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `erc-stg-2026-cnrs-awardees` CNRS 2026 年 ERC Starting Grant 获奖者名单 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `erc-uzh-postdoc-erc-cog` 苏黎世大学博后资助页：ERC Consolidator Grant | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ernst-mach-worldwide-news` Ernst Mach 奖学金（全球版）2027/28 轮公告（OeAD） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `es-fpu-2026` 西班牙 FPU 预博士合同（国家公告） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `es-juan-de-la-cierva-2026` 西班牙 Juan de la Cierva 2026 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `es-ramon-y-cajal-2026` 西班牙 Ramón y Cajal 2026 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `es-ub-predocs-ub` 巴塞罗那大学 PREDOCS-UB 预博士合同与研究停留 | ⚠️ | HTTP 403 → https://web.ub.edu/ca/web/beques-doctorat |
| `esrf-phd-conditions` 欧洲同步辐射装置（ESRF）· 博士生项目与招聘条件 | ⚠️ | HTTP 403 |
| `esrf-phd-programme` ESRF 欧洲同步辐射装置博士项目（PhD Programme） | ⚠️ | HTTP 403 |
| `essex-ahrc-dtp` 埃塞克斯大学 AHRC 博士培训伙伴（DTP）奖学金 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `essex-government-scholarships` 埃塞克斯大学政府系博士奖学金页 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `essex-leverhulme-sustainable-transitions` 埃塞克斯大学 Leverhulme 可持续转型博士中心奖学金 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `essex-scholarships-index` 埃塞克斯大学研究生奖学金总入口 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `eth-ai-center-doctoral-fellowships` ETH AI Center Doctoral Fellowships | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `eu-es-ramon-y-cajal-2026` 西班牙 Ramón y Cajal 2026 博后合同（BOE 公告） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `eura-jobs-opportunities` EURA 欧洲城市与区域研究协会职位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `euraxess-japan` EURAXESS Japan（欧日科研职位与流动信息） | ⚠️ | ReadTimeout（超时） |
| `eurofusion-engineering-grants` EUROfusion 工程资助（Engineering Grants） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `eutopia-cotutelle-programme-hub` EUTOPIA 联合培养（co-tutelle）博士项目总页 | ⚠️ | HTTP 503 |
| `exactus-turku` EXACTUS 图尔库大学自然科学博士项目（芬兰） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `faraday-battery-phd-studentships` 法拉第研究所电池 PhD/EngD 奖学金（英国合作高校） | ⚠️ | HTTP 403 |
| `fbk-international-phd` 布鲁诺·凯斯勒基金会（FBK）国际博士项目 | ⚠️ | HTTP 403 |
| `federation-hdr-scholarships` Federation University 研究生（HDR）奖学金总页 | ⚠️ | HTTP 403 |
| `fhi-mpg-open-positions` 马普学会 Fritz Haber 研究所（FHI）招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ford-predoctoral-fellowship-sfsu` Ford Foundation Predoctoral Fellowship（经高校页面介绍） | ⚠️ | HTTP 403 → https://www.sfsu.edu/departments/fellowships |
| `forhistiur-stellenanzeigen` ForHistIur 法律史职位公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `forrest-research-fellowships` Forrest 研究基金会博士后奖学金（西澳） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `forte-starting-grants-2026` Forte 瑞典健康与福利研究理事会 Starting Grants 2026 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fr-culture-contrats-doctoraux-architecture` 法国文化部建筑、城市与景观博士合同（Contrats doctoraux） | ⚠️ | HTTP 403 |
| `fr-ens-csc-call-2024` ENS Paris-Saclay · CSC 博士资助通知 | ⚠️ | HTTP 503 |
| `fr-ens-lyon-csc` ENS de Lyon CSC 博士资助 | ⚠️ | HTTP 403 |
| `fr-implanteus-eur-theses` Implanteus（阿维尼翁大学 EUR）2026–2029 博士合同课题 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fr-insa-lyon-utt-csc` INSA Lyon × UTT CSC 全额博士项目 | ⚠️ | HTTP 503 |
| `fr-lille-engsys-phd` 里尔大学 ED ENGSYS · 博士申请与选拔页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fr-lille-engsys-thesis-funding-2026` 里尔大学 ENGSYS 博士资助征集汇总（2026） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fr-paris-cite-csc-appel-2026` 巴黎城市大学 · CSC 博士征集 2026（PDF） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fr-paris-ed562-funding` 巴黎大学 ED562 博士资助说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fraunhofer-individual-doctoral-projects` Fraunhofer 个人博士项目（Individual Doctoral Projects） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fred-hutch-graduate-program` Fred Hutch 与华盛顿大学联合分子与细胞生物学博士项目 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fredhutch-postdoc-programs` Fred Hutch 博士后项目总览 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fwo` FWO（Research Foundation – Flanders） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fwo-junior-postdoc` FWO 比利时初级博士后奖学金（Junior Postdoctoral） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fwo-phd-fundamental` FWO 博士研究员奖学金（基础研究，佛兰德） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fwo-senior-postdoc` FWO 比利时高级博士后奖学金（Senior Postdoctoral） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `g-evol-muenster-open-phd` G-Evol 开放博士岗位列表（明斯特大学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `gal-predoc-usc` 加利西亚大区预博士资助（含 USC） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `gambling-harm-promovendus-nl` 蒂尔蒙大学 Tranzo 博士岗位：预防赌博伤害（promovendus） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gatech-ae-postdoc-fellowship` Georgia Tech 航空航天学院 AE Post-Doc Fellowship（博士后研究员计划） | ⚠️ | HTTP 503 |
| `gatech-eas-graduate-financial-assistance` 佐治亚理工学院地球与大气科学研究生资助 | ⚠️ | HTTP 503 |
| `gatech-math-financial-aid` 佐治亚理工数学系博士资助 | ⚠️ | HTTP 503 |
| `gatech-me-funding-ga-gta` 佐治亚理工学院机械工程博士资助（GRA/GTA） | ⚠️ | HTTP 503 |
| `gatech-me-graduate-financial-aid` Georgia Tech 机械工程研究生资助（逐年承诺） | ⚠️ | HTTP 503 |
| `gatech-physics-financial-support` 佐治亚理工物理系财务支持 | ⚠️ | HTTP 503 |
| `gih-sport-doctoral-studentships` 瑞典体育与健康科学学院（GIH）运动科学博士岗位 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gks` Global Korea Scholarship（GKS） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `gks-2027-notice-list` GKS 2027 年度公告列表（NIIED / Study in Korea） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `green-cdt-nuclear-sheffield` GREEN 核能博士培训中心（谢菲尔德牵头） | ⚠️ | HTTP 503 → https://sheffield.ac.uk/materials/postgraduate/phd-study/centre-doctoral-training-nuclear-energy-green |
| `gsas-harvard-natsci-support` 哈佛 GSAS 自然科学与工程博士资助保障 | ⚠️ | HTTP 403 |
| `gsi-hgs-hire-graduate-school` GSI 亥姆霍兹重离子研究中心 HGS-HIRe for FAIR 研究生院 | ⚠️ | HTTP 503 → https://hgs-hire.de/ |
| `gsnz-student-opportunities` 新西兰地球科学学会（GSNZ）学生机会 | ⚠️ | HTTP 403 |
| `gu-cul-doctoral-school` 哥德堡大学 CUL 研究生院（教育科学/教师研究方向） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gu-ocean-vacancies` 哥德堡大学海洋中心招聘页（Ocean vacancies） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gu-sahlgrenska-doctoral-studies` 哥德堡大学 Sahlgrenska 学院博士培养与招生说明 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gu-vacancies` 哥德堡大学全校职位页（博士岗） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gulbenkian-armenian-studies-phd` 古本江基金 · 亚美尼亚研究奖学金（博士研究） | ⚠️ | HTTP 403 |
| `gurdon-wellcome-masters-phd` Gurdon Institute（剑桥）Wellcome Masters+PhD 发育生物学项目 | ⚠️ | HTTP 403 |
| `hague-academy-doctoral-scholarship` 海牙国际法学院课程与博士奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `harvard-gsas-bbs` 哈佛 GSAS 生物与生物医学科学博士项目（BBS） | ⚠️ | HTTP 403 |
| `harvard-gsas-fas-humanities-funding` 哈佛 GSAS 文理学院人文社科博士资助（含东亚语言文明 EALC） | ⚠️ | HTTP 403 |
| `harvard-gsas-phd-financial-aid-page` Harvard GSAS 博士资助页 | ⚠️ | HTTP 403 |
| `harvard-gsas-phd-funding-news` Harvard GSAS 博士资助扩展公告 | ⚠️ | HTTP 403 |
| `helsinki-collegium-arts-postdoc` 赫尔辛基高等研究院艺术博士后 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `herbert-miami-marketing-phd` University of Miami Herbert 商学院营销学博士 | ⚠️ | HTTP 403 |
| `hku-cs-how-to-apply-2027` HKU 计算机科学系 2027 年研究型博士申请指南 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `hku-cs-phd-admissions` HKU 计算与数据科学学院 PhD/MPhil 招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `hku-math-pg` HKU 数学系研究生申请页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `hubrecht-hipp` Hubrecht 国际博士项目（HIPP，乌得勒支） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `huji-csc-phd-scholarship-pdf` CSC 与希伯来大学（HUJI）博士奖学金项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-csc-scholarship` 希伯来大学 CSC–HUJI 联合奖学金（中国籍博士/博后） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-doctoral-research` 希伯来大学国际办公室：博士研究 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-frieberg-postdoc-s42` 希伯来大学 Louis Frieberg 东亚研究博士后（中国、日本、韩国、蒙古） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-funding-opportunities` 希伯来大学国际生资助机会汇总 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-imric-positions` 希伯来大学医学研究所（IMRIC）职位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-leonard-davis-postdoc` 希伯来大学 Leonard Davis 国际关系研究所博士后（安全、国际政治经济、外交） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-mandel-scholarships-page` 希伯来大学 Mandel 学院奖学金与资助页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-open-calls` 希伯来大学国际办公室学者奖学金与博士后征集总页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-postdoc-fellowships-2027` 希伯来大学博士后奖学金（2027–28 学年，Scholarship Portal 申请） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `huji-racah-international-students` 希伯来大学 Racah 物理研究所国际学生与博士资助说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `iapetus2-nerc-dtp` IAPETUS2 NERC 博士培训伙伴 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `icerm-postdocs` ICERM（布朗大学）博士后项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `icfo-phd-fellowships` ICFO 光子科学研究所国际博士奖学金（巴塞罗那） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `icm-csic-inphinit-hosts` ICM-CSIC INPhINIT 博士候选人接收公告（巴塞罗那） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `icm-csic-pif-phd-calls` ICM-CSIC（巴塞罗那海洋科学研究所）PIF 全额资助博士岗位 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `icmat-severo-ochoa-fpi-past` ICMAT Severo Ochoa 博士研究奖学金（FPI，马德里） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `idealab-language-brain-doctorate` IDEALAB 语言与大脑实验研究国际博士项目（波茨坦·格罗宁根·麦考瑞） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `idrc-idra-doctoral-awards` IDRC 国际博士研究奖（Universities Canada） | ⚠️ | HTTP 403 |
| `ieb-beatriu-de-pinos` Beatriu de Pinós 博士后奖学金（IEB 巴塞罗那经济学院/UB 推荐） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ieee-eds-phd-student-fellowship` IEEE 电子器件学会（EDS）博士生奖学金 | ⚠️ | ReadTimeout（超时） |
| `ieee-npss-graduate-scholarship` IEEE 核与等离子体科学学会（NPSS）研究生奖学金 | ⚠️ | ReadTimeout（超时） |
| `ieee-photonics-graduate-scholarship` IEEE Photonics Society 研究生奖学金（Graduate Student Scholarship） | ⚠️ | HTTP 403 |
| `ieee-photonics-gs-scholarship` IEEE Photonics Society 研究生奖学金（Graduate Student Scholarship） | ⚠️ | HTTP 403 |
| `ieee-vis-positions` IEEE VIS Open Positions 邮件列表 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ifom-cancer-biology-phd` IFOM 癌症生物学博士项目（米兰） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ift-madrid-cosmo-job-offers` 马德里 IFT 宇宙学组招聘与职位列表 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ift-madrid-predoctorales` IFT 马德里（UAM-CSIC）预博士合同与奖学金页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `igbmc-job-offers` IGBMC（斯特拉斯堡）招聘与职位页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `igbmc-thesis-internships` IGBMC 博士课题与实习页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `iitkgp-rolling-phd` IIT Kharagpur 滚动制博士招生 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `illinois-ece-sarwate-fellowship` UIUC ECE Sarwate 研究生奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `illinois-grainger-guarantee` UIUC 工学院博士五年资助保障 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imcbio-igbmc-phd` IMCBio 国际博士项目（斯特拉斯堡大学研究生院，IGBMC 等实验室） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `imprs` International Max Planck Research Schools（IMPRS） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-astrophysics-lmu` IMPRS on Astrophysics（LMU 慕尼黑 / MPE、MPA、ESO 联合国际研究生院） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-bi-official-how-to-apply` IMPRS-BI（生物智能国际马普研究生院，慕尼黑/Seewiesen）· 官方申请页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-cbp-call-for-applications` IMPRS-CBP 马普国际研究生院招生页（法兰克福/美因茨） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-coni-leipzig` IMPRS 认知神经影像（莱比锡 MPI CBS） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-cpqm-quantum-materials` IMPRS-CPQM 量子材料化学与物理国际博士学院（MPI 固体化学物理所 / TU Dresden / St Andrews） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-evolbio-max-planck` IMPRS EvolBio（马普进化生物学国际博士项目，普伦/基尔） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-global-multiplicity-halle` IMPRS "Global Multiplicity"（MPI 社会人类学 + 哈勒/莱比锡/埃朗根大学）博士项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-gravity-aei-potsdam` IMPRS Gravity at the Extreme（AEI，波茨坦/汉诺威） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-hd-astro-heidelberg` IMPRS-HD 天文与宇宙物理（海德堡） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-idi-berlin-call` IMPRS-IDI 感染生物学国际博士项目征集（马普感染生物学所等） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-life-admission` IMPRS LIFE（马普人类发展研究所，柏林） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-mfo-tuebingen` IMPRS「From Molecules to Organisms」（图宾根） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-ml` IMPRS-ML 分子生命科学国际研究生院（慕尼黑） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-mmfd-tuebingen-info` IMPRS-MMFD 图宾根 5 年 MSc/PhD 信息日页（马普生物控制论所） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-molecular-plant-science` IMPRS Molecular Plant Science（波茨坦，马普分子植物生理所） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-neuro-goettingen` IMPRS Neurosciences（哥廷根） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-phds-csde-fellowship` IMPRS-PHDS 人口科学博士奖学金（马普人口研究所） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-plant-breeding-cologne-application` Max Planck 植物育种研究所 IMPRS（科隆）博士申请入口 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-qbee-konstanz` IMPRS-QBEE（康斯坦茨大学 × 马普动物行为所） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-qdc-dresden` IMPRS Quantum Dynamics and Control（德累斯顿） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-stns-halle-nise` IMPRS-STNS 博士项目（马普微结构物理研究所 NISE 部门，哈勒） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-tp-application` IMPRS-TP 马普国际研究生院（申请页） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-ufast-hamburg` IMPRS UFAST（汉堡超快成像与结构动力学国际马普研究生院） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ims-csc-scholarship` 分子科学研究所（IMS）CSC 博士奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imt-lucca-phd-admissions` IMT 高等研究院（Lucca）博士招生页（Systems Science / MBHT / Cultural Systems / CySec 等） | ⚠️ | HTTP 403 |
| `imtlucca-phd-programmes-admissions` IMT 卢卡高等研究院 · 博士项目招生总页（Systems Science / Cultural Systems） | ⚠️ | HTTP 403 |
| `in-alicante-job-offers` 阿利坎特神经科学研究所（IN, CSIC-UMH）岗位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `innovation-fund-denmark-industrial-phd` Innovation Fund Denmark 工业博士（Industrial PhD） | ⚠️ | HTTP 454 |
| `institut-agro-phd-schools` L'Institut Agro 博士学院与博士项目（法国） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `institut-curie-ic-phd` 居里研究所国际博士项目 IC-PhD（巴黎） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `instn-cea-theses` INSTN 博士与博后课题清单（CEA） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ip-paris-csc-joint` IP Paris 与 CSC 联合博士资助项目 | ⚠️ | HTTP 403 → https://www.ip-paris.fr/en/education/useful-information/international/cooperation-china |
| `ipp-yourphd-rolling` 马普等离子体物理研究所（IPP）博士申请入口（YourPhD） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `irb-barcelona-intl-phd-fellowships` IRB Barcelona 国际博士奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `irb-drive-doctoral-fellowships` IRB Barcelona × IRB-DRIVE 国际博士奖学金（巴塞罗那大学/庞培法布拉大学学位） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ismrm-career-postdocs` ISMRM 职业中心：磁共振博后与研究职位 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `iucaa-phd-inat` IUCAA 博士项目（INAT/JEST 入学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `iuem-brest-recruitment` 布雷斯特欧洲海洋研究所（IUEM）招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ivado-postdoc-funding` IVADO 博士后研究资助项目（魁北克） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `jobrxiv` jobRxiv | ⚠️ | HTTP 403 |
| `jsmc-jena` 耶拿微生物通讯研究生院（JSMC） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `kaist-coe-phd-stipend` KAIST 工学院博士学费减免与生活费说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `kaist-innocore-postdoc` KAIST InnoCORE 全球博士后计划（AI+S&T） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `kaist-mathsci-employment` KAIST 数理科学系英文招聘页（教授与博后） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `kaist-multimodal-ai-admissions` KAIST 多模态 AI 实验室招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `kaist-paik-cogi-openings` Sang-Bum Paik 课题组（CoGI）· KAIST · 计算神经科学/神经 AI 招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `kas-auslaender-promotion` 康拉德·阿登纳基金会（KAS）外国博士生奖学金（2026 指南） | ⚠️ | HTTP 403 |
| `kavli-ipmu-postdoc` Kavli IPMU 博士后研究员（PD 计划） | ⚠️ | HTTP 403 |
| `kempner-research-fellowship` Kempner Research Fellowship（哈佛 Kempner 研究所） | ⚠️ | HTTP 403 |
| `kemri-wellcome-phd-studentships` KEMRI-Wellcome Trust 博士奖学金（Kilifi / Nairobi，官方招聘门户） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `kist-hakyeon-joint-phd` KIST 学·研协同研究硕博（统合）课程招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `kist-school-ust-degree-admission` KIST 学院（UST KIST School）学位课程招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `kopri-fellowship` 韩国极地研究所（KOPRI）访问学者奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ksu-postdoc` KSU 沙特国王大学全职博士后 | ⚠️ | HTTP 403 |
| `kth-architecture-doctoral-funding` KTH 建筑学博士申请与资助规则 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `kth-energy-phd-studies` KTH 能源与环境系统博士培养 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `kth-ericsson-industrial-phd` KTH × Ericsson 工业博士（SSF 资助） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `kth-how-to-apply-phd` KTH 如何申请博士（受雇博士岗位入口说明） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `kth-jobs` KTH 皇家理工 Vacancies | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `kth-vacant-doctoral` KTH 空缺博士岗位汇总（每年约九次发布） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `kth-vehicle-maritime-aerospace-phd` KTH 车辆、海洋与航空航天工程博士项目 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `lbl-als-collaborative-postdoc` LBNL ALS 合作博士后奖学金（Advanced Light Source） | ⚠️ | HTTP 403 |
| `lebesgue-math-phd-grants` Henri Lebesgue 数学中心博士资助（雷恩、南特、布雷斯特等实验室） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `leibniz-graduate-schools-rig` 莱布尼茨研究生院（Leibniz Graduate Schools）奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `leibniz-individual-doctoral-projects` Leibniz 个人博士项目（Individual Doctoral Projects） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `leipzig-gsgas-daad` 莱比锡大学 GSGAS DAAD 研究生院奖学金（GSSP） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lesc-cnrs-contrats-doctoraux-2026` LESC（CNRS 民族学与比较社会学实验室）博士合同 2026 | ⚠️ | HTTP 503 |
| `lille-doctoral-funding-2026` 里尔大学博士资助汇总（2026 年附件 PDF） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lille-institutional-funding` 里尔大学博士院校资助国际生选拔 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lmb-cambridge-scholarships` MRC LMB 剑桥奖学金（LMB Cambridge Scholarship，面向海外学生） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lmb-mrc-studentship` MRC LMB 博士 studentship（剑桥学生资助页） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lmb-phd` MRC 分子生物学实验室（LMB）PhD | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lorraine-isite-saps-cd-2026` 洛林大学 iSITE Lorraine · SAPS 方向博士合同征集（2026） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lorraine-sjpeg-cd` 洛林大学 ED SJPEG（法经政管）博士合同 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lsz-graduate-school` Life Science Zurich Graduate School | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lszgs-track1` 生命科学苏黎世研究生院（LSZGS，ETH 与苏黎世大学）博士申请入口 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ltu-creaternity-doctoral-school` 吕勒奥理工大学 Creaternity 博士研究员岗位（可持续材料与循环经济） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `luce-acls-china-studies` Luce/ACLS 中国研究项目奖学金 | ⚠️ | HTTP 403 |
| `luiss-phd-admissions` Luiss Guido Carli 博士项目招生入口（Data Science / Economics / Law & Business / Management / Politics） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `made4manufacturing-cdt` MADE4Manufacturing EPSRC CDT（谢菲尔德，EngD/PhD 全奖） | ⚠️ | HTTP 503 |
| `marshall-usc-phd-funding` 南加州大学 Marshall 商学院博士项目资助 | ⚠️ | HTTP 503 |
| `masts-vacancies` MASTS 苏格兰海洋科学网络职位与博士公告 | ⚠️ | HTTP 403 |
| `mat-faraday-institution-phd-training` 法拉第研究所博士培训项目（电池与储能） | ⚠️ | HTTP 403 |
| `mat-sheffield-energy-storage-phd` 谢菲尔德大学储能全额资助博士（Energy 2050） | ⚠️ | HTTP 503 |
| `mathjobs` MathJobs（AMS） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `matse-illinois-phd` UIUC MatSE 材料科学与工程博士 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `max-planck-school-cognition-application` Max Planck School of Cognition · 博士项目申请页（2027 年秋季入学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `max-planck-schools` Max Planck Schools（Cognition / Matter to Life / Photonics） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mbl-whitman-fellowship` 海洋生物实验室（MBL）Whitman 中心研究员计划 | ⚠️ | HTTP 403 |
| `mcgill-csc-joint` 麦吉尔大学 CSC 联合博士奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mcgill-csc-joint-doctoral` 麦吉尔大学（McGill）CSC 联合奖学金（博士） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mcgill-ding-lab-phd-2026` McGill Ding Lab（Jun Ding）· McGill 大学 · 单细胞多组学/AI 药物 招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mcgill-pharma-stipend` McGill 药学院研究生最低津贴与学费补助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mcgill-postdoc-funding-portal` 麦吉尔大学研究生与博士后研究院 · 博士后资助机会汇总 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mcmaster-kinesiology-funding` 麦克马斯特大学 运动学研究生常见问题（资助说明） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `medunigraz-phd-program` 格拉茨医科大学博士项目（分子医学、TIMO、TRPC.at 等） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `miami-first-year-biomedical` 迈阿密大学米勒医学院博士第一年项目（生物医学科学）资助 | ⚠️ | HTTP 403 |
| `miami-um-fellowship` 迈阿密大学 UM Fellowship（研究生院） | ⚠️ | HTTP 403 → https://www.grad.miami.edu/about/costs-fellowships-and-other-funding/fellowships,-financial-aid,-and-other-funding-opportunities/graduate-school-fellowships-and-scholarships/um-fellowship/index.html |
| `middlesex-senss-studentships` ESRC SENSS 博士奖学金（埃塞克斯大学牵头的社会科学 DTP） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mit-bcs-phd` MIT 脑与认知科学系（BCS）博士项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mit-biological-engineering-phd` MIT 生物工程博士 | ⚠️ | HTTP 403 |
| `mit-dusp-phd-funding` MIT 城市研究与规划系（DUSP）博士 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mit-fellowship-stipend-ay2027` MIT 研究生 Fellowship 标准月薪（AY2027，2026-27 学年） | ⚠️ | HTTP 403 |
| `mit-media-lab-mas-phd` MIT Media Lab 媒体艺术与科学（MAS 转 PhD） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mit-microbiology-phd` MIT 微生物学博士 | ⚠️ | HTTP 403 |
| `mit-polisci-phd-funding-faq` MIT 政治学系博士资助政策（官方 FAQ） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mit-sloan-phd-program` MIT 斯隆管理学院博士项目（研究生教育办公室入口） | ⚠️ | HTTP 403 |
| `mlai-studyinaustria-ista` ISTA 全额资助博士岗（奥地利留学门户） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `molgen-mpimg-careers` 马普分子遗传学研究所（MPIMG）工作与学习页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `monash-animal-behaviour-evolutionary-ecology` 莫纳什大学动物行为与进化生态学全额奖学金 | ⚠️ | HTTP 403 |
| `mount-sinai-icahn-phd-intl` 西奈山伊坎医学院国际学生资助页（生物医学科学与神经科学博士） | ⚠️ | HTTP 403 |
| `mpg-bachelors-fast-track-phd` 马普学会 · 本科生直通博士（IMPRS 快速通道奖学金） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpg-jobboard` Max Planck Society Job Board | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpg-postdocs-program` 马普学会（Max Planck）博士后门户 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpg-susmat-jobs-page` 马普可持续材料研究所（MPI-SusMat）招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpgc-qm-application-portal` Max Planck Graduate Center for Quantum Materials (MPGC-QM) · 官方申请页（2027 年秋季入学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpgc-qm-phd-2026` 马普量子材料研究生中心（MPGC-QM）全额资助博士岗位 2026 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-animal-behavior-job-offers` 马普动物行为研究所（康斯坦茨/雷道尔夫策尔）官方招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-cbg-imprs-celldevosys` IMPRS-CellDevoSys 博士项目（马普分子细胞生物学与遗传学研究所，德累斯顿） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-cbs-leipzig-jobs` 马普人类认知与脑科学研究所招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-ds-living-matter-phd-w091` 马普动力学与自组织研究所活性物质 PhD 岗位（MPIDS-W091） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-empirical-aesthetics-institute` 马普经验美学研究所（无统一研究生院，按课题组招生） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-fkf-job-openings` MPI 固体研究所（斯图加特）招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-marburg-open-positions` 马普陆地微生物研究所（MPI Marburg）招聘总页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-multidisciplinary-sciences-jobs` 马普多学科科学研究所（MPI-NAT，哥廷根）招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-political-social-science-phd` 马普政治与社会科学研究所博士岗位渠道 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-private-law-doctoral-candidates` 马普外国与国际私法研究所博士候选人 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-sp-postdoc-phd-positions` Max Planck 信息安全与隐私研究所（MPI-SP）博后与博士招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpi-susmat-admission` 马普可持续材料研究所（MPI-SusMat）博士招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpia-imprs-heidelberg` 海德堡马普天文研究所（MPIA）IMPRS 页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpib-jobs-page` Max Planck Institute for Human Development 招聘页（柏林） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpic-ai-molecular-phd-postdoc` 马普化学研究所（MPIC）AI 驱动分子建模博士/博后岗位（Yafang Cheng 组） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpip-mainz-graduate-education` 马普高分子研究所（MPIP）研究生培养与博士招生说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpip-mainz-landfester-jobs` 马普高分子研究所 Landfester 课题组招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpipz-imprs-open-projects` 科隆马普植物科学 IMPRS 当前开放课题 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpq-job-offers-phd-postdoc` 马普量子光学研究所（MPQ）职位页：博士与博后 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mps-matter-to-life` Max Planck School Matter to Life（MSc/PhD 一体化） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mps-matter-to-life-integrated-msc-phd` Max Planck School Matter to Life · 硕博连读（2 年硕士 + 3 年博士） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpsc-cognition` 马普认知学院（Max Planck School of Cognition，莱比锡）国际博士项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpsp-photonics-application` Max Planck School of Photonics 博士申请页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mrc-impact-midlands-dtp` MRC AIM 博士培训项目（伯明翰/莱斯特/诺丁汉） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `munich-aerospace-doctoral-scholarships` Munich Aerospace 博士奖学金（TUM 与慕尼黑联邦国防军大学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `naoj-fellow-program` 国立天文台 NAOJ Fellow 与项目助理教授 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `nber-postdoc-wealth-inequality` NBER 财富与收入不平等博士后 | ⚠️ | HTTP 403 → https://www.nber.org/post-doctoral-fellowship-wealth-and-income-inequality-0 |
| `nbi-copenhagen-phd-listings` 哥本哈根大学尼尔斯·玻尔研究所（NBI）· 博士职位列表 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `nccr-catalysis-boost-fellowships` NCCR Catalysis Boost 博士奖学金（面向女性研究者） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `ncku-studyintaiwan-scholarship-434` 成功大学（NCKU）国际博士生奖学金（Study in Taiwan 页） | ⚠️ | HTTP 525 |
| `ncu-studyintaiwan-scholarship-29` 中央大学博士奖学金（Study in Taiwan 页） | ⚠️ | HTTP 525 |
| `ndseg-fellowship` NDSEG Fellowship（美国国防部） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `nextstep-esrf-ill-cofund` NEXTSTEP 博士项目（ESRF 与 ILL，MSCA COFUND） | ⚠️ | HTTP 403 → https://www.esrf.fr/home/UsersAndScience/the-phd-programme-at-the-esrf/nextstep.html |
| `nibb-cellular-dynamics-recruit` 基础生物学研究所（NIBB）细胞动力学研究室招聘 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `nidirect-dfe-pgr-scheme` 北爱尔兰经济部（DfE）博士奖学金 | ⚠️ | HTTP 503 → https://www.nidirect.gov.uk/articles/department-economy-postgraduate-researcher-pgr-scheme |
| `nips-phd-scholarship` 生理学研究所（NIPS）SOKENDAI 博士奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `nl-academictransfer-phd-guide` AcademicTransfer · 荷兰读博指南（带薪岗位 vs 奖学金岗位） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `nl-tudelft-radiation-science-vacancies` 代尔夫特理工大学辐射科学与技术系职位（博士雇员） | ⚠️ | HTTP 403 → https://www.tudelft.nl/tnw/over-faculteit/afdelingen/radiation-science-technology/about-us/vacancies |
| `nnf-ias-health-sustainability-fellowship` NNF-IAS 健康与可持续发展研究员（北欧四所高等研究院联合博后） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `nord-university-phd-business` Nord 大学商学院博士项目（挪威） | ⚠️ | HTTP 403 |
| `nrc-canada-postdoc` 加拿大国家研究理事会（NRC）Luise and Gerhard Herzberg 博士后奖学金 | ⚠️ | HTTP 403 |
| `nrc-research-associateship` NRC Research Associateship Programs（联邦实验室博士后） | ⚠️ | HTTP 403 |
| `ntnu-physics-intl-admissions` 台湾师范大学物理系国际生招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ntu-ai-for-x-postdoc` NTU AI-for-X 博士后奖学金（NRF 联合资助） | ⚠️ | ReadTimeout（超时） |
| `nwo-rubicon-2026` NWO Rubicon 博后流动资助（荷兰，NWO 官方项目页） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `oeaw-apart-gsk` ÖAW APART-GSK（奥地利科学院·人文社科博后） | ⚠️ | HTTP 403 → https://www.oeaw.ac.at/en/stipendien/fellowships/apart-gsk |
| `oeaw-apart-mint` ÖAW APART-MINT（奥地利科学院·数理/自然/工程/医学早期博后） | ⚠️ | HTTP 403 → https://www.oeaw.ac.at/en/stipendien/fellowships/apart-mint |
| `oeaw-doc-fellowship` ÖAW DOC 博士奖学金（奥地利科学院） | ⚠️ | HTTP 403 → https://www.oeaw.ac.at/en/stipendien/fellowships/doc |
| `oeaw-post-doctrack` 奥地利科学院 Post-DocTrack | ⚠️ | HTTP 403 → https://www.oeaw.ac.at/en/stipendien/fellowships/post-doctrack |
| `ohio-state-ece-funding` Ohio State ECE 博士资助 | ⚠️ | HTTP 403 |
| `oxford-gresearch-scholarship` G-Research 研究生奖学金（牛津数学所） | ⚠️ | HTTP 403 |
| `paris-cite-ed562-contrat-2026` 巴黎城市大学 ED562 博士合同公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `penn-gse-phd-funding` 宾夕法尼亚大学教育学院博士资助 | ⚠️ | HTTP 403 |
| `penn-state-philosophy-phd-funding` Penn State 哲学系博士资助与支持 | ⚠️ | HTTP 403 |
| `penn-state-political-science-funding` 宾州州立大学政治学系资助 | ⚠️ | HTTP 403 |
| `pi-academic-jobs-aggregator` Perimeter Institute 学术岗位聚合页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-42-ciclo-bando` 都灵理工第 42 周期博士招生公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-csc-call` 都灵理工大学 CSC 博士预选 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-csc-phd` 都灵理工大学（Politecnico di Torino）CSC 博士合作项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-dbdmg-phd-opportunities` 都灵理工大学 DBDMG 组 · PhD 机会分类页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-dottorato-42-second-session` 都灵理工大学第 42 周期博士招生第二批次 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-msca-doctoral-networks-2026` 都灵理工大学 MSCA 博士网络 2026 招生入口 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-national-phd-programmes` 都灵理工国家级博士项目（含 AI） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-phd` 都灵理工博士招生公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polito-phd-42nd-cycle-funded-positions` 都灵理工大学（Politecnico di Torino）第42周期博士岗位逐项更新表 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polyu-yi-zhang-group` PolyU 张毅课题组 · 博士、MPhil 与博后招生 | ⚠️ | HTTP 403 |
| `population-europe-study-opps` Population Europe 研究与职业机会板（人口学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `porsche-industrial-doctorate` 保时捷博士项目（Doktorarbeit bei Porsche） | ⚠️ | HTTP 403 |
| `portsmouth-cosmology-astro-phd` 朴茨茅斯大学宇宙学与天体物理博士（ICG） | ⚠️ | HTTP 403 → https://www.port.ac.uk/study/courses/postgraduate-research/pgr-cosmology-and-astrophysics |
| `portsmouth-intl-phd-studentships` 朴茨茅斯大学面向国际生的博士奖学金 | ⚠️ | HTTP 403 → https://www.port.ac.uk/study/postgraduate-research/funding-your-research-degree/phd-studentships-for-international-students |
| `portsmouth-phd-scholarships` 朴茨茅斯大学 · 博士奖学金页面 | ⚠️ | HTTP 403 |
| `potsdam-clp-positions` 波茨坦大学计算语言学实验室（CLP）岗位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `potsdam-job-advertisements` 波茨坦大学职位公告总页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `print4life-dn-network` Print4Life 博士网络（生物医学增材制造） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `psi-hr-higher-education` PSI 博士生页面（Doctoral Students） | ⚠️ | HTTP 403 → https://www.psi.ch/en/hr/higher-education |
| `psi-job-opportunities` PSI 保罗谢尔研究所招聘总页（含博士岗） | ⚠️ | HTTP 403 |
| `psi-lac-work-with-us` PSI 气溶胶实验室（LAC）招聘与自荐入口 | ⚠️ | HTTP 403 |
| `psi-lms-openings` PSI 材料理论模拟组（LMS）岗位 | ⚠️ | HTTP 403 |
| `psi-lnq-open-positions` PSI 量子纳米科学组（LNQ）岗位 | ⚠️ | HTTP 403 |
| `psi-phds-careercenter` 瑞士保罗谢尔研究所 PSI 博士与博后页 | ⚠️ | HTTP 403 → https://www.psi.ch/en/hr/job-opportunities |
| `psi-sinq-open-positions` PSI SINQ 中子源博士岗位 | ⚠️ | HTTP 403 |
| `psl-math-doctoral-contracts` PSL 数学与应用研究生项目博士合同（2026 批次） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `qt-eu-jobs` Quantum Flagship 量子技术岗位 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `raeng-research-fellowship-sheffield` 英国皇家工程院研究员（RAEng Research Fellowship，谢菲尔德校内流程） | ⚠️ | HTTP 503 |
| `ramon-areces-postdoc-abroad-no` Fundación Ramón Areces 海外博士后进修（生命与材料科学，不适用） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `research-in-germany-phd-portals` Research in Germany 博士岗位招聘门户汇总 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `riken-chromdyna-recruitment` RIKEN 化学动力学研究组招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `riken-rqc-career-opportunities` 理研（RIKEN）量子计算中心招聘页（含 IPA 国际项目） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `rki-berlin-global-health-phd` 柏林全球卫生博士项目（RKI，英文授课，每年约 15 人） | ⚠️ | HTTP 403 |
| `rug-werkenbij-all-vacancies` 格罗宁根大学（RUG）全部职位（werkenbij） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `sarchi-cosmopolitan-karoo-postgrad` SARChI 研究主席项目研究生与博后机会（Cosmopolitan Karoo） | ⚠️ | ReadTimeout（超时） |
| `sauder-ubc-phd-financial-support` UBC Sauder 商学院博士（PhD in Business Administration）资助说明 | ⚠️ | HTTP 502 |
| `schlumberger-faculty-future` Schlumberger Foundation Faculty for the Future（女性 STEM 博士奖学金） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `scilifelab-careers` SciLifeLab 职位页（瑞典） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `scilifelab-ddls-opportunities` DDLS 研究学院职位入口（SciLifeLab / KAW 资助） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `scilifelab-ddls-postdoc` SciLifeLab DDLS 数据驱动生命科学博士后 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `scilifelab-pulse-postdoc-programme` SciLifeLab PULSE 博士后计划（学术与创业双轨，MSCA COFUND） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `scripps-research-phd` Scripps Research 研究生院博士资助 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `serbia-world-in-serbia-scholarship` 塞尔维亚政府奖学金 World in Serbia | ⚠️ | HTTP 503 |
| `sfi-swiss-finance-phd` Swiss Finance Institute 金融学博士项目（SFI，瑞士多校联合） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `sgbm-freiburg` 弗赖堡 Spemann 生物与医学研究生院（SGBM） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `sheffield-csc-phd` 谢菲尔德大学 Sheffield–CSC 博士奖学金 | ⚠️ | HTTP 503 |
| `sheffield-csc-scholarship` 谢菲尔德大学–CSC 博士奖学金项目 | ⚠️ | HTTP 503 → https://sheffield.ac.uk/postgraduate/phd/scholarships/csc |
| `sheffield-energy-storage-cdt` 谢菲尔德能源储存 EPSRC CDT 全额博士（能源 2050 研究所） | ⚠️ | HTTP 503 |
| `sheffield-energy2050-phd` 谢菲尔德大学 Energy 2050 博士机会 | ⚠️ | HTTP 503 → https://sheffield.ac.uk/energy2050/phd-opportunities |
| `sheffield-fully-funded-epsrc-phds` 谢菲尔德大学 · EPSRC 全额资助博士项目 | ⚠️ | HTTP 503 → https://sheffield.ac.uk/postgraduate/fully-funded-epsrc-phds |
| `sheffield-intl-scholarship-eligibility` 谢菲尔德大学国际生博士奖学金资格页 | ⚠️ | HTTP 503 |
| `sheffield-natural-robotics-joining` 谢菲尔德大学 Natural Robotics 实验室加入说明 | ⚠️ | HTTP 503 |
| `sheffield-philosophy-phd-funding` 谢菲尔德哲学博士奖学金（AHRC DLA） | ⚠️ | HTTP 503 → https://sheffield.ac.uk/philosophy/postgraduate/phd/funding |
| `sheffield-science-engineering-scholarships` 谢菲尔德大学理工科博士奖学金（EPSRC DLA 等） | ⚠️ | HTTP 503 → https://sheffield.ac.uk/postgraduate/phd/scholarships/science-engineering/about |
| `sigdial-opportunities` SIGdial 机会页（对话系统/NLP） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `simon-rochester-phd-fellowship` 罗切斯特大学 Simon 商学院博士学费奖学金与津贴 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `smu-dedman-econ-phd-funding` SMU Dedman 经济学系博士项目（资助与申请政策） | ⚠️ | ReadTimeout（超时） |
| `soas-teaching-scholarships` SOAS 教学奖学金（博士） | ⚠️ | HTTP 503 |
| `sorbonne-ed-litterature-cd` 索邦大学 ED 法国与比较文学博士合同 | ⚠️ | HTTP 503 |
| `sorbonne-ed515-contrat-doctoral` 索邦大学 ED 515（复杂生命系统）博士合同 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ssar-herp-labs` SSAR 两栖爬行实验室招生表 | ⚠️ | ReadTimeout（超时） |
| `stockholm-misu-work-with-us` 斯德哥尔摩大学气象系（MISU）岗位页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `stockholm-zoology-work-with-us` 斯德哥尔摩大学动物学系招聘页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `su-economics-phd-employed` 斯德哥尔摩大学经济系博士项目（带薪雇员制） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `su-linguistics-work-with-us` 斯德哥尔摩大学语言学系招聘与博士岗位页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `su-phd-economics-stockholm` 斯德哥尔摩大学经济学博士项目（与 IIES 合作） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `sustech-um-joint-phd` 南方科技大学－澳门大学全额奖学金联合培养博士项目 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `tau-international-postdoc-scholarships` 特拉维夫大学国际办公室博后奖学金 | ⚠️ | HTTP 403 |
| `tau-research-fellowship-intl-phd` 特拉维夫大学国际博硕士研究访问奖学金 | ⚠️ | HTTP 403 |
| `tau-sagol-regular-phd` 特拉维夫大学 Sagol 神经科学学院博士（常规轨道） | ⚠️ | HTTP 403 |
| `tcd-irish-hci-mailing-list` 爱尔兰 HCI 邮件列表（TCD SIGCHI 分部） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `technion-aerospace-phd-studies` Technion 航空工程博士项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `technion-excellence-scholarships` Technion 研究生卓越奖学金与奖项 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `technion-intl-phd-excellence` Technion 国际博士卓越项目 | ⚠️ | HTTP 502 |
| `technion-intl-postdoc-positions` Technion International 博后研究岗位与资助汇总 | ⚠️ | HTTP 502 |
| `technion-thhi-nanoscience-postdoc-2026` 以色列理工 THHI Rebecca Dratofsky 博士后奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `temple-fox-marketing-phd` 天普大学 Fox 商学院市场营销博士（资助页） | ⚠️ | HTTP 403 |
| `tinbergen-phd-vacancies` Tinbergen Institute 博士岗位页 | ⚠️ | HTTP 429 |
| `tml-tuebingen-jobs` 图宾根大学机器学习理论组（TML）职位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `tobb-etu-full-scholarship` TOBB 经济与技术大学（ETÜ）研究生全额奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `toronto-epic-doctoral-awards` 多伦多大学 EPIC 传染病与大流行博士奖 | ⚠️ | HTTP 403 |
| `tri-i-mdphd-intl-restriction` Tri-I 医博（MD-PhD）项目：国际生申请限制说明 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `tse-doctoral-program` 图卢兹经济学院（TSE）博士项目 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `tse-iast-political-economy-postdoc-2027` TSE-IAST 政治经济学博士后（2027 年 1 月入职） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `tudelft-bk-phd-vacatures` TU Delft 建筑与建成环境学院博士职位 | ⚠️ | HTTP 403 → https://www.tudelft.nl/bk/over-faculteit/afdelingen/architectural-engineering-and-technology/onderzoek/phd-vacatures |
| `tudelft-cheme-careers` 代尔夫特理工大学（TU Delft）化工系博士岗位页 | ⚠️ | HTTP 403 → https://www.tudelft.nl/tnw/over-faculteit/afdelingen/chemical-engineering/career-at-cheme |
| `tudelft-flexechem-phd` FlexEChem 博士岗位（TU Delft 化工系 / e-Refinery） | ⚠️ | HTTP 403 |
| `tudelft-qutech-taminiau-quantum-control-phd` 代尔夫特理工 QuTech Taminiau 组量子控制博士岗位 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `tum-doctorate` TUM 慕尼黑工大博士岗位与研究生院 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `turku-dpt-call` 图尔库大学 DPT 技术博士项目招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uab-csc-agreement` 巴塞罗那自治大学（UAB）CSC 协议与博士项目清单 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uab-csc-phd-opportunities` 巴塞罗那自治大学 UAB 博士机会与 CSC 联合资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uab-digital-humanities-calls` 巴塞罗那自治大学（UAB）数字人文组 · 招募与资助征集页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uab-pip-2026` 巴塞罗那自治大学（UAB）PIP 预博士合同 2026 公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uach-beca-institucional-doctorado` 智利奥斯特拉尔大学（UACh）博士机构奖学金（Beca Institucional de Doctorado） | ⚠️ | ReadTimeout（超时） |
| `uam-csc-predoctoral` 马德里自治大学（UAM）CSC 博士及联合培养资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ub-csc-phd` 巴塞罗那大学 CSC 博士项目 | ⚠️ | HTTP 403 → https://web.ub.edu/ca/web/beques-doctorat |
| `ubc-international-tuition-award` UBC 国际学费奖（International Tuition Award） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `ubc-pharmsci-funding-awards` UBC 药学系博士资助与奖学金 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `uclouvain-eli-open-positions` UCLouvain ELI 研究所开放岗位 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `uclouvain-fsr-postdoc-incoming` UCLouvain FSR 国际博士后接收资助 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `uclouvain-iris-financer-doctorat` UCLouvain IRIS · 博士经费说明（Financer son doctorat） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `ucsd-biochem-phd-stipend` UCSD 生物化学与分子生物学（BMB）博士资助页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `udes-excellence-research-scholarships` 舍布鲁克大学研究卓越博士奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uibk-karriereportal` 因斯布鲁克大学职位门户（Karriereportal） | ⚠️ | HTTP 503 |
| `uio-mn-ledige-stillinger` 奥斯陆大学数学与自然科学学院（MN）职位页 | ⚠️ | HTTP 403 |
| `uio-odont-ledige-stillinger` 奥斯陆大学牙医学院（Dentistry）职位页 | ⚠️ | HTTP 403 |
| `uiuc-geography-gis-graduate-funding` 伊利诺伊大学厄巴纳-香槟分校 地理与GIS系研究生资助页 | ⚠️ | HTTP 403 |
| `uiuc-polsci-graduate-faq` UIUC 政治学博士招生 FAQ（五年资助） | ⚠️ | HTTP 403 |
| `umd-econ-phd-support` 马里兰大学经济系博士资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unam-pbep-posgrado-2026-1` UNAM 研究生奖学金 PBEP 招生条款（硕博） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unifr-chem-phd-jobs` 弗里堡大学化学系博士岗位 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unifr-postes-vacants` 弗里堡大学中央招聘页（含博士岗） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unilim-ced-contrats` 利摩日大学博士合同征集 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unilim-m2-contrats-doctoraux` 利摩日大学 M2 阶段博士合同招募（2026） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unipr-phd-xlii-news` 帕尔马大学（UNIPR）XLII 周期博士公告新闻 | ⚠️ | HTTP 403 |
| `unisa-phd-xlii` 萨莱诺大学（UNISA）博士课程与 XLII 周期公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unist-grad-admissions` UNIST 蔚山科技院研究生招生 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `univ-paris-cite-eiffel-doctorat-2027` Université Paris Cité · Bourse Eiffel 博士 2027-2028 批次 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `univpm-phd-xlii` 马尔凯理工大学（UNIVPM）XLII 周期博士公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uol-jobs-icbm-marine` 奥尔登堡大学招聘门户（ICBM 海洋研究博士岗位入口） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `upna-research-calls-predoctoral` 纳瓦拉公立大学（UPNA）研究人员公告页 · 预博士合同与 MSCA 岗位 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uppsala-dpcr-phd-programme` 乌普萨拉大学和平与冲突研究系博士项目 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `uppsala-jobs-vacancies` 乌普萨拉大学招聘页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `uppsala-math-phd` 乌普萨拉大学数学系博士招生 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `uppsala-math-phd-round` 乌普萨拉大学数学系博士岗位（2026 年批次新闻） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `us-buffalo-engineering-paid-assistantships` 布法罗大学工学院带薪助理（Paid Assistantships） | ⚠️ | HTTP 403 |
| `us-cmu-epp-phd-faq` CMU 工程与公共政策（EPP）博士 FAQ | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `us-cs-osu-cse-graduate-associateship` 俄亥俄州立大学 CSE 博士研究/教学助理资助 | ⚠️ | HTTP 403 |
| `us-iowa-state-graduate-assistantships` 爱荷华州立大学研究生院助教与研究助理 | ⚠️ | HTTP 502 |
| `us-missouri-stat-graduate-assistantships` 密苏里大学统计系研究生助理 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `us-priv-cmu-bme-aid` 卡内基梅隆生物医学工程博士资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `us-priv-duke-12-month-phd-funding` 杜克大学博士 12 个月津贴与五年保障细则 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `us-uiuc-cs-financial-aid` UIUC 计算机系博士资助说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `us-uiuc-siebel-financial-aid` UIUC Siebel 学院研究生资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `us-umd-cs-phd-funding` UMD 计算机系博士资助保障 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `us-umich-presidents-postdoc` 密歇根大学总统博士后项目 | ⚠️ | HTTP 403 |
| `usal-convocatorias-aggregator` 萨拉曼卡大学研究办公室公告汇总（Convocatorias） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `usherbrooke-doctoral-exemption` 舍布鲁克大学博士国际生学费豁免 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `utt-csc` 特鲁瓦理工大学（UTT）CSC 博士资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `utu-autumn-2026-call` 图尔库大学 2026 秋季博士研究员招聘（OPPI/KEVEKO） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `utu-bgg-doctoral-call-sept-2026` 图尔库大学 BGG 博士项目征集（2026 年 9 月，2027 年入学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uu-law-doctoral-positions` 乌普萨拉大学法学院带薪博士岗位 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `uzh-dast-jobs` 苏黎世大学 DAST 组职位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uzh-doctoral-programs` 苏黎世大学博士项目总览 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uzh-prospective-phds-postdocs` 苏黎世大学 SPiNS 组 Prospective PhDs and PostDocs | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `vuw-csc-scholarship-scheme` 惠灵顿维多利亚大学 · 国家留学基金委（CSC）联合奖学金 | ⚠️ | HTTP 403 |
| `vuw-wellington-doctoral-scholarship` 惠灵顿维多利亚大学博士奖学金 | ⚠️ | HTTP 403 |
| `washu-complit-phd-funding` 华盛顿大学圣路易斯分校比较文学博士（全额资助，至少5年） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `yale-fds-postdoc-2026` 耶鲁大学数据科学研究所（FDS）· 博后职位 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `yonsei-frontier-lab-fellowship` 延世大学 Yonsei Frontier Lab 博士后研究员（非韩国籍） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |

## 发生跳转的链接（可考虑更新为最终地址）

| 信源 | 详情 |
| --- | --- |
| `science-careers` | HTTP 200 → https://jobs.sciencecareers.org/jobs/ |
| `helmholtz-jobs` | HTTP 200 → https://www.helmholtz.de/en/career |
| `rhodes` | HTTP 200 → https://www.rhodeshouse.ox.ac.uk/scholarships/applications/china/ |
| `astar-arap` | HTTP 200 → https://www.a-star.edu.sg/scholarships/international-awards/astar-research-attachment-programme-arap |
| `hkust-pgs` | HTTP 200 → https://fytgs.hkust.edu.hk/admissions/Admissions-to-Hong-Kong-Campus/submitting-an-application/scholarships-and-fees |
| `hkbu-pg-scholarships` | HTTP 200 → https://gs.hkbu.edu.hk/fees-scholarships-and-financial-aid/other-funding-and-scholarship |
| `eduhk-phd` | HTTP 200 → https://gs.eduhk.hk/prospective/rpg/scholarship-and-financial-assistance/ |
| `cryolist` | HTTP 200 → https://lists.cryolist.org/mailman/listinfo/cryolist |
| `jrec-in` | HTTP 200 → https://jrecin.jst.go.jp/seek/SeekTop |
| `aicentre-dk-phd` | HTTP 200 → https://www.aicentre.dk/phd-fellowships |
| `saarbrucken-gscs` | HTTP 200 → https://www.graduateschool-computerscience.de/ |
| `helmholtz-graduate-schools` | HTTP 200 → https://www.helmholtz.de/en/career/careers-at-helmholtz/phd-candidates/helmholtz-graduate-schools |
| `hida-data-science-schools` | HTTP 200 → https://www.helmholtz.de/en/career/science/helmholtz-information-data-science-academy-hida |
| `bms-berlin` | HTTP 200 → https://www.math-berlin.de/application/ |
| `fnr-pride` | HTTP 200 → https://www.fnr.lu/funding-instruments/pride/ |
| `tuwien-jobs` | HTTP 200 → https://jobs.tuwien.ac.at/Jobs |
| `polimi-phd` | HTTP 200 → https://www.polimi.it/dottorato |
| `sissa-phd` | HTTP 200 → https://www.sissa.it/en/job-opportunities/ammissione-corsi-phd-sissa-lanno-accademico-202627-admission-sissa-phd-courses |
| `champalimaud-indp` | HTTP 200 → https://fchampalimaud.org/education-art-science/research |
| `sutd-pgf` | HTTP 200 → https://www.sutd.edu.sg/admissions/graduate/scholarship/sutd-graduate-fellowships-scholarships/ |
| `usyd-rtp-international` | HTTP 200 → https://www.sydney.edu.au/scholarships/australian-government-research-training-program/rtp-international.html |
| `ibm-academic-awards-phd` | HTTP 200 → https://research.ibm.com/labs/yorktown-heights/ibm-academic-awards-program |
| `warwick-stats-cdt-funding` | HTTP 200 → https://warwick.ac.uk/fac/sci/statistics/postgrad/centre-for-doctoral-training/fees-funding/ |
| `manchester-maths-scholarship` | HTTP 200 → https://www.se.manchester.ac.uk/study/postgraduate-research/fees-and-funding/search-for-funding/school-of-natural-sciences-scholarship/ |
| `oxford-maths-scholarships` | HTTP 200 → https://www.maths.ox.ac.uk/study-here/postgraduate-study/scholarships |
| `lsgnt-cdt` | HTTP 200 → https://www.lsgnt-cdt.ac.uk/ |
| `mfc-cdt-climate-maths` | HTTP 200 → https://www.mfccdt.ac.uk/ |
| `plymouth-marine-research-studentship` | HTTP 200 → https://www.plymouth.ac.uk/research/institutes/marine-institute/funding-support-development-and-recognition/marine-research-plymouth-phd-studentship |
| `imperial-maths-cdts-list` | HTTP 200 → https://www.imperial.ac.uk/mathematics/postgraduate/cdts/ |
| `chem-kekule-fci` | HTTP 200 → https://www.vci.de/fonds/stipendien/kekule-stipendium/seiten-2.jsp |
| `chem-epfl-doctoral-salary` | HTTP 200 → https://www.epfl.ch/education/phd/doctoral-studies-structure/doctoral-students-salary/ |
| `chem-epfl-lpdc-openings` | HTTP 200 → https://www.epfl.ch/labs/lpdc/openings/ |
| `chem-york-wild-fund` | HTTP 200 → https://www.york.ac.uk/chemistry/study/funding/wild-fund-scholarship/ |
| `neurosciences-asso-intl-contracts` | HTTP 200 → https://www.neurosciences.asso.fr/en/appel-d-offres/contrats-doctoraux-pour-etudiants-internationaux/ |
| `pasteur-doctoral-programs` | HTTP 200 → https://www.pasteur.fr/en/about-us/our-missions/education/training-programs/doctoral-programs |
| `simons-fellows-to-faculty` | HTTP 200 → https://www.simonsfoundation.org/news/applications-open-for-2027-fellows-to-faculty-award-program/ |
| `fyssen-postdoc-grants` | HTTP 200 → https://www.fondationfyssen.fr/en/our-actions/study-grants/ |
| `utoronto-pharmacy-funding-policy` | HTTP 200 → https://www.pharmacy.utoronto.ca/sites/default/files/2024-07/PHM%20Graduate%20Student%20Financial%20Support%20Policy%20-%20Sept%202024_0.pdf |
| `hku-airlab-open-positions` | HTTP 200 → https://airlab.hku.hk/open-positions/ |
| `epfl-cvlab-positions` | HTTP 200 → https://www.epfl.ch/labs/cvlab/employment/ |
| `aag-student-opportunities` | HTTP 200 → https://www.aag.org/studentopportunities/ |
| `tamu-architecture-pathways` | HTTP 200 → http://www.arch.tamu.edu/academics/graduate-programs/nextgen-built-environments-scholars/ |
| `aalto-doctoral-programme-arts-design-architecture` | HTTP 200 → https://www.aalto.fi/en/study-options/aalto-doctoral-programme-in-arts-design-and-architecture |
| `surrey-csc-awards` | HTTP 200 → https://www.surrey.ac.uk/fees-and-funding/studentships/china-scholarship-council-surrey-awards |
| `bath-china-doctoral-funding` | HTTP 200 → https://www.bath.ac.uk/campaigns/funding-opportunities-for-new-doctoral-students-from-china/ |
| `sussex-phd-funding-search` | HTTP 200 → https://www.sussex.ac.uk/study/fees-funding/phd-funding |
| `keele-pgr-funding` | HTTP 200 → https://www.keele.ac.uk/research/postgraduateresearch/feesandfunding/postgraduateresearchfunding/ |
| `aberystwyth-wgsss` | HTTP 200 → https://www.aber.ac.uk/en/interpol/study-with-us/postgraduate/phd/funding/ |
| `ubc-kinesiology-phd` | HTTP 200 → https://www.grad.ubc.ca/prospective-students/graduate-degree-programs/phd-kinesiology |
| `edinburgh-bhf-phd-opportunities` | HTTP 200 → https://medicine-vet-medicine.ed.ac.uk/bhf-centre-of-research-excellence/work-with-us/phd-opportunities |
| `stanford-shorenstein-contemporary-asia` | HTTP 200 → https://fsi.stanford.edu/news/stanfords-asia-pacific-research-center-invites-applications-2027-2029-postdoctoral-and |
| `sydney-csc-phd-scholarship` | HTTP 200 → https://www.sydney.edu.au/scholarships/e/china-scholarship-council-research-programs-scholarship.html |
| `kyoto-u-mext-scholarship` | HTTP 200 → https://www.kyoto-u.ac.jp/en/education-campus/procedures/scholarships/mext |
| `simons-society-of-fellows-junior` | HTTP 200 → https://www.simonsfoundation.org/simons-society-of-fellows/ |
| `miller-research-fellowship` | HTTP 200 → https://miller.berkeley.edu/nominate-apply/miller-research-fellowship |
| `azrieli-international-postdoc` | HTTP 200 → https://azrielifoundation.org/azrieli-fellows-news/call-for-applications-for-the-azrieli-international-postdoctoral-fellowship-2027-28/ |
| `nu-polisci-financial-support` | HTTP 200 → https://polisci.northwestern.edu/graduate/prospective/financial-support.html |
| `nu-religious-studies-funding` | HTTP 200 → https://religious-studies.northwestern.edu/graduate/funding-grants/ |
| `rice-jones-phd-financial-assistance` | HTTP 200 → https://business.rice.edu/graduate-programs/phd-business/financial-assistance |
| `ucsb-idrf-international-fellowship` | HTTP 200 → https://www.graddiv.ucsb.edu/funding-options |
| `pitt-katz-phd-tuition-aid` | HTTP 200 → https://www.business.pitt.edu/katz-admissions/admissions-tuition-phd-program/ |
| `colorado-leeds-phd-funding` | HTTP 200 → https://www.colorado.edu/business/phd/funding |
| `arizona-eller-accounting-phd` | HTTP 200 → https://eller.arizona.edu/programs/doctoral/accounting/admissions |
| `rochester-biostat-phd-financial-aid` | HTTP 200 → https://www.urmc.rochester.edu/education/graduate/phd/statistics/apply/financial-aid |
| `ub-economics-phd` | HTTP 200 → https://www.ub.edu/school-economics/phd-in-economics/ |
| `ie-university-phd-funding` | HTTP 200 → https://www.ie.edu/business-school/programs/doctorates/phd-in-management/admissions-fees/ |
| `kitp-theoretical-physics-postdoc` | HTTP 200 → https://www.kitp.ucsb.edu/about-us/careers/postdoctoral-scholars-in-theoretical-physics |
| `hdsi-harvard-data-science-postdoc` | HTTP 200 → https://datascience.harvard.edu/programs-old/fellowships-funds/hdsi-postdoctoral-fellows/ |
| `khk-aachen-cultures-of-research` | HTTP 200 → https://khk.rwth-aachen.de/call-for-fellowship-applications-2027-28/ |
| `ntu-npgs` | HTTP 200 → https://www.ntu.edu.sg/admissions/graduate/financialmatters/scholarships/npgs |
| `ntu-research-scholarship` | HTTP 200 → https://www.ntu.edu.sg/admissions/graduate/financialmatters/scholarships/rss |
| `academia-sinica-postdoc-scholar` | HTTP 200 → https://www.sinica.edu.tw/default |
| `ictp-saifr-postdoc` | HTTP 200 → https://www.ictp-saifr.org/postdoctoral/ |
| `foodbiosystems-bbsrc-dtp` | HTTP 200 → https://ourresearch.reading.ac.uk/foodbiosystems/about-us/ |
| `hull-aura-offshore-wind-cdt` | HTTP 200 → https://auracdt.org/ |
| `cdt-aqt-applied-quantum` | HTTP 200 → https://www.aqt.ac.uk/apply/ |
| `qmul-cpm-cdt` | HTTP 200 → https://www.qmul.ac.uk/coact/ |
| `babraham-institute-phd` | HTTP 200 → https://www.babraham.ac.uk/work-and-study/phd-opportunities |
| `jic-international-scholarship` | HTTP 200 → https://jic.ac.uk/training-careers/postgraduate-opportunities/international-scholarships/ |
| `hbigs-heidelberg` | HTTP 200 → https://www.hbigs.uni-heidelberg.de/en |
| `cim-imprs-muenster` | HTTP 200 → https://www.uni-muenster.de/CiM-IMPRS/about/introduction.html |
| `imt-lucca-phd` | HTTP 200 → https://www.imtlucca.it/news/202122-phd-call-for-applications-now-open |
| `wustl-dbbs-financial-support` | HTTP 200 → https://dbbs.wustl.edu/about/stipends-benefits-grants/ |
| `penn-phd-funding-minimum` | HTTP 200 → https://valuing-grad-students.upenn.edu/node/5 |
| `sbfi-eskas` | HTTP 200 → https://www.sbfi.admin.ch/en/swiss-government-excellence-scholarships |
| `cnes-theses-postdocs` | HTTP 200 → https://cnes.fr/theses-post-doctorats |
| `boell-studienwerk-phd` | HTTP 200 → https://www.boell.de/en/applying-scholarship |
| `oxford-bsg-dphil-funding` | HTTP 200 → https://www.bsg.ox.ac.uk/study/dphil/dphil-fees-and-funding |
| `hku-law-phd-pgs` | HTTP 200 → https://www.law.hku.hk/prospective-students/research-programmes-introduction/ |
| `gii-geneva-financing-phd` | HTTP 200 → https://www.graduateinstitute.ch/scholarships |
| `polyu-dual-phd-degree` | HTTP 200 → https://www.polyu.edu.hk/gs/prospective-students/collaborative-phd-programmes/dual-phd-degree-programmes/ |
| `ualberta-csc-prospective` | HTTP 200 → https://www.ualberta.ca/en/admissions-programs/sponsored-student-program/csc-information-for-prospective-students.html |
| `ubc-csc-doctoral` | HTTP 200 → https://www.grad.ubc.ca/awards/china-scholarship-council-doctoral-scholarships |
| `toulouse-csc-phd` | HTTP 200 → https://en.univ-toulouse.fr/research-dynamics-phd/international-phd-programmes |
| `google-deepmind-student-researcher` | HTTP 200 → https://deepmind.google/student-researcher-program/ |
| `nyu-courant-postdoc` | HTTP 200 → https://math.nyu.edu:443/dynamic/research/postdoctoral-and-visitor-programs/ |
| `eiffel-france-excellence-campusfrance` | HTTP 200 → https://www.campusfrance.org/en/france-excellence-eiffel-scholarship-program |
| `astar-ags-official` | HTTP 200 → https://www.a-star.edu.sg/scholarships/scholarships/ags--scholarship |
| `uk-liverpool-pgr-scholarships` | HTTP 200 → https://www.liverpool.ac.uk/study/fees-and-funding/scholarships-and-bursaries/postgraduate-researchers/ |
| `uk-newcastle-pgr-funding` | HTTP 200 → https://www.ncl.ac.uk/postgraduate-research/fees-and-funding/ |
| `research-in-bavaria-phd-programmes` | HTTP 200 → https://www.research-in-bavaria.de/fileadmin-research/user_upload/Research_in_Bavaria/PDFs/PhD_Programs_in_English.pdf |
| `studyinholland-phd-info` | HTTP 200 → https://www.studyinnl.org/dutch-education/phd |
| `sutd-istd-phd-opportunities` | HTTP 200 → https://www.sutd.edu.sg/programme-listing/istd-phd-programme |
| `oru-available-positions` | HTTP 200 → https://www.oru.se/english/career/available-positions/ |
| `kaw-postdoc-calls` | HTTP 200 → https://kaw.wallenberg.org/en/funding-guide/calls |
| `lsmu-postdoctoral-fellowships` | HTTP 200 → https://lsmu.lt/en/admission/postgraduate-training/postdoctoral-fellowships/ |
| `uts-international-research-scholarship` | HTTP 200 → https://www.uts.edu.au/for-students/admissions-entry/scholarships/scholarships-search/international-research-scholarship |
| `rmit-vcp-phd-scholarship` | HTTP 200 → https://www.rmit.edu.au/scholarships/research/vcps |
| `rmit-international-tuition-fee-scholarships` | HTTP 200 → https://www.rmit.edu.au/scholarships/research/international-tuition-fee-scholarships |
| `uc-canberra-hdr-stipend` | HTTP 200 → https://www.canberra.edu.au/scholarships/?study-level=Higher+Degree+by+Research |
| `grenoble-quang2-quantum-phd-call` | HTTP 200 → https://phdquantumgrenoble.univ-grenoble-alpes.fr/phd-application |
| `fraunhofer-iee-jobs-theses-phd` | HTTP 200 → https://www.iee.fraunhofer.de/en/career.html |
| `mathjobs-bonn-karriere` | HTTP 200 → https://www.mathematics.uni-bonn.de/hcm/opportunities |
| `salford-industry-phd` | HTTP 200 → https://www.salford.ac.uk/business/grow-your-business/collaborative-rd/knowledge-transfer-partnership-and-industry-phd |
| `usn-norway-industrial-phd` | HTTP 200 → https://www.usn.no/english/research/our-research-centres-and-groups/technology/norwegian-industrial-systems-engineering-research-group/research/industrial-ph-d-in-systems-engineering |
| `paris-cifre-city-call` | HTTP 200 → https://www.paris.fr/pages/cifre-un-dispositif-d-accueil-de-doctorants-a-paris-candidatez-en-ligne-4222/ |
| `uk-bbsrc-cambridge-biosciences-dtp` | HTTP 200 → https://bbsrcdtp.lifesci.cam.ac.uk/how-apply |
| `uk-glasgow-csc-phd` | HTTP 200 → https://www.gla.ac.uk/colleges/socialsciences/studentfundingopportunities/postgraduateresearch/chinascholarshipcouncilcscphdscholarships/ |
| `uk-birmingham-csc-phd` | HTTP 200 → https://www.birmingham.ac.uk/study/scholarships-funding/china-scholarship-council-university-of-birmingham-phd-scholarships |
| `uw-biostat-funding-guarantee` | HTTP 200 → https://www.biostat.washington.edu/apply/costs |
| `lund-stats-doctoral-studentship` | HTTP 200 → https://www.lusem.lu.se/organisation/department-statistics/doctoral-studies-department-statistics |
| `chem-epfl-lcsa-cramer-openings` | HTTP 200 → https://www.epfl.ch/labs/lcsa/job-openings/ |
| `chem-imperial-studentships` | HTTP 200 → https://www.imperial.ac.uk/chemistry/postgraduate/phd/phd-studentships/ |
| `chem-durham-postgrad-opportunities` | HTTP 200 → https://www.durham.ac.uk/departments/academic/chemistry/postgraduate-study/postgraduate-opportunities/ |
| `noc-student-hub-opportunities` | HTTP 200 → https://www.noc.ac.uk/work-with-us/student-gateway/current-opportunities |
| `excellent-brains-coe-vienna` | HTTP 200 → https://coe.univie.ac.at/?page_id=55 |
| `az-cambridge-noncl-phd` | HTTP 200 → https://www.ats.cam.ac.uk/az-funded-non-clinical-phd-studentship |
| `imperial-bioeng-studentships` | HTTP 200 → https://www.imperial.ac.uk/bioengineering/study/postgraduate-research/doctoral/funding/studentships/ |
| `mila-research-masters-and-phd` | HTTP 200 → https://mila.quebec/en/prospective-students/research-masters-and-phd |
| `glasgow-jws-phd` | HTTP 200 → https://www.gla.ac.uk/schools/engineering/phdopportunities/ |
| `lund-vacancies` | HTTP 200 → https://www.lunduniversity.lu.se/vacancies |
| `arch-epfl-edar-enac` | HTTP 200 → https://www.epfl.ch/schools/enac/education/test_archi-hub/labs-epfl-architecture-under-construction/ |
| `arch-zgis-salzburg-news` | HTTP 200 → https://www.plus.ac.at/geoinformatik/news-jobs/news/ |
| `arch-lse-geography-phd-funding` | HTTP 200 → https://www.lse.ac.uk/geography-and-environment/study/phd/mphil-phd-frequently-asked-questions |
| `columbia-jsd-financing` | HTTP 200 → https://www.law.columbia.edu/admissions/graduate-admissions/jsd-admissions/financing-your-jsd-degree |
| `uaces-vacancies-board` | HTTP 200 → https://www.uaces.org/resources/vacancies |
| `jobs-ac-uk-politics-studentships` | HTTP 200 → https://www.jobs.ac.uk:443/categories/politics |
| `cambridge-ames-postgraduate-funding` | HTTP 200 → https://www.ames.cam.ac.uk/study-with-us/postgraduate-study/postgraduate-funding |
| `ubc-asian-studies-phd-funding` | HTTP 200 → https://www.grad.ubc.ca/prospective-students/graduate-degree-programs/phd-asian-studies |
| `hku-arts-pgs-rates` | HTTP 200 → https://arts.hku.hk/admissions/research-postgraduate-admissions/research-postgraduate/ |
| `ucalgary-kinesiology-phd` | HTTP 200 → https://grad.ucalgary.ca/future-students/graduate/discover-opportunities/explore-programs/kinesiology-phd |
| `utoronto-kpe-phd` | HTTP 200 → https://kpe.utoronto.ca/academics-researchfuture-students/phd-kinesiology |
| `ubc-phd-funding-guarantee` | HTTP 200 → https://www.grad.ubc.ca/prospective-students/phd |
| `uwe-sww-dtp-studentships` | HTTP 200 → https://www.uwe.ac.uk/research/postgraduate-research-study/studentships |
| `teesside-funded-opportunities` | HTTP 200 → https://www.tees.ac.uk/sections/research/funded_opportunities.cfm |
| `bcu-phd-studentships` | HTTP 200 → https://www.bcu.ac.uk/research/our-phds/phd-opportunities |
| `leeds-beckett-graduate-school-studentships` | HTTP 200 → https://www.leedsbeckett.ac.uk/research-degrees-and-research-students/studentships/ |
| `bu-ssw-phd-funding` | HTTP 200 → https://www.bu.edu/ssw/admissions-financial-aid/phd-program/phd-funding/ |
| `uoregon-lundquist-phd-funding` | HTTP 200 → https://business.uoregon.edu/programs/phd/apply/tuition-financing |
| `clemson-graduate-finance` | HTTP 200 → https://www.clemson.edu/admissions/graduate-admissions/cost-and-aid.html |
| `uga-graduate-funding` | HTTP 200 → https://grad.uga.edu/funding/ |
| `unl-future-phd-students` | HTTP 200 → https://business.unl.edu/graduate-programs/phd-programs/phd-economics/ |
| `drexel-lebow-phd-funding` | HTTP 200 → https://www.lebow.drexel.edu/admissions/doctorate/phd-admissions/assistantships-and-financial-aid |
| `es-upm-programa-propio-talento-2026` | HTTP 200 → https://www.upm.es/investigacion/el-programa-propio-de-financiacion-como-estrategia-cientifica |
| `nsf-msprf-postdoc` | HTTP 200 → https://simpler.grants.gov/opportunity/793e4716-44ff-4f29-9a06-326f00e9bae9 |
| `slac-panofsky-fellowship` | HTTP 200 → https://ddst.slac.stanford.edu/career-pathways-development/panofsky-fellowship |
| `acs-postdoc-fellowship` | HTTP 200 → https://www.cancer.org/research/we-fund-cancer-research/apply-research-grant/grant-types/postdoctoral-fellowships.html |
| `nimh-postdoc-irta` | HTTP 200 → https://www.nimh.nih.gov/research/research-conducted-at-nimh/scientific-director/office-of-fellowship-and-training/fellowships-and-training-programs/postdoctoral-intramural-research-awards-program |
| `inside-higher-ed-postdoc-na` | HTTP 200 → https://careers.insidehighered.com/jobs/postdoc/north-america/3/ |
| `academia-sinica-postdoc-guidelines` | HTTP 200 → https://www.sinica.edu.tw/en/cp/331 |
| `sutd-external-fellowships` | HTTP 200 → https://www.sutd.edu.sg/admissions/graduate/scholarship/external-fellowships-scholarships |
| `uk-2027-swbio-bristol` | HTTP 200 → https://www.bristol.ac.uk/study/postgraduate/research/south-west-biosciences-doctoral-training-partnership-bbsrc/ |
| `uniud-phd-scholarships` | HTTP 200 → https://www.uniud.it/it/ricerca/lavorare-nella-ricerca/dottorato-ricerca/il-percorso-dottorale/borse-di-studio-dottorato |
| `anid-doctorado-nacional-chile` | HTTP 200 → https://anid.cl/capital-humano-e-insercion/doctorado-nacional/ |
| `anid-becas-chile-abroad-excluded` | HTTP 200 → https://anid.cl/capital-humano-e-insercion/becas-en-el-extranjero-becas-chile/ |
| `nigms-t32-faq` | HTTP 200 → https://www.nigms.nih.gov/training/instpostdoc/Pages/Research-Training-Grant-Programs-faqs |
| `duke-biochem-financial-support` | HTTP 200 → https://bcb.duke.edu |
| `tufts-gsbs-intl-applicants` | HTTP 200 → https://gsbs.tufts.edu/admissions/application-requirements/international-applicants |
| `lund-medicine-prospective-phd` | HTTP 200 → https://www.lunduniversity.lu.se/study/study-opportunities-lund-university/doctoral-studies |
| `psl-fabriques-antique-cd` | HTTP 200 → https://www.psl.eu/article/appel-candidature-pour-des-contrats-doctoraux-les-fabriques-de-lantique/ |
| `newberry-long-term-fellowships` | HTTP 200 → https://www.newberry.org/research/fellowships/long-term-fellowships |
| `herchel-smith-postdoc` | HTTP 200 → https://www.herchelsmith.cam.ac.uk/postdoctoral-fellowships/how-apply |
| `fes-auslaender-promotion` | HTTP 200 → https://www.fes.de/studienfoerderung/stipendium/promotionsfoerderung-fuer-auslaender-innen |
| `oist-phd-program` | HTTP 200 → https://www.oist.jp/admissions |
| `merl-phd-internships` | HTTP 200 → https://merl.com/employment/internship-openings |
| `mit-mathworks-fellows` | HTTP 200 → https://engineering.mit.edu/graduate/mathworks-fellowships |
| `graz-doctoral-admission` | HTTP 200 → https://doctorate.uni-graz.at/en/study-service/admission/ |
| `meduni-open-phd` | HTTP 200 → https://oc10.meduniwien.ac.at/open-phd-positions |
| `hbku-scholarship-policy-pdf` | HTTP 200 → https://www.hbku.edu.qa/en/scholarship |
| `nyuad-global-phd-electrical-engineering` | HTTP 200 → https://nyuad.nyu.edu/en/academics/graduate-and-phd/phd-programs/global-phd-student-fellowship-in-electrical-engineering.html |
| `oxford-law-clarendon-scholarships` | HTTP 200 → https://www.law.ox.ac.uk/admissions/scholarships-index/other-sources-funding-index/clarendon-scholarships |
| `research-ireland-placement` | HTTP 200 → https://www.researchireland.ie/funding/enterprise-fellowships/ |
| `eit-digital-industrial-phd` | HTTP 200 → https://www.eit.europa.eu/our-activities/opportunities/eit-digital-call-phd-students-and-partners |
| `ghent-csc-program` | HTTP 200 → https://www.ugent.be/en/research/funding/globalsouth/cscprogram |
| `khalifa-tsinghua-sigs-joint-phd` | HTTP 200 → https://www.ku.ac.ae/khalifa-university-phd-students-begin-jointly-awarded-program-at-tsinghua-sigs?p=124233 |
| `ihes-nonspecific-postdoc` | HTTP 200 → https://www.ihes.fr/en/applications/post-docs/non-specific-postdoctoral-programme/ |
| `cambridge-maths-phd-funding` | HTTP 200 → https://www.maths.cam.ac.uk/postgrad/research-degrees |
| `renyi-young-researcher-calls` | HTTP 200 → https://www.renyi.hu/en/news/calls-young-researcher-positions-open-renyi |
| `epfl-cyd-fellowships` | HTTP 200 → https://www.ar.admin.ch/en/en-cyber-defence-campus |
| `warwick-chancellors-intl-scholarship` | HTTP 200 → https://warwick.ac.uk/services/dc/schols_fund/applicants/competitions/ |
| `surrey-cs-funded-phd` | HTTP 200 → https://www.surrey.ac.uk/fees-and-funding/studentships |
| `tigp-biodiv-taiwan` | HTTP 200 → https://tigp-biodiv.biodiv.tw/index.php/2019-admission-information/ |
| `cambridge-creates-nerc-dla-funding` | HTTP 200 → https://nercdtp.esc.cam.ac.uk/prospective-students/funding-information-updated-2026-entry |
| `sussex-ahrc-dla-stuart-hall` | HTTP 200 → https://archive.sussex.ac.uk/study/scholarships/1964-AHRC-Doctoral-Landscape-Award-Stuart-Hall-Foundation-Studentships |
| `roehampton-leverhulme-doctoral` | HTTP 200 → https://www.roehampton.ac.uk/connected-waters/ |
| `utoronto-utm-university-fellowship` | HTTP 200 → https://www.utm.utoronto.ca/cps/graduate/chemistry/financial-support/scholarshipsfellowshipsawards/regular-university-toronto |
| `nyu-shanghai-doctoral-fellowship` | HTTP 200 → https://shanghai.nyu.edu/page/neural-science-phd-program |
| `rajan-lab-comp-neuro-join` | HTTP 200 → https://www.rajanlab.com/join-us |
| `berlin-neuroscience-network-funding-hub` | HTTP 200 → https://www.neurocure.de/career/career-support.html |
| `mcgill-integrated-program-neuroscience` | HTTP 200 → https://www.mcgill.ca/gradapplicants/program/neuroscience-phd |
| `dumbarton-oaks-mellon-landscape-fellowships` | HTTP 200 → https://www.doaks.org/fellowships-awards/mellon-fellowships |
| `uts-urban-planning-phd` | HTTP 200 → https://www.uts.edu.au/courses/doctor-of-philosophy-phd-thesis-urban-planning |
| `gsd-phd-program` | HTTP 200 → https://www.gsd.harvard.edu/offices-and-facilities/advanced-studies-programs/programs/doctor-of-philosophy/ |
| `berkeley-gateway-fellowship` | HTTP 200 → https://ihouse.berkeley.edu/live-i-house/i-house-financial-aid/gateway-fellowship-program |
| `qmul-csc-eecs-studentships` | HTTP 200 → https://www.qmul.ac.uk/eecs/phd/phd-studentships/csc-phd-studentships-in-electronic-engineering-and-computer-science/ |
| `aberdeen-elphinstone-funding` | HTTP 200 → https://www.abdn.ac.uk/elphinstone/programmes/funding/ |
| `salford-phd-studentships` | HTTP 200 → https://www.salford.ac.uk/postgraduate-research/fees |
| `surrey-doctoral-college-awards` | HTTP 200 → https://www.surrey.ac.uk/doctoral-college/prospective-postgraduate-researchers/funding-opportunities |
| `manchester-phd-chinese-studies-s42` | HTTP 200 → https://www.manchester.ac.uk/study/postgraduate-research/programmes/list/06087/phd-chinese-studies/ |
| `ulpgc-contratos-predoctorales-info` | HTTP 200 → https://www.ulpgc.es/sites/default/files/ArchivosULPGC/sinvestigacion/informacion_contratos_predoct_y_convocatorias.pdf |
| `unive-msca-pf-ca-foscari` | HTTP 200 → https://www.unive.it/pag/28536/#c767421 |
| `ip-paris-phd-track-scholarships` | HTTP 200 → https://www.ip-paris.fr/en/education/useful-information/scholarships |
| `simons-plant-biology-postdoc` | HTTP 200 → https://www.simonsfoundation.org/life-sciences/simons-postdoctoral-fellowships-in-plant-biology/ |
| `northwestern-energy-fellows` | HTTP 200 → https://trienens-institute.northwestern.edu/research/postdoctoral-fellowships/sustainability-and-energy-fellows-program/ |
| `ictp-phd-sandwich-programmes` | HTTP 200 → https://www.ictp.it/sti/phd-and-sandwich-programmes |
| `hkustgz-iot-thrust-phd` | HTTP 200 → https://infh.hkust-gz.edu.cn/academics/iot/about-iot/ |
| `cuhksz-lam-robotics-group` | HTTP 200 → https://freeformrobotics.org/contact/ |
| `hhmi-gilliam-fellowship` | HTTP 200 → https://www.hhmi.org/programs/gilliam-fellows |
| `qmul-doctoral-training-studentships` | HTTP 200 → https://www.qmul.ac.uk/postgraduate/research/funding_phd/doctoral-training-studentships/ |
| `brandeis-neuroscience-funding` | HTTP 200 → https://www.brandeis.edu/graduate-admissions/tuition-financial-aid/phd.html |
| `fau-ibns-imprs-sc` | HTTP 200 → https://www.fau.edu/science/areas-of-study/neuroscience/ |
| `ulb-uni-international-phd` | HTTP 200 → https://crcn.ulb.ac.be/news/call-for-the-international-uni-ph-d-program-2026/ |
| `ijs-cobotat-funded-phd` | HTTP 200 → https://cobotat.ijs.si/news/prosta-delovna-mesta-2/ |
| `kf-graduate-studies-scholarship` | HTTP 200 → https://www.kf.or.kr/kfEng/main.do?menuno=3793 |
| `polyu-xu-shengduo-phd-studentship` | HTTP 200 → https://www.polyu.edu.hk/me/people/academic-teaching-staff/xu-shengduo-prof/-/media/3e74d0a55b494249b4ba46b79bff914a.ashx |
| `ada-postdoctoral-fellowship` | HTTP 200 → https://professional.diabetes.org/research-grants/current-funding-opportunities/postdoctoral-fellowships |
| `bbsrc-nwdp-manchester-liverpool` | HTTP 200 → https://www.bmh.manchester.ac.uk/study/research/funding-fees/funded-programmes/bbsrc-nwdp/ |
| `mcgill-fmhs-min-funding` | HTTP 200 → https://www.mcgill.ca/medhealthsci-gradstudies/fmhs-graduate-student-funding-policy/minimum-funding-packages-fmhs-graduate-programs-2025-2026 |
| `caltech-gps-stanback-postdoc` | HTTP 200 → https://applications.caltech.edu/ |
| `lmu-gsn-funding` | HTTP 200 → https://www.lmu.de/gsn/en/studying-at-gsn-lmu/become-a-gsn-student/ |
| `owlf-oberwolfach-leibniz-fellows` | HTTP 200 → https://www.mfo.de/scientific-program/longer-term/oberwolfach-leibniz-fellows |
| `ucalgary-linguistics-phd-funding` | HTTP 200 → https://grad.ucalgary.ca/future-students/graduate/discover-opportunities/explore-programs/linguistics-phd |
| `imprs-physics-of-light-erlangen` | HTTP 200 → https://mpl.mpg.de/study-work-or-visit/careers-science |
| `manchester-topological-photonics-phd` | HTTP 200 → https://www.jobs.ac.uk/search/?academicDisciplineFacet[0]=physical-and-environmental-sciences&subDisciplineFacet[0]=materials-science&subDisciplineFacet[1]=physics-and-astronomy&academicDisciplineFacet[1]=engineering-and-technology&subDisciplineFacet[2]=electrical-and-electronic-engineering&jobTypeFacet[0]=phds&salaryBandFacet[0]=20000-24999&salaryBandFacet[1]=15000-19999&salaryBandFacet[2]=25000-29999&expired-job-redirect=true |
| `imperial-materials-scholarship-hub` | HTTP 200 → https://www.imperial.ac.uk/materials/study/materialsphd/phd-application-process--scholarship-hub/ |
| `imperial-materials-phd-projects` | HTTP 200 → https://www.imperial.ac.uk/materials/study/materialsphd/phdprojects/ |
| `cambridge-zoology-2026-27` | HTTP 200 → https://www.zoo.cam.ac.uk/2027-28-project-list |
| `simons-ee-fellowships` | HTTP 200 → https://www.simonsfoundation.org/life-sciences/simons-graduate-fellowships-in-ecology-and-evolution/ |
| `kent-leverhulme-space-for-nature` | HTTP 200 → https://www.kent.ac.uk/durrell-institute-conservation-ecology/research/leverhulme-scholars |
| `cifor-cgiar-germany-hub-phd` | HTTP 200 → https://hub.landscapealliance.org/phd-research-scholarship/about-phd-research-scholarship |
| `wur-phd-programme` | HTTP 200 → https://www.wur.nl/en/education/phd-programme?utm_source=verkorte_url&utm_medium=redirect |
| `jobs-ac-uk-agri-food-vet-phd` | HTTP 200 → https://www.jobs.ac.uk:443/search/agriculture-food-and-veterinary/phd |
| `penn-state-abe-job-postings` | HTTP 200 → https://abe.psu.edu/graduate/resources/job-postings |
| `imperial-life-sciences-phd-2027` | HTTP 200 → https://www.imperial.ac.uk/life-sciences/postgraduate/research/phd-opportunities/department-of-life-sciences-phd-studentships/ |
| `bu-bioinformatics-funding` | HTTP 200 → https://www.bu.edu/bioinformatics/admissions/finaid/ |
| `illc-uva-tcs-positions` | HTTP 200 → https://www.illc.uva.nl/NewsandEvents/News/Positions |
| `mpi-inf-automation-logic-offers` | HTTP 200 → https://www.mpi-inf.mpg.de/departments/automation-of-logic/offers |
| `aea-grad-funding` | HTTP 200 → https://www.aeaweb.org/resources/students/grad-prep/funding |
| `durham-business-finance-phd` | HTTP 200 → https://www.durham.ac.uk/business/about/departments/finance/phd-in-finance-/ |
| `lse-econ-costs-financial-aid` | HTTP 200 → https://www.lse.ac.uk/economics/study/research/costs-and-financial-aid |
| `lse-sociology-phd` | HTTP 200 → https://www.lse.ac.uk/sociology/phd |
| `iussp-jobs` | HTTP 200 → https://iussp.org/en/jobs |
| `hkpfs-hku-gradsch` | HTTP 200 → https://gradsch.hku.hk/prospective_students/fees_scholarships_and_financial_support/hong_kong_phd_fellowship_scheme |
| `asa-career-center` | HTTP 200 → https://www.asanet.org/academic-professional-resources/career-center/ |
| `uts-research-degree-closing-dates` | HTTP 200 → https://www.uts.edu.au/for-students/admissions-entry/how-to-apply/masters-by-research-phd/application-closing-dates |
| `canberra-research-scholarships` | HTTP 200 → https://www.canberra.edu.au/scholarships/?study-level=Higher+Degree+by+Research |
| `bond-hdr-scholarships` | HTTP 200 → https://bond.edu.au/researchers/research-degrees/hdr-scholarships |
| `giessen-gcsc-stipendien` | HTTP 200 → https://www.uni-giessen.de/login?came_from=/de/fbz/ggkgcsc/graduierten-programme/index/promotion/stipendien/ausschreibung |
| `birmingham-csc-joint-phd` | HTTP 200 → https://www.birmingham.ac.uk/study/scholarships-funding/china-scholarship-council-university-of-birmingham-phd-scholarships |
| `naples-federico-ii-csc-humanities` | HTTP 200 → https://www.dottoratostoria.unina.it/index.php/call-for-pre-selection-china-scholarship-council-csc-grant-2025/ |
| `leiden-graduate-school-archaeology-phd` | HTTP 200 → https://www.universiteitleiden.nl/en/archaeology/graduate-school-archaeology/prospective-phd-candidates |
| `tohoku-insc-scholarships` | HTTP 200 → https://www.insc.tohoku.ac.jp/english/scholarship-for-international-students/ |
| `snu-president-fellowship` | HTTP 200 → https://oga.snu.ac.kr/ |
| `dfg-walter-benjamin` | HTTP 200 → https://www.dfg.de/en/research-funding/funding-opportunities/programmes/individual/walter-benjamin |
| `tcd-trda-school-based` | HTTP 200 → https://www.tcd.ie/graduatestudies/awards/trda-school-based/ |
| `optica-workinoptics` | HTTP 200 → https://www.optica.org/careers |
| `mila-postdoctoral-fellowships` | HTTP 200 → https://mila.quebec/en/prospective-students/postdoctoral-fellowships |
| `simons-institute-research-fellowships` | HTTP 200 → https://simons.berkeley.edu/research-fellowship-call-applications |
| `ca-uoft-ece-funding` | HTTP 200 → https://www.ece.utoronto.ca/graduates/financial-support/package/ |
| `ca-uoft-glse-postdoc` | HTTP 200 → https://rhse.temertymedicine.utoronto.ca/postdoctoral-fellowship-programs-awards-and-funds |
| `ca-mitacs-global-excellence-postdoc` | HTTP 200 → https://research.ucalgary.ca/opportunity/2026-2026-mitacs-accelerate-global-excellence-award-gea |
| `ca-ualberta-killam-postdoc` | HTTP 200 → https://www.ualberta.ca/en/graduate-studies/fees-funding/scholarships-awards/funding-for-postdoctoral-scholars.html |
| `ca-mcgill-desautels-tuition-aid` | HTTP 200 → https://www.mcgill.ca/desautels/programs/phd/admissions/tuition-financial-aid |
| `csc-paris-saclay-joint-doctoral` | HTTP 200 → https://www.universite-paris-saclay.fr/en/csc-joint-doctoral-programme-universite-paris-saclay-and-chinese-scholarship-council |
| `utoronto-csc-joint` | HTTP 200 → https://www.sgs.utoronto.ca/awards/china-scholarship-council/ |
| `tcd-csc-joint` | HTTP 200 → https://www.tcd.ie:443/study/international/scholarships/postgraduate/csc/ |
| `goettingen-ugoe-csc-phd` | HTTP 200 → https://uni-goettingen.de/en/308975.html |
| `simula-job-openings` | HTTP 200 → https://www.simula.no/careers/job-openings |
| `polmeth-mailing-list` | HTTP 200 → https://polmeth.org/join-the-listserv |
| `cnic-predoctoral-program` | HTTP 200 → https://www.cnic.es/es/node/191 |
| `wehi-international-phd-scholar` | HTTP 200 → https://www.wehi.edu.au/education/phd/international-phd-scholar-initiative/ |
| `wehi-phd-scholarship` | HTTP 200 → https://www.wehi.edu.au/education/phd/phd-scholarships/ |
| `qimr-international-phd` | HTTP 200 → https://www.qimrb.edu.au/people-and-careers/international-phd-scholarships |
| `msca-dn-2025-results-news` | HTTP 200 → https://marie-sklodowska-curie-actions.ec.europa.eu/whats-new/news/msca-awards-eur61718-million-for-doctoral-programmes |
| `ukro-msca-dn-guidance` | HTTP 200 → https://www.horizoneurope.ukri.org/ |
| `centa-birmingham-phds` | HTTP 200 → https://www.birmingham.ac.uk/study/postgraduate/research/funding/centa-studentships |
| `epfl-grid-ess-positions` | HTTP 200 → https://www.epfl.ch/labs/grid-ess/grid-integrated-energy-storage-systems-lab/open-positions/ |
| `chem-stanford-phd-financial-support` | HTTP 200 → https://chemistry.stanford.edu/academics/about-phd-program/financial-support |
| `epfl-edma-applicants` | HTTP 200 → https://www.epfl.ch/education/phd/edma-mathematics/edma-how-to-apply/ |
| `epfl-edey-applicants` | HTTP 200 → https://www.epfl.ch/education/phd/edey-energy/edey-how-to-apply/ |
| `epfl-edce-applicants` | HTTP 200 → https://www.epfl.ch/education/phd/edce-civil-and-environmental-engineering/edce-how-to-apply/ |
| `epfl-admission-criteria` | HTTP 200 → https://www.epfl.ch/education/admission/admission-2/phd-admission-criteria-and-application/ |
| `epfl-lab-head-positions` | HTTP 200 → https://www.epfl.ch/labs/head/home/open-positions/ |
| `snf-doctoral-salary-news` | HTTP 200 → https://www.snf.ch/en/kHunysxdKHpyUL8s/news/salary-increase-for-doctoral-students |
| `pasteur-paris-university-phd` | HTTP 200 → https://www.pasteur.fr/en/about-us/our-missions/education/training-programs/doctoral-programs/ppu |
| `ki-available-doctoral-positions` | HTTP 200 → https://education.ki.se/doctoral-education/available-positions-for-doctoral-education |
| `cifar-ai-strategy-portal` | HTTP 200 → https://cifar.ca/ai/ |
| `amii-career-opportunities` | HTTP 200 → https://www.amii.ca/about/career-opportunities |
| `studyinjapan-mext-research-2027` | HTTP 200 → https://www.studyinjapan.go.jp/en/smap-stopj-applications-research.html |
| `rca-studentships` | HTTP 200 → https://www.rca.ac.uk/study/apply-to-study/funding-your-studies/funding-for-mphil-and-phd-students/ |
| `rca-funding-research-students` | HTTP 200 → https://www.rca.ac.uk/study/apply-to-study/funding-your-studies/funding-for-mphil-and-phd-students/ |
| `sussex-ahrc-dla` | HTTP 200 → https://archive.sussex.ac.uk/study/scholarships/1963-AHRC-Doctoral-Landscape-Award-PhD-Scholarships-for-research-in-Arts-and-Humanities |
| `itatti-2027-2028-fellowships` | HTTP 200 → https://itatti.harvard.edu/news/applications-are-now-open-i-tatti%E2%80%99s-202728-fellowships |
| `sydney-architecture-design-planning-rs` | HTTP 200 → https://www.sydney.edu.au/scholarships/a/architecture-design-and-planning-research-scholarship.html |
| `oxford-education-dphil` | HTTP 200 → https://www.education.ox.ac.uk/course/dphil/ |
| `imprs-cim-muenster` | HTTP 200 → https://www.uni-muenster.de/CiM-IMPRS/application/ |
| `mpi-cbg-phd-program` | HTTP 200 → https://www.mpi-cbg.de/join-us/phd-program |
| `unibo-csc-joint-phd` | HTTP 200 → https://www.unibo.it/en/study/phd-professional-masters-specialisation-schools-and-other-programmes/phd/phd-programmes-funded-by-the-china-scholarship-council |
| `simons-dissertation-math` | HTTP 200 → https://www.simonsfoundation.org/mathematics-physical-sciences/simons-dissertation-fellowship-in-mathematics/ |
| `us-priv-brown-five-year-guarantee` | HTTP 200 → https://graduateschool.brown.edu/financing-support/funding-guarantee |
| `us-priv-nyu-global-public-health-fellowship` | HTTP 200 → https://publichealth.nyu.edu/admissions/financial-aid |
| `us-priv-bu-engineering-ece-funding` | HTTP 200 → https://www.bu.edu/eng/academics/departments-and-divisions/electrical-and-computer-engineering/resources/resources-current-students/phd-financial/ |
| `us-priv-vanderbilt-physics-aid` | HTTP 200 → https://as.vanderbilt.edu/physics-astronomy/ |
| `us-priv-vanderbilt-philosophy-funding` | HTTP 200 → https://as.vanderbilt.edu/philosophy/graduate-admissions/ |
| `unimib-dottorato-interesse-nazionale` | HTTP 200 → https://www.unimib.it/studiare/dottorato-ricerca/corsi-dottorato/dottorato-interesse-nazionale |
| `iusspavia-phd-cycle42` | HTTP 200 → https://www.iusspavia.it:443/en/news/applications-phd-programmes-scuola-universitaria-superiore-iuss-di-pavia-42nd-cycle-academic |
| `imperial-frontier-ai-phd` | HTTP 200 → https://www.imperial.ac.uk/frontier-ai/join-us-for-a-phd/ |
| `igradu-ulm-application` | HTTP 200 → https://www.uni-ulm.de/en/einrichtungen/igradu/info-applicants |
| `helmholtz-current-calls` | HTTP 200 → https://www.helmholtz.de/en/research/current-calls-for-applications |
| `kent-leverhulme-space-for-nature-phd-3` | HTTP 200 → https://www.kent.ac.uk/durrell-institute-conservation-ecology/research/leverhulme-scholars |
| `exeter-gamebirds-lowland-ecosystems-phd` | HTTP 200 → https://www.jobs.ac.uk/search/?academicDisciplineFacet[0]=psychology&jobTypeFacet[0]=phds&salaryBandFacet[0]=up-to-9999&expired-job-redirect=true |
| `utep-eeb-funded-ra-phd` | HTTP 200 → https://www.utep.edu/science/eeb/academic%20programs/phd.html |
| `rmit-arc-coe-combs-phd` | HTTP 200 → https://www.rmit.edu.au/scholarships/research/phd-scholarship-in-arc-coe-combs |
| `kaust-bioscience-phd` | HTTP 200 → https://www.kaust.edu.sa/en/study/biomed/bioscience |
| `cispa-rossow-system-security-jobs` | HTTP 200 → https://syssec.cispa.de/jobs |
| `ethz-cs-doctoral-study-program` | HTTP 200 → https://inf.ethz.ch/doctorate/doctoral-study-program.html |
| `kit-kastel-doctoral-research` | HTTP 200 → https://www.kastel.kit.edu/1827.php |
| `imperial-structures-phd-study` | HTTP 200 → https://www.imperial.ac.uk/civil-engineering/research/research-disciplines/structures/study-with-us/phd-study/ |
| `mit-aeroastro-funding` | HTTP 200 → https://aeroastro.mit.edu/education/funding/ |
| `ntu-cee-phd-by-research` | HTTP 200 → https://www.ntu.edu.sg/admissions/graduate/programme/cee-PhD-programme-(by-research) |
| `isae-supaero-doctoral-teams` | HTTP 200 → https://www.isae-supaero.fr/notre-offre-de-formations/formation-doctorale-isae-supaero/ |
| `sedarc-sussex-esrc-2027` | HTTP 200 → https://archive.sussex.ac.uk/study/scholarships/1962-SEDarc-ESRC-PhD-scholarships-for-research-in-the-Social-Sciences |
| `sedarc-royal-holloway-esrc` | HTTP 200 → https://www.royalholloway.ac.uk/studying-here/fees-and-funding/research-degrees/sources-of-funding/sedarc-student-led-studentships/ |
| `senss-dtp-reading-esrc` | HTTP 200 → https://www.reading.ac.uk/doctoral-researcher-college/funding/phd-studentships/esrc-sedarc-dtp |
| `scdtp-southampton-esrc` | HTTP 200 → https://www.southampton.ac.uk/study/fees-funding/scholarships/scdtp |
| `asu-sanford-sociology-phd` | HTTP 200 → https://degrees.asu.edu/masters-phd/major/ASU00/LASOCPHD/sociology-phd |
| `doaks-fellowships` | HTTP 200 → https://www.doaks.org/fellowships-awards/index |
| `leiden-nwo-phd-humanities-archaeology` | HTTP 200 → https://www.universiteitleiden.nl/en/archaeology/graduate-school-archaeology/prospective-phd-candidates/nwo-call-phds-in-the-humanities |
| `classics-l-mailing-list` | HTTP 200 → https://mcl.as.uky.edu/listservs |
| `frankfurt-school-doctoral` | HTTP 200 → https://www.frankfurt-school.de/en/study/doctoral |
| `bis-phd-fellowship` | HTTP 200 → https://www.bis.org/about/careers/early-careers |
| `milano-bicocca-ecostatdata` | HTTP 200 → https://www.dems.unimib.it/en/news/call-applications-phd-economics-statistics-and-data-science-ecostatdata |
| `erasmus-ese-phd` | HTTP 200 → https://www.eur.nl/en/ese/working/phd-vacancies |
| `eea-job-market-hub` | HTTP 200 → https://eeassoc.org/job-market |
| `tu-berlin-irtg-stochastics` | HTTP 200 → https://www3.math.tu-berlin.de/stoch/IRTG/2025/08/25/new-call-for-applications-2/ |
| `eu-dfg-emmy-noether` | HTTP 200 → https://www.dfg.de/en/research-funding/funding-opportunities/programmes/individual/emmy-noether |
| `upatras-chemeng-phd-scholarships` | HTTP 200 → https://www.chemeng.upatras.gr/en/announces/1185 |
| `microsoft-research-careers` | HTTP 200 → https://www.microsoft.com/en-us/research/careers/ |
| `ca-mcgill-intl-external-awards` | HTTP 200 → https://www.mcgill.ca/gps/funding/intl/additional-international-funding-opportunities |
| `ru-is-phd-positions` | HTTP 200 → https://www.ru.is/en/namid/find-your-study-programme/doctoral#department-of-computer-science |
| `ssf-research-institute-doctoral-fid26` | HTTP 200 → https://strategiska.se/wp-content/uploads/sites/2/fid26_en.pdf |
| `au-csiro-topup-uow` | HTTP 200 → https://www.uow.edu.au/research/graduate-research/scholarships/items/csiro-top-up-scholarships.php |
| `qmul-csc-projects` | HTTP 200 → https://www.qmul.ac.uk/maths/postgraduate/postgraduate-research/phd-projects/current-phd-projects/china-scholarship-council-projects/ |
| `maastricht-csc-paused` | HTTP 200 → https://www.maastrichtuniversity.nl/um-china-team |
| `cambridge-studentships-list` | HTTP 200 → https://www.cam.ac.uk/taxonomy/jobs-categories/studentships |
| `ntu-erian-phd` | HTTP 200 → https://www.ntu.edu.sg/erian/about-us/join-us/phd-scholarships |
| `unipd-mlg-phd-scholarships` | HTTP 200 → https://mlg.math.unipd.it/open-positions/ |
| `mila-faq` | HTTP 200 → https://mila.quebec/en/prospective-students-postdocs/frequently-asked-questions |
| `eur-research-master-economics` | HTTP 200 → https://www.eur.nl/en/research-master/research-master-economics |
| `leiden-scholarships` | HTTP 200 → https://www.universiteitleiden.nl/en/scholarships |
| `psl-phd-tracks` | HTTP 200 → https://www.psl.eu/formations/choisir-une-formation/psl-phd-tracks/ |
| `compound-semi-cdt` | HTTP 200 → https://www.cdt-compound-semiconductor.org/about-us/ |
| `nanogune-combined-master-phd` | HTTP 200 → https://www.nanogune.eu/en/combined-master-phd-positions |
| `ictp-postdoc-positions` | HTTP 200 → https://www.ictp.it/opportunity/2026-cmsp-postdoctoral-position |
| `oead-shanghai-office` | HTTP 200 → https://oead.at/en/the-oead/oead-cooperation-offices-abroad/scientific-cooperation-office-in-shanghai |
| `mff-cuni-scholarships` | HTTP 200 → https://www.mff.cuni.cz/en/admissions/scholarships |
| `lmu-life-science-munich-csc` | HTTP 200 → https://www.bio.lmu.de/lsm/en/ |
| `clay-research-fellowship` | HTTP 200 → https://www.claymath.org/fellowship-nominations/ |
| `uchicago-linguistics-funding` | HTTP 200 → https://linguistics.uchicago.edu/graduate/graduate-program/funding |
| `uchicago-humanities-financing` | HTTP 200 → https://artshumanities.uchicago.edu/admissions/tuition-and-financial-aid |
| `brown-five-year-guarantee` | HTTP 200 → https://graduateschool.brown.edu/financing-support/funding-guarantee |
| `tulane-interdisciplinary-phd-stipend` | HTTP 200 → https://medicine.tulane.edu/interdisciplinary-phd-program/stipends-and-benefits |
| `raeng-research-fellowships-entry` | HTTP 200 → https://raeng.org.uk/programmes-and-prizes/programmes/uk-grants-and-prizes/support-for-research/research-fellowships/ |
| `nyu-shanghai-phd-programs` | HTTP 200 → https://shanghai.nyu.edu/page/phd-programs |
| `oxford-csae-economics-scholarships` | HTTP 200 → https://csae.site.ox.ac.uk/scholarships |
| `cuhk-hkpfs` | HTTP 200 → https://www.gs.cuhk.edu.hk/admissions/scholarships-fees/hkpfs |
| `usc-ilab-phd-fall-2027` | HTTP 200 → https://www.i-lab.usc.edu/ |
| `aalto-doctoral-pilot` | HTTP 200 → https://www.aalto.fi/en/doctoralpilot |
| `northwestern-theory-group-prospective` | HTTP 200 → https://theory.cs.northwestern.edu/prospective-graduate-students/ |
| `hpi-database-group-positions` | HTTP 200 → https://hpi.de/en/database-group/home/ |
| `imdea-networks-job-listings` | HTTP 200 → https://networks.imdea.org/taxonomy_jobs/research-2/ |
| `rocq-prover-jobs-board` | HTTP 200 → https://discourse.rocq-prover.org/tag/jobs/15 |
| `warwick-csc-2027` | HTTP 200 → https://warwick.ac.uk/services/dc/schols_fund/applicants/competitions/ |
| `fub-csc-application-procedure` | HTTP 200 → https://www.fu-berlin.de/en/sites/china/foerdermoeglichkeiten/fuer_chinesen/csc-phd-program/application-procedure-phd/index.html |
| `bergamo-csc` | HTTP 200 → https://www.unibg.it/internazionale/destinazione-unibg/riconoscimento-dottorati-ricerca-conseguiti-allestero/phd-grants |
| `qmul-sbcs-csc` | HTTP 300 → https://www.qmul.ac.uk:443/sbcs/postgraduate/phd-programmes/studentships/china-scholarship-council |
| `ualberta-csc-medicine` | HTTP 200 → https://www.ualberta.ca/en/medicine/programs/graduatestudies/china-scholarship-council.html |
| `ubc-4yf-doctoral` | HTTP 200 → https://www.grad.ubc.ca/awards/four-year-doctoral-fellowship-4yf |
| `ucalgary-ages` | HTTP 200 → https://grad.ucalgary.ca/awards-and-funding/award-opportunities/ages |
| `stonybrook-chem-how-to-apply` | HTTP 200 → https://www.stonybrook.edu/chemistry-new/academics/phd-program/how-to-apply.html |
| `lund-psychology-phd-programme` | HTTP 200 → https://www.psy.lu.se/en/research/study-phd-programme?q=education/study-psychology-0/study-phd-programme |
| `mdc-berlin-phd` | HTTP 200 → https://www.mdc-berlin.de/phd |
| `basf-nao-asia-phd` | HTTP 200 → https://www.basf.com/cn/en/microsites/nao/how-to-apply |
| `airbus-vie-phds` | HTTP 200 → https://www.airbus.com/en/careers/students-and-graduates/vie-and-phds |
| `mat-bordeaux-edsc40-funded-theses` | HTTP 200 → https://doctorat.u-bordeaux.fr/application/files/6717/7945/9169/Tableau_projets_finances_2026-2027-CM-MaJ-14mai26.pdf |
| `kochi-tech-csc-kut-phd` | HTTP 200 → https://www.kochi-tech.ac.jp/english/admission/csc_kut_scholarship_program/guideline-full-time-phd-student.html |
| `lmu-csc-scholarship-program` | HTTP 200 → https://www.lmu.de/en/about-lmu/lmu-globally-connected/global-partnerships-and-networks/lmu-csc-scholarship-program/ |
| `canada-postdoctoral-research-award` | HTTP 200 → https://nserc-crsng.canada.ca/en/funding-opportunity/canada-postdoctoral-research-award-program |
| `us-pcm-uw-ess-funding` | HTTP 200 → https://ess.uw.edu/education/graduate-program/ |
| `anu-jcsmr-taiyang-loong-phd` | HTTP 200 → https://jcsmr.anu.edu.au/study/scholarships/taiyang-and-loong-talo-phd-supplementary-scholarship |
| `bifold-graduate-school-berlin` | HTTP 200 → https://www.bifold.berlin/education/graduate-school/admission |
| `econ-princeton-phd-admissions` | HTTP 200 → https://economics.princeton.edu/graduate-program/ |
| `iocb-prague-phd-call` | HTTP 200 → https://www.uochb.cz/en/call-for-phd-applications |
| `ucla-chemistry-biochem-phd-support` | HTTP 200 → https://www.chemistry.ucla.edu/awards-and-fellowships/ |
| `uiuc-psychology-phd-funding` | HTTP 200 → https://psychology.illinois.edu/academics/phd-psychology/psychology-phd-financial-information |
| `berkeley-psych-phd-funding` | HTTP 200 → https://psychology.berkeley.edu/graduate/admission/funding-residency |
| `calgary-werklund-phd-funding` | HTTP 200 → https://werklund.ucalgary.ca/graduate-programs/phd-funding |
| `toronto-eeb-graduate-stipends` | HTTP 200 → https://eeb.utoronto.ca/education/graduate/graduate-finances/graduate-stipends/ |
| `imprs-trust` | HTTP 200 → https://www.imprs-trust.mpg.de/ |
| `usc-dornsife-econ-phd-financial-support` | HTTP 200 → https://dornsife.usc.edu/econ/doctoral/financial-support/ |
| `bu-econ-phd-five-year-funding` | HTTP 200 → https://www.bu.edu/econ/admissions/apply-for-a-phd/expenses-financial-aid/ |
| `immunosensation2-bonn-phd-program` | HTTP 200 → https://www.uni-bonn.de/de/forschung-lehre/early-career/eine-promotion-planen/spps/immunosensation3 |
| `marum-research-academy-job-lists` | HTTP 200 → https://www.marum.de/research-academy/career-development/job-lists.html |
| `unito-csc-phd-preselection` | HTTP 200 → https://en.unito.it/research/opportunities-research-careers/phd/internationalization-phd-courses |
| `au-qimr-positions-vacant` | HTTP 200 → https://www.qimrb.edu.au/people-and-careers |
| `eapls-job-vacancies` | HTTP 200 → https://eapls.org/jobs/vacancies/ |
| `eso-studentship` | HTTP 200 → https://www.eso.org/sci/activities/fellowships-and-studentships/FeSt-overview/ESOstudentship.html |
| `nerc-creates-dla` | HTTP 200 → https://nercdtp.esc.cam.ac.uk/nerc-creates-dla |
| `stanford-doerr-postdoc` | HTTP 200 → https://sustainability.stanford.edu/about-school/dei/postdoctoral-resources/postdoctoral-fellowship-program |
| `cuhk-ees-hkpfs` | HTTP 200 → https://www.ees.cuhk.edu.hk/programme/postgraduate-programmes/postgraduate-programme/ |
| `ucalgary-geoscience-phd` | HTTP 200 → https://grad.ucalgary.ca/future-students/graduate/discover-opportunities/explore-programs/geoscience-phd?page=1 |
| `ocb-jobs` | HTTP 200 → https://www.us-ocb.org/ |
| `crick-phd-programme` | HTTP 200 → https://www.crick.ac.uk/careers-and-study/students/summer-students/phd-student-recruitment |
| `tampere-ippe-epi-phd` | HTTP 200 → https://www.tuni.fi/en/tau/doctoral-programmes/international-doctoral-programme-epidemiology-and-public-health-ippe |
| `cuhk-sph-research-postgrad` | HTTP 200 → https://sphpc.cuhk.edu.hk/rpg-programme/ |
| `cuhk-phd-public-health-hkpfs` | HTTP 200 → https://sphpc.cuhk.edu.hk/phd-in-public-health-2025-26-hong-kong-phd-fellowship-scheme-hkpfs-open-for-application-2/?lang=zh |
| `cambridge-dtp-mr` | HTTP 200 → https://www.medschl.cam.ac.uk/school-clinical-medicine-doctoral-training-programme |
| `illinois-ischool-phd-assistantships` | HTTP 200 → https://ischool.illinois.edu/academics/graduate/phd-information-sciences/tuition-financial-support |
| `indiana-luddy-funding` | HTTP 200 → https://luddy.iu.edu/cost-financial-aid/graduate-funding/index.html |
| `mila-edi-scholarships` | HTTP 200 → https://mila.quebec/en/news/twenty-one-edi-scholarships-awarded-to-exceptional-researchers |
| `schmidt-ai2050-early-career` | HTTP 200 → https://www.schmidtsciences.org/ai2050-early-career-fellows-2024/ |
| `schmidt-ai-in-science-toronto` | HTTP 200 → https://brn.utoronto.ca |
| `hkust-hkpfs` | HTTP 200 → https://fytgs.hkust.edu.hk/scholarships/hong-kong-phd-fellowship-scheme |
| `toronto-chemeng-grad` | HTTP 200 → https://chem-eng.utoronto.ca/graduate-studies/ |
| `oise-funded-phd-cohort` | HTTP 200 → https://www.oise.utoronto.ca/registrar-students/grad-funding |
| `durham-psychology-funding` | HTTP 200 → https://www.durham.ac.uk/departments/academic/psychology/postgraduate-study/funding/ |
| `sse-phd-economics` | HTTP 200 → https://www.hhs.se/education/phd/economics/ |
| `cjbs-phd-funding` | HTTP 200 → https://www.jbs.cam.ac.uk/phd-research-masters/financing-your-phd/ |
| `nl-utrecht-phd-vacancies` | HTTP 200 → https://www.uu.nl/en/organisation/phd-programmes/starting-a-phd-track/phd-vacancies |
| `nl-rug-phd-vacancies` | HTTP 200 → https://www.rug.nl/cf/research/phd-programme/phd-vacancies |
| `nl-euraxess-netherlands` | HTTP 200 → https://www.euraxess.nl:443/ |
| `be-imec-phd` | HTTP 200 → https://www.imec-int.com/en/work-at-imec/job-opportunities/phd-at-imec |
| `getty-predoc-postdoc-fellowships` | HTTP 200 → https://www.getty.edu/projects/pre-and-postdoctoral-fellowships/ |
| `uottawa-phd-intl-research-scholarship` | HTTP 200 → https://www.uottawa.ca/study/graduate-studies/funding-financing/awards/phd-student-international-research-scholarship |
| `utoronto-sgs-financial-support` | HTTP 200 → https://sgs.calendar.utoronto.ca/financial-support |
| `utoronto-connaught-intl` | HTTP 200 → https://www.sgs.utoronto.ca/awards/connaught-doctoral-scholarships/ |
| `ucalgary-funding-floor` | HTTP 200 → https://grad.ucalgary.ca/awards-and-funding/funding-TB-students |
| `sfu-physics-funding` | HTTP 200 → https://www.sfu.ca/physics/graduate/prospective/financial-support.html |
| `laval-doctorate-tuition-exemption` | HTTP 200 → https://www.ulaval.ca/etudes/droits-de-scolarite/etudiant-de-linternational |
| `dal-research-excellence` | HTTP 200 → https://www.dal.ca/faculty/gradstudies/finance-your-studies/scholarships-bursaries/research-excellence-scholarship.html |
| `osgoode-phd-funding` | HTTP 200 → https://www.osgoode.yorku.ca/programs/graduate-program/admissions/funding-and-fees/ |
| `mcmaster-eng-min-funding` | HTTP 200 → https://www.eng.mcmaster.ca//app/uploads/2025/01/Minimum-Funding-Packages-for-Graduate-Students_May-28-2024.pdf |
| `mitacs-elevate-postdoc` | HTTP 200 → https://www.mitacs.ca/our-programs/elevate/ |
| `pims-postdoc` | HTTP 200 → https://pims.math.ca/programs/scientific/postdoctoral |
| `gov-canada-intl-scholarships` | HTTP 200 → https://www.educanada.ca/scholarships-bourses/index.aspx?lang=eng |
| `iisc-international-phd` | HTTP 200 → https://oir.iisc.ac.in/index.php/iisc-full-time-international-research-programmes/ |
| `polyu-hkpfs` | HTTP 200 → https://www.polyu.edu.hk/engl/study/research-postgraduate-programme/hong-kong-phd-fellowship-scheme/ |
| `um-umps-phd` | HTTP 200 → https://grs.um.edu.mo/index.php/prospective-students/phd-funding/um-phd-scholarship/ |
| `purdue-education-grad-funding` | HTTP 200 → https://education.purdue.edu/students/graduate-students/graduate-fellowships-and-assistantships/ |
| `osu-german-admissions-funding` | HTTP 200 → https://germanic.osu.edu/graduate-studies-0/admissions-and-funding |
| `uiowa-engineering-grad-funding` | HTTP 200 → https://engineering.uiowa.edu/future-students/graduate-programs/graduate-funding |
| `uiowa-microbiology-financial-support` | HTTP 200 → https://microbiology.medicine.uiowa.edu/graduate-education/admissions/financial-support |
| `umd-smith-phd-financial-support` | HTTP 200 → https://www.rhsmith.umd.edu/programs/phd/admissions/financial-support |
| `paris-saclay-adi-cotutelle` | HTTP 200 → https://www.universite-paris-saclay.fr/en/adi-international-doctoral-cotutelle-funding-programme-2026 |
| `psl-doctorat-college` | HTTP 200 → https://www.psl.eu/formations/choisir-une-formation/ |
| `best-toulouse-cofund` | HTTP 200 → https://www.utoulouse.fr/medias/fichier/2025-11-27-un-nouveau-programme-doctoral-europe-en_1764324558566-pdf?INLINE=FALSE&jsonLdModel= |
| `arcane-grenoble-cofund` | HTTP 200 → https://arcane.univ-grenoble-alpes.fr/news/phd-cofund-call |
| `research-luxembourg-phd-portal` | HTTP 200 → https://www.researchluxembourg.org/en/be-with-us/start-your-phd-with-us/ |
| `us-cornell-cs-phd-funding` | HTTP 200 → https://www.cs.cornell.edu/phd-computer-science |
| `us-harvard-seas-phd-funding` | HTTP 200 → https://seas.harvard.edu/current-prospective-students/prospective-gradaute-students/funding-scholarship-graduate-programs |
| `us-uchicago-social-sciences-funding` | HTTP 200 → https://socialsciences.uchicago.edu/admissions/funding-and-financing |
| `erc-avcr-selection-procedures` | HTTP 200 → https://www.avcr.cz/en/about-us/career/selection-procedures |
| `iisc-ipdf-postdoc` | HTTP 200 → https://www.iisc.ac.in/careers/post-doctoral-fellowship/ |
| `iiser-pune-intl-phd` | HTTP 200 → https://www.iiserpune.ac.in/education/programmes/international-programmes |
| `um-talent-programme-rskto` | HTTP 200 → https://rskto.um.edu.mo/umtp/ |
| `karolinska-doctoral-admission` | HTTP 200 → https://education.ki.se/doctoral-education/want-to-study-at-doctoral-level-at-karolinska-institutet |
| `nki-vacancies` | HTTP 200 → https://www.nki.nl/careers-study/vacancies/ |
| `biozentrum-phd-faq` | HTTP 200 → https://phdstudents.biozentrum.unibas.ch/faq-phd-at-the-biozentrum/ |
| `ecn-berlin-phd` | HTTP 200 → https://www.neurocure.de/career/educational-programs/einstein-center-for-neurosciences-berlin.html |
| `sussex-csc-scholarships` | HTTP 200 → https://archive.sussex.ac.uk/study/scholarships/1756-China-Scholarship-Council-CSC-University-of-Sussex-Scholarships |
| `durham-business-phd-scholarships` | HTTP 200 → https://www.durham.ac.uk/business/programmes/phd/phd-scholarships/ |
| `loughborough-csc-phd` | HTTP 200 → https://www.lboro.ac.uk/study/postgraduate/fees-funding/research-degree-funding/china-scholarship-council/ |
| `reading-international-phd-studentships` | HTTP 200 → https://www.reading.ac.uk/doctoral-researcher-college/funding/phd-studentships/international-phd-studentships |
| `qmul-csc-joint-phd` | HTTP 200 → https://www.qmul.ac.uk/maths/postgraduate/postgraduate-research/fees-and-funding/china-scholarship-council/ |
| `amolf-phd-jobs` | HTTP 200 → https://www.amolf.nl/careers/vacancy-overview/?position%5B0%5D=phd |
| `4tu-sai-engd-vacancies` | HTTP 200 → https://www.4tu.nl/sai/education/vacancies/ |
| `ut-ids-vacancy` | HTTP 200 → https://www.utwente.nl/en/eemcs/ids/work/vacancy/ |
| `lumc-graduate-school-phd` | HTTP 200 → https://www.lumc.nl/en/research/graduate-school/becoming-a-phd-candidate/ |
| `nus-cs-phd-scholarships` | HTTP 200 → https://www.comp.nus.edu.sg/programmes/pg/phdcs/scholarships/ |
| `ntu-ccds-phd-cs-engineering` | HTTP 200 → https://www.ntu.edu.sg/spms/admissions/grad/detail/ccds-phd-computing-datascience |
| `astar-singa-research-projects` | HTTP 200 → https://www.a-star.edu.sg/scholarships/research-projects |
| `hkust-science-rpg` | HTTP 200 → https://science.hkust.edu.hk/academic_programs/postgrad_prog/research_postgraduate/admissions |
| `uts-csc-phd` | HTTP 200 → https://www.uts.edu.au/for-students/admissions-entry/scholarships/scholarships-search/csc-uts-phd-scholarship |
| `uow-csc-joint-phd` | HTTP 200 → https://www.uow.edu.au/research/graduate-research/scholarships/items/joint-postgraduate-scholarships-program---china-scholarship-council-csc.php |
| `auckland-csc-phd` | HTTP 200 → https://www.auckland.ac.nz/en/study/international-students/scholarships-loans-and-funding/country-specific-scholarships-and-funding0.html |
| `ufz-higrade-doctoral` | HTTP 200 → https://www.ufz.de/higrade/index.php?en=41184 |
| `cerge-ei-phd-economics` | HTTP 200 → https://ei.cerge-ei.cz/phd-in-economics/ |
| `jagiellonian-doctoral-scholarship` | HTTP 200 → https://phd.uj.edu.pl/pl-PL/scholarship-financial-support/regular |
| `rockefeller-graduate-program` | HTTP 200 → https://www.rockefeller.edu/education-and-training/graduate-program-in-bioscience/ |
| `mitacs-accelerate-phd-fellowship` | HTTP 200 → https://www.mitacs.ca/our-programs/accelerate-fellowship/ |
| `salk-academic-training` | HTTP 200 → https://www.salk.edu/about/careers/academic-training/ |
| `uwo-ivey-phd-funding` | HTTP 200 → https://www.ivey.uwo.ca/phd/admissions/funding/ |
| `dartmouth-graduate-stipends` | HTTP 200 → https://guarinigrad.dartmouth.edu/ |
| `cruk-scotland-institute-phd` | HTTP 200 → https://www.crukscotlandinstitute.ac.uk/study/studentships/ |
| `cruk-manchester-phd-studentships` | HTTP 200 → https://www.bmh.manchester.ac.uk/study/research/funding-fees/funded-programmes/cruk-phd-studentships/ |
| `nl-erasmus-mc-phd-routes` | HTTP 200 → https://www.eur.nl/en/erasmusmc/graduate-school/phd-tracks/obtaining-phd-position |
| `nl-erasmus-mc-scholarships` | HTTP 200 → https://www.eur.nl/en/erasmusmc/programmes/practical-matters/scholarships |
| `nl-erasmus-mc-vacancies` | HTTP 200 → https://www.werkenbijerasmusmc.nl/en/vacancies |
| `lu-lih-doctoral-training` | HTTP 200 → https://www.lih.lu/en/article/new-phd-grants/ |
| `jobs-ac-uk-microbiology-studentships` | HTTP 200 → https://www.jobs.ac.uk:443/categories/microbiology |
| `studyinfinland-doctoral-admissions` | HTTP 200 → https://www.studyinfinland.fi/admissions/doctoral-admissions |
| `durham-csc-joint-award` | HTTP 200 → https://www.durham.ac.uk/study/scholarships/international/chinese-scholarships-council/ |
| `harvard-international-graduate-funding` | HTTP 200 → https://scholarships.harvard.edu/international-graduate-students/ |
| `stanford-bioengineering-financial-aid` | HTTP 200 → https://bioengineering.stanford.edu/academics-admission/graduate-funding |
| `cambridge-guimaraes-phd-2027` | HTTP 200 → https://guimaraes.phy.cam.ac.uk/join-our-group/ |
| `utexas-ml-research-fellows` | HTTP 200 → https://ml.utexas.edu/postdoctoral-positions |
| `us-berkeley-statistics-phd-financial-support` | HTTP 200 → https://statistics.berkeley.edu/academics/phd/admissions/financial-support |
| `us-berkeley-grad-division-funding` | HTTP 200 → https://grad.berkeley.edu/financial/options-for-financial-support/doctoral-funding-packages/ |
| `us-utaustin-grad-recruitment-fellowship` | HTTP 200 → https://graduate.utexas.edu/funding/fellowships/grad-school/recruitment |
| `bristol-pg-research-scholarship` | HTTP 200 → https://www.bristol.ac.uk/students/support/finances/scholarships/phd-research-scholarship/ |
| `bonn-hcm-postdoc-positions` | HTTP 200 → https://www.mathematics.uni-bonn.de/hsm-school/postdoctoral-positions |
| `northumbria-solar-space-phd` | HTTP 200 → https://www.northumbria.ac.uk/research/research-a-z/solar-and-space-physics/fully-funded-phd-opportunities/ |
| `exeter-nerc-gw4-dtp` | HTTP 200 → https://www.exeter.ac.uk/study/pg-research/funding/phdfunding/fundedcentres/gw4/ |
| `tum-life-sciences-doctorate` | HTTP 200 → https://www.ls.tum.de/en/ls/research/doctorate/ |
| `bern-gcb-graduate-school` | HTTP 200 → https://www.gcb.unibe.ch/ |
| `ihub-iitmandi-postdoc-call` | HTTP 200 → https://www.ihubiitmandi.in/wp-content/uploads/2025/01/Advertisement-new.pdf |
| `cam-med-funding-opportunities` | HTTP 200 → https://www.medschl.cam.ac.uk/institutions/medicine/join/work-with-us |
| `imperial-gida-studentships` | HTTP 200 → https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/opportunities/studentships/ |
| `mlai-ellis-phd-admission-guidelines` | HTTP 200 → https://ellis.eu/research/phd-postdoc/guidelines-phd-admission-process |
| `psyedu-sheffield-psychology-phd-opportunities` | HTTP 200 → https://sheffield.ac.uk/psychology/postgraduate/phd |
| `psyedu-colorado-psych-neuro-recruiting` | HTTP 200 → https://www.colorado.edu/psych-neuro/graduate-programs/application-information/faculty-recruiting-graduate-students |
| `imperial-business-school-phd-funding` | HTTP 200 → https://www.imperial.ac.uk/business-school/study/phd/ |
| `hec-paris-phd-fees-funding` | HTTP 200 → https://www.hec.edu/en/phd-program/financing |
| `ubc-sauder-marketing-phd` | HTTP 200 → https://www.grad.ubc.ca/prospective-students/graduate-degree-programs/phd-business-administration-marketing-behavioural-science |
| `utep-business-phd-2026-applications` | HTTP 200 → https://www.utep.edu/business/graduate/phd/admission.html |
| `ainse-postgraduate-research-award` | HTTP 200 → https://www.ainse.edu.au/postgraduate/ |
| `uva-phd-vacancies-page` | HTTP 200 → https://www.uva.nl/en/phd |
| `ut-careers-phd-page` | HTTP 200 → https://utwentecareers.nl/en/ut-as-employer/phd/ |
| `eur-university-phd-vacancies` | HTTP 200 → https://www.eur.nl/en/working-at-eur/vacancies/overview |
| `uoft-utias-funding-2026-27` | HTTP 200 → https://www.utias.utoronto.ca/graduate-students/2026-27-funding-and-financial-support/ |
| `uoft-cs-funding-tuition` | HTTP 200 → https://web.cs.toronto.edu/graduate/funding-tuition-awards |
| `waterloo-international-doctoral-funding` | HTTP 200 → https://uwaterloo.ca/environment/graduate/future-graduate-students/funding-packages/funding-international-doctoral-students |
| `ubc-okanagan-phd-minimum-funding` | HTTP 200 → https://gradstudies.ok.ubc.ca/prospective-students/research-graduate-programs/ |
| `mcgill-chiu-kay-lui-csc-fellowships` | HTTP 200 → https://www.mcgill.ca/gps/funding/chiu-kay-lui-csc-fellowships |
| `imperial-design-engineering-deps` | HTTP 200 → https://www.imperial.ac.uk/design-engineering/study/phd/funding-opportunities/design-engineering-scholarships/design-engineering-phd-scholarships-deps/ |
| `nus-overseas-postdoc-fellowship` | HTTP 200 → https://www.nus.edu.sg/careers/wp-content/uploads/2024/01/NUS-OPF-scheme.pdf |
| `bar-ilan-postdoc-fellowship` | HTTP 200 → https://validate.perfdrive.com/?ssa=3962ef57-d02d-4d80-887d-5aafda77122c&ssb=25817246217&ssc=https%3A%2F%2Facad-sec.biu.ac.il%2FPostDrE&ssi=6807fad6-dzai-4a31-b964-b9bae9536f2b&ssk=botmanager_support@radware.com&ssm=11299680284157523103950170114997&ssn=92ef8153245b2c2c13aa48ed541549b096059f783574-45ae-4d5d-8b28cf&sso=ba2af49f-7ef7b45bce7c269508691c58ac5831f157d91500ed43856f&ssp=09511769211797811275179781582914722&ssq=72179305103786481383951037362756415628222&ssr=My40MS4yMTAuMTIx&sst=Mozilla/5.0%20(Windows%20NT%2010.0;%20Win64;%20x64)%20AppleWebKit/537.36%20(KHTML,%20like%20Gecko)%20Chrome/126.0%20Safari/537.36&ssu=&ssv=&ssw=&ssx=eyJ1em14IjoiN2ZjMDAwMDYyYThjZDYtODc3Yy00ODk2LWFhNjItNjM2OWUxOTFlM2IxMS0xNzk3ODUxMDM3MTE1MC0wMTM4NWQxNjZhZWI3YTJkODQzMTAiLCJyZCI6ImJpdS5hYy5pbCIsIl9fdXptZiI6IjdmOTAwMDlmNzgzNTc0LTQ1YWUtNGQ1ZC04NDlmLTdlZjdiNDViY2U3YzEtMTc5Nzg1MTAzNzExNTAtMDAyMjhjMjRkMjJkYzJlZTk1MjEwIn0= |
| `hkust-fytgs-fees` | HTTP 200 → https://fytgs.hkust.edu.hk/admissions/Admissions-to-Hong-Kong-Campus/submitting-an-application/scholarships-and-fees#fees |
| `polyu-ise-fellowship-schemes` | HTTP 200 → https://www.polyu.edu.hk/gs/prospective-students/fellowship-scholarship-schemes/ |
| `nus-soc-graduate-scholarships` | HTTP 200 → https://www.comp.nus.edu.sg/financial-support/graduate-scholarships/ |
| `shanahan-fellowship-allen-institute` | HTTP 200 → https://alleninstitute.org/careers/shanahan-foundation-fellowship |
| `northwestern-tgs-phd-funding-faq` | HTTP 200 → https://www.tgs.northwestern.edu/funding/about-graduate-funding/funding-faqs.html |
| `stonybrook-genetics-graduate-program` | HTTP 200 → https://www.stonybrook.edu/gradgenetics/about/welcome.html |
| `nl-nwo-phd-humanities-uva-aihr` | HTTP 200 → https://aihr.uva.nl/phds-in-the-humanities/becoming-a-phd-candidate/phd-candidates-employed-by-the-faculty-of-humanities |
| `nl-tue-jobs-vacancies` | HTTP 200 → https://www.tue.nl/en/working-at-tue/vacancy-overview/ |
| `lu-fnr-afdoc` | HTTP 200 → https://www.fnr.lu/funding-instruments/afdoc/ |
| `hhmi-hanna-gray-postdoc` | HTTP 200 → https://www.hhmi.org/programs/hanna-h-gray-fellows?utm_source=mpd&utm_medium=online-ad&utm_campaign=hgf-2022 |
| `pasteur-research-calls` | HTTP 200 → https://research.pasteur.fr/fr/project/call-emulate-2020-mucibiome-impact-of-the-colon-mucus-layer-colonized-by-microbiota-on-the-colonic-epithelium-mechanics-under-strech-and-on-the-pathogenesis-of-entamoeba-histolytica/ |
| `cruk-career-development-fellowship` | HTTP 200 → https://www.cancerresearchuk.org:443/for-researchers/apply-for-and-manage-your-funding/our-funding-schemes/career-development-fellowship |
| `us-rochester-urmc-biostat-financial-aid` | HTTP 200 → https://www.urmc.rochester.edu/education/graduate/phd/statistics/apply/financial-aid |
| `us-georgetown-biology-phd-funding` | HTTP 200 → https://biology.georgetown.edu/phd-program/funding/ |
| `us-georgetown-grad-school-phd-fellowships` | HTTP 200 → https://grad.georgetown.edu/financial-support/merit-based-financial-aid/fellowships/ |
| `us-indiana-public-health-cost` | HTTP 200 → https://publichealth.indiana.edu/doctoral/cost.html |
| `sofinaboel-fellowship-2027` | HTTP 200 → https://www.frs-fnrs.be/fr/financements/sofinaboel-fellowships-2027 |
| `univ-eiffel-theses-candidates` | HTTP 200 → https://www.univ-gustave-eiffel.fr/?lang=en |
| `usmb-college-doctoral-grants` | HTTP 200 → https://www.univ-smb.fr/college-doctoral/doctorat/candidater-au-concours/ |
| `uni-lu-yadias-doctoral-fellowship-2026` | HTTP 200 → https://yadias.uni.lu/call-information/ |
| `us-umass-cics-funding` | HTTP 200 → https://www.cics.umass.edu/academics/academic-policies/graduate-programs-policies/msphd-degree-requirements/other-msphd-program-information |
| `us-uci-bren-funding` | HTTP 200 → https://informatics.ics.uci.edu/graduate-application-process/ |
| `us-brown-cs-phd` | HTTP 200 → https://cs.brown.edu/degrees/doctoral/ |
| `koc-gsse-financial-aid` | HTTP 200 → https://gsse.ku.edu.tr/en/application/financial-aid-packages/ |
| `bath-research-with-impact-phd` | HTTP 200 → https://www.bath.ac.uk/announcements/university-of-bath-launches-research-with-impact-phd-scholarships/ |
| `aberdeen-csc-china-funding` | HTTP 200 → https://www.abdn.ac.uk/study/international/country-territory/china/funding |
| `aberystwyth-aberdoc-scholarships` | HTTP 200 → https://www.aber.ac.uk/en/study-with-us/pg-studies/scholarships/ |
| `bangor-postgraduate-funding` | HTTP 200 → https://www.bangor.ac.uk/studentfinance/postgraduate/funding |
| `hk-sg-hkust-weihan-phd-openings` | HTTP 200 → https://weihan.people.ust.hk/?page_id=40 |
| `ru-phd-decolonising-reparations-2026` | HTTP 200 → https://www.ru.nl/en/working-at/job-opportunities/opportunity-expired |
| `eur-future-phd-candidates` | HTTP 200 → https://www.eur.nl/en/working-at-eur/working-areas/phd |
| `macdiarmid-phd-scholarships` | HTTP 200 → https://www.macdiarmid.ac.nz/about-us/join-us/phd-scholarships |
| `dodd-walls-phd-projects` | HTTP 200 → https://www.doddwalls.ac.nz/about-us/join-us |
| `rbi-available-research-jobs` | HTTP 200 → https://euraxess.ec.europa.eu/search?keys=RU%C4%90ER%20BO%C5%A0KOVI%C4%86%20INSTITUTE&type=job_offer |
| `fesb-split-doctoral-2026` | HTTP 200 → https://eng.fesb.unist.hr/2026/04/24/doctoral-study-call-for-applications-for-academic-year-2026-2027/ |
| `unibuc-physics-phd-admission-en` | HTTP 200 → https://doctorat.fizica.unibuc.ro/Doctorat/Admitere/Main.php |
| `lzp-postdoc-activity-1119` | HTTP 200 → https://www.lzp.gov.lv/lv/1st-call-research-applications-under-1119-activity-post-doctoral-research |
| `adum-offers-explainer` | HTTP 200 → https://www.universite-paris-saclay.fr/recherche/doctorat-et-hdr/proposer-un-sujet-de-these |
| `kiel-chem-job-links` | HTTP 200 → https://ravel.pctc.uni-kiel.de/boss/links/job-search/ |
| `rcs-phd-mphil` | HTTP 200 → https://www.rcs.ac.uk/courses/phd-mphil/ |
| `reading-afesp-phd` | HTTP 200 → https://ourresearch.reading.ac.uk/earth-system-prediction/phd-opportunities/ |
| `nber-predoc-postings` | HTTP 200 → https://www.nber.org/career-resources/research-assistant-positions-not-nber |
| `jpal-predoc-programs` | HTTP 200 → https://www.povertyactionlab.org/resource/pre-doctoral-programs |
| `cz-gacr-postdoc-calls` | HTTP 200 → https://www.med.muni.cz/en/research-and-development/project-support/news-calls/ga-cr-calls-for-2027-announced |
| `sk-upjs-postdoc-2026` | HTTP 200 → https://www.upjs.sk/en/actualities/call-for-applications-for-postdoctoral-research-positions/ |
| `chicago-booth-phd-financial-aid` | HTTP 200 → https://www.chicagobooth.edu/phd/admissions/financial-aid |
| `scheller-phd-funding` | HTTP 200 → https://www.scheller.gatech.edu/explore-programs/phd/funding/index.html |
| `ohio-state-fisher-phd-funding` | HTTP 200 → https://fisher.osu.edu/graduate/phd-programs |
| `nl-uva-kdvi-phd-employee` | HTTP 200 → https://kdvi.uva.nl/research/phd-work/phd-student-as-an-employee |
| `nl-maastricht-phd-vacancies-page` | HTTP 200 → https://www.maastrichtuniversity.nl/about-um/faculties/school-business-and-economics/research/phd/prospective-phd-candidate-looking |
| `fr-ens-csc-phd-cooperation` | HTTP 200 → https://www.ens.psl.eu/en/une-formation-d-exception/formations/echanges-internationaux/other-exchange-programs-and |
| `reading-darc-vacancies` | HTTP 200 → https://ourresearch.reading.ac.uk/met-darc/aboutus/vacancies-in-darc/ |
| `oxford-earth-sciences-dphil-admissions` | HTTP 200 → https://www.earth.ox.ac.uk/graduate/admissions |
| `mcgill-eps-funding` | HTTP 200 → https://www.mcgill.ca/eps/programs/graduate-programs/funding |
| `hku-sph-research-postgraduate` | HTTP 200 → https://sph.hku.hk/en/Teaching-and-Learning/Research-Postgraduate |
| `lmu-munich-epi-public-health-daad` | HTTP 200 → https://www.med.lmu.de/ibe/de/ph.d.-medical-research-in-epidemiology-and-public-health/ |
| `uoregon-cms-phd-ge-funding` | HTTP 200 → https://journalism.uoregon.edu/scholarships-funding/graduate-funding |
| `lindner-cincinnati-phd` | HTTP 200 → https://www.business.uc.edu/programs-degrees/graduate/phd.html |
| `iowa-state-ivy-phd` | HTTP 200 → https://www.ivybusiness.iastate.edu/academics/phd-program/ |
| `lancaster-lums-phd-funding` | HTTP 200 → https://www.lancaster.ac.uk/lums/phd/funding/ |
| `hitotsubashi-mext-business-doctoral` | HTTP 200 → https://international.hit-u.ac.jp/en/pros/mext/apply/ |
| `guelph-idts-award` | HTTP 200 → https://www.uoguelph.ca/regweb/studentfinance/apps/grawards?id=I5982 |
| `yale-political-science-funding` | HTTP 200 → https://politicalscience.yale.edu/academics/graduate-program/funding-professional-development-resources |
| `tamu-ece-funding-policy` | HTTP 200 → https://engineering.tamu.edu/electrical/admissions-and-aid/scholarships-aid/graduate/index.html |
| `purdue-engineering-phd-funding` | HTTP 200 → https://engineering.purdue.edu/ENE/academics/graduate |
| `berkeley-math-financial-aid` | HTTP 200 → https://math.berkeley.edu/graduate/funding |
| `us-cs-uf-cise-fellowship-ta` | HTTP 200 → https://cise.ufl.edu/admissions/graduate/ |
| `us-cs-colorado-boulder-funding` | HTTP 200 → https://www.colorado.edu/cs/admissions/graduate-admissions/funding-opportunities |
| `us-cs-uh-phd-assistantship` | HTTP 200 → https://www.uh.edu/nsm/computer-science/graduate/admissions/funding/index.php |
| `us-ucsc-graduate-division-support` | HTTP 200 → https://graduateadmissions.ucsc.edu/help-for-applicants/financial-support/ |
| `giessen-gcsc-doctoral-scholarships` | HTTP 200 → https://www.uni-giessen.de/login?came_from=/de/fbz/ggkgcsc/graduierten-programme/index/promotion/stipendien/ausschreibung |
| `aspen-summer-program` | HTTP 200 → https://aspenphys.org/for-physicists/admissions-and-eligibility-criteria/ |
| `ictp-math-postdoc-2026` | HTTP 200 → https://2022.ictp.it/opportunity/mathematics-postdoctoral-positions-2027 |
| `cruk-scotland-centre-phd-studentship` | HTTP 200 → https://www.crukscotlandcentre.ac.uk/training/phd-studentships |
| `airc-short-term-fellowships-abroad` | HTTP 200 → https://www.direzionescientifica.airc.it/funding-for-research/other-funding-opportunities/ |
| `irish-cancer-society-fellowships` | HTTP 200 → https://www.cancer.ie/cancer-research/researchers-hub/apply-for-funding/fellowships |
| `sk-nsp-scholarships` | HTTP 200 → https://www.scholarships.sk:443/ |
| `janelia-careers-lab-postdoc` | HTTP 200 → https://www.hhmi.org/careers/janelia |
| `ualberta-math-stats-funding` | HTTP 200 → https://www.ualberta.ca/en/mathematical-and-statistical-sciences/graduate-studies/funding.html |
| `gfz-career-doctoral-entry` | HTTP 200 → https://www.gfz.de/en/career/phd-at-gfz |
| `mittag-leffler-junior-fellowship` | HTTP 200 → https://www.mittag-leffler.se/calls/call-for-junior-fellowships/ |
| `rmit-hci-phd-scholarship` | HTTP 200 → https://www.rmit.edu.au/scholarships/research/phd-scholarship-in-computer-science-human-computer-interaction |
| `cu-boulder-cs-fall-2027-recruiting` | HTTP 200 → https://www.colorado.edu/cs/admissions/graduate-admissions/discover-graduate-programs |
| `hhmi-freeman-hrabowski-scholars` | HTTP 200 → https://www.hhmi.org/programs/freeman-hrabowski-scholars |
| `cuhk-sph-phd-public-health` | HTTP 200 → https://sphpc.cuhk.edu.hk/phd-in-public-health-2025-26-hong-kong-phd-fellowship-scheme-hkpfs-open-for-application-2/ |
| `uwindsor-doctoral-entrance-award` | HTTP 200 → https://www.uwindsor.ca/graduate-studies/456/scholarships-and-awards |
| `uiceland-doctoral-grants-fund` | HTTP 200 → https://english.hi.is/research/funds-and-grants/internal-grants/phd-grants-fund |
| `usc-annenberg-communication-phd` | HTTP 200 → https://annenberg.usc.edu/admissions/tuition-and-financial-aid |
| `purdue-me-phd-guarantee` | HTTP 200 → https://engineering.purdue.edu/ME/graduate/prospective |
| `dzne-doctoral-researchers` | HTTP 200 → https://www.dzne.de/en/career/career-options/science/ |
| `gfz-potsdam-job-offers` | HTTP 200 → https://www.gfz.de/en/career/job-offers |
| `arizona-infosci-phd-funding` | HTTP 200 → https://infosci.arizona.edu/phd-information/admissions-funding |
| `jic-foundation-rotation-phd` | HTTP 200 → https://jic.ac.uk/training-careers/postgraduate-opportunities/rotation-phd/ |
| `clemson-cs-phd-faq` | HTTP 200 → https://www.clemson.edu/cecas/departments/computing/academics/graduates/faq.html |
| `gatech-public-policy-phd-guaranteed-funding` | HTTP 200 → https://spp.gatech.edu/graduate/phd |
| `oulu-open-positions` | HTTP 200 → https://oulunyliopisto.varbi.com/en/ |
| `sokendai-statistical-science-phd` | HTTP 200 → http://www.soken.ac.jp/en/admission/application_info/stat/ |
| `ncsu-ece-phd-funding` | HTTP 200 → https://ece.ncsu.edu/grad/phd/funding/ |
| `ntu-npgs-scholarship` | HTTP 200 → https://www.ntu.edu.sg/admissions/graduate/financialmatters/scholarships/npgs |
| `eurasip-jobs-phd` | HTTP 200 → https://jobs.eurasip.org/ |
| `imperial-itp-phd-recruitment` | HTTP 200 → https://www.imperial.ac.uk/media/imperial-college/research-centres-and-groups/intelligent-transmission/PhD-recruitment.pdf |
| `loughborough-sehs-funding-opportunities` | HTTP 200 → https://www.lboro.ac.uk/schools/sport-exercise-health-sciences/postgraduate-research/funding/ |
| `gmu-history-art-history-phd-funding` | HTTP 200 → https://historyarthistory.gmu.edu/graduate/graduate-student-resources/funding |
| `unlv-graduate-assistantship-benefits` | HTTP 200 → https://www.unlv.edu/graduatecollege/ga/benefits |
| `siepr-young-scholars-postdoc` | HTTP 200 → https://siepr.stanford.edu/programs/young-scholars-program/young-scholars-program-postdoctoral-fellows-application |
| `jk-science-tokyo-wise-sss` | HTTP 200 → https://www.wise-sss.titech.ac.jp/en/news/doctoral-level-education-and-student-support-system/ |
| `rsu-doctoral-grants-erdf` | HTTP 200 → https://www.rsu.lv/en/news/second-selection-competition-doctoral-grants-riga-stradins-university-announced |
| `prismas-maxiv-doctoral` | HTTP 200 → https://www.maxiv.lu.se/education-outreach/programs-and-activities/prismas/ |
| `binghamton-som-phd-funding` | HTTP 200 → https://www.binghamton.edu/som/academics/ |
| `isye-or-doctoral-program` | HTTP 200 → https://www.isye.gatech.edu/academics/doctoral/degrees/operations-research |
| `ibm-goldstine-postdoc-fellowship` | HTTP 200 → https://research.ibm.com/labs/yorktown-heights/goldstine |
| `unsw-canberra-csc-phd` | HTTP 200 → https://www.unsw.edu.au/canberra/study-with-us/scholarships |
| `pitt-biostat-phd-faq` | HTTP 200 → https://www.publichealth.pitt.edu/biostatistics/financial-aid/frequently-asked-questions-financial-aid |
| `stanford-gap-12-month-phd-funding` | HTTP 200 → https://vpge.stanford.edu/fellowships-funding/graduate-student-funding |
| `hirszfeld-doctoral-school-recruitment` | HTTP 200 → https://szkoladoktorska.hirszfeld.pl/en/doctoral-school/recruitment/current-recruitment/ |
| `bse-upf-economics-phd-track` | HTTP 200 → https://bse.eu/masters-degrees/economics-finance/upf-phd-track |
| `cuni-physics-phd-quantum-optics` | HTTP 200 → https://www.mff.cuni.cz/en/physicsphd/f6/program-overview |
| `hku-biosch-ecology-biodiversity-postgrad` | HTTP 200 → https://www.biosch.hku.hk/research/eb-research-studies-2/ |
| `hokkaido-lfs-igp-scholarship` | HTTP 200 → https://www.lfsci.hokudai.ac.jp/en/info/2323.html |
| `manchester-mae-pgrta-dse516` | HTTP 200 → https://www.jobs.ac.uk/search/?academicDisciplineFacet[0]=engineering-and-technology&subDisciplineFacet[0]=mechanical-engineering&subDisciplineFacet[1]=aerospace-engineering&jobTypeFacet[0]=phds&salaryBandFacet[0]=10000-14999&salaryBandFacet[1]=up-to-9999&salaryBandFacet[2]=15000-19999&expired-job-redirect=true |
| `sheffield-mecheng-phd` | HTTP 200 → https://sheffield.ac.uk/mac/phd/projects |
| `dfg-gefoerderte-verfahren-jobs` | HTTP 200 → https://www.dfg.de/de/ueber-uns/geschaeftsstelle/karriereseite/dfg-gefoerderte-verfahren |
| `iuj-scholarship` | HTTP 200 → https://www.iuj.ac.jp/admissions/cost/ |
| `burnet-study` | HTTP 200 → https://www.burnet.edu.au/careers-and-study/study-at-burnet/ |
| `isglobal-phd-programme` | HTTP 200 → https://www.isglobal.org/-/isglobal-phd-programme |
| `smith-school-oxford-dphil-route` | HTTP 200 → https://www.smithschool.ox.ac.uk/page/graduate-students |
| `epfl-edmx-applicants` | HTTP 200 → https://www.epfl.ch/education/phd/edmx-materials-science-and-engineering/edmx-how-to-apply/ |
| `stipendium-hungaricum-study-finder` | HTTP 200 → https://stipendiumhungaricum.hu/wp-content/uploads/2019/11/study.jpg |
| `ista-phd-program` | HTTP 200 → https://phd.pages.ista.ac.at/apply/ |
| `sbp-phd-program` | HTTP 200 → https://sbpdiscovery.org/education/graduate-school/curriculum-policies/ |
| `syracuse-maxwell-phd-admission` | HTTP 200 → https://www.maxwell.syr.edu/academics/public-administration-international-affairs-department/public-administration-all-programs/phd-in-public-administration/admission |
| `ku-graduate-scholarships` | HTTP 200 → https://www.ku.ac.ae/scholarships-postgraduate |
| `ethz-ai-center-postdoc-fellowship-2027` | HTTP 200 → https://jobs.ethz.ch/site/index |
| `ethz-ai-center-doctoral-fellowship-2027-posting` | HTTP 200 → https://www.jobs.ethz.ch/site/index |
| `ethz-robotx-phd-fellowship-2027` | HTTP 200 → https://jobs.ethz.ch/site/index |
| `ethz-robotx-postdoc-fellowship` | HTTP 200 → https://jobs.ethz.ch/site/index |
| `ethz-robot-learning-doctoral-soft-robotics` | HTTP 200 → https://jobs.ethz.ch/site/index |
| `max-planck-eth-cls-job-posting-2026` | HTTP 200 → https://jobs.ethz.ch/site/index |
| `fraunhofer-promovieren-guide` | HTTP 200 → https://www.fraunhofer.de/content/dam/zv/de/jobs-karriere/Promovieren-mit-Fraunhofer.pdf |
| `usyd-defence-innovation-network-phd-supplement` | HTTP 200 → https://www.sydney.edu.au/scholarships/a/defence-innovation-network-postgraduate-research-supplementary-s.html |
| `york-history-of-art-ahrc-dla-2027` | HTTP 200 → https://www.york.ac.uk/history-of-art/study/partnerships/ |
| `nber-fellowship-calls` | HTTP 200 → https://www.nber.org/career-resources/calls-fellowship-applications |
| `mit-sfs-overview-funding` | HTTP 200 → https://sfs.mit.edu/graduate-students/funding-and-aid/departmental-funding/ |
| `rochester-phd-funding-faq` | HTTP 200 → https://rochester.edu/college/gradstudies/costs-financial-support/financial-support.html |
| `rcsi-star-phd` | HTTP 200 → https://www.rcsi.com/dublin/research-and-innovation/research-careers/star-programme/star-phd |
| `passau-dfg-rtg-2720-dpe` | HTTP 200 → https://www.wiwi.uni-passau.de/en/strategy-innovation/research/dfg-research-training-group-digital-platform-ecosystems-dpe |
| `hanken-doctoral-funding-routes` | HTTP 200 → https://www.hanken.fi/en/apply/programmes/phd-programme/financing-doctoral-studies |
| `auckland-fmhs-deans-intl-doctoral` | HTTP 200 → https://www.auckland.ac.nz/en/study/scholarships-and-awards/find-a-scholarship/deans-international-doctoral-scholarship-640-fmhs.html |
| `utoronto-factor-inwentash-sw-phd-funding` | HTTP 200 → https://socialwork.utoronto.ca/funding-page/phd-funding-2/ |
| `ruc-vacant-positions` | HTTP 200 → https://ruc.dk/en/working-roskilde-university |
| `nyu-tandon-phd-fellowship` | HTTP 200 → https://engineering.nyu.edu/research/office-research/phd-student-funding |
| `jax-phd-cooperative` | HTTP 200 → https://www.jax.org/education-and-learning/pre-and-postdoctoral-program/phd-programs |
| `hec-montreal-phd-funding-guide` | HTTP 200 → https://www.hec.ca/sites/default/files/2026-09/regulations-governing-funding-phd.pdf |
| `bcm-phd-benefits` | HTTP 200 → https://www.bcm.edu/education/graduate-school-of-biomedical-sciences/admissions/stipends-benefits/fees-and-expenses/2021-22-fees-and-expenses |
| `trent-phd-guaranteed-funding` | HTTP 200 → https://www.trentu.ca/graduatestudies/funding-tuition/funding |
| `bc-chemistry-funding` | HTTP 200 → https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/academics/graduate/welcome/ |
| `dtu-framebio-recruitment` | HTTP 200 → https://framebio.dtu.dk/Recruitment |
| `camk-doctoral-recruitment-2026` | HTTP 200 → https://geoplanetschool.camk.edu.pl/2026-2027-recruitment-in-the-discipline-of-astronomy/ |
| `esa-exploration-science-cofunded-phd` | HTTP 200 → https://explorationscience.esa.int/research-opportunities/call-for-co-funded-phd-research-proposals-for-esa-exploration-science/ |
| `mila-supervision-requests` | HTTP 200 → https://mila.quebec/en/prospective-students-and-postdocs/research-programs/request-supervisor |
| `riken-aip-student-recruitment` | HTTP 200 → https://aip.riken.jp/aip-osc2-0/ |
| `hessian-ai-research` | HTTP 200 → https://www.hessian.ai/research/ |
| `imperial-chem-eng-phd-scholarships` | HTTP 200 → https://www.imperial.ac.uk/chemical-engineering/courses/postgraduate/phd/scholarships/ |
| `cambridge-ieef-phd` | HTTP 200 → https://ieef.cam.ac.uk/new-phd-scholarships-available/ |
| `polyu-hkpfs-portal` | HTTP 200 → https://www.polyu.edu.hk/gs/prospective-students/hkpfs/ |
| `kaust-faster-join` | HTTP 200 → https://kaustforms.formstack.com/forms/join_faster |
| `osu-comparative-studies-graduate-funding` | HTTP 200 → https://comparativestudies.osu.edu/graduate/prospective-graduate-students/graduate-funding |
| `colorado-mechanical-phd-funding` | HTTP 200 → https://www.colorado.edu/mechanical/academics/ms-programs/funding-and-fellowships |
| `ua-grad-college-ga-benefits` | HTTP 200 → https://grad.arizona.edu/gaships/ |
| `uci-socsci-funding-within` | HTTP 200 → https://www.gradstudies.socsci.uci.edu/funding/funding_within_uci.php |
| `queens-psych-funding` | HTTP 200 → https://www.queensu.ca/psychology/graduate-program/prospective-students/funding-awards-and-financial-support |
| `dal-psych-financial-information` | HTTP 200 → https://www.dal.ca/faculty/science/psychology_neuroscience/programs/graduate-programs/financial-information.html |
| `mcgill-spgh-funding-policy` | HTTP 200 → https://www.mcgill.ca/spgh/about-us/governance/graduate-student-funding-policy |
| `brandeis-heller-phd-funding` | HTTP 200 → https://www.brandeis.edu/graduate-admissions/tuition-financial-aid/phd.html |
| `mqv-imprs-qst-doctoral-fellowships` | HTTP 200 → https://www.munich-quantum-valley.de/education/doctoral-fellowships |
| `chalmers-ees-graduate-school` | HTTP 200 → https://www.chalmers.se/en/research/doctoral-studies/graduate-schools/energy-environment-and-systems/ |
| `erasmus-mc-phd-vacancies` | HTTP 200 → https://www.eur.nl/en/erasmusmc/graduate-school/phd-tracks/obtaining-phd-position/phd-vacancies |
| `ijs-young-researchers-fellowships` | HTTP 200 → https://www.ijs.si/ijsw/Young%20researchers%2C%20fellowships |
| `semmelweis-sh-social-science` | HTTP 200 → https://apply.stipendiumhungaricum.hu/courses/course/4126-phd-semmelweis-university-doctoral-school-social-science-sociological-sciences |
| `renyi-doctoral-calls` | HTTP 200 → https://www.renyi.hu/en/news/renyi-institute-announces-calls-doctoral-and-visiting-researcher-applications |
| `unicamp-pppd-imecc-2026` | HTTP 200 → https://prpg.unicamp.br/wp-content/uploads/sites/10/2026/03/Edital-PPPD-IMECC-2026.pdf |
| `ozyegin-gsb-phd-scholarship` | HTTP 200 → https://library.ozyegin.edu.tr/en/phd-business/scholarship-opportunities-2026-2027 |
| `bocconi-phd-econ-fin-fellowships` | HTTP 200 → https://www.unibocconi.it/en/programs/phd/admission-phd-programs/financial-conditions |
| `sciences-po-econ-doctoral-contract` | HTTP 200 → https://www.sciencespo.fr/ecole-recherche/en/academics/phd/doctorate-economics/ |
| `crest-genes-doctoral-contracts` | HTTP 200 → https://crest.science/research/doctoral-studies-and-phd-track/ |
| `ip-paris-econ-phd-track` | HTTP 200 → https://www.ip-paris.fr/education/phd-track/phd-track-economie |
| `cuhk-econ-phd-camp-2026` | HTTP 200 → https://www.econ.cuhk.edu.hk/en/news-and-events/event/cuhk-economics-phd-recruitment-camp-2026/ |
| `frbsf-sargent-dissertation-fellowship` | HTTP 200 → https://www.frbsf.org/work-with-us/careers/thomas-j-sargent-dissertation-fellowship/ |
| `harvard-hou-family-taiwan-fellowship` | HTTP 200 → https://fairbank.fas.harvard.edu/affiliation-2/hou-family-fellows-in-taiwan-studies/ |
