# 信源可用性报告

生成时间：2026-12-31T11:29:54+00:00（由 `scripts/probe_sources.py` 在 GitHub Actions 中真实访问生成）

- 链接：4005 个，✅ 可访问 3572，⚠️ 被拦截/需登录 318，❌ 失效 115
- 抓取器：16 个，能拿到岗位 12 个

## 抓取器

| 信源 | 状态 | 样例岗位 | 耗时 | 错误 |
| --- | :-: | --- | --- | --- |
| `academictransfer` | ✅ 5 | Post Doc: Learning interactions in collective cell migration | 110.9s |  |
| `agu-careers` | ✅ 5 | University of Victoria: Postdoctoral and PhD Opportunities in Geodesy and Geomec | 1.8s |  |
| `bluesky-phd-position` | ✅ 5 | Functional Cancer Genomics PhD Position 2027 at the University of Helsinki Start | 2.5s |  |
| `chemistry-world-jobs` | ⚠️ 0 条  |  | 2.0s |  |
| `cstheory-jobs` | ✅ 5 | MathQuEST Postdoctoral Researcher on “Fully Optimal Verifiable Computation” at T | 1.2s |  |
| `daad-phdgermany` | ❌  |  | 136.5s | ConnectTimeout: HTTPSConnectionPool(host='www.daad.de', port=443): Max retries exceeded with url: /en/studying-in-germany/phd-studies-research/phd-germany/?phd-p=1 (Caused by ConnectTimeoutError(<HTTPSConnection(host |
| `euraxess` | ✅ 5 | Postdoctoral studies in RNA Biology (scholarship) | 2.3s |  |
| `inspire-jobs` | ✅ 5 | PhD in theoretical physics | 3.4s |  |
| `jobbnorge` | ✅ 5 | Stipendiat i energiteknologi og geovitenskap | 2.8s |  |
| `jobrxiv` | ✅ 5 | Doctoral student position in Exercise Timing and Muscle Energy Metabolism (MSCA  | 3.2s |  |
| `jobs-ac-uk` | ✅ 5 | PhD Studentship: Actuated Microdevices for Oral Delivery of Biologics | 4.7s |  |
| `physics-today-jobs` | ✅ 2 | Institute of Science and Technology Austria (ISTA): Fully Funded PhD Positions | 1.9s |  |
| `science-careers` | ✅ 5 | Helmholtz-Zentrum München: PhD Positions in Metabolic Disease within the MEDIcul | 1.4s |  |
| `sfn-neurojobs` | ❌  |  | 1.3s | HTTPError: 404 Client Error: Not Found for url: https://neurojobs.sfn.org/jobsrss/?keywords=phd |
| `the-unijobs` | ❌  |  | 1.1s | ParseError: syntax error: line 1, column 0 |
| `varbi` | ✅ 5 | Postdoctoral position in Electrical Engineering with focus on radio-based sensin | 20.8s |  |

## 需要关注的链接

⚠️ 多为网站拦截脚本访问（403/429）或需要登录，浏览器中通常可正常打开；❌ 需修复。

| 信源 | 状态 | 详情 |
| --- | :-: | --- |
| `aarhus-arts-4plus4-phd` 奥胡斯大学文学院 4+4 博士奖学金公开征集（含人类学） | ❌ | HTTP 404 |
| `abg` ABG（Association Bernard Gregory） | ❌ | HTTP 404 → https://abg.asso.fr/en/candidatOffres |
| `alberta-innovates-gss` Alberta Innovates 研究生奖学金（AI-GSS） | ❌ | HTTP 404 |
| `alliance-paris-lumieres-postdoc-2026` Alliance Paris Lumières 博士后合同（2027 批次） | ❌ | DNS 解析失败 |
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
| `cuhk-pgs-studentship` 香港中文大学 · 研究生助学金（PGS）与 HKPFS 说明 | ❌ | HTTP 404 → https://www.cuhk.edu.hk/en/admissions/postgraduate-studentship.html |
| `data61-phd-rmit` RMIT Data61 博士奖学金 | ❌ | HTTP 404 → https://www.rmit.edu.au/scholarships/research/phd-data61 |
| `dfe-qub-phd-funding` 北爱尔兰 DfE 博士奖学金（女王大学贝尔法斯特分校） | ❌ | HTTP 404 |
| `dff-international-postdoc-grant` 丹麦 DFF 国际博士后资助 | ❌ | HTTP 404 |
| `edinburgh-neuro-jobs-phds` 爱丁堡神经科学中心职位与博士机会汇总 | ❌ | HTTP 404 |
| `edinburgh-neuroscience-jobs` Edinburgh Neuroscience 职位页 | ❌ | HTTP 404 → https://edinburghneuroscience.ed.ac.uk/opportunities/jobs-internships-phds |
| `edstep-phd-financing` 格勒诺布尔阿尔卑斯大学 EDSTEP 博士经费类型说明（合同博士 / CIFRE） | ❌ | HTTP 404 |
| `eth-ai-center-doctoral-fellowships` ETH AI Center Doctoral Fellowships | ❌ | HTTP 404 |
| `ethz-dphys-open-positions` ETH Zürich 物理系 D-PHYS 博士/博后岗位入口页 | ❌ | HTTP 404 |
| `fau-math-phd-ta-stipend` 佛罗里达大西洋大学数学系博士助教 | ❌ | HTTP 404 → https://www.fau.edu/science/departments/math/ta.php |
| `fr-lille-engsys-thesis-funding-2026` 里尔大学 ENGSYS 博士资助征集汇总（2026） | ❌ | HTTP 404 → https://egengsys.univ-lille.fr/en/welcome/news/news-detail/campagnes-de-financements-de-these-2026 |
| `fu-berlin-csc-phd-program-2026` 柏林自由大学（FU Berlin）CSC 博士合作项目 2026 岗位说明 | ❌ | HTTP 404 |
| `fwf-hertha-firnberg-postdoc` FWF Hertha Firnberg 女性博士后职业项目（奥地利） | ❌ | HTTP 404 |
| `helmholtz-munich-chc-postdoc` Helmholtz Munich 计算健康中心博后项目 | ❌ | HTTP 404 |
| `hiit-postdoc-cs` HIIT（赫尔辛基信息技术研究所）计算机科学博士后岗位 | ❌ | DNS 解析失败 |
| `hitec-graduate-school` HITEC 亥姆霍兹能源与气候博士培训项目（Jülich） | ❌ | HTTP 404 |
| `hk-sg-cuhk-ccs-phd-fellowship` CUHK 中国语文学系博士奖学金 | ❌ | HTTP 404 |
| `hku-cs-how-to-apply-2027` HKU 计算机科学系 2027 年研究型博士申请指南 | ❌ | HTTP 404 → https://www.cs.hku.hk/programmes/research-based/how-to-apply-2027 |
| `hku-cs-phd-admissions` HKU 计算与数据科学学院 PhD/MPhil 招生页 | ❌ | HTTP 404 → https://www.cs.hku.hk/programmes/research-based/mphil-phd-admission |
| `imprs-kir-historical-reciprocities` IMPRS-KIR「Knowledge and Its Resources: Historical Reciprocities」博士项目（MPIWG 与柏林三所大学） | ❌ | HTTP 404 |
| `imprs-qd-heidelberg-application` IMPRS-QD 海德堡量子动力学与凝聚态国际研究生院（申请页） | ❌ | HTTP 404 |
| `imprs-quantum-science-technology` IMPRS 量子科学与技术（慕尼黑）博士招生 | ❌ | HTTP 404 |
| `isae-supaero-doctoral-teams` ISAE-SUPAERO 博士研究团队（含 ONERA 联合团队） | ❌ | HTTP 404 |
| `iza-jobs-portal` IZA 劳动经济研究所招聘平台 | ❌ | DNS 解析失败 |
| `jk-kaist-kim-group-openings` KAIST Sangsik Kim 课题组招生（博后/博士/硕士） | ❌ | HTTP 404 |
| `jpl-nasa-npp` NASA Postdoctoral Program（NPP，可派驻 JPL） | ❌ | DNS 解析失败 |
| `kaist-mlv-openings` KAIST 机器学习与视觉实验室（MLV）招聘页 | ❌ | HTTP 404 |
| `kaust-phd-admissions-portal` KAUST 硕博/博士申请入口 | ❌ | HTTP 404 |
| `kavli-institute-cosmology-fellowship` 剑桥 Kavli 宇宙学研究所研究员（Kavli Institute Fellowship） | ❌ | HTTP 404 |
| `kcl-imaging-cdt` KCL EPSRC 成像博士培训中心（Imaging CDT）博士 | ❌ | HTTP 404 |
| `laval-goodman-doctoral-studentship` 拉瓦尔大学 Goodman 药物研发博士奖学金 | ❌ | HTTP 404 |
| `london-nerc-dtp` 伦敦 NERC 博士培训伙伴（London NERC DTP） | ❌ | HTTP 404 |
| `manchester-social-anthropology-phd` 曼彻斯特大学社会人类学博士 | ❌ | HTTP 404 → https://www.manchester.ac.uk/study/postgraduate-research/programmes/list/03205/phd-social-anthropology/SOAN70652#programme-details |
| `mannheim-baor-phd` 曼海姆大学 商业分析与运筹学 博士助研岗位 | ❌ | HTTP 404 |
| `mannheim-om-phd-programme` 曼海姆商学院运营管理全奖博士项目 | ❌ | HTTP 404 |
| `meduniwien-open-positions` 维也纳医科大学（MedUni Wien）在招岗位总页 | ❌ | HTTP 404 |
| `mlai-studyinaustria-ista` ISTA 全额资助博士岗（奥地利留学门户） | ❌ | HTTP 404 |
| `mpifg-postdoctoral-program-2027` 马普社会研究所（MPIfG）博士后项目 2027 | ❌ | HTTP 410 |
| `mrc-dtp` UKRI 博士 studentship 申请指南（含 MRC DTP） | ❌ | HTTP 404 |
| `nationalarchives-cdp-guidance` 英国国家档案馆 · 合作博士（Collaborative Doctoral Partnerships）指南 | ❌ | HTTP 410 |
| `nl-nwo-phd-humanities-rug` 格罗宁根大学 NWO「人文学博士」项目（2026 轮） | ❌ | HTTP 404 |
| `novo-research-abroad-postdoc-bioscience` Novo Nordisk Foundation 海外研究博后（Bioscience and Basic Biomedicine） | ❌ | HTTP 404 |
| `nsysu-intl-phd-scholarship` 中山大学（高雄）国际博士生奖学金 | ❌ | HTTP 404 |
| `nsysu-oia-outstanding-intl-scholarship` 中山大学优秀国际生奖学金（OIA 官网） | ❌ | HTTP 404 |
| `nus-overseas-postdoc-fellowship` NUS 海外博士后奖学金（NUS-OPF）申请流程 | ❌ | HTTP 404 → https://www.nus.edu.sg/careers/wp-content/uploads/2024/01/NUS-OPF-scheme.pdf |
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
| `paris8-arte-cd-2026-2029` 巴黎第八大学 ARTE 博士合同（2026–2029） | ❌ | DNS 解析失败 |
| `physics-utah-phd-appguide` 犹他大学物理系博士申请指南（资助条款） | ❌ | HTTP 404 → https://www.physics.utah.edu/wp-content/uploads/sites/65/2024/08/AppGuideF25.pdf |
| `pku-boya-postdoc` 北京大学博雅博士后（北大博士后网通知） | ❌ | HTTP 404 |
| `polyu-xiao-huang-ai-lab` PolyU 黄晓（AI 实验室）· 全奖博士与博后招生 | ❌ | HTTP 404 → https://www4.comp.polyu.edu.hk/~xiaohuang/lab.html |
| `postech-financial-aid` POSTECH 国际研究生资助政策 | ❌ | HTTP 404 |
| `postech-intl-admission-guide-2026` POSTECH 国际研究生招生指南（2026） | ❌ | HTTP 404 |
| `psl-curie-immunology-postdoc` PSL / Institut Curie 免疫学博士后岗位（2026） | ❌ | HTTP 404 |
| `qub-dfe-media-broadcast-studentships` 贝尔法斯特女王大学 DfE 全额博士奖学金（媒体与广播） | ❌ | HTTP 404 → https://www.qub.ac.uk/courses/postgraduate-research/phd-opportunities/dfe-fully-funded-phd-studentships--media-and-broadcast.html |
| `riken-aip-postdoc-26-548-xai` RIKEN AIP 博士后（26-548，可解释 AI 团队） | ❌ | HTTP 404 |
| `riken-jra-call` 理研 Junior Research Associate（JRA）兼职研究员 | ❌ | HTTP 404 |
| `riken-researcher-26-372` 理研（RIKEN）研究员/博士后公开招聘 26-372 | ❌ | HTTP 404 |
| `ruhr-bochum-developmental-psychology-phd` 波鸿鲁尔大学 发展心理学博士研究助理（早期儿童情景记忆项目） | ❌ | HTTP 410 |
| `sk-bilateral-scholarships-china` 斯洛伐克教育部双边奖学金（含中国名额） | ❌ | HTTP 404 |
| `snu-president-fellowship` 首尔大学总统奖学金（SNU President Fellowship） | ❌ | HTTP 404 |
| `st-andrews-epsrc-studentship` 圣安德鲁斯大学 EPSRC 博士奖学金 | ❌ | HTTP 404 |
| `stipendium-hungaricum-2026-27-news` Stipendium Hungaricum 2026/27 申请公告（匈牙利政府奖学金，含博士） | ❌ | HTTP 404 |
| `stipendium-hungaricum-study-finder` 匈牙利 Stipendium Hungaricum 官方项目检索入口（Study Finder） | ❌ | HTTP 404 |
| `sutd-external-fellowships` SUTD 外部奖学金（A*STAR、AISG 等博士奖学金列表） | ❌ | HTTP 404 |
| `sutd-istd-phd-opportunities` SUTD ISTD 博士机会（按课题组列出在招项目） | ❌ | HTTP 404 |
| `sutd-pgf` SUTD President's Graduate Fellowship | ❌ | HTTP 404 |
| `sutd-presidential-postdoc` 新加坡科技设计大学总统博士后奖学金（SUTD-PPF） | ❌ | HTTP 404 |
| `swinburne-research-stipend` Swinburne 博士研究津贴奖学金 | ❌ | HTTP 404 |
| `swinburne-supra` 斯威本科技大学研究生研究奖（SUPRA） | ❌ | HTTP 404 |
| `telethon-global-call` Fondazione Telethon 全球科学人才征集 | ❌ | HTTP 404 → https://www.fondazionetelethon.org/global-call-for-scientific-talent-at-the-fondazione-telethon-institutes |
| `toronto-phs-phd-funding-policy` 多伦多大学 Dalla Lana 公共卫生学院博士资助政策 | ❌ | HTTP 404 → https://www.dlsph.utoronto.ca/academic-policies/phd-funding-policy-for-phs-students-2025-26 |
| `tuebingen-ml-cluster-open-positions` 图宾根大学机器学习卓越集群岗位页 | ❌ | HTTP 404 |
| `ua-grad-college-ga-benefits` 亚利桑那大学研究生院助教/助研（GA）福利 | ❌ | DNS 解析失败 |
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
| `aa-school-phd-programme` 伦敦 AA 建筑联盟学院博士项目 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `aalto-msca-solar-wind-sail-phd` Aalto 大学 MSCA 博士网络岗：电推进太阳风帆任务设计 | ⚠️ | HTTP 403 |
| `aarhus-math-phd-2027` 奥胡斯大学数学系博士岗位（概率论与分析，2027 年 2 月起） | ⚠️ | HTTP 403 |
| `acls-fellowships-competition` ACLS Fellowships（美国学术团体协会人文社科奖学金） | ⚠️ | HTTP 403 |
| `agu-findajob-geology` AGU FindAJob 地质学职位页 | ⚠️ | HTTP 403 |
| `agu-findajob-ocean-science-phd` AGU FindAJob 海洋科学博士/博后筛选页 | ⚠️ | HTTP 403 |
| `aist-innhr-postdoc-en` AIST 博士后研究员英文招聘页（innhr） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aist-ncm-recruit` AIST 英文招聘页（博士后与研究岗） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ajou-university-graduate-scholarship` 亚洲大学（Ajou University）研究生奖学金（BK21 与校内奖学金） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `alcf-margaret-butler-fellowship` ALCF Margaret Butler 计算科学奖学金 | ⚠️ | HTTP 403 |
| `almoa-dn-positions` ALMOA 博士网络（Klagenfurt 协调，13 个博士岗） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `amu-doctoral-contracts` 普罗旺斯大学（AMU）博士合同竞争（2026–2029） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `amu-ed372-financing` 艾克斯-马赛大学 ED372 博士资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `amu-ed659-funding` 艾克斯-马赛大学 ED659 博士资助 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `amu-ed67-contrat-doc-2026-2029` Aix-Marseille 大学 ED 67 博士合同申请表（2026–2029） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `amu-inter-ed-doctoral-contracts` Aix-Marseille 大学跨博士学院合同征集（Collège doctoral） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `anu-taiyang-loong-phd` ANU Taiyang and Loong 计算生物博士奖学金（JCSMR） | ⚠️ | HTTP 403 |
| `arch-daniels-postdoc-funding` 多伦多大学 Daniels 学院 · 博士后资助机会列表 | ⚠️ | HTTP 403 → https://www.daniels.utoronto.ca/research/postdoctoral-funding-opportunities/research-excellence-postdoctoral-fellowship-program |
| `aries-dtp-studentships` ARIES 博士培训伙伴奖学金（含 Cefas 合作 CASE 项目） | ⚠️ | HTTP 405 |
| `arizona-cs-aid` 亚利桑那大学计算机系研究生资助 | ⚠️ | HTTP 503 |
| `aston-phd-health-life-sciences` 阿斯顿大学博士项目（健康与生命科学，含资助岗位） | ⚠️ | HTTP 403 |
| `au-csiro-data61-studyaustralia-portal` CSIRO Data61 PhD 奖学金（Study Australia 官方检索页） | ⚠️ | HTTP 500 |
| `au-health-perfusion-pet-phd` 奥胡斯大学 Perfusion PET 成像工具博士项目 · 招生 | ⚠️ | HTTP 403 |
| `au-hudson-student-brochure` Hudson 研究所研究生手册（Monash 授位） | ⚠️ | HTTP 403 |
| `au-physics-orbitronics-phd` 奥胡斯大学 轨道电子学与拓扑物理博士（2026 年 11 月征集） | ⚠️ | HTTP 403 |
| `au-tech-mass-spec-imaging-phd` 奥胡斯大学 计算质谱成像与空间代谢组学博士 · 招生 | ⚠️ | HTTP 403 |
| `auburn-chemeng-intl-assistantship` 奥本大学化学工程博士（助研/助教资助） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `aviz-inria-hci-jobs` Inria AVIZ 可视化与人机交互团队招聘页 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `basel-endress-postdoc-cluster` Georg H. Endress 博士后奖学金（巴塞尔–弗赖堡量子集群） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `biblhertz-census-reception-antiquity` Census Fellowship in the Reception of Antiquity（洪堡大学 / 沃伯格 / Hertziana） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `bih-phd-programme-en` 柏林卫生研究院 BIH 英文博士项目（Translate to English PhD Programme） | ⚠️ | HTTP 403 → https://www.bihealth.org/en/translation/innovation-enabler/academy/promotion-of-young-talents/translate-to-englisch-bih-phd-programm |
| `biozentrum-phd-faq` Biozentrum 博士生常见问题（FAQ） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `biozentrum-phd-fellowship` 巴塞尔大学 Biozentrum PhD Fellowship | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `biozentrum-phd-fellowships` 巴塞尔大学 Biozentrum PhD 奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `birmingham-sr-phd-admissions` 伯明翰大学空间研究与引力波博士招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `bms-berlin` Berlin Mathematical School（MATH+） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `bonn-math-postdoc-positions` 波恩大学数学系 · 博士后岗位 | ⚠️ | HTTP 403 → https://www.mathematics.uni-bonn.de/login?came_from=/hcm/opportunities/jobs/postdoc-positions |
| `botany-society-jobs-board` 美国植物学会（BSA）共享职位板 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `brandeis-heller-phd-funding` 布兰迪斯大学 Heller 学院博士资助页 | ⚠️ | HTTP 403 |
| `brandeis-ibs-econ-finance-phd` Brandeis 国际商学院国际经济与金融博士（全额资助） | ⚠️ | HTTP 403 |
| `brandeis-neuroscience-funding` 布兰迪斯大学（Brandeis）神经科学博士资助 | ⚠️ | HTTP 403 |
| `buffalo-econ-financial-aid` 布法罗大学经济系研究生资助与助理 | ⚠️ | HTTP 403 |
| `buffalo-exercise-nutrition-assistantships` 纽约州立大学布法罗分校运动与营养科学助教/助研岗位 | ⚠️ | HTTP 403 |
| `buffalo-urban-regional-planning-phd` 布法罗大学城市与区域规划 PhD | ⚠️ | HTTP 403 |
| `bytedance-scholarship` ByteDance Scholarship（字节跳动奖学金） | ⚠️ | ReadTimeout（超时） |
| `cam-esrc-dtp-studentship` 剑桥 CAM-DTP ESRC 社科博士奖学金页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `cea-dam-postdocs-2026-livret` CEA DAM 2026 博士后岗位手册 | ⚠️ | HTTP 503 |
| `cea-dam-theses-2026-livret` CEA DAM 2026 博士课题手册 | ⚠️ | HTTP 503 |
| `cees-uzh-fellowship` 苏黎世大学 CEES 东欧与欧亚研究员计划 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `cgu-studyintaiwan-scholarship-339` 长庚大学博士奖学金（Study in Taiwan 页） | ⚠️ | HTTP 525 |
| `che-intl-scholarship-programs` 以色列高教委（CHE）国际生奖学金项目总目录 | ⚠️ | HTTP 403 |
| `chem-weizmann-graduate` Weizmann 研究生与博后入口 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `cifre-anrt` CIFRE（法国企业联合培养博士）说明 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ciqus-vacancies` CiQUS 圣地亚哥大学化学研究中心招聘页 | ⚠️ | HTTP 500 |
| `cispa-cristal-lab-trustworthy-ai-phd-postdoc` CISPA CRISTAL 实验室 可信 AI 博士与博后招聘 | ⚠️ | HTTP 403 |
| `cornell-kic-nanoscale-postdoc` 康奈尔 Kavli 研究所（KIC）纳米科学实验博士后奖学金 | ⚠️ | HTTP 403 |
| `cranfield-net-zero-aviation-cdt` 克兰菲尔德大学净零航空博士培训中心（Net Zero Aviation CDT） | ⚠️ | HTTP 502 |
| `crest-genes-doctoral-contracts` CREST / GENES 博士合同（ENSAE 经济与统计） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `csiro-ai-for-missions-phd` CSIRO AI for Missions 博士奖学金（澳大利亚） | ⚠️ | HTTP 403 |
| `csiro-iphd-opportunities` CSIRO 工业博士（iPhD）项目机会 | ⚠️ | HTTP 403 |
| `csiro-iphd-program-research-opportunities` CSIRO iPhD 工业博士项目（研究机会列表） | ⚠️ | HTTP 403 |
| `csiro-postdoctoral-fellowships` CSIRO Postdoctoral Fellowships（含 CERC 研究员岗位） | ⚠️ | HTTP 403 |
| `csiro-postgraduate-studentships` CSIRO 研究生奖学金计划 | ⚠️ | HTTP 403 |
| `cuhk-phd-public-health-hkpfs` CUHK 公共卫生 PhD（HKPFS 资助名额） | ⚠️ | ReadTimeout（超时） |
| `cuhk-sph-phd-public-health` 香港中文大学公共卫生 Research PhD（可申请 HKPFS） | ⚠️ | ReadTimeout（超时） |
| `cuhk-sph-research-postgrad` 香港中文大学公共卫生及基层医疗学院研究生（MPhil/PhD） | ⚠️ | ReadTimeout（超时） |
| `curie-ic-phd` Institut Curie 国际博士项目（IC-PhD，巴黎） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `daad-ainet-postdoc-network` DAAD AInet 国际 AI 早期职业研究者项目（Postdoc-NeT-AI） | ⚠️ | HTTP 403 |
| `daad-china` DAAD 北京代表处 | ⚠️ | HTTP 503 |
| `daad-china-foerderprogramme-deutschland` DAAD 中国办公室 · 德国资助项目检索（面向中国学生） | ⚠️ | HTTP 503 → https://www.daad.org.cn/de/foerderung-finden/foerderprogramme-in-deutschland |
| `daad-dlr-research-fellowships` DAAD-DLR 研究奖学金（航空航天/能源/交通） | ⚠️ | HTTP 403 |
| `daad-ifi-postdoc-ai-cs` DAAD IFI 研究奖学金（AI 与计算机科学国际流动项目，博后线） | ⚠️ | HTTP 403 |
| `daad-international-programmes-db` DAAD International Programmes 数据库（英文博士项目筛选） | ⚠️ | HTTP 403 |
| `daad-kc-wong-postdoc` DAAD-王宽诚博士后奖学金（中文页） | ⚠️ | HTTP 503 |
| `daad-phdgermany` DAAD PhDGermany 数据库 | ⚠️ | HTTP 403 |
| `daad-phdgermany-programme-page` DAAD PhDGermany 项目说明页 | ⚠️ | HTTP 403 |
| `daad-prime-postdoc` DAAD PRIME 博士后研究项目（德国） | ⚠️ | HTTP 403 |
| `daad-scholarship-db` DAAD 奖学金数据库 | ⚠️ | HTTP 403 |
| `dartmouth-graduate-stipends` 达特茅斯学院研究生院津贴与福利 | ⚠️ | HTTP 403 |
| `dartmouth-mellon-postdoc` Dartmouth Leslie Center 梅隆博士后（Mellon Postdoctoral Fellowships） | ⚠️ | HTTP 403 |
| `desy-doctoral-positions` DESY 博士研究主题与岗位（汉堡、采泽） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `desy-fellowship-exp-particle-physics` DESY Fellowships · 实验粒子物理博后（每年两轮） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `desy-fellowship-theoretical-particle-physics` DESY Fellowships · 理论粒子物理博后（每年一轮） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `desy-theory-phd-positions` DESY 理论物理组博士岗位（汉堡） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `diw-graduate-center-phd` DIW Berlin Graduate Center 博士项目（经济学，柏林） | ⚠️ | HTTP 403 |
| `dlr-graduate-program` DLR 博士研究生培训计划（DLR Graduate Program） | ⚠️ | HTTP 403 |
| `doaks-fellowships` Dumbarton Oaks 拜占庭与古典研究初级研究员奖 | ⚠️ | HTTP 403 |
| `dumbarton-oaks-mellon-landscape-fellowships` Dumbarton Oaks Mellon 园林与景观研究员奖学金 | ⚠️ | HTTP 403 |
| `eco-n-leipzig-graduiertenkolleg` ECO-N 莱比锡博士培训组（Graduiertenkolleg） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ed-erasme-contrats-2026` ED Érasme（巴黎北大学）博士合同招生 | ⚠️ | HTTP 503 |
| `ed-galilee-contrats-2026` ED Galilée（巴黎北大学）博士合同招生 | ⚠️ | HTTP 503 |
| `elte-stipendium-hungaricum` 匈牙利 Stipendium Hungaricum 博士项目（ELTE 页面） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `enerhy-cdt` EnerHy 绿氢与风能博士培训中心（CDT） | ⚠️ | HTTP 403 |
| `ens-paris-saclay-cdsn` ENS Paris-Saclay 特定博士合同（CDSN） | ⚠️ | HTTP 503 |
| `erc-research-in-germany-stg` Research in Germany：ERC Starting Grants 说明 | ⚠️ | HTTP 403 |
| `erc-uzh-postdoc-erc-cog` 苏黎世大学博后资助页：ERC Consolidator Grant | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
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
| `euan-macdonald-mnd-phd` Euan MacDonald Centre MND 博士 studentship（爱丁堡/邓迪/圣安德鲁斯） | ⚠️ | HTTP 503 |
| `eurofusion-engineering-grants` EUROfusion 工程资助（Engineering Grants） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `eutopia-cotutelle-programme-hub` EUTOPIA 联合培养（co-tutelle）博士项目总页 | ⚠️ | HTTP 503 |
| `fau-imprs-sc` IMPRS-SC 突触与神经回路国际马普研究生院（FAU） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `fbk-international-phd` 布鲁诺·凯斯勒基金会（FBK）国际博士项目 | ⚠️ | HTTP 403 |
| `federation-hdr-scholarships` Federation University 研究生（HDR）奖学金总页 | ⚠️ | HTTP 403 |
| `ford-predoctoral-fellowship-sfsu` Ford Foundation Predoctoral Fellowship（经高校页面介绍） | ⚠️ | HTTP 403 → https://www.sfsu.edu/departments/fellowships |
| `forhistiur-stellenanzeigen` ForHistIur 法律史职位公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fr-ens-csc-call-2024` ENS Paris-Saclay · CSC 博士资助通知 | ⚠️ | HTTP 503 |
| `fr-insa-lyon-utt-csc` INSA Lyon × UTT CSC 全额博士项目 | ⚠️ | HTTP 503 |
| `fraunhofer-emft-phd` Fraunhofer EMFT 博士入口（微系统与传感器方向） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fraunhofer-fhr-doctorate` Fraunhofer FHR 博士入口（Doctoral Degree at Fraunhofer FHR） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fraunhofer-fokus-science-careers` 弗劳恩霍夫 FOKUS（柏林）科研与博士培养入口 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fraunhofer-iee-jobs-theses-phd` Fraunhofer IEE · 博士论文与博士岗位招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fraunhofer-ilt-doctorate` 弗劳恩霍夫激光技术研究所（ILT）直接入职博士岗位 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fraunhofer-individual-doctoral-projects` Fraunhofer 个人博士项目（Individual Doctoral Projects） | ⚠️ | HTTP 403 |
| `fraunhofer-ipm-phd-program` 弗劳恩霍夫物理测量技术研究所（IPM）博士项目 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `fraunhofer-promovieren-guide` Fraunhofer《Promovieren mit Fraunhofer》博士说明（官方 PDF） | ⚠️ | ReadTimeout（超时） |
| `g-evol-muenster-open-phd` G-Evol 开放博士岗位列表（明斯特大学） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `gal-predoc-usc` 加利西亚大区预博士资助（含 USC） | ⚠️ | HTTP 500 |
| `galilee-cd-session2-2026` 巴黎北大学 ED Galilée 博士合同 2026 第二轮 | ⚠️ | HTTP 503 |
| `gifu-english-agri-phd` 岐阜大学联合农学研究科英文授课博士项目（2027） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `grass-fellowship-mbl` Grass Fellowship（MBL 神经科学夏季研究基金） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `gsas-harvard-natsci-support` 哈佛 GSAS 自然科学与工程博士资助保障 | ⚠️ | HTTP 403 |
| `gsi-hgs-hire-graduate-school` GSI 亥姆霍兹重离子研究中心 HGS-HIRe for FAIR 研究生院 | ⚠️ | HTTP 503 → https://hgs-hire.de/ |
| `gsnz-student-opportunities` 新西兰地球科学学会（GSNZ）学生机会 | ⚠️ | HTTP 403 |
| `gu-cul-doctoral-school` 哥德堡大学 CUL 研究生院（教育科学/教师研究方向） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gu-ocean-vacancies` 哥德堡大学海洋中心招聘页（Ocean vacancies） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gu-sahlgrenska-doctoral-studies` 哥德堡大学 Sahlgrenska 学院博士培养与招生说明 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gu-vacancies` 哥德堡大学全校职位页（博士岗） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `gurdon-wellcome-masters-phd` Gurdon Institute（剑桥）Wellcome Masters+PhD 发育生物学项目 | ⚠️ | HTTP 403 |
| `harvard-gsas-bbs` 哈佛 GSAS 生物与生物医学科学博士项目（BBS） | ⚠️ | HTTP 403 |
| `harvard-gsas-fas-humanities-funding` 哈佛 GSAS 文理学院人文社科博士资助（含东亚语言文明 EALC） | ⚠️ | HTTP 403 |
| `harvard-gsas-phd-financial-aid-page` Harvard GSAS 博士资助页 | ⚠️ | HTTP 403 |
| `harvard-gsas-phd-funding-news` Harvard GSAS 博士资助扩展公告 | ⚠️ | HTTP 403 |
| `helsinki-doctoral-researcher-positions` 赫尔辛基大学博士生院统一资助的博士研究员职位 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `herbert-miami-marketing-phd` University of Miami Herbert 商学院营销学博士 | ⚠️ | HTTP 403 |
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
| `icgeb-arturo-falaschi-fellowships` ICGEB Arturo Falaschi 博士/博后奖学金（生命科学，的里雅斯特/新德里/开普敦） | ⚠️ | HTTP 520 |
| `icmat-severo-ochoa-fpi-past` ICMAT Severo Ochoa 博士研究奖学金（FPI，马德里） | ⚠️ | ReadTimeout（超时） |
| `idrc-idra-doctoral-awards` IDRC 国际博士研究奖（Universities Canada） | ⚠️ | HTTP 403 |
| `ieee-eds-phd-student-fellowship` IEEE 电子器件学会（EDS）博士生奖学金 | ⚠️ | ReadTimeout（超时） |
| `ieee-npss-graduate-scholarship` IEEE 核与等离子体科学学会（NPSS）研究生奖学金 | ⚠️ | ReadTimeout（超时） |
| `ieee-photonics-graduate-scholarship` IEEE Photonics Society 研究生奖学金（Graduate Student Scholarship） | ⚠️ | HTTP 403 |
| `ieee-photonics-gs-scholarship` IEEE Photonics Society 研究生奖学金（Graduate Student Scholarship） | ⚠️ | HTTP 403 |
| `ieee-vis-positions` IEEE VIS Open Positions 邮件列表 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ifom-cancer-biology-phd` IFOM 癌症生物学博士项目（米兰） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `igbmc-job-offers` IGBMC（斯特拉斯堡）招聘与职位页 | ⚠️ | HTTP 403 |
| `igbmc-thesis-internships` IGBMC 博士课题与实习页 | ⚠️ | HTTP 403 |
| `iitkgp-rolling-phd` IIT Kharagpur 滚动制博士招生 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `iium-ummatic-phd` IIUM Postgraduate Ummatic 博士奖学金（2026） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imcbio-igbmc-phd` IMCBio 国际博士项目（斯特拉斯堡大学研究生院，IGBMC 等实验室） | ⚠️ | HTTP 403 |
| `imprs-astro-garching` IMPRS Astrophysics（加兴，马普天体物理国际研究生院） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-astrophysics-lmu` IMPRS on Astrophysics（LMU 慕尼黑 / MPE、MPA、ESO 联合国际研究生院） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imprs-mis-leipzig` IMPRS Mathematics in the Sciences（莱比锡） | ⚠️ | HTTP 503 |
| `imprs-ml` IMPRS-ML 分子生命科学国际研究生院（慕尼黑） | ⚠️ | HTTP 403 |
| `imprs-neuro-goettingen` IMPRS Neurosciences（哥廷根） | ⚠️ | HTTP 403 |
| `imprs-qdc-dresden` IMPRS Quantum Dynamics and Control（德累斯顿） | ⚠️ | HTTP 403 |
| `imprs-ufast-hamburg` IMPRS UFAST（汉堡超快成像与结构动力学国际马普研究生院） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `imt-lucca-phd` IMT 卢卡高等研究院博士招生 | ⚠️ | HTTP 403 → https://www.imtlucca.it/it/node/6088 |
| `imt-lucca-phd-admissions` IMT 高等研究院（Lucca）博士招生页（Systems Science / MBHT / Cultural Systems / CySec 等） | ⚠️ | HTTP 403 |
| `imtlucca-phd-programmes-admissions` IMT 卢卡高等研究院 · 博士项目招生总页（Systems Science / Cultural Systems） | ⚠️ | HTTP 403 |
| `in-alicante-job-offers` 阿利坎特神经科学研究所（IN, CSIC-UMH）岗位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `innovation-fund-denmark-industrial-phd` Innovation Fund Denmark 工业博士（Industrial PhD） | ⚠️ | HTTP 454 |
| `innsbruck-dune-phd` 因斯布鲁克大学 DUNE（Euclid 弱引力透镜）PhD 职位 | ⚠️ | ReadTimeout（超时） |
| `institut-agro-phd-schools` L'Institut Agro 博士学院与博士项目（法国） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `institut-curie-ic-phd` 居里研究所国际博士项目 IC-PhD（巴黎） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ip-paris-csc-joint` IP Paris 与 CSC 联合博士资助项目 | ⚠️ | HTTP 403 → https://www.ip-paris.fr/en/education/useful-information/international/cooperation-china |
| `jhu-xdbio-phd-2026` 约翰霍普金斯大学 XDBio 跨学科生物博士项目（2026 年 9 月入学要求） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `jsmc-jena` 耶拿微生物通讯研究生院（JSMC） | ⚠️ | HTTP 403 |
| `kas-auslaender-promotion` 康拉德·阿登纳基金会（KAS）外国博士生奖学金（2026 指南） | ⚠️ | HTTP 403 |
| `kavli-ipmu-postdoc` Kavli IPMU 博士后研究员（PD 计划） | ⚠️ | HTTP 403 |
| `kempner-research-fellowship` Kempner Research Fellowship（哈佛 Kempner 研究所） | ⚠️ | HTTP 403 |
| `kit-doctoral-programs` 卡尔斯鲁厄理工学院（KIT）博士项目总入口 | ⚠️ | ReadTimeout（超时） |
| `kmutt-intl-scholarships` 泰国 KMUTT 国际生奖学金总页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `koc-gsb-phd-business` 科奇大学商学院博士项目 | ⚠️ | HTTP 403 |
| `koc-gsse-financial-aid` 科奇大学理工研究生院奖学金与资助 | ⚠️ | HTTP 403 |
| `ksu-postdoc` KSU 沙特国王大学全职博士后 | ⚠️ | HTTP 403 |
| `lanl-postdoc-eligibility-appointments` Los Alamos National Laboratory 博士后项目 · 资格与聘任说明 | ⚠️ | HTTP 403 |
| `lbl-als-collaborative-postdoc` LBNL ALS 合作博士后奖学金（Advanced Light Source） | ⚠️ | HTTP 403 |
| `lebesgue-math-phd-grants` Henri Lebesgue 数学中心博士资助（雷恩、南特、布雷斯特等实验室） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `leibniz-graduate-schools-rig` 莱布尼茨研究生院（Leibniz Graduate Schools）奖学金 | ⚠️ | HTTP 403 |
| `leibniz-individual-doctoral-projects` Leibniz 个人博士项目（Individual Doctoral Projects） | ⚠️ | HTTP 403 |
| `leipzig-gsgas-daad` 莱比锡大学 GSGAS DAAD 研究生院奖学金（GSSP） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `leipzig-math-phd` 莱比锡大学数学研究所博士招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lesc-cnrs-contrats-doctoraux-2026` LESC（CNRS 民族学与比较社会学实验室）博士合同 2026 | ⚠️ | HTTP 503 |
| `lsz-graduate-school` Life Science Zurich Graduate School | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `lszgs-track1` 生命科学苏黎世研究生院（LSZGS，ETH 与苏黎世大学）博士申请入口 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `luce-acls-china-studies` Luce/ACLS 中国研究项目奖学金 | ⚠️ | HTTP 403 |
| `max-planck-weizmann-joint-postdoc` Max Planck–Weizmann 联合博士后项目 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `mbl-whitman-fellowship` 海洋生物实验室（MBL）Whitman 中心研究员计划 | ⚠️ | HTTP 403 |
| `miami-first-year-biomedical` 迈阿密大学米勒医学院博士第一年项目（生物医学科学）资助 | ⚠️ | HTTP 403 |
| `miami-um-fellowship` 迈阿密大学 UM Fellowship（研究生院） | ⚠️ | HTTP 403 → https://www.grad.miami.edu/about/costs-fellowships-and-other-funding/fellowships,-financial-aid,-and-other-funding-opportunities/graduate-school-fellowships-and-scholarships/um-fellowship/index.html |
| `middlesex-senss-studentships` ESRC SENSS 博士奖学金（埃塞克斯大学牵头的社会科学 DTP） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mit-biological-engineering-phd` MIT 生物工程博士 | ⚠️ | HTTP 403 |
| `mit-fellowship-stipend-ay2027` MIT 研究生 Fellowship 标准月薪（AY2027，2026-27 学年） | ⚠️ | HTTP 403 |
| `mit-microbiology-phd` MIT 微生物学博士 | ⚠️ | HTTP 403 |
| `mit-sloan-phd-program` MIT 斯隆管理学院博士项目（研究生教育办公室入口） | ⚠️ | HTTP 403 |
| `monash-vl4ai-distrobot-phd` Monash VL4AI · 分布式 AI / 自主机器人（Monash–NVIDIA）全奖博士岗位 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `monash-vl4ai-phd` Monash VL4AI 视觉-语言 AI 研究组博士岗位 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mount-sinai-icahn-phd-intl` 西奈山伊坎医学院国际学生资助页（生物医学科学与神经科学博士） | ⚠️ | HTTP 403 |
| `mpi-susmat-admission` 马普可持续材料研究所（MPI-SusMat）博士招生页 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `mpil-heidelberg-foreign-doctoral-grants` 马普比较公法与国际法研究所（海德堡）外国博士访学资助 | ⚠️ | HTTP 503 |
| `mrc-impact-midlands-dtp` MRC AIM 博士培训项目（伯明翰/莱斯特/诺丁汉） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `munich-aerospace-doctoral-scholarships` Munich Aerospace 博士奖学金（TUM 与慕尼黑联邦国防军大学） | ⚠️ | HTTP 403 |
| `naoj-fellow-program` 国立天文台 NAOJ Fellow 与项目助理教授 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `nber-postdoc-wealth-inequality` NBER 财富与收入不平等博士后 | ⚠️ | HTTP 403 → https://www.nber.org/post-doctoral-fellowship-wealth-and-income-inequality-0 |
| `ncku-studyintaiwan-scholarship-434` 成功大学（NCKU）国际博士生奖学金（Study in Taiwan 页） | ⚠️ | HTTP 525 |
| `ncu-studyintaiwan-scholarship-29` 中央大学博士奖学金（Study in Taiwan 页） | ⚠️ | HTTP 525 |
| `ndseg-fellowship` NDSEG Fellowship（美国国防部） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `nextstep-esrf-ill-cofund` NEXTSTEP 博士项目（ESRF 与 ILL，MSCA COFUND） | ⚠️ | HTTP 503 |
| `nl-tudelft-radiation-science-vacancies` 代尔夫特理工大学辐射科学与技术系职位（博士雇员） | ⚠️ | HTTP 403 → https://www.tudelft.nl/tnw/over-faculteit/afdelingen/radiation-science-technology/about-us/vacancies |
| `nord-university-phd-business` Nord 大学商学院博士项目（挪威） | ⚠️ | HTTP 403 |
| `nrc-canada-postdoc` 加拿大国家研究理事会（NRC）Luise and Gerhard Herzberg 博士后奖学金 | ⚠️ | HTTP 403 |
| `nrc-research-associateship` NRC Research Associateship Programs（联邦实验室博士后） | ⚠️ | HTTP 403 |
| `nsf-grfp` NSF GRFP（仅作提醒） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `nwo-rubicon-2026` NWO Rubicon 博后流动资助（荷兰，NWO 官方项目页） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `nyu-hauser-global-fellows` NYU 法学院 Hauser Global Fellows | ⚠️ | HTTP 403 |
| `nyu-hauser-remarque-global-fellowship` NYU Hauser/Remarque 全球研究员（国际法与欧洲法） | ⚠️ | HTTP 403 |
| `nyu-law-economics-postgraduate-fellowship` NYU 法与经济中心博士后（Post-Graduate）研究员 | ⚠️ | HTTP 403 |
| `nyu-law-global-postdoc-fellows` NYU 法学院全球博士后研究员项目（Global Fellows） | ⚠️ | HTTP 403 |
| `oeaw-apart-gsk` ÖAW APART-GSK（奥地利科学院·人文社科博后） | ⚠️ | HTTP 403 → https://www.oeaw.ac.at/en/stipendien/fellowships/apart-gsk |
| `oeaw-apart-mint` ÖAW APART-MINT（奥地利科学院·数理/自然/工程/医学早期博后） | ⚠️ | HTTP 403 → https://www.oeaw.ac.at/en/stipendien/fellowships/apart-mint |
| `oeaw-doc-fellowship` ÖAW DOC 博士奖学金（奥地利科学院） | ⚠️ | HTTP 403 → https://www.oeaw.ac.at/en/stipendien/fellowships/doc |
| `oeaw-post-doctrack` 奥地利科学院 Post-DocTrack | ⚠️ | HTTP 403 → https://www.oeaw.ac.at/en/stipendien/fellowships/post-doctrack |
| `ohio-state-ece-funding` Ohio State ECE 博士资助 | ⚠️ | HTTP 403 |
| `oxford-gresearch-scholarship` G-Research 研究生奖学金（牛津数学所） | ⚠️ | HTTP 403 |
| `penn-gse-phd-funding` 宾夕法尼亚大学教育学院博士资助 | ⚠️ | HTTP 403 |
| `penn-state-philosophy-phd-funding` Penn State 哲学系博士资助与支持 | ⚠️ | HTTP 403 |
| `penn-state-political-science-funding` 宾州州立大学政治学系资助 | ⚠️ | HTTP 403 |
| `polito-msca-doctoral-networks-2026` 都灵理工大学 MSCA 博士网络 2026 招生入口 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `polyu-yi-zhang-group` PolyU 张毅课题组 · 博士、MPhil 与博后招生 | ⚠️ | HTTP 403 |
| `porsche-industrial-doctorate` 保时捷博士项目（Doktorarbeit bei Porsche） | ⚠️ | HTTP 403 |
| `potsdam-clp-positions` 波茨坦大学计算语言学实验室（CLP）岗位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `psa-uk-opportunities` 英国政治研究协会（PSA）机会页 | ⚠️ | HTTP 520 |
| `psi-hr-higher-education` PSI 博士生页面（Doctoral Students） | ⚠️ | HTTP 403 → https://www.psi.ch/en/hr/higher-education |
| `psi-job-opportunities` PSI 保罗谢尔研究所招聘总页（含博士岗） | ⚠️ | HTTP 403 |
| `psi-lac-work-with-us` PSI 气溶胶实验室（LAC）招聘与自荐入口 | ⚠️ | HTTP 403 |
| `psi-lms-openings` PSI 材料理论模拟组（LMS）岗位 | ⚠️ | HTTP 403 |
| `psi-lnq-open-positions` PSI 量子纳米科学组（LNQ）岗位 | ⚠️ | HTTP 403 |
| `psi-phds-careercenter` 瑞士保罗谢尔研究所 PSI 博士与博后页 | ⚠️ | HTTP 403 → https://www.psi.ch/en/hr/job-opportunities |
| `psi-sinq-open-positions` PSI SINQ 中子源博士岗位 | ⚠️ | HTTP 403 |
| `psl-math-doctoral-contracts` PSL 数学与应用研究生项目博士合同（2026 批次） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `pwr-wroclaw-tech-doctoral-school-2026` Wroclaw Tech (PWr) · Doctoral School 招生与奖学金 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `research-in-germany-phd-portals` Research in Germany 博士岗位招聘门户汇总 | ⚠️ | HTTP 403 |
| `riken-aip-student-recruitment` 理研先进智能项目（RIKEN AIP）海外学生招收 | ⚠️ | HTTP 503 |
| `riken-chromdyna-recruitment` RIKEN 化学动力学研究组招聘页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `riken-rqc-career-opportunities` 理研（RIKEN）量子计算中心招聘页（含 IPA 国际项目） | ⚠️ | HTTP 503 |
| `rki-berlin-global-health-phd` 柏林全球卫生博士项目（RKI，英文授课，每年约 15 人） | ⚠️ | HTTP 403 |
| `rug-werkenbij-all-vacancies` 格罗宁根大学（RUG）全部职位（werkenbij） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `schlumberger-faculty-future` Schlumberger Foundation Faculty for the Future（女性 STEM 博士奖学金） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `science-careers` Science Careers | ⚠️ | HTTP 403 |
| `scripps-research-phd` Scripps Research 研究生院博士资助 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `sgbm-freiburg` 弗赖堡 Spemann 生物与医学研究生院（SGBM） | ⚠️ | HTTP 403 |
| `sk-nsp-scholarships` 斯洛伐克国家奖学金计划（NSP，博士/研究） | ⚠️ | HTTP 403 |
| `skku-intl-grad-merit-scholarship` 成均馆大学研究生国际生奖学金 | ⚠️ | HTTP 503 |
| `sni-phd-school-basel` 巴塞尔大学 SNI 纳米科学博士学院（SNI PhD School） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `soas-teaching-scholarships` SOAS 教学奖学金（博士） | ⚠️ | HTTP 403 |
| `stsci-brinson-prize-fellowship` STScI Brinson 奖学金（天体物理博士后） | ⚠️ | HTTP 502 |
| `study-in-india-portal` Study in India 外国学生统一门户（含奖学金入口） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `tcd-irish-hci-mailing-list` 爱尔兰 HCI 邮件列表（TCD SIGCHI 分部） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `tinbergen-phd-vacancies` Tinbergen Institute 博士岗位页 | ⚠️ | HTTP 429 |
| `tml-tuebingen-jobs` 图宾根大学机器学习理论组（TML）职位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `toronto-epic-doctoral-awards` 多伦多大学 EPIC 传染病与大流行博士奖 | ⚠️ | HTTP 403 |
| `tudelft-bk-phd-vacatures` TU Delft 建筑与建成环境学院博士职位 | ⚠️ | HTTP 403 → https://www.tudelft.nl/bk/over-faculteit/afdelingen/architectural-engineering-and-technology/onderzoek/phd-vacatures |
| `tudelft-cheme-careers` 代尔夫特理工大学（TU Delft）化工系博士岗位页 | ⚠️ | HTTP 403 → https://www.tudelft.nl/tnw/over-faculteit/afdelingen/chemical-engineering/career-at-cheme |
| `tudelft-flexechem-phd` FlexEChem 博士岗位（TU Delft 化工系 / e-Refinery） | ⚠️ | HTTP 403 |
| `uach-beca-institucional-doctorado` 智利奥斯特拉尔大学（UACh）博士机构奖学金（Beca Institucional de Doctorado） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `ub-csc-phd` 巴塞罗那大学 CSC 博士项目 | ⚠️ | HTTP 403 → https://web.ub.edu/ca/web/beques-doctorat |
| `ubc-mechanics-lab-fiber-network-phd` UBC 力学实验室（Mechanics Lab）· 纤维网络孔弹性力学 博士招生 | ⚠️ | HTTP 403 |
| `uea-csc` 东英吉利大学 CSC 博士奖学金 | ⚠️ | HTTP 405 |
| `uea-phd-funding-deadlines-2027` 东英吉利大学（UEA）博士资助截止日期总表 | ⚠️ | HTTP 405 |
| `uea-senss-studentships` 东英吉利 SENSS 学生主导 ESRC 博士奖学金 | ⚠️ | HTTP 405 |
| `uibk-doctoral-scholarship` 因斯布鲁克大学 博士奖学金 | ⚠️ | ReadTimeout（超时） |
| `uiuc-geography-gis-graduate-funding` 伊利诺伊大学厄巴纳-香槟分校 地理与GIS系研究生资助页 | ⚠️ | HTTP 403 |
| `uiuc-polsci-graduate-faq` UIUC 政治学博士招生 FAQ（五年资助） | ⚠️ | HTTP 403 |
| `unam-pbep-posgrado-2026-1` UNAM 研究生奖学金 PBEP 招生条款（硕博） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unibo-csc-joint-phd` 博洛尼亚大学 CSC 联合博士选拔页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unibo-industrial-chemistry-2026-27` 博洛尼亚大学工业化学博士（第 42 期 2026-27） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unibo-physics-phd-2026` 博洛尼亚大学物理博士（2026–2027，INFN 合作） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unibuc-physics-phd-admission-en` 布加勒斯特大学物理博士学院英文招生页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unige-life-sciences-phd-school` 日内瓦大学生命科学博士学院冬季招生 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `unige-lifesciences-jobs` 日内瓦大学 生命科学博士学院岗位页 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `unilim-ced-contrats` 利摩日大学博士合同征集 | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unilim-m2-contrats-doctoraux` 利摩日大学 M2 阶段博士合同招募（2026） | ⚠️ | SSLError（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `unina-phd-federico-ii` 那不勒斯费德里科二世大学第 42 周期博士招生 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `unisa-phd-xlii` 萨莱诺大学（UNISA）博士课程与 XLII 周期公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `units-phd-xlii-notice` 的里雅斯特大学（UNITS）XLII 周期博士公告 | ⚠️ | HTTP 403 |
| `univpm-phd-xlii` 马尔凯理工大学（UNIVPM）XLII 周期博士公告 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `upb-phd-admission-methodology-2026` 布加勒斯特理工大学 2026–27 博士录取方法论 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `us-buffalo-engineering-paid-assistantships` 布法罗大学工学院带薪助理（Paid Assistantships） | ⚠️ | HTTP 403 |
| `us-cs-osu-cse-graduate-associateship` 俄亥俄州立大学 CSE 博士研究/教学助理资助 | ⚠️ | HTTP 403 |
| `us-iowa-state-graduate-assistantships` 爱荷华州立大学研究生院助教与研究助理 | ⚠️ | HTTP 503 |
| `us-umich-presidents-postdoc` 密歇根大学总统博士后项目 | ⚠️ | HTTP 403 |
| `uzh-dast-jobs` 苏黎世大学 DAST 组职位页 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uzh-doctoral-programs` 苏黎世大学博士项目总览 | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `uzh-prospective-phds-postdocs` 苏黎世大学 SPiNS 组 Prospective PhDs and PostDocs | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |
| `vuw-csc-scholarship-scheme` 惠灵顿维多利亚大学 · 国家留学基金委（CSC）联合奖学金 | ⚠️ | HTTP 403 |
| `vuw-wellington-doctoral-scholarship` 惠灵顿维多利亚大学博士奖学金 | ⚠️ | HTTP 403 |
| `weizmann-feinberg` Weizmann School of Science（原 Feinberg Graduate School） | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `weizmann-merbl-lab-recruiting` Merbl 课题组 · 魏茨曼研究所 · 免疫学 招生 | ⚠️ | ConnectionError（连接失败，可能限制境外访问） |
| `yonsei-frontier-lab-fellowship` 延世大学 Yonsei Frontier Lab 博士后研究员（非韩国籍） | ⚠️ | ConnectTimeout（境外服务器访问受限或证书问题，浏览器中通常可打开） |

## 发生跳转的链接（可考虑更新为最终地址）

| 信源 | 详情 |
| --- | --- |
| `mpg-jobboard` | HTTP 200 → https://www.mpg.de/jobboard |
| `helmholtz-jobs` | HTTP 200 → https://www.helmholtz.de/en/career |
| `gks` | HTTP 200 → https://www.studyinkorea.go.kr/ko/main.do;jsessionid=6kvrMrkT627QOVE0qq0DSMiQYBz0gxiN-Y26qi9f.studyinkorea10 |
| `rhodes` | HTTP 200 → https://www.rhodeshouse.ox.ac.uk/scholarships/applications/china/ |
| `hkust-pgs` | HTTP 200 → https://fytgs.hkust.edu.hk/admissions/Admissions-to-Hong-Kong-Campus/submitting-an-application/scholarships-and-fees |
| `hkbu-pg-scholarships` | HTTP 200 → https://gs.hkbu.edu.hk/fees-scholarships-and-financial-aid/other-funding-and-scholarship |
| `eduhk-phd` | HTTP 200 → https://gs.eduhk.hk/prospective/rpg/scholarship-and-financial-assistance/ |
| `cryolist` | HTTP 200 → https://lists.cryolist.org/mailman/listinfo/cryolist |
| `jrec-in` | HTTP 200 → https://jrecin.jst.go.jp/seek/SeekTop |
| `aicentre-dk-phd` | HTTP 200 → https://www.aicentre.dk/phd-fellowships |
| `saarbrucken-gscs` | HTTP 200 → https://www.graduateschool-computerscience.de/ |
| `helmholtz-graduate-schools` | HTTP 200 → https://www.helmholtz.de/en/career/careers-at-helmholtz/phd-candidates/helmholtz-graduate-schools |
| `hida-data-science-schools` | HTTP 200 → https://www.helmholtz.de/en/career/science/helmholtz-information-data-science-academy-hida |
| `fnr-pride` | HTTP 200 → https://www.fnr.lu/funding-instruments/pride/ |
| `tuwien-jobs` | HTTP 200 → https://jobs.tuwien.ac.at/Jobs |
| `polimi-phd` | HTTP 200 → https://www.polimi.it/dottorato |
| `polito-phd` | HTTP 200 → https://www.polito.it/en/education/phd-programmes/admissions-to-phd-programmes/admissions/archive-of-past-calls-for-applications |
| `sissa-phd` | HTTP 200 → https://www.sissa.it/en/job-opportunities/ammissione-corsi-phd-sissa-lanno-accademico-202627-admission-sissa-phd-courses |
| `champalimaud-indp` | HTTP 200 → https://fchampalimaud.org/education-art-science/research |
| `unist-grad-admissions` | HTTP 200 → https://admg-intl.unist.ac.kr/admg-eng/admission/graduate-admissions.do |
| `usyd-rtp-international` | HTTP 200 → https://www.sydney.edu.au/scholarships/australian-government-research-training-program/rtp-international.html |
| `ibm-academic-awards-phd` | HTTP 200 → https://research.ibm.com/labs/yorktown-heights/ibm-academic-awards-program |
| `aisg-phd-fellowship` | HTTP 200 → https://aisingapore.org/research/phd-fellowship-programme/ |
| `polito-national-phd-programmes` | HTTP 200 → https://www.polito.it/en/education/phd-programmes/phd-programmes/national-phd-programmes |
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
| `mpi-cbs-leipzig-jobs` | HTTP 200 → https://www.mpg.de/149614/human-cognitive-and-brain-sciences?filter=jobs |
| `ubc-pharmsci-funding-awards` | HTTP 200 → https://pharmsci.ubc.ca/programs/msc-phd-degrees/tuition-funding-and-awards |
| `utoronto-pharmacy-funding-policy` | HTTP 200 → https://www.pharmacy.utoronto.ca/sites/default/files/2024-07/PHM%20Graduate%20Student%20Financial%20Support%20Policy%20-%20Sept%202024_0.pdf |
| `miccai-job-board` | HTTP 200 → https://miccai.org/job-board/ |
| `cyber-valley-jobs` | HTTP 200 → https://cyber-valley.de/career/ |
| `hku-airlab-open-positions` | HTTP 200 → https://airlab.hku.hk/open-positions/ |
| `epfl-cvlab-positions` | HTTP 200 → https://www.epfl.ch/labs/cvlab/employment/ |
| `aag-student-opportunities` | HTTP 200 → https://www.aag.org/studentopportunities/ |
| `tamu-architecture-pathways` | HTTP 200 → http://www.arch.tamu.edu/academics/graduate-programs/nextgen-built-environments-scholars/ |
| `aalto-doctoral-programme-arts-design-architecture` | HTTP 200 → https://www.aalto.fi/en/study-options/aalto-doctoral-programme-in-arts-design-and-architecture |
| `surrey-csc-awards` | HTTP 200 → https://www.surrey.ac.uk/fees-and-funding/studentships/china-scholarship-council-surrey-awards |
| `bath-china-doctoral-funding` | HTTP 200 → https://www.bath.ac.uk/campaigns/funding-opportunities-for-new-doctoral-students-from-china/ |
| `sussex-phd-funding-search` | HTTP 200 → https://www.sussex.ac.uk/study/fees-funding/phd-funding |
| `portsmouth-intl-phd-studentships` | HTTP 200 → https://www.port.ac.uk/study/postgraduate-research/funding-your-research-degree |
| `keele-pgr-funding` | HTTP 200 → https://www.keele.ac.uk/research/postgraduateresearch/feesandfunding/postgraduateresearchfunding/ |
| `aberystwyth-wgsss` | HTTP 200 → https://www.aber.ac.uk/en/interpol/study-with-us/postgraduate/phd/funding/ |
| `ubc-kinesiology-phd` | HTTP 200 → https://www.grad.ubc.ca/prospective-students/graduate-degree-programs/phd-kinesiology |
| `edinburgh-bhf-phd-opportunities` | HTTP 200 → https://medicine-vet-medicine.ed.ac.uk/bhf-centre-of-research-excellence/work-with-us/phd-opportunities |
| `stanford-shorenstein-contemporary-asia` | HTTP 200 → https://fsi.stanford.edu/news/stanfords-asia-pacific-research-center-invites-applications-2027-2029-postdoctoral-and |
| `sydney-csc-phd-scholarship` | HTTP 200 → https://www.sydney.edu.au/scholarships/e/china-scholarship-council-research-programs-scholarship.html |
| `kyoto-u-mext-scholarship` | HTTP 200 → https://www.kyoto-u.ac.jp/en/education-campus/procedures/scholarships/mext |
| `uclouvain-fsr-postdoc-incoming` | HTTP 200 → https://uclouvain.be/en/news/appel-fsr-bourses-accueil-de-post-doctorants-en-mobilite-internationale |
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
| `wustl-dbbs-financial-support` | HTTP 200 → https://dbbs.wustl.edu/about/stipends-benefits-grants/ |
| `penn-phd-funding-minimum` | HTTP 200 → https://valuing-grad-students.upenn.edu/node/5 |
| `sbfi-eskas` | HTTP 200 → https://www.sbfi.admin.ch/en/swiss-government-excellence-scholarships |
| `cnes-theses-postdocs` | HTTP 200 → https://cnes.fr/theses-post-doctorats |
| `boell-studienwerk-phd` | HTTP 200 → https://www.boell.de/en/applying-scholarship |
| `oxford-bsg-dphil-funding` | HTTP 200 → https://www.bsg.ox.ac.uk/study/dphil/dphil-fees-and-funding |
| `hku-law-phd-pgs` | HTTP 200 → https://www.law.hku.hk/prospective-students/research-programmes-introduction/ |
| `gii-geneva-financing-phd` | HTTP 200 → https://www.graduateinstitute.ch/scholarships |
| `nidirect-dfe-pgr-scheme` | HTTP 200 → https://www.nidirect.gov.uk/articles/department-economy-postgraduate-researcher-pgr-scheme |
| `polyu-dual-phd-degree` | HTTP 200 → https://www.polyu.edu.hk/gs/prospective-students/collaborative-phd-programmes/dual-phd-degree-programmes/ |
| `ualberta-csc-prospective` | HTTP 200 → https://www.ualberta.ca/en/admissions-programs/sponsored-student-program/csc-information-for-prospective-students.html |
| `ubc-csc-doctoral` | HTTP 200 → https://www.grad.ubc.ca/awards/china-scholarship-council-doctoral-scholarships |
| `toulouse-csc-phd` | HTTP 200 → https://en.univ-toulouse.fr/research-dynamics-phd/international-phd-programmes |
| `google-deepmind-student-researcher` | HTTP 200 → https://deepmind.google/student-researcher-program/ |
| `nyu-courant-postdoc` | HTTP 200 → https://math.nyu.edu:443/dynamic/research/postdoctoral-and-visitor-programs/ |
| `eiffel-france-excellence-campusfrance` | HTTP 200 → https://www.campusfrance.org/en/france-excellence-eiffel-scholarship-program |
| `uk-liverpool-pgr-scholarships` | HTTP 200 → https://www.liverpool.ac.uk/study/fees-and-funding/scholarships-and-bursaries/postgraduate-researchers/ |
| `uk-newcastle-pgr-funding` | HTTP 200 → https://www.ncl.ac.uk/postgraduate-research/fees-and-funding/ |
| `research-in-bavaria-phd-programmes` | HTTP 200 → https://www.research-in-bavaria.de/fileadmin-research/user_upload/Research_in_Bavaria/PDFs/PhD_Programs_in_English.pdf |
| `studyinholland-phd-info` | HTTP 200 → https://www.studyinnl.org/dutch-education/phd |
| `sheffield-fully-funded-epsrc-phds` | HTTP 200 → https://sheffield.ac.uk/postgraduate/phd/scholarships/science-engineering |
| `oru-available-positions` | HTTP 200 → https://www.oru.se/english/career/available-positions/ |
| `kaw-postdoc-calls` | HTTP 200 → https://kaw.wallenberg.org/en/funding-guide/calls |
| `lsmu-postdoctoral-fellowships` | HTTP 200 → https://lsmu.lt/en/admission/postgraduate-training/postdoctoral-fellowships/ |
| `uts-international-research-scholarship` | HTTP 200 → https://www.uts.edu.au/for-students/admissions-entry/scholarships/scholarships-search/international-research-scholarship |
| `rmit-vcp-phd-scholarship` | HTTP 200 → https://www.rmit.edu.au/scholarships/research/vcps |
| `rmit-international-tuition-fee-scholarships` | HTTP 200 → https://www.rmit.edu.au/scholarships/research/international-tuition-fee-scholarships |
| `uc-canberra-hdr-stipend` | HTTP 200 → https://www.canberra.edu.au/scholarships/?study-level=Higher+Degree+by+Research |
| `grenoble-quang2-quantum-phd-call` | HTTP 200 → https://phdquantumgrenoble.univ-grenoble-alpes.fr/phd-application |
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
| `chem-rseq-jobs` | HTTP 200 → https://rseq.org/socios-y-profesionales/ofertas-de-empleo/ |
| `uol-jobs-icbm-marine` | HTTP 200 → https://uol.de/jobs |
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
| `fondecyt-postdoctorado-2027` | HTTP 200 → https://portaluchile.uchile.cl/convocatorias/243091/concurso-fondecyt-de-postdoctorados-2027 |
| `slac-panofsky-fellowship` | HTTP 200 → https://ddst.slac.stanford.edu/career-pathways-development/panofsky-fellowship |
| `acs-postdoc-fellowship` | HTTP 200 → https://www.cancer.org/research/we-fund-cancer-research/apply-research-grant/grant-types/postdoctoral-fellowships.html |
| `nimh-postdoc-irta` | HTTP 200 → https://www.nimh.nih.gov/research/research-conducted-at-nimh/scientific-director/office-of-fellowship-and-training/fellowships-and-training-programs/postdoctoral-intramural-research-awards-program |
| `inside-higher-ed-postdoc-na` | HTTP 200 → https://careers.insidehighered.com/jobs/postdoc/north-america/3/ |
| `academia-sinica-postdoc-guidelines` | HTTP 200 → https://www.sinica.edu.tw/en/cp/331 |
| `uk-2027-swbio-bristol` | HTTP 200 → https://www.bristol.ac.uk/study/postgraduate/research/south-west-biosciences-doctoral-training-partnership-bbsrc/ |
| `uniud-phd-scholarships` | HTTP 200 → https://www.uniud.it/it/ricerca/lavorare-nella-ricerca/dottorato-ricerca/il-percorso-dottorale/borse-di-studio-dottorato |
| `kaist-mathsci-employment` | HTTP 200 → https://mathsci.kaist.ac.kr/en/employment/ |
| `anid-doctorado-nacional-chile` | HTTP 200 → https://anid.cl/capital-humano-e-insercion/doctorado-nacional/ |
| `anid-becas-chile-abroad-excluded` | HTTP 200 → https://anid.cl/capital-humano-e-insercion/becas-en-el-extranjero-becas-chile/ |
| `nigms-t32-faq` | HTTP 200 → https://www.nigms.nih.gov/training/instpostdoc/Pages/Research-Training-Grant-Programs-faqs |
| `duke-biochem-financial-support` | HTTP 200 → https://bcb.duke.edu |
| `tri-i-mdphd-intl-restriction` | HTTP 200 → https://teach.weill.cornell.edu/mdphd/admissions/financial-support |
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
| `mpgc-qm-phd-2026` | HTTP 200 → https://www.mpg.de/jobboard |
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
| `uts-urban-planning-phd` | HTTP 200 → https://www.uts.edu.au/courses/doctor-of-philosophy-phd-thesis-urban-planning |
| `gsd-phd-program` | HTTP 200 → https://www.gsd.harvard.edu/offices-and-facilities/advanced-studies-programs/programs/doctor-of-philosophy/ |
| `berkeley-gateway-fellowship` | HTTP 200 → https://ihouse.berkeley.edu/live-i-house/i-house-financial-aid/gateway-fellowship-program |
| `cmu-ri-doctoral-robotics` | HTTP 200 → https://www.ri.cmu.edu/education/graduate/phd/apply |
| `qmul-csc-eecs-studentships` | HTTP 200 → https://www.qmul.ac.uk/eecs/phd/phd-studentships/csc-phd-studentships-in-electronic-engineering-and-computer-science/ |
| `aberdeen-elphinstone-funding` | HTTP 200 → https://www.abdn.ac.uk/elphinstone/programmes/funding/ |
| `salford-phd-studentships` | HTTP 200 → https://www.salford.ac.uk/postgraduate-research/fees |
| `surrey-doctoral-college-awards` | HTTP 200 → https://www.surrey.ac.uk/doctoral-college/prospective-postgraduate-researchers/funding-opportunities |
| `manchester-phd-chinese-studies-s42` | HTTP 200 → https://www.manchester.ac.uk/study/postgraduate-research/programmes/list/06087/phd-chinese-studies/ |
| `ulpgc-contratos-predoctorales-info` | HTTP 200 → https://www.ulpgc.es/sites/default/files/ArchivosULPGC/sinvestigacion/informacion_contratos_predoct_y_convocatorias.pdf |
| `unive-msca-pf-ca-foscari` | HTTP 200 → https://www.unive.it/pag/28536/#c767421 |
| `ip-paris-phd-track-scholarships` | HTTP 200 → https://www.ip-paris.fr/en/education/useful-information/scholarships |
| `simons-plant-biology-postdoc` | HTTP 200 → https://www.simonsfoundation.org/life-sciences/simons-postdoctoral-fellowships-in-plant-biology/ |
| `mcgill-postdoc-funding-portal` | HTTP 200 → https://www.mcgill.ca/gps/funding/opportunities/postdocs |
| `northwestern-energy-fellows` | HTTP 200 → https://trienens-institute.northwestern.edu/research/postdoctoral-fellowships/sustainability-and-energy-fellows-program/ |
| `fredhutch-postdoc-programs` | HTTP 200 → https://www.fredhutch.org/en/education-training/postdoctoral-fellows-programs.html |
| `ictp-phd-sandwich-programmes` | HTTP 200 → https://www.ictp.it/sti/phd-and-sandwich-programmes |
| `hkustgz-iot-thrust-phd` | HTTP 200 → https://infh.hkust-gz.edu.cn/academics/iot/about-iot/ |
| `cuhksz-lam-robotics-group` | HTTP 200 → https://freeformrobotics.org/contact/ |
| `kumamoto-u-mext-2027-stem-cell-biology` | HTTP 200 → https://www.medphas.kumamoto-u.ac.jp/medgrad/assets/uploads/2027_English_GUIDELINE_Advanced-Stem-Cell-Biology-Fields.pdf |
| `hhmi-gilliam-fellowship` | HTTP 200 → https://www.hhmi.org/programs/gilliam-fellows |
| `qmul-doctoral-training-studentships` | HTTP 200 → https://www.qmul.ac.uk/postgraduate/research/funding_phd/doctoral-training-studentships/ |
| `fau-ibns-imprs-sc` | HTTP 200 → https://www.fau.edu/science/areas-of-study/neuroscience/ |
| `ulb-uni-international-phd` | HTTP 200 → https://crcn.ulb.ac.be/news/call-for-the-international-uni-ph-d-program-2026/ |
| `ijs-cobotat-funded-phd` | HTTP 200 → https://cobotat.ijs.si/news/prosta-delovna-mesta-2/ |
| `kf-graduate-studies-scholarship` | HTTP 200 → https://www.kf.or.kr/kfEng/main.do?menuno=3793 |
| `washu-complit-phd-funding` | HTTP 200 → https://complitandthought.washu.edu/graduate |
| `polyu-xu-shengduo-phd-studentship` | HTTP 200 → https://www.polyu.edu.hk/me/people/academic-teaching-staff/xu-shengduo-prof/-/media/3e74d0a55b494249b4ba46b79bff914a.ashx |
| `ada-postdoctoral-fellowship` | HTTP 200 → https://professional.diabetes.org/research-grants/current-funding-opportunities/postdoctoral-fellowships |
| `fr-culture-contrats-doctoraux-architecture` | HTTP 200 → https://www.culture.gouv.fr/catalogue-des-demarches-et-subventions/appels-a-projets-candidatures/attribution-des-contrats-doctoraux-du-ministere-de-la-culture-en-architecture-ville-et-paysage |
| `sheffield-science-engineering-scholarships` | HTTP 200 → https://sheffield.ac.uk/postgraduate/phd/scholarships/science-engineering/about |
| `kth-how-to-apply-phd` | HTTP 200 → https://www.kth.se/en/studies/phd/how-to-apply-1.520089 |
| `scilifelab-pulse-postdoc-programme` | HTTP 200 → https://www.scilifelab.se/research/pulse/ |
| `bbsrc-nwdp-manchester-liverpool` | HTTP 200 → https://www.bmh.manchester.ac.uk/study/research/funding-fees/funded-programmes/bbsrc-nwdp/ |
| `mcgill-fmhs-min-funding` | HTTP 200 → https://www.mcgill.ca/medhealthsci-gradstudies/fmhs-graduate-student-funding-policy/minimum-funding-packages-fmhs-graduate-programs-2025-2026 |
| `caltech-gps-stanback-postdoc` | HTTP 200 → https://applications.caltech.edu/ |
| `lmu-gsn-funding` | HTTP 200 → https://www.lmu.de/gsn/en/studying-at-gsn-lmu/become-a-gsn-student/ |
| `owlf-oberwolfach-leibniz-fellows` | HTTP 200 → https://www.mfo.de/scientific-program/longer-term/oberwolfach-leibniz-fellows |
| `ucalgary-linguistics-phd-funding` | HTTP 200 → https://grad.ucalgary.ca/future-students/graduate/discover-opportunities/explore-programs/linguistics-phd |
| `tudelft-qutech-taminiau-quantum-control-phd` | HTTP 200 → https://www.academictransfer.com/en/jobs/364776/phd-position-on-quantum-control/ |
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
| `asa-career-center` | HTTP 200 → https://www.asanet.org/academic-professional-resources/career-center/ |
| `kth-vehicle-maritime-aerospace-phd` | HTTP 200 → https://www.kth.se/en/sci/forskning/forskarutbildning/forskaramnet-farkostteknik-1.1304809 |
| `uts-research-degree-closing-dates` | HTTP 200 → https://www.uts.edu.au/for-students/admissions-entry/how-to-apply/masters-by-research-phd/application-closing-dates |
| `canberra-research-scholarships` | HTTP 200 → https://www.canberra.edu.au/scholarships/?study-level=Higher+Degree+by+Research |
| `bond-hdr-scholarships` | HTTP 200 → https://bond.edu.au/researchers/research-degrees/hdr-scholarships |
| `giessen-gcsc-stipendien` | HTTP 200 → https://www.uni-giessen.de/login?came_from=/de/fbz/ggkgcsc/graduierten-programme/index/promotion/stipendien/ausschreibung |
| `birmingham-csc-joint-phd` | HTTP 200 → https://www.birmingham.ac.uk/study/scholarships-funding/china-scholarship-council-university-of-birmingham-phd-scholarships |
| `naples-federico-ii-csc-humanities` | HTTP 200 → https://www.dottoratostoria.unina.it/index.php/call-for-pre-selection-china-scholarship-council-csc-grant-2025/ |
| `leiden-graduate-school-archaeology-phd` | HTTP 200 → https://www.universiteitleiden.nl/en/archaeology/graduate-school-archaeology/prospective-phd-candidates |
| `tohoku-insc-scholarships` | HTTP 200 → https://www.insc.tohoku.ac.jp/english/scholarship-for-international-students/ |
| `kyushu-isc-mext-info` | HTTP 200 → https://www.isc.kyushu-u.ac.jp/intlweb/en/student/government-expense |
| `dfg-walter-benjamin` | HTTP 200 → https://www.dfg.de/en/research-funding/funding-opportunities/programmes/individual/walter-benjamin |
| `tcd-trda-school-based` | HTTP 200 → https://www.tcd.ie/graduatestudies/awards/trda-school-based/ |
| `optica-workinoptics` | HTTP 200 → https://www.optica.org/careers |
| `mila-postdoctoral-fellowships` | HTTP 200 → https://mila.quebec/en/prospective-students/postdoctoral-fellowships |
| `simons-institute-research-fellowships` | HTTP 200 → https://simons.berkeley.edu/research-fellowship-call-applications |
| `ca-uoft-ece-funding` | HTTP 200 → https://www.ece.utoronto.ca/graduates/financial-support/package/ |
| `ca-uoft-glse-postdoc` | HTTP 200 → https://rhse.temertymedicine.utoronto.ca/postdoctoral-fellowship-programs-awards-and-funds |
| `ca-mitacs-global-excellence-postdoc` | HTTP 200 → https://research.ucalgary.ca/opportunity/2026-2026-mitacs-accelerate-global-excellence-award-gea |
| `ca-ualberta-killam-postdoc` | HTTP 200 → https://www.ualberta.ca/en/graduate-studies/fees-funding/scholarships-awards/funding-for-postdoctoral-scholars.html |
| `ca-ubc-okanagan-min-funding` | HTTP 200 → https://okanagan.calendar.ubc.ca/faculties-schools-and-colleges/college-graduate-studies/minimum-funding |
| `ca-mcgill-desautels-tuition-aid` | HTTP 200 → https://www.mcgill.ca/desautels/programs/phd/admissions/tuition-financial-aid |
| `csc-paris-saclay-joint-doctoral` | HTTP 200 → https://www.universite-paris-saclay.fr/en/csc-joint-doctoral-programme-universite-paris-saclay-and-chinese-scholarship-council |
| `mcgill-csc-joint` | HTTP 200 → https://www.mcgill.ca/gps/funding/intl/international/csc-chinese-students |
| `utoronto-csc-joint` | HTTP 200 → https://www.sgs.utoronto.ca/awards/china-scholarship-council/ |
| `tcd-csc-joint` | HTTP 200 → https://www.tcd.ie:443/study/international/scholarships/postgraduate/csc/ |
| `goettingen-ugoe-csc-phd` | HTTP 200 → https://uni-goettingen.de/en/308975.html |
| `polito-csc-call` | HTTP 200 → https://www.polito.it/en/education/phd-programmes/admissions-to-phd-programmes/admissions/call-for-applications-csc |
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
| `taiwan-scholarship-2026-guidelines` | HTTP 200 → https://www.roc-taiwan.org/Embassy_Error/error-vpn_data_url.html |
| `studyinjapan-mext-research-2027` | HTTP 200 → https://www.studyinjapan.go.jp/en/smap-stopj-applications-research.html |
| `rca-studentships` | HTTP 200 → https://www.rca.ac.uk/study/apply-to-study/funding-your-studies/funding-for-mphil-and-phd-students/ |
| `rca-funding-research-students` | HTTP 200 → https://www.rca.ac.uk/study/apply-to-study/funding-your-studies/funding-for-mphil-and-phd-students/ |
| `sussex-ahrc-dla` | HTTP 200 → https://archive.sussex.ac.uk/study/scholarships/1963-AHRC-Doctoral-Landscape-Award-PhD-Scholarships-for-research-in-Arts-and-Humanities |
| `itatti-2027-2028-fellowships` | HTTP 200 → https://itatti.harvard.edu/news/applications-are-now-open-i-tatti%E2%80%99s-202728-fellowships |
| `sydney-architecture-design-planning-rs` | HTTP 200 → https://www.sydney.edu.au/scholarships/a/architecture-design-and-planning-research-scholarship.html |
| `oxford-education-dphil` | HTTP 200 → https://www.education.ox.ac.uk/course/dphil/ |
| `uab-csc-phd-opportunities` | HTTP 200 → https://www.uab.cat/web/mobility-international-exchange/international-support-service/phd-opportunities-at-the-uab-1345830338586.html |
| `imprs-cim-muenster` | HTTP 200 → https://www.uni-muenster.de/CiM-IMPRS/application/ |
| `mpi-cbg-phd-program` | HTTP 200 → https://www.mpi-cbg.de/join-us/phd-program |
| `simons-dissertation-math` | HTTP 200 → https://www.simonsfoundation.org/mathematics-physical-sciences/simons-dissertation-fellowship-in-mathematics/ |
| `us-priv-brown-five-year-guarantee` | HTTP 200 → https://graduateschool.brown.edu/financing-support/funding-guarantee |
| `us-priv-nyu-global-public-health-fellowship` | HTTP 200 → https://publichealth.nyu.edu/admissions/financial-aid |
| `us-priv-bu-engineering-ece-funding` | HTTP 200 → https://www.bu.edu/eng/academics/departments-and-divisions/electrical-and-computer-engineering/resources/resources-current-students/phd-financial/ |
| `us-priv-vanderbilt-physics-aid` | HTTP 200 → https://as.vanderbilt.edu/physics-astronomy/ |
| `us-priv-vanderbilt-philosophy-funding` | HTTP 200 → https://as.vanderbilt.edu/philosophy/graduate-admissions/ |
| `us-priv-cmu-bme-aid` | HTTP 200 → https://bme.engineering.cmu.edu/programs/graduate-programs/index.html |
| `unimib-dottorato-interesse-nazionale` | HTTP 200 → https://www.unimib.it/studiare/dottorato-ricerca/corsi-dottorato/dottorato-interesse-nazionale |
| `iusspavia-phd-cycle42` | HTTP 200 → https://www.iusspavia.it:443/en/news/applications-phd-programmes-scuola-universitaria-superiore-iuss-di-pavia-42nd-cycle-academic |
| `imperial-frontier-ai-phd` | HTTP 200 → https://www.imperial.ac.uk/frontier-ai/join-us-for-a-phd/ |
| `igradu-ulm-application` | HTTP 200 → https://www.uni-ulm.de/en/einrichtungen/igradu/info-applicants |
| `helmholtz-current-calls` | HTTP 200 → https://www.helmholtz.de/en/research/current-calls-for-applications |
| `quantum-informatics-cdt` | HTTP 200 → https://www.quantuminformatics-cdt.ac.uk/apply/ |
| `kent-leverhulme-space-for-nature-phd-3` | HTTP 200 → https://www.kent.ac.uk/durrell-institute-conservation-ecology/research/leverhulme-scholars |
| `exeter-gamebirds-lowland-ecosystems-phd` | HTTP 200 → https://www.jobs.ac.uk/search/?academicDisciplineFacet[0]=psychology&jobTypeFacet[0]=phds&salaryBandFacet[0]=up-to-9999&expired-job-redirect=true |
| `utep-eeb-funded-ra-phd` | HTTP 200 → https://www.utep.edu/science/eeb/academic%20programs/phd.html |
| `rmit-arc-coe-combs-phd` | HTTP 200 → https://www.rmit.edu.au/scholarships/research/phd-scholarship-in-arc-coe-combs |
| `sheffield-energy-storage-cdt` | HTTP 200 → https://sheffield.ac.uk/energy2050/study/phd-opportunities/energy-storage-fully-funded-phd |
| `kaust-bioscience-phd` | HTTP 200 → https://www.kaust.edu.sa/en/study/biomed/bioscience |
| `cispa-rossow-system-security-jobs` | HTTP 200 → https://syssec.cispa.de/jobs |
| `ethz-cs-doctoral-study-program` | HTTP 200 → https://inf.ethz.ch/doctorate/doctoral-study-program.html |
| `kit-kastel-doctoral-research` | HTTP 200 → https://www.kastel.kit.edu/1827.php |
| `imperial-structures-phd-study` | HTTP 200 → https://www.imperial.ac.uk/civil-engineering/research/research-disciplines/structures/study-with-us/phd-study/ |
| `mit-aeroastro-funding` | HTTP 200 → https://aeroastro.mit.edu/education/funding/ |
| `ntu-cee-phd-by-research` | HTTP 200 → https://www.ntu.edu.sg/admissions/graduate/programme/cee-PhD-programme-(by-research) |
| `sedarc-sussex-esrc-2027` | HTTP 200 → https://archive.sussex.ac.uk/study/scholarships/1962-SEDarc-ESRC-PhD-scholarships-for-research-in-the-Social-Sciences |
| `sedarc-royal-holloway-esrc` | HTTP 200 → https://www.royalholloway.ac.uk/studying-here/fees-and-funding/research-degrees/sources-of-funding/sedarc-student-led-studentships/ |
| `senss-dtp-reading-esrc` | HTTP 200 → https://www.reading.ac.uk/doctoral-researcher-college/funding/phd-studentships/esrc-sedarc-dtp |
| `scdtp-southampton-esrc` | HTTP 200 → https://www.southampton.ac.uk/study/fees-funding/scholarships/scdtp |
| `asu-sanford-sociology-phd` | HTTP 200 → https://degrees.asu.edu/masters-phd/major/ASU00/LASOCPHD/sociology-phd |
| `dfk-paris-doctoral-contracts` | HTTP 200 → https://www.dfk-paris.org/en/page/contracts-doctoral-candidates-3928.html |
| `leiden-nwo-phd-humanities-archaeology` | HTTP 200 → https://www.universiteitleiden.nl/en/archaeology/graduate-school-archaeology/prospective-phd-candidates/nwo-call-phds-in-the-humanities |
| `classics-l-mailing-list` | HTTP 200 → https://mcl.as.uky.edu/listservs |
| `sheffield-philosophy-phd-funding` | HTTP 200 → https://sheffield.ac.uk/hpdh/postgraduate/phd-funding |
| `frankfurt-school-doctoral` | HTTP 200 → https://www.frankfurt-school.de/en/study/doctoral |
| `bis-phd-fellowship` | HTTP 200 → https://www.bis.org/about/careers/early-careers |
| `milano-bicocca-ecostatdata` | HTTP 200 → https://www.dems.unimib.it/en/news/call-applications-phd-economics-statistics-and-data-science-ecostatdata |
| `erasmus-ese-phd` | HTTP 200 → https://www.eur.nl/en/ese/working/phd-vacancies |
| `eea-job-market-hub` | HTTP 200 → https://eeassoc.org/job-market |
| `potsdam-job-advertisements` | HTTP 200 → https://www.uni-potsdam.de/en/arbeiten-an-der-up/application/job-advertisements |
| `tu-berlin-irtg-stochastics` | HTTP 200 → https://www3.math.tu-berlin.de/stoch/IRTG/2025/08/25/new-call-for-applications-2/ |
| `fwo-senior-postdoc` | HTTP 200 → https://www.fwo.be/en/support-programmes/all-calls/postdoctoral-researchers/senior-postdoctoral-fellowship/ |
| `eu-dfg-emmy-noether` | HTTP 200 → https://www.dfg.de/en/research-funding/funding-opportunities/programmes/individual/emmy-noether |
| `upatras-chemeng-phd-scholarships` | HTTP 200 → https://www.chemeng.upatras.gr/en/announces/1185 |
| `microsoft-research-careers` | HTTP 200 → https://www.microsoft.com/en-us/research/careers/ |
| `ca-mcgill-intl-external-awards` | HTTP 200 → https://www.mcgill.ca/gps/funding/intl/additional-international-funding-opportunities |
| `ru-is-phd-positions` | HTTP 200 → https://www.ru.is/en/namid/find-your-study-programme/doctoral#department-of-computer-science |
| `ssf-research-institute-doctoral-fid26` | HTTP 200 → https://strategiska.se/wp-content/uploads/sites/2/fid26_en.pdf |
| `au-csiro-topup-uow` | HTTP 200 → https://www.uow.edu.au/research/graduate-research/scholarships/items/csiro-top-up-scholarships.php |
| `qmul-csc-projects` | HTTP 200 → https://www.qmul.ac.uk/maths/postgraduate/postgraduate-research/phd-projects/current-phd-projects/china-scholarship-council-projects/ |
| `maastricht-csc-paused` | HTTP 200 → https://www.maastrichtuniversity.nl/um-china-team |
| `polito-csc-phd` | HTTP 200 → https://www.polito.it/ateneo/un-ateneo-internazionale/il-politecnico-nel-mondo/china-center/polito-csc |
| `uab-csc-agreement` | HTTP 200 → https://www.uab.cat/web/mobility-international-exchange/international-support-service/china-scholarship-council/csc-uab-1345830338586.html |
| `cambridge-studentships-list` | HTTP 200 → https://www.cam.ac.uk/taxonomy/jobs-categories/studentships |
| `ntu-erian-phd` | HTTP 200 → https://www.ntu.edu.sg/erian/about-us/join-us/phd-scholarships |
| `unipd-mlg-phd-scholarships` | HTTP 200 → https://mlg.math.unipd.it/open-positions/ |
| `mila-faq` | HTTP 200 → https://mila.quebec/en/prospective-students-postdocs/frequently-asked-questions |
| `eur-research-master-economics` | HTTP 200 → https://www.eur.nl/en/research-master/research-master-economics |
| `leiden-scholarships` | HTTP 200 → https://www.universiteitleiden.nl/en/scholarships |
| `psl-phd-tracks` | HTTP 200 → https://www.psl.eu/formations/choisir-une-formation/psl-phd-tracks/ |
| `oxford-china-oxford-scholarship-fund` | HTTP 200 → https://www.oxforduchina.org/scholarships/ |
| `compound-semi-cdt` | HTTP 200 → https://www.cdt-compound-semiconductor.org/about-us/ |
| `nanogune-combined-master-phd` | HTTP 200 → https://www.nanogune.eu/en/combined-master-phd-positions |
| `quantum-informatics-cdt-faq` | HTTP 200 → https://www.quantuminformatics-cdt.ac.uk/faqs/ |
| `imprs-tp-application` | HTTP 200 → https://www.imprs-tp.mpg.de/2879/application |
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
| `cbs-economics-doctoral-fellowships-mpi` | HTTP 200 → https://www.econ.mpg.de/419085/application |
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
| `mcgill-pharma-stipend` | HTTP 200 → https://www.mcgill.ca/pharma/students/graduate/financial-aid-and-funding/stipends-and-tuition-assistance |
| `stonybrook-chem-how-to-apply` | HTTP 200 → https://www.stonybrook.edu/chemistry-new/academics/phd-program/how-to-apply.html |
| `aarhus-phd-salary-employment-info` | HTTP 200 → https://phd.arts.au.dk/financing/salary-and-employment/salary-5-3 |
| `lund-psychology-phd-programme` | HTTP 200 → https://www.psy.lu.se/en/research/study-phd-programme?q=education/study-psychology-0/study-phd-programme |
| `mdc-berlin-phd` | HTTP 200 → https://www.mdc-berlin.de/phd |
| `basf-nao-asia-phd` | HTTP 200 → https://www.basf.com/cn/en/microsites/nao/how-to-apply |
| `airbus-vie-phds` | HTTP 200 → https://www.airbus.com/en/careers/students-and-graduates/vie-and-phds |
| `mat-bordeaux-edsc40-funded-theses` | HTTP 200 → https://doctorat.u-bordeaux.fr/application/files/6717/7945/9169/Tableau_projets_finances_2026-2027-CM-MaJ-14mai26.pdf |
| `sfi-swiss-finance-phd` | HTTP 200 → https://www.sfi.ch/en/phd/apply-now-2022 |
| `kochi-tech-csc-kut-phd` | HTTP 200 → https://www.kochi-tech.ac.jp/english/admission/csc_kut_scholarship_program/guideline-full-time-phd-student.html |
| `lmu-csc-scholarship-program` | HTTP 200 → https://www.lmu.de/en/about-lmu/lmu-globally-connected/global-partnerships-and-networks/lmu-csc-scholarship-program/ |
| `canada-postdoctoral-research-award` | HTTP 200 → https://nserc-crsng.canada.ca/en/funding-opportunity/canada-postdoctoral-research-award-program |
| `us-pcm-uw-ess-funding` | HTTP 200 → https://ess.uw.edu/education/graduate-program/ |
| `dff-sapere-aude-research-leader` | HTTP 200 → https://dff.dk/en/managing-your-grant/previous-calls-and-guidelines/previous-calls-and-guidelines/expired-instruments/2026/oktober/sapere-aude-dff-research-leader-e26/ |
| `anu-jcsmr-taiyang-loong-phd` | HTTP 200 → https://jcsmr.anu.edu.au/study/scholarships/taiyang-and-loong-talo-phd-supplementary-scholarship |
| `bifold-graduate-school-berlin` | HTTP 200 → https://www.bifold.berlin/education/graduate-school/admission |
| `econ-princeton-phd-admissions` | HTTP 200 → https://economics.princeton.edu/graduate-program/ |
| `iocb-prague-phd-call` | HTTP 200 → https://www.uochb.cz/en/call-for-phd-applications |
| `mcgill-csc-joint-doctoral` | HTTP 200 → https://www.mcgill.ca/gps/funding/intl/international/csc-chinese-students |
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
| `portsmouth-cosmology-astro-phd` | HTTP 200 → https://www.port.ac.uk/study/courses/postgraduate-research/cosmology-and-astrophysics-postgraduate-research-degrees |
| `nerc-creates-dla` | HTTP 200 → https://nercdtp.esc.cam.ac.uk/nerc-creates-dla |
| `stanford-doerr-postdoc` | HTTP 200 → https://sustainability.stanford.edu/about-school/postdoctoral-resources/postdoctoral-fellowship-program/ |
| `cuhk-ees-hkpfs` | HTTP 200 → https://www.ees.cuhk.edu.hk/programme/postgraduate-programmes/postgraduate-programme/ |
| `ucalgary-geoscience-phd` | HTTP 200 → https://grad.ucalgary.ca/future-students/graduate/discover-opportunities/explore-programs/geoscience-phd?page=1 |
| `ocb-jobs` | HTTP 200 → https://www.us-ocb.org/ |
| `crick-phd-programme` | HTTP 200 → https://www.crick.ac.uk/careers-and-study/students/summer-students/phd-student-recruitment |
| `tampere-ippe-epi-phd` | HTTP 200 → https://www.tuni.fi/en/tau/doctoral-programmes/international-doctoral-programme-epidemiology-and-public-health-ippe |
| `cambridge-dtp-mr` | HTTP 200 → https://www.medschl.cam.ac.uk/school-clinical-medicine-doctoral-training-programme |
| `illinois-ischool-phd-assistantships` | HTTP 200 → https://ischool.illinois.edu/academics/graduate/phd-information-sciences/tuition-financial-support |
| `indiana-luddy-funding` | HTTP 200 → https://luddy.iu.edu/cost-financial-aid/graduate-funding/index.html |
| `mila-edi-scholarships` | HTTP 200 → https://mila.quebec/en/news/twenty-one-edi-scholarships-awarded-to-exceptional-researchers |
| `schmidt-ai2050-early-career` | HTTP 200 → https://www.schmidtsciences.org/ai2050-early-career-fellows-2024/ |
| `schmidt-ai-in-science-toronto` | HTTP 200 → https://brn.utoronto.ca |
| `hkust-hkpfs` | HTTP 200 → https://fytgs.hkust.edu.hk/scholarships/hong-kong-phd-fellowship-scheme |
| `sheffield-energy2050-phd` | HTTP 200 → https://sheffield.ac.uk/energy2050/study/phd-opportunities |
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
| `euraxess-japan` | HTTP 200 → https://euraxess.ec.europa.eu/worldwide/japan |
| `purdue-education-grad-funding` | HTTP 200 → https://education.purdue.edu/students/graduate-students/graduate-fellowships-and-assistantships/ |
| `osu-german-admissions-funding` | HTTP 200 → https://germanic.osu.edu/graduate-studies-0/admissions-and-funding |
| `uiowa-engineering-grad-funding` | HTTP 200 → https://engineering.uiowa.edu/future-students/graduate-programs/graduate-funding |
| `uiowa-microbiology-financial-support` | HTTP 200 → https://microbiology.medicine.uiowa.edu/graduate-education/admissions/financial-support |
| `umd-smith-phd-financial-support` | HTTP 200 → https://www.rhsmith.umd.edu/programs/phd/admissions/financial-support |
| `paris-saclay-adi-cotutelle` | HTTP 200 → https://www.universite-paris-saclay.fr/en/adi-international-doctoral-cotutelle-funding-programme-2026 |
| `psl-doctorat-college` | HTTP 200 → https://www.psl.eu/formations/choisir-une-formation/ |
| `lille-institutional-funding` | HTTP 200 → https://egbsl.univ-lille.fr/en/apply-for-a-phd/selection-for-institutional-fundings |
| `best-toulouse-cofund` | HTTP 200 → https://www.utoulouse.fr/medias/fichier/2025-11-27-un-nouveau-programme-doctoral-europe-en_1764324558566-pdf?INLINE=FALSE&jsonLdModel= |
| `arcane-grenoble-cofund` | HTTP 200 → https://arcane.univ-grenoble-alpes.fr/news/phd-cofund-call |
| `research-luxembourg-phd-portal` | HTTP 200 → https://www.researchluxembourg.org/en/be-with-us/start-your-phd-with-us/ |
| `us-cornell-cs-phd-funding` | HTTP 200 → https://www.cs.cornell.edu/phd-computer-science |
| `us-harvard-seas-phd-funding` | HTTP 200 → https://seas.harvard.edu/current-prospective-students/prospective-gradaute-students/funding-scholarship-graduate-programs |
| `us-umd-cs-phd-funding` | HTTP 200 → https://www.cs.umd.edu/node/25572 |
| `us-uchicago-social-sciences-funding` | HTTP 200 → https://socialsciences.uchicago.edu/admissions/funding-and-financing |
| `us-cmu-epp-phd-faq` | HTTP 200 → https://epp.engineering.cmu.edu/education/graduate/phd-program/index.html |
| `erc-avcr-selection-procedures` | HTTP 200 → https://www.avcr.cz/en/about-us/career/selection-procedures |
| `iisc-ipdf-postdoc` | HTTP 200 → https://www.iisc.ac.in/careers/post-doctoral-fellowship/ |
| `iiser-pune-intl-phd` | HTTP 200 → https://www.iiserpune.ac.in/education/programmes/international-programmes |
| `um-talent-programme-rskto` | HTTP 200 → https://rskto.um.edu.mo/umtp/ |
| `karolinska-doctoral-admission` | HTTP 200 → https://education.ki.se/doctoral-education/want-to-study-at-doctoral-level-at-karolinska-institutet |
| `nki-vacancies` | HTTP 200 → https://www.nki.nl/careers-study/vacancies/ |
| `ecn-berlin-phd` | HTTP 200 → https://www.neurocure.de/career/educational-programs/einstein-center-for-neurosciences-berlin.html |
| `lancaster-funded-phd-opportunities` | HTTP 200 → https://www.lancaster.ac.uk/study/fees-and-funding/scholarships-and-bursaries/funded-phd-opportunities/ |
| `sheffield-csc-scholarship` | HTTP 200 → https://sheffield.ac.uk/postgraduate/phd/scholarships/csc |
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
| `hkust-science-rpg` | HTTP 200 → https://science.hkust.edu.hk/academic_programs/postgrad_prog/research_postgraduate/admissions |
| `uts-csc-phd` | HTTP 200 → https://www.uts.edu.au/for-students/admissions-entry/scholarships/scholarships-search/csc-uts-phd-scholarship |
| `uow-csc-joint-phd` | HTTP 200 → https://www.uow.edu.au/research/graduate-research/scholarships/items/joint-postgraduate-scholarships-program---china-scholarship-council-csc.php |
| `auckland-csc-phd` | HTTP 200 → https://www.auckland.ac.nz/en/study/international-students/scholarships-loans-and-funding/country-specific-scholarships-and-funding0.html |
| `ufz-higrade-doctoral` | HTTP 200 → https://www.ufz.de/higrade/index.php?en=41184 |
| `mpib-jobs-page` | HTTP 200 → https://www.mpg.de/149875/human-development?filter=jobs |
| `cerge-ei-phd-economics` | HTTP 200 → https://ei.cerge-ei.cz/phd-in-economics/ |
| `jagiellonian-doctoral-scholarship` | HTTP 200 → https://phd.uj.edu.pl/pl-PL/scholarship-financial-support/regular |
| `rockefeller-graduate-program` | HTTP 200 → https://www.rockefeller.edu/education-and-training/graduate-program-in-bioscience/ |
| `mitacs-accelerate-phd-fellowship` | HTTP 200 → https://www.mitacs.ca/our-programs/accelerate-fellowship/ |
| `salk-academic-training` | HTTP 200 → https://www.salk.edu/about/careers/academic-training/ |
| `fred-hutch-graduate-program` | HTTP 200 → https://www.fredhutch.org/en/education-training/graduate-program.html |
| `uwo-ivey-phd-funding` | HTTP 200 → https://www.ivey.uwo.ca/phd/admissions/funding/ |
| `mpi-cbg-imprs-celldevosys` | HTTP 200 → https://imprs.mpi-cbg.de/3869/in-a-nutshell |
| `cruk-scotland-institute-phd` | HTTP 200 → https://www.crukscotlandinstitute.ac.uk/study/studentships/ |
| `cruk-manchester-phd-studentships` | HTTP 200 → https://www.bmh.manchester.ac.uk/study/research/funding-fees/funded-programmes/cruk-phd-studentships/ |
| `fr-paris-ed562-funding` | HTTP 200 → https://ed562.u-paris.fr/en/pages-anglais/funding/ |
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
| `us-uiuc-cs-financial-aid` | HTTP 200 → https://siebelschool.illinois.edu/admissions/financial-aid |
| `us-berkeley-statistics-phd-financial-support` | HTTP 200 → https://statistics.berkeley.edu/academics/phd/admissions/financial-support |
| `us-berkeley-grad-division-funding` | HTTP 200 → https://grad.berkeley.edu/financial/options-for-financial-support/doctoral-funding-packages/ |
| `us-utaustin-grad-recruitment-fellowship` | HTTP 200 → https://graduate.utexas.edu/funding/fellowships/grad-school/recruitment |
| `bristol-pg-research-scholarship` | HTTP 200 → https://www.bristol.ac.uk/students/support/finances/scholarships/phd-research-scholarship/ |
| `bonn-hcm-postdoc-positions` | HTTP 200 → https://www.mathematics.uni-bonn.de/hsm-school/postdoctoral-positions |
| `northumbria-solar-space-phd` | HTTP 200 → https://www.northumbria.ac.uk/research/research-a-z/solar-and-space-physics/fully-funded-phd-opportunities/ |
| `mpia-imprs-heidelberg` | HTTP 200 → https://www.imprs-hd.mpg.de/3192/Application |
| `exeter-nerc-gw4-dtp` | HTTP 200 → https://www.exeter.ac.uk/study/pg-research/funding/phdfunding/fundedcentres/gw4/ |
| `tum-life-sciences-doctorate` | HTTP 200 → https://www.ls.tum.de/en/ls/research/doctorate/ |
| `bern-gcb-graduate-school` | HTTP 200 → https://www.gcb.unibe.ch/ |
| `ihub-iitmandi-postdoc-call` | HTTP 200 → https://www.ihubiitmandi.in/wp-content/uploads/2025/01/Advertisement-new.pdf |
| `cam-med-funding-opportunities` | HTTP 200 → https://www.medschl.cam.ac.uk/institutions/medicine/join/work-with-us |
| `imperial-gida-studentships` | HTTP 200 → https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/opportunities/studentships/ |
| `mlai-ellis-phd-admission-guidelines` | HTTP 200 → https://ellis.eu/research/phd-postdoc/guidelines-phd-admission-process |
| `psyedu-swdtp-psychology-pathway` | HTTP 200 → https://www.swdtp.ac.uk/prospective-students-and-fellows/esrc-funded-studentships/psychology/ |
| `psyedu-sheffield-psychology-phd-opportunities` | HTTP 200 → https://sheffield.ac.uk/psychology/postgraduate/phd |
| `psyedu-colorado-psych-neuro-recruiting` | HTTP 200 → https://www.colorado.edu/psych-neuro/graduate-programs/application-information/faculty-recruiting-graduate-students |
| `imperial-business-school-phd-funding` | HTTP 200 → https://www.imperial.ac.uk/business-school/study/phd/ |
| `hec-paris-phd-fees-funding` | HTTP 200 → https://www.hec.edu/en/phd-program/financing |
| `ubc-sauder-marketing-phd` | HTTP 200 → https://www.grad.ubc.ca/prospective-students/graduate-degree-programs/phd-business-administration-marketing-behavioural-science |
| `temple-fox-marketing-phd` | HTTP 200 → https://bulletin.temple.edu/graduate/scd/fox/business-admin-marketing-phd/ |
| `utep-business-phd-2026-applications` | HTTP 200 → https://www.utep.edu/business/graduate/phd/admission.html |
| `green-cdt-nuclear-sheffield` | HTTP 200 → https://sheffield.ac.uk/cmbe/phd/doctoral-training-centres/nuclear-energy |
| `uva-phd-vacancies-page` | HTTP 200 → https://www.uva.nl/en/phd |
| `ut-careers-phd-page` | HTTP 200 → https://utwentecareers.nl/en/ut-as-employer/phd/ |
| `eur-university-phd-vacancies` | HTTP 200 → https://www.eur.nl/en/working-at-eur/vacancies/overview |
| `uoft-utias-funding-2026-27` | HTTP 200 → https://www.utias.utoronto.ca/graduate-students/2026-27-funding-and-financial-support/ |
| `uoft-cs-funding-tuition` | HTTP 200 → https://web.cs.toronto.edu/graduate/funding-tuition-awards |
| `waterloo-international-doctoral-funding` | HTTP 200 → https://uwaterloo.ca/environment/graduate/future-graduate-students/funding-packages/funding-international-doctoral-students |
| `ubc-okanagan-phd-minimum-funding` | HTTP 200 → https://gradstudies.ok.ubc.ca/prospective-students/research-graduate-programs/ |
| `mcgill-chiu-kay-lui-csc-fellowships` | HTTP 200 → https://www.mcgill.ca/gps/funding/chiu-kay-lui-csc-fellowships |
| `imperial-design-engineering-deps` | HTTP 200 → https://www.imperial.ac.uk/design-engineering/study/phd/funding-opportunities/design-engineering-scholarships/design-engineering-phd-scholarships-deps/ |
| `bar-ilan-postdoc-fellowship` | HTTP 200 → https://validate.perfdrive.com/?ssa=bd0c96b1-211e-42b2-8dae-6555894d9259&ssb=31819293603&ssc=https%3A%2F%2Facad-sec.biu.ac.il%2FPostDrE&ssi=27ad17ce-dzai-41ad-9703-96f42dca3bf8&ssk=botmanager_support@radware.com&ssm=14507616823318160109125663755677&ssn=d355f6ad56bd014dce73bc0ee3f674e004b932bc9364-eecf-4617-b7d0d0&sso=b71fdc41-529fffe507607de8e913b893fee351914bdef1b3626fea2b&ssp=82795070701798787650179877266188113&ssq=14052731608828701433316088565180615991398&ssr=NTIuMTU2LjEwOC42NA==&sst=Mozilla/5.0%20(Windows%20NT%2010.0;%20Win64;%20x64)%20AppleWebKit/537.36%20(KHTML,%20like%20Gecko)%20Chrome/126.0%20Safari/537.36&ssu=&ssv=&ssw=&ssx=eyJ1em14IjoiN2ZjMDAwN2IwNjQwMjYtMTIyOC00OWJhLWI0OGItZWFhODg2ZjRjMjAxMS0xNzk4NzE2MDg4Mjg5MC0wMTRhYmJkZDZhNDJjZjMwOThjMTAiLCJyZCI6ImJpdS5hYy5pbCIsIl9fdXptZiI6IjdmOTAwMDMyYmM5MzY0LWVlY2YtNDYxNy1iYzQxLTUyOWZmZmU1MDc2MDEtMTc5ODcxNjA4ODI4OTAtMDAyODc3M2Q5YzMyZTU3YzljODEwIn0= |
| `hkust-fytgs-fees` | HTTP 200 → https://fytgs.hkust.edu.hk/admissions/Admissions-to-Hong-Kong-Campus/submitting-an-application/scholarships-and-fees#fees |
| `polyu-ise-fellowship-schemes` | HTTP 200 → https://www.polyu.edu.hk/gs/prospective-students/fellowship-scholarship-schemes/ |
| `nus-soc-graduate-scholarships` | HTTP 200 → https://www.comp.nus.edu.sg/financial-support/graduate-scholarships/ |
| `cshl-graduate-program` | HTTP 200 → https://www.cshl.edu/phd-program/how-to-apply/ |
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
| `bath-research-with-impact-phd` | HTTP 200 → https://www.bath.ac.uk/announcements/university-of-bath-launches-research-with-impact-phd-scholarships/ |
| `aberdeen-csc-china-funding` | HTTP 200 → https://www.abdn.ac.uk/study/international/country-territory/china/funding |
| `aberystwyth-aberdoc-scholarships` | HTTP 200 → https://www.aber.ac.uk/en/study-with-us/pg-studies/scholarships/ |
| `bangor-postgraduate-funding` | HTTP 200 → https://www.bangor.ac.uk/studentfinance/postgraduate/funding |
| `hk-sg-hkust-weihan-phd-openings` | HTTP 200 → https://weihan.people.ust.hk/?page_id=40 |
| `ru-phd-decolonising-reparations-2026` | HTTP 200 → https://www.ru.nl/en/working-at/job-opportunities/opportunity-expired |
| `eur-future-phd-candidates` | HTTP 200 → https://www.eur.nl/en/working-at-eur/working-areas/phd |
| `mpi-ds-living-matter-phd-w091` | HTTP 200 → https://www.mpg.de/stellenboerse |
| `mpip-mainz-landfester-jobs` | HTTP 200 → https://www.mpip-mainz.mpg.de/en/landfester/jobs |
| `mpg-susmat-jobs-page` | HTTP 200 → https://www.mpg.de/152964/sustainable-materials?filter=jobs |
| `macdiarmid-phd-scholarships` | HTTP 200 → https://www.macdiarmid.ac.nz/about-us/join-us/phd-scholarships |
| `dodd-walls-phd-projects` | HTTP 200 → https://www.doddwalls.ac.nz/about-us/join-us |
| `rbi-available-research-jobs` | HTTP 200 → https://euraxess.ec.europa.eu/search?keys=RU%C4%90ER%20BO%C5%A0KOVI%C4%86%20INSTITUTE&type=job_offer |
| `fesb-split-doctoral-2026` | HTTP 200 → https://eng.fesb.unist.hr/2026/04/24/doctoral-study-call-for-applications-for-academic-year-2026-2027/ |
| `lzp-postdoc-activity-1119` | HTTP 200 → https://www.lzp.gov.lv/lv/1st-call-research-applications-under-1119-activity-post-doctoral-research |
| `lille-doctoral-funding-2026` | HTTP 200 → https://egsesam.univ-lille.fr/fileadmin/user_upload/edsesam/Documents/Webinaires_Helene/Annexe_synthese_financements_de_theses_2026.pdf |
| `adum-offers-explainer` | HTTP 200 → https://www.universite-paris-saclay.fr/recherche/doctorat-et-hdr/proposer-un-sujet-de-these |
| `kiel-chem-job-links` | HTTP 200 → https://ravel.pctc.uni-kiel.de/boss/links/job-search/ |
| `mit-media-lab-mas-phd` | HTTP 200 → https://www.media.mit.edu/graduate-program/apply/ |
| `rcs-phd-mphil` | HTTP 200 → https://www.rcs.ac.uk/courses/phd-mphil/ |
| `reading-afesp-phd` | HTTP 200 → https://ourresearch.reading.ac.uk/earth-system-prediction/phd-opportunities/ |
| `nber-predoc-postings` | HTTP 200 → https://www.nber.org/career-resources/research-assistant-positions-not-nber |
| `jpal-predoc-programs` | HTTP 200 → https://www.povertyactionlab.org/resource/pre-doctoral-programs |
| `cz-gacr-postdoc-calls` | HTTP 200 → https://www.med.muni.cz/en/research-and-development/project-support/news-calls/ga-cr-calls-for-2027-announced |
| `sk-upjs-postdoc-2026` | HTTP 200 → https://www.upjs.sk/en/actualities/call-for-applications-for-postdoctoral-research-positions/ |
| `chicago-booth-phd-financial-aid` | HTTP 200 → https://www.chicagobooth.edu/phd/admissions/financial-aid |
| `scheller-phd-funding` | HTTP 200 → https://www.scheller.gatech.edu/explore-programs/phd/funding/index.html |
| `ohio-state-fisher-phd-funding` | HTTP 200 → https://fisher.osu.edu/graduate/phd-programs |
| `lmb-phd` | HTTP 200 → https://mrclmb.ac.uk/careers-and-people/phd-students/how-to-apply/ |
| `nl-uva-kdvi-phd-employee` | HTTP 200 → https://kdvi.uva.nl/research/phd-work/phd-student-as-an-employee |
| `nl-maastricht-phd-vacancies-page` | HTTP 200 → https://www.maastrichtuniversity.nl/about-um/faculties/school-business-and-economics/research/phd/prospective-phd-candidate-looking |
| `be-vub-csc-phd` | HTTP 200 → https://www.vub.be/en/studying-vub/practical-info-for-students/how-much-does-studying-cost/financial-support/csc-vub-scholarship-programme |
| `fr-ens-csc-phd-cooperation` | HTTP 200 → https://www.ens.psl.eu/en/une-formation-d-exception/formations/echanges-internationaux/other-exchange-programs-and |
| `reading-darc-vacancies` | HTTP 200 → https://ourresearch.reading.ac.uk/met-darc/aboutus/vacancies-in-darc/ |
| `oxford-earth-sciences-dphil-admissions` | HTTP 200 → https://www.earth.ox.ac.uk/graduate/admissions |
| `mcgill-eps-funding` | HTTP 200 → https://www.mcgill.ca/eps/programs/graduate-programs/funding |
| `regensburg-hci-mailing-lists` | HTTP 200 → https://hci.uni-regensburg.de/ |
| `hku-sph-research-postgraduate` | HTTP 200 → https://sph.hku.hk/en/Teaching-and-Learning/Research-Postgraduate |
| `lmu-munich-epi-public-health-daad` | HTTP 200 → https://www.med.lmu.de/ibe/de/ph.d.-medical-research-in-epidemiology-and-public-health/ |
| `uoregon-cms-phd-ge-funding` | HTTP 200 → https://journalism.uoregon.edu/scholarships-funding/graduate-funding |
| `purdue-daniels-phd-funding` | HTTP 200 → https://business.purdue.edu/phd/funding.php |
| `lindner-cincinnati-phd` | HTTP 200 → https://www.business.uc.edu/programs-degrees/graduate/phd.html |
| `iowa-state-ivy-phd` | HTTP 200 → https://www.ivybusiness.iastate.edu/academics/phd-program/ |
| `lancaster-lums-phd-funding` | HTTP 200 → https://www.lancaster.ac.uk/lums/phd/funding/ |
| `hitotsubashi-mext-business-doctoral` | HTTP 200 → https://international.hit-u.ac.jp/en/pros/mext/apply/ |
| `guelph-idts-award` | HTTP 200 → https://www.uoguelph.ca/regweb/studentfinance/apps/grawards?id=I5982 |
| `cmu-cee-phd-costs-funding` | HTTP 200 → https://cee.engineering.cmu.edu/education/graduate/costs-funding.html |
| `yale-political-science-funding` | HTTP 200 → https://politicalscience.yale.edu/academics/graduate-program/funding-professional-development-resources |
| `tamu-ece-funding-policy` | HTTP 200 → https://engineering.tamu.edu/electrical/admissions-and-aid/scholarships-aid/graduate/index.html |
| `purdue-engineering-phd-funding` | HTTP 200 → https://engineering.purdue.edu/ENE/academics/graduate |
| `berkeley-math-financial-aid` | HTTP 200 → https://math.berkeley.edu/graduate/funding |
| `gatech-me-graduate-financial-aid` | HTTP 200 → https://me.gatech.edu/graduate-handbook-financial-aid |
| `us-cs-uf-cise-fellowship-ta` | HTTP 200 → https://cise.ufl.edu/admissions/graduate/ |
| `us-cs-colorado-boulder-funding` | HTTP 200 → https://www.colorado.edu/cs/admissions/graduate-admissions/funding-opportunities |
| `us-cs-uh-phd-assistantship` | HTTP 200 → https://www.uh.edu/nsm/computer-science/graduate/admissions/funding/index.php |
| `us-ucsc-graduate-division-support` | HTTP 200 → https://graduateadmissions.ucsc.edu/help-for-applicants/financial-support/ |
| `boeckler-promotionsstipendium` | HTTP 200 → https://www.boeckler.de/de/stipendium-fur-promovierende-2670.htm |
| `giessen-gcsc-doctoral-scholarships` | HTTP 200 → https://www.uni-giessen.de/login?came_from=/de/fbz/ggkgcsc/graduierten-programme/index/promotion/stipendien/ausschreibung |
| `aspen-summer-program` | HTTP 200 → https://aspenphys.org/for-physicists/admissions-and-eligibility-criteria/ |
| `ictp-math-postdoc-2026` | HTTP 200 → https://2022.ictp.it/opportunity/mathematics-postdoctoral-positions-2027 |
| `cruk-scotland-centre-phd-studentship` | HTTP 200 → https://www.crukscotlandcentre.ac.uk/training/phd-studentships |
| `airc-short-term-fellowships-abroad` | HTTP 200 → https://www.direzionescientifica.airc.it/funding-for-research/other-funding-opportunities/ |
| `irish-cancer-society-fellowships` | HTTP 200 → https://www.cancer.ie/cancer-research/researchers-hub/apply-for-funding/fellowships |
| `janelia-careers-lab-postdoc` | HTTP 200 → https://www.hhmi.org/careers/janelia |
| `ualberta-math-stats-funding` | HTTP 200 → https://www.ualberta.ca/en/mathematical-and-statistical-sciences/graduate-studies/funding.html |
| `gfz-career-doctoral-entry` | HTTP 200 → https://www.gfz.de/en/career/phd-at-gfz |
| `mittag-leffler-junior-fellowship` | HTTP 200 → https://www.mittag-leffler.se/calls/call-for-junior-fellowships/ |
| `rmit-hci-phd-scholarship` | HTTP 200 → https://www.rmit.edu.au/scholarships/research/phd-scholarship-in-computer-science-human-computer-interaction |
| `cu-boulder-cs-fall-2027-recruiting` | HTTP 200 → https://www.colorado.edu/cs/admissions/graduate-admissions/discover-graduate-programs |
| `hhmi-freeman-hrabowski-scholars` | HTTP 200 → https://www.hhmi.org/programs/freeman-hrabowski-scholars |
| `uwindsor-doctoral-entrance-award` | HTTP 200 → https://www.uwindsor.ca/graduate-studies/456/scholarships-and-awards |
| `uiceland-doctoral-grants-fund` | HTTP 200 → https://english.hi.is/research/funds-and-grants/internal-grants/phd-grants-fund |
| `usc-annenberg-communication-phd` | HTTP 200 → https://annenberg.usc.edu/admissions/tuition-and-financial-aid |
| `purdue-me-phd-guarantee` | HTTP 200 → https://engineering.purdue.edu/ME/graduate/prospective |
| `dzne-doctoral-researchers` | HTTP 200 → https://www.dzne.de/en/career/career-options/science/ |
| `gfz-potsdam-job-offers` | HTTP 200 → https://www.gfz.de/en/career/job-offers |
| `marshall-usc-phd-funding` | HTTP 200 → https://www.marshall.usc.edu/programs/graduate-programs/phd-program |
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
| `edinburgh-sps-doctoral-college-scholarship` | HTTP 200 → https://www.sps.ed.ac.uk/study/prospective/postgraduate-research-programmes/scholarships/sps-awards/edinburgh-doctoral-college-scholarship-school-of-social-and-political-science |
| `manchester-mae-pgrta-dse516` | HTTP 200 → https://www.jobs.ac.uk/search/?academicDisciplineFacet[0]=engineering-and-technology&subDisciplineFacet[0]=mechanical-engineering&subDisciplineFacet[1]=aerospace-engineering&jobTypeFacet[0]=phds&salaryBandFacet[0]=10000-14999&salaryBandFacet[1]=up-to-9999&salaryBandFacet[2]=15000-19999&expired-job-redirect=true |
| `sheffield-mecheng-phd` | HTTP 200 → https://sheffield.ac.uk/mac/phd/projects |
| `dfg-gefoerderte-verfahren-jobs` | HTTP 200 → https://www.dfg.de/de/ueber-uns/geschaeftsstelle/karriereseite/dfg-gefoerderte-verfahren |
| `iuj-scholarship` | HTTP 200 → https://www.iuj.ac.jp/admissions/cost/ |
| `burnet-study` | HTTP 200 → https://www.burnet.edu.au/careers-and-study/study-at-burnet/ |
| `isglobal-phd-programme` | HTTP 200 → https://www.isglobal.org/-/isglobal-phd-programme |
| `smith-school-oxford-dphil-route` | HTTP 200 → https://www.smithschool.ox.ac.uk/page/graduate-students |
| `stanford-sdss-deans-graduate-scholars` | HTTP 200 → https://sustainability.stanford.edu/our-community/access-belonging-community/community-resources/prospective-students/sdss-deans-graduate-scholars-award/ |
| `mpic-ai-molecular-phd-postdoc` | HTTP 200 → https://www.mpic.de/3538557/Job_opportunities |
| `epfl-edmx-applicants` | HTTP 200 → https://www.epfl.ch/education/phd/edmx-materials-science-and-engineering/edmx-how-to-apply/ |
| `polito-dottorato-42-second-session` | HTTP 200 → https://www.polito.it/didattica/dottorato-di-ricerca/ammissione-al-dottorato/ammissione/bando-di-concorso |
| `stockholm-zoology-work-with-us` | HTTP 200 → https://www.su.se/english/divisions/department-of-zoology/about-the-department/work-with-us |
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
| `usyd-defence-innovation-network-phd-supplement` | HTTP 200 → https://www.sydney.edu.au/scholarships/a/defence-innovation-network-postgraduate-research-supplementary-s.html |
| `edinburgh-bs-phd-scholarships` | HTTP 200 → https://www.business-school.ed.ac.uk/phd/scholarships-funding |
| `york-history-of-art-ahrc-dla-2027` | HTTP 200 → https://www.york.ac.uk/history-of-art/study/partnerships/ |
| `nber-fellowship-calls` | HTTP 200 → https://www.nber.org/career-resources/calls-fellowship-applications |
| `mit-sfs-overview-funding` | HTTP 200 → https://sfs.mit.edu/graduate-students/funding-and-aid/departmental-funding/ |
| `rochester-phd-funding-faq` | HTTP 200 → https://rochester.edu/college/gradstudies/costs-financial-support/financial-support.html |
| `rcsi-star-phd` | HTTP 200 → https://www.rcsi.com/dublin/research-and-innovation/research-careers/star-programme/star-phd |
| `passau-dfg-rtg-2720-dpe` | HTTP 200 → https://www.wiwi.uni-passau.de/en/strategy-innovation/research/dfg-research-training-group-digital-platform-ecosystems-dpe |
| `hanken-doctoral-funding-routes` | HTTP 200 → https://www.hanken.fi/en/apply/programmes/phd-programme/financing-doctoral-studies |
| `usm-postdoctoral-research-program` | HTTP 200 → https://dgiie.usm.cl/concursos/postdoctoral-research-program-2026/ |
| `auckland-fmhs-deans-intl-doctoral` | HTTP 200 → https://www.auckland.ac.nz/en/study/scholarships-and-awards/find-a-scholarship/deans-international-doctoral-scholarship-640-fmhs.html |
| `utoronto-factor-inwentash-sw-phd-funding` | HTTP 200 → https://socialwork.utoronto.ca/funding-page/phd-funding-2/ |
| `ruc-vacant-positions` | HTTP 200 → https://ruc.dk/en/working-roskilde-university |
| `nyu-tandon-phd-fellowship` | HTTP 200 → https://engineering.nyu.edu/research/office-research/phd-student-funding |
| `jax-phd-cooperative` | HTTP 200 → https://www.jax.org/education-and-learning/pre-and-postdoctoral-program/phd-programs |
| `hec-montreal-phd-funding-guide` | HTTP 200 → https://www.hec.ca/sites/default/files/2026-09/regulations-governing-funding-phd.pdf |
| `bcm-phd-benefits` | HTTP 200 → https://www.bcm.edu/education/graduate-school-of-biomedical-sciences/admissions/stipends-benefits/fees-and-expenses/2021-22-fees-and-expenses |
| `trent-phd-guaranteed-funding` | HTTP 200 → https://www.trentu.ca/graduatestudies/funding-tuition/funding |
| `bc-chemistry-funding` | HTTP 200 → https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/academics/graduate/welcome/ |
| `polito-phd-42nd-cycle-funded-positions` | HTTP 200 → https://www.polito.it/en/education/phd-programmes/admissions-to-phd-programmes/admissions/call-for-applications/previous-updates-on-the-positions-available-for-the-first-1 |
| `dtu-framebio-recruitment` | HTTP 200 → https://framebio.dtu.dk/Recruitment |
| `camk-doctoral-recruitment-2026` | HTTP 200 → https://geoplanetschool.camk.edu.pl/2026-2027-recruitment-in-the-discipline-of-astronomy/ |
| `esa-exploration-science-cofunded-phd` | HTTP 200 → https://explorationscience.esa.int/research-opportunities/call-for-co-funded-phd-research-proposals-for-esa-exploration-science/ |
| `mila-supervision-requests` | HTTP 200 → https://mila.quebec/en/prospective-students-and-postdocs/research-programs/request-supervisor |
| `hessian-ai-research` | HTTP 200 → https://www.hessian.ai/research/ |
| `imperial-chem-eng-phd-scholarships` | HTTP 200 → https://www.imperial.ac.uk/chemical-engineering/courses/postgraduate/phd/scholarships/ |
| `nef-cdt-southwest-nuclear` | HTTP 200 → https://southwestnuclearhub.ac.uk/cdt-nuclear-energy-futures/ |
| `cambridge-ieef-phd` | HTTP 200 → https://ieef.cam.ac.uk/new-phd-scholarships-available/ |
| `uclouvain-iris-financer-doctorat` | HTTP 200 → https://uclouvain.be/fr/instituts-recherche/iris/financer-son-doctorat |
| `polyu-hkpfs-portal` | HTTP 200 → https://www.polyu.edu.hk/gs/prospective-students/hkpfs/ |
| `kaust-faster-join` | HTTP 200 → https://kaustforms.formstack.com/forms/join_faster |
| `osu-comparative-studies-graduate-funding` | HTTP 200 → https://comparativestudies.osu.edu/graduate/prospective-graduate-students/graduate-funding |
| `gatech-me-funding-ga-gta` | HTTP 200 → https://me.gatech.edu/index.php/financial-aid |
| `gatech-eas-graduate-financial-assistance` | HTTP 200 → https://eas.gatech.edu/graduate-student-financial-assistance |
| `colorado-mechanical-phd-funding` | HTTP 200 → https://www.colorado.edu/mechanical/academics/ms-programs/funding-and-fellowships |
| `uci-socsci-funding-within` | HTTP 200 → https://www.gradstudies.socsci.uci.edu/funding/funding_within_uci.php |
| `queens-psych-funding` | HTTP 200 → https://www.queensu.ca/psychology/graduate-program/prospective-students/funding-awards-and-financial-support |
| `dal-psych-financial-information` | HTTP 200 → https://www.dal.ca/faculty/science/psychology_neuroscience/programs/graduate-programs/financial-information.html |
| `mcgill-spgh-funding-policy` | HTTP 200 → https://www.mcgill.ca/spgh/about-us/governance/graduate-student-funding-policy |
| `mqv-imprs-qst-doctoral-fellowships` | HTTP 200 → https://www.munich-quantum-valley.de/education/doctoral-fellowships |
| `chalmers-ees-graduate-school` | HTTP 200 → https://www.chalmers.se/en/research/doctoral-studies/graduate-schools/energy-environment-and-systems/ |
| `kth-energy-phd-studies` | HTTP 200 → https://www.energy.kth.se/education/doctoral-studies/doctoral-studies-in-energy-technology-1.942695 |
| `univ-paris-cite-eiffel-doctorat-2027` | HTTP 200 → https://u-paris.fr/bourse-dexcellence-eiffel-2027/ |
| `erasmus-mc-phd-vacancies` | HTTP 200 → https://www.eur.nl/en/erasmusmc/graduate-school/phd-tracks/obtaining-phd-position/phd-vacancies |
| `ijs-young-researchers-fellowships` | HTTP 200 → https://www.ijs.si/ijsw/Young%20researchers%2C%20fellowships |
| `semmelweis-sh-social-science` | HTTP 200 → https://apply.stipendiumhungaricum.hu/courses/course/4126-phd-semmelweis-university-doctoral-school-social-science-sociological-sciences |
| `renyi-doctoral-calls` | HTTP 200 → https://www.renyi.hu/en/news/renyi-institute-announces-calls-doctoral-and-visiting-researcher-applications |
| `unicamp-pppd-imecc-2026` | HTTP 200 → https://prpg.unicamp.br/wp-content/uploads/sites/10/2026/03/Edital-PPPD-IMECC-2026.pdf |
| `tobb-etu-full-scholarship` | HTTP 200 → https://www.etu.edu.tr/en/uluslararasi/sayfa/tuition-fees-and-scholarship-opportunities-2 |
| `ozyegin-gsb-phd-scholarship` | HTTP 200 → https://library.ozyegin.edu.tr/en/phd-business/scholarship-opportunities-2026-2027 |
| `bocconi-phd-econ-fin-fellowships` | HTTP 200 → https://www.unibocconi.it/en/programs/phd/admission-phd-programs/financial-conditions |
| `sciences-po-econ-doctoral-contract` | HTTP 200 → https://www.sciencespo.fr/ecole-recherche/en/academics/phd/doctorate-economics/ |
| `ip-paris-econ-phd-track` | HTTP 200 → https://www.ip-paris.fr/education/phd-track/phd-track-economie |
| `cuhk-econ-phd-camp-2026` | HTTP 200 → https://www.econ.cuhk.edu.hk/en/news-and-events/event/cuhk-economics-phd-recruitment-camp-2026/ |
| `frbsf-sargent-dissertation-fellowship` | HTTP 200 → https://www.frbsf.org/work-with-us/careers/thomas-j-sargent-dissertation-fellowship/ |
| `harvard-hou-family-taiwan-fellowship` | HTTP 200 → https://fairbank.fas.harvard.edu/affiliation-2/hou-family-fellows-in-taiwan-studies/ |
