# 版本记录 · Changelog

## Wildom Corpus 0.2.0 · Soleil 3.3.0-alpha.2 · 2026-12-29

- 公开 12 条来源题录、分层方法、汇总快照与独立运行的元数据初筛示例。增加署名角色查找和临时收藏。
- 从现行目录撤回 101 条来源记录，相关旧审核结论失效。现行中文目录为 4,215 条。独立待审的 100 条候选另计。旧快照不能用于回填。
- 取消对话测试场景与内部文献编号的关联，清除随机短句、异常备用句及旧界面的抽取逻辑。历史提交未改写。
- **接口变更**　`GET /api/quotes/random` 返回 HTTP 404 和 `{"detail":"no_approved_quotes"}`。调用端请展示题录或待核提示，不得补写内容。
- 同步 React、轻量网页、独立 HTML 与源码包。修复本机环境日轮资源被拦截和移动端清空对话时按钮移位。
- 本次变更不授予原文访问权，未进行训练或发布内部模型，也未开放个人资料。

The public release adds a bibliographic browser, a metadata checker and aggregate counts. It retires unsupported quotations and private cross-references. Clients must handle HTTP 404 from the legacy quotation endpoint without inventing a replacement. Older commits are historical snapshots. Do not import their content into the current catalogue.
