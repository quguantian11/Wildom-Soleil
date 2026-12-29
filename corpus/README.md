# Wildom Corpus v0.2.1 · 元数据初筛

这是可独立运行的公开简版。Python 3.11 以上，使用标准库，在仓库根目录执行。程序没有网络访问、内容生成、入库、放行或模型调用功能。

```sh
python -m corpus.preflight corpus/example.json
python -m unittest test_corpus
```

示例是纯合成的流程元数据。它只有内部参考许可，却请求展示，审核项未齐，也没有签认字段。预期返回 `outside_scope`、`pending_checks` 和 `missing_review`。这正是应当阻止的情况。

| 退出码 | 输出 | 意义 |
| ---: | --- | --- |
| 0 | human_review | 所有行的格式检查通过，等待人工核实 |
| 1 | hold | 至少一行需补证。按行号检查原因 |
| 2 | 错误信息 | 输入不可读、重复键、超出限制或 JSON 格式错误 |

## 输入约定

文件是 UTF-8 JSON 数组，1 至 10,000 行记录，最多 2,000,000 字节。使用合成数据，真实审核资料不要提交到公开仓库。字段见 [example.json](example.json)。

- `id` 在批内唯一。重复编号的所有行一起拦下。只用 ASCII 字母、数字、点、短横线和下划线，首字符为字母或数字。
- `kind` 仅接收 `source_metadata`。不得附正文、用户消息、权利文件或额外字段。程序不会判断提交者的类别声明是否真实。
- `layer` 取 `canon`、`treatise`、`commentary`、`research` 之一。用 `edition`、`locator`、`role`、`witness` 登记版本、位置、责任角色与所据文本编号。
- `request` 是本次用途，必须出现在 `permitted` 列表中。八类用途为 `internal` 内部参考、`quotation` 引文、`display` 展示、`search` 检索、`inference` 模型调用、`training` 训练、`redistribution` 再分发、`commercial` 商用。互不推定。
- `checks` 必须包含权限、溯源、文本忠实、释义关系、编辑、陪伴适用性和用途七项，详见[审核方法](../docs/review.md)。仅接受严格的布尔值 true 作为已填通过标识。缺证与不适用等复杂状态留给人工核查。
- `review` 包含审核人代号、日期（YYYY-MM-DD）、证据编号和核准记录编号。程序只能检查字段及日历日期，无法验证签名、人员身份或权利真伪。

输出按输入行号对应，不回显提交的文字。即使所有字段合格，`released` 也始终为 false。禁止将退出码 0 当作发布许可。

## English

Run the commands above from the repository root. This public reference checker validates an array of metadata records without sending or storing them. The synthetic example intentionally exits 1. Exit 0 only means the batch is ready for human review. Exit 2 means the file could not be processed. Duplicate IDs, undeclared fields, missing evidence and mismatched permissions are held. The seven checks and review references are self-declared. The tool cannot authenticate them or grant permission. Never submit real conversations, full texts, credentials or private evidence.
