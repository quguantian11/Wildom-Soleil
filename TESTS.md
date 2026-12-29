# 如何复验 · Reproducing the checks

请在隔离环境使用 Python 3.11–3.13 和 Node 24，以下命令从仓库根目录运行。安装依赖需要网络。检查使用合成数据和模拟服务，不需要真实业务空间或密钥。

## 仅查 Corpus · Standard library only

```sh
python -m unittest test_corpus
python -m corpus.preflight corpus/example.json
```

第二条命令故意返回 1，显示三项待核原因。请勿把检查通过解释为获得引用或发布许可。

## 应用与离线构建 · Application and standalone build

```sh
python -m pip install -r requirements.txt
node build-web.mjs
python make_preview.py
python -m pytest -q
python regression.py
python verify.py
python tools/test_local.py
python tools/stress.py
python qwen_check.py
node test_ui.mjs
node test_preview.mjs
```

`frontend/src/experience.ts` 和 `docs/catalog.json` 是轻量网页的输入。修改后按上面顺序生成 `web/app.js` 和 `WISDOM-offline.html`。确认独立页面在断网时仍可查书目，旧引文接口没有返回正文。

## React 与浏览器 · Production build and browser

```sh
cd frontend
npm ci
npm run build
cd ..
python -m pip install playwright
python -m playwright install chromium
python browser_check.py
```

也可将 `CHROME_BIN` 指向已安装的 Chromium。应用测试使用本机回环端口，覆盖 1400、390、320 像素浏览器宽度，检查输入法合成事件、查找与收藏、清空对话、前文和安全提示。浏览器模拟无法代替手机真机、真实模型或专业审阅。

## 下载包 · Source archive

保留历史文件名 `WISDOM-Community.zip`，供原下载链接使用。在 Git 工作区先审查并暂存允许公开的源文件，再运行 `python tools/package_source.py`，检查输出后暂存新压缩包。用 `python tools/package_source.py --check` 逐件核对。打包只读取 Git 暂存内容，排除下载包自身。不要把私人资料添加到 Git。

Test runs call no live provider. The standalone HTML contains only local scripts, styles and images. The public checker uses a deliberately incomplete fixture. Browser tests exercise the local app, not real users, professional review or provider quality.
