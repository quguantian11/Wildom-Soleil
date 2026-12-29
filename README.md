<p align="center"><img src="Wildom-Soleil-banner.svg" width="100%" alt="问光 Wildom Soleil · 紫金日轮与群山" /></p>

<p align="center"><strong>让东方智慧跨越语言与文化，成为每个人都能拥有的温暖陪伴。</strong><br/>
Making Eastern wisdom accessible to everyone, everywhere.</p>

<p align="center"><a href="#我们怎样查证一句话">方法</a> · <a href="#目前的进展">进展</a> · <a href="#接下来做什么">下一步</a> · <a href="#邀请你一起建设问光">共建</a> · <a href="#联系我们">联系</a> · <a href="#english">EN</a></p>

## 我们是谁

**问光 Wildom Soleil** 是一个把东方智慧、现代心理学与人工智能结合起来的开源研发项目。 我们从自己学佛时遇到的困惑出发，想让普通人更容易查清一句话的来历，也希望人在遇到难处时，能有一个说完心里话的地方。

我们以利他为初心，秉持利美精神，尊重不同传统和不同读法。问光提供学习与日常倾听，不能替代专业诊疗或紧急援助。

**我们正在寻找文献校勘者、学术编辑和心理学专业人士。** [查看共建任务](CONTRIBUTING.md)

项目联系人 **Ray** · [309134026@qq.com](mailto:309134026@qq.com)

