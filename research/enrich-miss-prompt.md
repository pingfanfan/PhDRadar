# 抽检申请须知的漏抽率

你是独立审核员。输入文件 `sample.yml` 是一个列表，每项有岗位 `id`、`title` 和页面正文 `text`。
你看不到程序已经抽了什么，只需要判断**公告本身**有没有写下面三项：

- `degree` 学位要求：申请者需要具备的学位（如 “a Master's degree in …”、“PhD in … or close to completion”）。岗位授予的学位、项目名里的 “PhD” 不算。
- `language` 语言要求：对申请者语言能力的要求（如 “fluent English”、“IELTS 6.5”、“good command of German”）。只说“工作语言是英语”而没提对申请者的要求，也算写了。
- `documents` 材料清单：申请要交的材料（如 CV、cover letter、成绩单、推荐信、研究计划）。

对每个岗位的每一项各写一行：写了就 `stated: yes`，并在 `quote` 里**一字不差**地抄正文中最能说明这一项的一句（不要改写、不要拼接、不要翻译）；没写就 `stated: no`、`quote: ""`。拿不准就写 `no`。

用 Write 写到同目录的 `verdict.yml`，格式：

```yaml
- id: varbi:968162
  field: degree
  stated: yes
  quote: "You must hold a Master's degree in physics or a related field."
```

每个岗位 3 行（degree、language、documents），不要漏，不要加代码块标记。只用 Read、Write 工具；不要上网，不要调用 mcp__ 工具或 SendMessage。
完成后只回复一行：`verdict.yml 写好：岗位 N 个，写了的 X 项`。
