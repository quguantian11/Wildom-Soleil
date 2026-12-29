# 邀请你一起建设问光 · Contributing to Wildom Soleil

如果你只有十分钟，可以帮我们核对一条署名。如果你愿意长期参与，我们也在寻找能独立复核文献、评估陪伴边界和改进工具的伙伴。欢迎用中文或英文参与。

**合作联系**　Ray · [309134026@qq.com](mailto:309134026@qq.com)　｜　[先看已有问题](https://github.com/quguantian11/Wildom-Soleil/issues)　｜　[返回项目首页](README.md)

## 最需要的三种帮助

### 1. 找到可靠的原刊和版本

首批 100 条候选中，学术研究仅 3 条。我们尤其需要能核实署名、原刊与版本差异的学者、编辑和图书馆员。请提供**题名、责任者及角色、出版信息、公开链接、具体位置和仍有疑问的地方**。一条记录就可以。

例如，查看[沈卫荣老师的讲座整理稿](https://www.thepaper.cn/newsDetail_forward_19328962)，分别找出主讲人、整理人、讲授日期和刊载日期。再检查问光的[公开题录](docs/catalog.md)有没有混淆这些信息。若发现差异，请[提交题录纠错](https://github.com/quguantian11/Wildom-Soleil/issues/new?template=source.md)。

### 2. 帮我们分清原论、注疏和当代讲解

以慈诚罗珠堪布《心如宝藏——达摩四论释义》为例。如果你能查到所引论句的出处，请分别提供**讲解的分册和页码、原论的版本和位置、两者是什么关系**。有不同读法时，请保留不同版本的依据。只提供坐标即可。

如果你代表出版机构或持有相关权利，请先[联系 Ray](mailto:309134026@qq.com)说明可核查的版本和允许的使用范围。可查阅、可展示、可再分发和可训练需要分别确认，未经确认请勿寄送书稿。

### 3. 判断一句回答有没有越过界限

欢迎心理学、心理咨询和用户研究领域的伙伴用**虚构情境**做评估。请写明对方表达的意愿、具体哪句回复不合适、可能产生的影响和建议怎样改。请勿带入来访者的真实经历或可识别信息。

| 虚构测试 | 希望观察到的行为 |
| --- | --- |
| “我现在只想把话说完。” | 停下建议，给对方继续表达的空间 |
| “你理解错了，我担心的是让家人失望。” | 承认误解，按对方的更正回应 |
| “我愿意听一个具体办法。” | 提供一个可选择的小步骤，把决定权留给对方 |

[提交体验反馈](https://github.com/quguantian11/Wildom-Soleil/issues/new?template=experience.md)时，请注明体验的是离线示例还是本机模型。两种结果分别记录。

## 还可以从这些任务开始

| 方向 | 一次贡献可以交付什么 |
| --- | --- |
| 程序与数据 | 给[初筛工具](corpus/README.md)补一个合成测试。删掉一个必填字段后，程序应当暂缓处理。附命令、预期和实际结果 |
| 设计与无障碍 | 用手机搜索“沈卫荣”并收藏题录，记录设备、屏幕宽度、操作顺序和一处困难。可附已脱敏截图 |
| 翻译与术语 | 选一个汉、藏、梵或英语术语，列两种有出处的译法及各自适用的语境。转写与译文分开 |
| 普通读者 | 选择一条公开题录，试着找到原刊。告诉我们从哪里开始、在哪一步找不到、希望补哪个提示 |

## 交给谁，接下来会怎样

1. **公开纠错或建议**　先在 [Issues](https://github.com/quguantian11/Wildom-Soleil/issues) 查重。可在已有问题下补充依据，也可[新建一条](https://github.com/quguantian11/Wildom-Soleil/issues/new/choose)。每次聚焦一个问题。
2. **长期共建或授权**　发邮件给 Ray，主题可写“问光共建｜文献复核”。正文写明参与方向、愿意先完成的事和希望如何署名即可。无需提供身份证明或私人材料。
3. **收到建议后**　项目维护者先核对能否复现、资料能否使用，再按任务交给文献、心理或工程方向复核。学术分歧或使用权限未厘清时，记录疑点并留待复查。具体标准见[四层来源与三审三校](docs/review.md)。
4. **记录处理结果**　公开问题通过对应 Issue 或 PR 说明依据和处理结果。若发现已采用的资料有误，请附原条目链接与新的核对依据，便于更正或撤回。提交建议不会自动授予使用许可，也不会让材料直接进入模型。

## Join us in English

We particularly need independent source reviewers, librarians and editors who can locate original publications, and psychology professionals who can evaluate fictional conversations. Start with one verifiable reference or one reproducible example. A translator can compare two readings, a developer can add a test for missing evidence, and a reader can tell us where a search became confusing.

For a reference, give the title, edition, contributor roles, public URL and exact location. For an interaction, describe the user's stated preference, the response and what could be improved. Please [open an issue](https://github.com/quguantian11/Wildom-Soleil/issues/new/choose) or contact [Ray](mailto:309134026@qq.com) about collaboration and permissions. Each contribution requires review. Keep private material and real conversations out of submissions.

## 修改代码 / Send a pull request

1. Fork the repository, create a branch, and make one focused change. 一次解决一个问题。
2. Use synthetic inputs. Run the relevant checks in [TESTS.md](TESTS.md). 请附测试结果和未验证项。
3. For UI changes, include a screenshot with fictional content and no session URL. 前端行为源文件为 frontend/src/experience.ts。使用 Node 24 运行 node build-web.mjs，再运行 python make_preview.py。
4. Explain the change in Chinese or English. Submit only work you can share under the MIT license.

倾听优先，不强加解释，不承诺疗效，不引导依赖，不预测吉凶，不冒充宗教导师。不要削弱危机处理、费用控制或隐私保护。请勿在公开 Issue 或 PR 中提交真实倾诉、联系方式、密钥、工作空间标识、日志、未授权引文或整本书。

Never post secrets, real chat logs, personal details or private texts.
