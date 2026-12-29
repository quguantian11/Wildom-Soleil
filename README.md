<img src="Wildom-Soleil.svg" width="78" alt="问光 Wildom Soleil" />

# 问光 Wildom Soleil

**Wildom Corpus v0.2.0** · **Soleil 3.3.0-alpha.2** · [MIT](LICENSE) · [English](#english)

问光希望让普通人读懂东方智慧，也能在想说心里话时得到尊重。查一句话，得知道谁说的、在哪一版、前后文是什么。听一个人说话，也要留心他此刻想得到怎样的回应。

[打开共建指南](CONTRIBUTING.md) · [查看来源目录](docs/catalog.md) · [查阅审核方法](docs/review.md) · [查看版本变化](CHANGELOG.md)

## 两分钟试用

下载 [离线体验页](https://github.com/quguantian11/Wildom-Soleil/raw/refs/heads/main/WISDOM-offline.html)，保存到电脑后用浏览器打开。无需账户、联网或密钥。

1. 在「来源目录」搜“慈诚罗珠”，查看《心如宝藏》的分册信息。再搜“侯浩然”，看一篇讲座如何分别标注主讲人与整理者。可以复制题录或在本页收藏，刷新后清空。
2. 在「心语对话」用虚构情境试试“我总是迁就家人”，接着说“我只想有人听我说”。离线回复来自程序内的对话示例。它们与文献分开保存，无法用于引用。
3. 想试审核工具，可运行 `python -m corpus.preflight corpus/example.json`。示例故意缺少展示许可，程序应返回 `hold` 和退出码 1。[看懂检查结果](corpus/README.md)。

## 我们正在建设什么

| 模块 | 解决的问题 | 当前公开范围 |
| --- | --- | --- |
| Corpus 语料库 | 怎样回到作者、版本和具体位置 | [12 条公开题录](docs/catalog.md)、汇总数据与分层方法 |
| Studio 审核工具 | 怎样发现错署、缺证和用途冲突 | [元数据初筛工具](corpus/README.md)、审核标准与合成测试。完整工作台尚未公开 |
| Soleil 用户应用 | 怎样把查证和日常陪伴放到手边 | 离线示例、来源目录和可选的本机对话服务 |

三者独立版本管理。公开项目不包含内部书稿、录音、个人对话、评测答案或训练权重。安心偈语正在核校，当前没有获准公开展示的引文。旧的随机引文接口返回 HTTP 404。

## 2026 年 12 月 29 日发展快照

| 统计对象 | 规模 | 含义 |
| --- | ---: | --- |
| 独立保存的研究素材 | 10 包，3,454 个文件 | 含分册、电子转录、影像等，同一作品可能有多份文件 |
| 中文目录 | 17 份底稿，2,242,386 汉字 | 18 个主题，4,215 个唯一编号，覆盖 2,234,833 汉字 |
| 文献定位 | 19 组对读，50 处注疏定位 | 有定位证据，学术判断另审 |
| 首批待审内容 | 100 条 | 本批正式放行 0 条，用于训练 0 条 |
| 本仓库 | 12 条题录 | 可按人物和题名查找，无引文正文 |

以上统计存在交叉，不能相加。4,215 个行段与登记信息相符，仅表明位置可核对。发布前还要查版本、归属、语境、权限与具体用途。详见[汇总数据](docs/verification.json)与[统计说明](docs/review.md)。

## 一起参与

欢迎研究者提供异本坐标，工程师改进校验，设计师测试窄屏与无障碍，翻译者校对术语，心理专业人士用虚构情境评估陪伴边界。[选择一件可独立完成的事](CONTRIBUTING.md)或[提交问题](https://github.com/quguantian11/Wildom-Soleil/issues/new/choose)。

## 本机开发

在独立环境用 Python 3.11–3.13 运行。离线体验单文件无需安装依赖。

```sh
python -m pip install -r local-requirements.txt
python local_web.py
```

按回车进入离线模式。临时地址只供本人使用，按 Ctrl+C 关闭。请勿将本机服务直接开放到公网。开发构建和验收步骤见 [TESTS.md](TESTS.md)。

可选的千问模式使用自己的北京百炼业务空间，在本机设置 `WISDOM_WORKSPACE_ID`。先确认成本、限额与数据处理条件，选择 `CHAT6` 后仅在终端隐藏提示中输入专用密钥。当条消息与最近至多三轮对话可能传给供应商。请用虚构内容，调用可能收费。本机限制无法替代供应商费用上限。

问光供日常陪伴与学习，不能替代专业诊疗和紧急服务。

## English

Wildom Soleil pairs everyday listening with source-aware reading. **Corpus v0.2.0** publishes an aggregate research snapshot, a twelve-record bibliography and a small offline checker. **Studio** is the review workflow. Its private workbench is outside this release. **Soleil 3.3.0-alpha.2** includes a Chinese demo and a local app.

Open [WISDOM-offline.html](WISDOM-offline.html) locally and try the bibliography or a scripted conversation. No key or connection is needed. No quotation has been cleared for this release. The 4,215 internal index entries are location records. The first 100 candidates remain under review. The repository contains no private manuscripts, recordings, model weights or reference answers.

For local development, run the two commands above and press Enter for offline mode. Keep the session URL private. Optional live mode can send a message and up to three preceding turns to a third party and may incur charges. Use fictional examples only. The app cannot provide medical or emergency care.

[Review method](docs/review.md) · [Checker](corpus/README.md) · [Testing](TESTS.md) · [Contribute](CONTRIBUTING.md)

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

## 项目联系 / Contact

欢迎交流项目合作与社区共建。For partnerships and community inquiries, contact **Ray** at [309134026@qq.com](mailto:309134026@qq.com).

## 致谢 / Acknowledgments

感谢 [East Scholars](https://www.eastscholars.com) 对问光 Wildom Soleil 的大力支持！

We warmly thank [East Scholars](https://www.eastscholars.com) for their generous support of Wildom Soleil.