[下载离线体验页](https://github.com/quguantian11/Wildom-Soleil/raw/refs/heads/main/WISDOM-offline.html) · [公开题录](docs/catalog.md) · [版本](CHANGELOG.md) · [MIT](LICENSE)

## 我们在做什么

如果有人问“这句话真是他讲的吗”，问光要能帮他查回原书。如果他说“我只想有人听我说”，问光要能停下建议，尊重他的意愿。为此，我们把工作分成三个相互配合的部分。

| 项目 | 要解决的问题 | 现在可以体验 |
| --- | --- | --- |
| **Corpus** 智慧语料库 | 一句话出自哪部书、哪一版、哪一页？ | [查作者、讲者、分册与刊载出处](docs/catalog.md) |
| **Studio** 审核工具 | 署名有误、上下文不全或许可不明时，怎样及时发现？ | [运行元数据初筛示例](corpus/README.md)，完整工作台仍在内部验证 |
| **Soleil** 用户应用 | 怎样让查证和倾听都更方便？ | 搜索并收藏题录，体验中文对话。离线版使用预写示例，本机版可另行接入模型 |

## 我们怎样查证一句话

**先分清谁在说，再判断能否引用。** 例如，慈诚罗珠堪布《心如宝藏——达摩四论释义》里既有原论，也有讲解。引用论句，要回到所引论书。介绍堪布的理解，要标明讲解所在的分册与位置。

再看[《汉藏佛教视域中的观音崇拜和修持（上）》](https://www.thepaper.cn/newsDetail_forward_19328962)。沈卫荣老师主讲，侯浩然整理。讲授日期和刊载日期也不同。我们在来源说明中分别记录两种署名和两个日期，方便读者核对。

| 四层来源 | 要核对什么 | 首批待审 |
| --- | --- | ---: |
| 佛教原典 | 经名、经号、译者、卷页和异本 | 10 条 |
| 祖师论著 | 原论、注疏、引文之间的关系 | 15 条 |
| 当代智慧 | 讲者、分册或时间位置，区分引用和讲解 | 72 条 |
| 学术研究 | 研究者、讲者、整理者、原刊和论证语境 | 3 条 |

四层按**材料在文献中承担的角色**划分。汉文、藏文、梵文等语种与所属传统一并记录。遇到不同读法，保留各自的证据。现代心理学文献与对话评测另行管理。

我们按[三审三校](docs/review.md)设计审核流程。机器先找缺项、可能重复的段落和用途冲突。人工依次审版本、审语义与归属、审用途，再逐字初校、交叉复校、核对最终展示。证据或许可不足就暂缓。机器不能签发引文，也不能替原文补字。

## 目前的进展

### 资料从哪里来

**2026 年 12 月 29 日 · [Corpus v0.2.0](https://github.com/quguantian11/Wildom-Soleil/releases/tag/corpus-v0.2.0) · Soleil 3.3.0-alpha.2**

团队保存的 10 个研究资料包共含 3,454 个文件，包括分册、转录和影像等，同一部作品可能对应多个文件。其中，中文目录整理了 **17 份底稿、2,242,386 个汉字、18 个主题**，建立 **4,215 条**可回查原段的定位记录。

| 中文目录中的资料 | 底稿 | 定位记录 |
| --- | ---: | ---: |
| 《慧灯之光》一至十二册，第十一、十二册合本 | 11 份 | 2,908 条 |
| 《心如宝藏——达摩四论释义》上、下册 | 2 份 | 607 条 |
| 《前世今生论》 | 1 份 | 229 条 |
| 《正见：佛陀的证悟》 | 1 份 | 52 条 |
| 《人间是剧场》 | 1 份 | 278 条 |
| 《八万四千问》问答整理稿，出版底本待核 | 1 份 | 141 条 |
| **合计** | **17 份** | **4,215 条** |

- **查证进度**　已做 19 组文献对读、50 处注疏定位。首批 100 条候选仍待复核，获准公开引用 0 条，用于训练 0 条。各项统计有交叉，不能累加。
- **公开范围**　[12 条公开题录](docs/catalog.md)包括慈诚罗珠堪布的分册信息、沈卫荣老师的公开讲座，以及宗萨钦哲仁波切、索达吉堪布的出版与机构页面。题录用于查找出处。列名不代表本人参与或推荐问光。
- **暂未开放**　书稿全文、录音、逐条内部索引、个人对话、评测答案和模型权重均未随代码发布。安心偈语待核，旧随机引文接口返回 HTTP 404。详见[统计依据](docs/verification.json)。

## 接下来做什么

1. **优先补学术研究和原典。** 首批候选中学术研究只有 3 条。先找可回查的原刊、异本与页码，逐项核实许可。四层各积累至少 100 条可用于产品的独立内容，是后续目标。
2. **让一条内容走完审核。** 从题录回到出处，记录分歧和独立复核意见。只有通过核验的内容才进入选读，并提供纠错和撤回途径。
3. **验证真实对话与手机体验。** 用虚构场景测试只想倾诉、主动求助和纠正误解等情况。中国方案先验证千问，国际方案评估 OpenAI 等候选模型，两条路线共用一套来源与陪伴标准，目前尚未完成双线部署。

## 邀请你一起建设问光

**开源是问光从一个人推动的产品，走向全球共同建设的第一步。**

不必会写代码。一次核对、一条纠错、一次耐心的试用，都可以成为第一份贡献。

| 我们正在寻找 | 第一件可以交给我们的成果 |
| --- | --- |
| 佛学研究者、古籍校勘者 | 给出一条原论和注疏各自的版本、卷页或行号，指出哪里容易混淆 |
| 学者、图书馆员、出版与版权伙伴 | 推荐一篇有稳定原刊链接的研究文章，标清署名和可查询的使用条件 |
| 心理学与心理咨询专业人士 | 用一段虚构对话，标出哪一句过度解读了当事人，并说明更合适的回应 |
| 程序员、数据工程师 | 用一条合成测试验证缺少出处或许可时，程序能否拦住这条记录 |
| 设计师、无障碍测试者 | 在手机上查一次书目，记录哪里难读、难点或被键盘遮挡 |
| 汉、藏、梵、英语等语言工作者 | 对照一个术语的两种译法，附各自语境和可查版本 |
| 读者与体验者 | 告诉我们你搜了什么、卡在哪一步、原本希望看到什么 |

[选一项任务](CONTRIBUTING.md)　[纠正题录](https://github.com/quguantian11/Wildom-Soleil/issues/new?template=source.md)　[反馈体验](https://github.com/quguantian11/Wildom-Soleil/issues/new?template=experience.md)

## 联系我们

**项目联系人 Ray**　[309134026@qq.com](mailto:309134026@qq.com)

项目合作、学术复核、出版授权或希望私下交流，请直接发邮件。写明你愿意参与的方向和一件具体能做的事即可。公开建议可用中文或英文提交到 [GitHub Issues](https://github.com/quguantian11/Wildom-Soleil/issues)。请勿上传未授权原文、真实倾诉、个人资料或密钥。

感谢 [East Scholars](https://www.eastscholars.com) 对问光 Wildom Soleil 的大力支持！

---

## 两分钟上手

1. 保存[离线体验页](https://github.com/quguantian11/Wildom-Soleil/raw/refs/heads/main/WISDOM-offline.html)，用浏览器打开，无需账号或密钥。在「来源目录」搜“慈诚罗珠”，再依次搜“沈卫荣”和“侯浩然”，观察同一篇讲座的两种署名。可以复制题录或临时收藏，刷新后清空。
2. 在「心语对话」用虚构情境输入“我总是迁就家人”，再说“我只想有人听我说”。离线回复是预写示例，不能用作引文。
3. 试用审核工具时，在[源码包](https://github.com/quguantian11/Wildom-Soleil/raw/refs/heads/main/WISDOM-Community.zip)解压后的项目根目录运行 `python -m corpus.preflight corpus/example.json`。示例故意缺少展示许可，预期返回 `hold` 和退出码 1。[查看检查结果说明](corpus/README.md)。

<details>
<summary><strong>本机开发、模型调用与测试</strong></summary>

在独立环境用 Python 3.11–3.13 运行。离线体验单文件无需安装依赖。

```sh
python -m pip install -r local-requirements.txt
python local_web.py
```

按回车进入离线模式。临时地址只供本人使用，按 Ctrl+C 关闭。请勿将本机服务直接开放到公网。开发构建和验收步骤见 [TESTS.md](TESTS.md)。

可选的千问模式使用自己的北京百炼业务空间，在本机设置 `WISDOM_WORKSPACE_ID`。先确认成本、限额与数据处理条件，选择 `CHAT6` 后仅在终端隐藏提示中输入专用密钥。当前消息与最近至多三轮对话可能传给供应商。请用虚构内容，调用可能收费。本机限制无法替代供应商费用上限。

问光供日常陪伴与学习，不能替代专业诊疗和紧急服务。

</details>

<details>
<summary><strong>问光开源宣言 · Wildom Soleil Open Source Manifesto</strong></summary>

当一个人说“我只想有人听我说”，问光就该放下准备好的建议，听他把话说完。我们希望，来自不同文化、说着不同语言的人，都能在这里感到自己的话被认真听见。

When someone says, “I just want to be heard,” Wildom Soleil should set its advice aside and listen. We want people to feel heard in their own language, wherever they call home.

- **智慧共享 · Share wisdom** — 认真核对出处，尊重不同传统和信仰。Verify sources and respect different traditions and beliefs.
- **技术开放 · Build in the open** — 公开代码和测试，让每个人都能指出问题、参与改进。Share code and tests so anyone can question a decision or improve it.
- **慈悲为本 · Listen with compassion** — 尊重当事人对自己经历的理解，给建议前先听听对方想要什么。Let people describe their own experience and ask what they need before offering advice.
- **长期主义 · Earn trust over time** — 每次更新都守护隐私与尊严，坦诚说明 AI 的能力边界。Protect privacy and dignity with every change. Be honest about what AI can and cannot do.

What began with one person is now an invitation to build Wildom Soleil together.

</details>

## English

**Wildom Soleil** is an open-source project at the intersection of Eastern wisdom, psychology and AI. We want readers to be able to trace a passage back to its source, and people who need to talk to feel heard. Our companion is for everyday support and learning. It cannot provide clinical or emergency care.

**How we work.** Corpus tracks editions and locations. Studio helps reviewers separate canonical texts, treatises, contemporary teachings and academic research. A checker flags gaps. People review attribution, context and permissions before publication. Soleil brings reading and listening into one app. Our [offline demo](https://github.com/quguantian11/Wildom-Soleil/raw/refs/heads/main/WISDOM-offline.html) uses scripted Chinese conversations.

**Progress and priorities.** Our 17 internal Chinese source files contain 2,242,386 Han characters. We have indexed 4,215 passages and shared [12 bibliographic records](docs/catalog.md). All 100 pilot candidates still await review. No quotation is cleared for public display. We are seeking more primary sources and published research, testing the review process and evaluating how live responses respect a listener's wishes.

**Join us.** Scholars and librarians can check a reference. Psychology professionals can critique a fictional reply. Translators can compare two terms. Developers, designers and readers can report a reproducible problem. [Choose a task](CONTRIBUTING.md) or [open an issue](https://github.com/quguantian11/Wildom-Soleil/issues/new/choose). For partnerships or permissions, contact **Ray** at [309134026@qq.com](mailto:309134026@qq.com).

We warmly thank [East Scholars](https://www.eastscholars.com) for supporting Wildom Soleil.
