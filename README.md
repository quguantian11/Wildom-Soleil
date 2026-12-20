<img src="./Wildom-Soleil.svg" width="92" height="92" alt="Wildom Soleil · 问光日轮" />

# Wildom Soleil · 问光 · 东方智慧 AI 陪伴

## 问光开源宣言 · Wildom Soleil Open Source Manifesto

> **让东方智慧跨越语言与文化，成为每个人都能拥有的温暖陪伴。**
>
> **Making Eastern wisdom accessible to everyone, everywhere.**

当一个人说“我只想有人听我说”，问光就该放下准备好的建议，听他把话说完。我们希望，来自不同文化、说着不同语言的人，都能在这里感到自己的话被认真听见。

When someone says, “I just want to be heard,” Wildom Soleil should set its advice aside and listen. We want people to feel heard in their own language, wherever they call home.

- **智慧共享 · Share wisdom** — 认真核对出处，尊重不同传统和信仰。Verify sources and respect different traditions and beliefs.
- **技术开放 · Build in the open** — 公开代码和测试，让每个人都能指出问题、参与改进。Share code and tests so anyone can question a decision or improve it.
- **慈悲为本 · Listen with compassion** — 尊重当事人对自己经历的理解，给建议前先听听对方想要什么。Let people describe their own experience and ask what they need before offering advice.
- **长期主义 · Earn trust over time** — 每次更新都守护隐私与尊严，坦诚说明 AI 的能力边界。Protect privacy and dignity with every change. Be honest about what AI can and cannot do.

**开源是问光从一个人推动的产品，走向全球共同建设的第一步。**

What began with one person is now an invitation to build Wildom Soleil together.

[参与共建 / Contribute](CONTRIBUTING.md) · [提出想法 / Open an issue](../../issues/new) · [离线测试 / Tests](TESTS.md)

## 问光 · About Wildom Soleil

**有烦恼可以说。想安静一会儿，可以读一句。**

An open-source AI companion rooted in Eastern wisdom. Talk through a difficult moment or pause with a short reflection. Chinese interface · Local alpha 3.3.0-alpha.1 · [MIT](LICENSE)

## 从一句话开始 · Start here

下载 [Wildom Soleil 离线体验页](WISDOM-offline.html)，用浏览器打开。无需注册、联网或密钥。试着输入“我总是迁就家人”，接着说“我只想有人听我说”，再试“那我该怎么办？”。

Download [Wildom Soleil offline](WISDOM-offline.html) and open it locally. The offline preview uses scripted Chinese examples. No account or API key is required.

- **心语对话**  在用户想说话时倾听，在对方主动寻求办法时给一个小选择。用户纠正我们时，以对方的新解释为准。
- **安心偈语**  从团队创作的短句中随机读一句。没有占卜、吉凶预测或经典原文背书。

## 一起做什么 · Help us improve

不写代码也可以参与。欢迎用中文或英文，在 [Issues](../../issues) 里分享一个具体的改进建议。

You can contribute without writing code. Choose a starting point and share a suggestion in Chinese or English.

| 参与者 | 可以从这里开始 | A first contribution |
| --- | --- | --- |
| 程序员 · Developers | 为“用户只想倾诉时停止给建议”补一项离线测试。 | Add a test for a user who asks to be heard without advice. |
| 设计师 · Designers | 在小屏手机上试着写一段话，检查键盘是否挡住发送按钮。 | Check whether the mobile keyboard covers the Send button. |
| 翻译者 · Translators | 用你的母语写一句“今天，心里还好吗？”，说说它听起来像谁在问。 | Translate the opening greeting into your language. Who does it sound like? |
| 佛学研究者 · Buddhist studies researchers | 选一条安心短句，指出可能引起误解的概念，并给出可核对的书目与页码。 | Flag a concept that could be misunderstood and cite an edition and page. |
| 心理学专业人士 · Psychology professionals | 用虚构对话指出一句过度解读的回应，建议更尊重当事人的说法。 | Use a fictional exchange to flag an assumption and suggest a more respectful reply. |

请只使用虚构案例，不要公开真实对话、个人信息、整本书稿或密钥。Use fictional examples only. Keep real conversations, personal data, full manuscripts and credentials private.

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

感谢 [East Scholars](https://www.eastscholars.com) 对问光 Wildom Soleil 的大力支持！

We warmly thank [East Scholars](https://www.eastscholars.com) for their generous support of Wildom Soleil.
