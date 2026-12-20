# 脱敏工程快照验收

在隔离 Linux 环境运行以下命令。供应商调用数 0。网页 20 项、接口 6 项、工程 8 项、压力 100 轮、场景 6 项，基础回归和 9 项模拟通过。tests 下三个函数直接运行通过，未运行 pytest 命令。Node 使用模拟 DOM，含场景、拒绝匹配、上下文、页面事件及 1200 次抽句。未验证真机浏览器、Windows、React 生产构建、Docker、模型回复与线上部署。

```sh
python qwen_check.py
python test_web.py
python test_gate.py
python regression.py
python verify.py
python tools/test_local.py
python tools/stress.py
python test_scenes.py
node test_ui.mjs
python make_preview.py
node test_preview.mjs
```
