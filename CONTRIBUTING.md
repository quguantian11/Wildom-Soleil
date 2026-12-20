# 欢迎参与问光 · Contributing to Wildom Soleil

欢迎用中文或英文交流。不会编程也能参与。Help us make replies more attentive, less prescriptive, and easier to read.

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
