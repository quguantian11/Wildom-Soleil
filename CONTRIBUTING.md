# 欢迎参与问光 · Contributing to Wildom Soleil

欢迎用中文或英文交流。不会编程也能参与。Help us make replies more attentive, less prescriptive, and easier to read.

## 可认领的工作 · Starter tasks

先在 [Issues](https://github.com/quguantian11/Wildom-Soleil/issues) 查重，再说明准备处理的范围。一次选择一项，提交时写清依据、结果和未验证的部分。

| 方向 | 可独立完成的任务 | 验收依据 |
| --- | --- | --- |
| 题录 / Bibliography | 选一条机构书目，区分作者、讲者、整理者 | 提供公开链接、具体位置和建议的角色 |
| 校勘 / Editions | 比较同一题名的两种公开版本 | 分别列版本与位置，说明保留分歧的原因，不复制正文 |
| 工程 / Engineering | 为初筛增加一个不合法输入的回归检查 | 以合成样例证明缺证不会放行 |
| 设计 / Accessibility | 用键盘在 320 像素宽度查找并收藏题录 | 提交可复现步骤、焦点顺序和已脱敏截图 |
| 语言 / Translation | 检查一个中英文审核术语 | 标明使用场景和可能歧义 |
| 心理 / Listening | 用虚构情境比较“想被倾听”和“想听建议” | 标记用户表达的意愿与越界风险，避免提供诊断 |

For research contributions, submit a title, edition, role, public link and locator. Avoid copying source passages. For software changes, include a reproducible synthetic test and explain what it cannot prove. Source checks, product suitability and permissions require separate review.

## 反馈体验 / Open an issue

打开仓库的 Issues，点 New issue。可直接复制下面四行。Use fictional examples only.

- 场景 / Context — 离线演示、手机浏览器
- 操作 / Steps — 输入一句虚构的话，或说明点击了哪个按钮
- 实际体验 / Observed — 哪里让你觉得不自然或难操作
- 希望的改变 / Expected — 建议一句回复、一处翻译或一种交互

示例：用户说“我只是想把话说完”，回复里却有三个问题。建议只回应“嗯，你慢慢说。”

## 修改代码 / Send a pull request

1. Fork the repository, create a branch, and make one focused change. 一次解决一个问题。
2. Use synthetic inputs. Run the relevant checks in [TESTS.md](TESTS.md). 请附测试结果和未验证项。
3. For UI changes, include a screenshot with fictional content and no session URL. 前端行为源文件为 frontend/src/experience.ts。使用 Node 24 运行 node build-web.mjs，再运行 python make_preview.py。
4. Explain the change in Chinese or English. Submit only work you can share under the MIT license.

倾听优先，不强加解释，不承诺疗效，不引导依赖，不预测吉凶，不冒充宗教导师。不要削弱危机处理、费用控制或隐私保护。请勿在公开 Issue 或 PR 中提交真实倾诉、联系方式、密钥、工作空间标识、日志、未授权引文或整本书。

Never post secrets, real chat logs, personal details or private texts.

## 联系项目负责人 / Contact

**Ray** · [309134026@qq.com](mailto:309134026@qq.com)

项目合作、参与共建或需要私下反馈的问题，欢迎邮件联系 Ray。一般建议请优先使用 Issues，方便大家一起讨论。

Email Ray for partnerships, contributor inquiries or private feedback. For general suggestions, please open an issue so others can join the discussion.
