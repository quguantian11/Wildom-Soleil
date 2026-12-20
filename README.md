# 问光 WISDOM · 东方智慧 AI 陪伴

**有烦恼可以说。想安静一会儿，可以读一句。**

An open-source AI companion rooted in Eastern wisdom. Talk through a difficult moment or pause with a short reflection. Chinese interface · Local alpha 3.3.0-alpha.1 · [MIT](LICENSE)

[参与共建 / Contribute](CONTRIBUTING.md) · [讨论与反馈 / Issues](../../issues) · [离线测试 / Tests](TESTS.md)

## 从一句话开始 · Start here

下载 [WISDOM-offline.html](WISDOM-offline.html)，用浏览器打开。无需注册、联网或密钥。试着输入“我总是迁就家人”，接着说“我只想有人听我说”，再试“那我该怎么办？”。

Download **WISDOM-offline.html** and open it locally. The offline preview uses scripted Chinese examples. No account or API key is required.

- **心语对话**  在用户想说话时倾听，在对方主动寻求办法时给一个小选择。用户纠正我们时，以对方的新解释为准。
- **安心偈语**  从团队创作的短句中随机读一句。没有占卜、吉凶预测或经典原文背书。

## 一起做什么 · Help us improve

| 方向 | 第一次参与可以做的事 |
| --- | --- |
| 中文对话 · Dialogue | 写一组虚构对话，标出回答中哪一句在替用户下结论。 |
| 英文表达 · Translation | 选一句中文界面文案，提供自然的英文表达并解释语气。 |
| 移动体验 · Accessibility | 用小屏幕或键盘操作两个入口，记录被遮挡或无法操作的控件。 |
| 工程 · Engineering | 复现一个问题，补一项离线测试，提交小范围修改。 |

First-time contributors are welcome. Open an issue with fictional examples or submit a focused pull request. Please keep real conversations, personal data, books and credentials out of public reports.

## 在本机运行 · Local development

在源码根目录运行以下命令。建议使用 Python 3.11–3.13 的独立虚拟环境。启动后按回车进入离线模式，Ctrl+C 退出。

```sh
python -m pip install -r local-requirements.txt
python local_web.py
```

Press Enter for offline mode. The server listens on loopback only. Keep the temporary URL private. On Windows, START-WEB.bat can install local dependencies.

当前版本开源团队开发的对话策略、意图识别、安全规则、前后端、原创短句与离线评测。真实回复由外部模型 API 生成。第三方模型权重、书稿和私有审阅库不在项目中。

Optional live mode uses a third-party Qwen API. Configure your own Beijing workspace ID through WISDOM_WORKSPACE_ID before starting. Select CHAT6 only after checking provider costs and data policies. Enter the key only in the local hidden prompt. The current message and up to three prior turns may be sent to the provider. Charges may apply. Local limits cannot enforce a provider spending cap.

真实模式会向北京百炼发送当条消息和最近至多三轮对话，可能产生费用。请使用自己的业务空间、专用密钥与虚构测试内容。请勿公开部署本机测试服务。

问光只提供日常陪伴，无法替代专业支持或紧急服务。This experimental project does not provide medical care or emergency support.

## 项目联系 / Contact

欢迎交流项目合作与社区共建。For partnerships and community inquiries, contact **Ray** at [309134026@qq.com](mailto:309134026@qq.com).

## 致谢 / Acknowledgments

感谢 [East Scholars](https://www.eastscholars.com) 对问光 WISDOM 的大力支持！

We warmly thank [East Scholars](https://www.eastscholars.com) for their generous support of WISDOM.
