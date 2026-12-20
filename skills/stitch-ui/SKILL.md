---
name: stitch-ui
description: >-
  Use when a product screen is designed in Google Stitch and the agent must
  implement or update it from the exported code.html: copy the HTML structure
  and Tailwind class names as-is, compile Tailwind at build time as a local
  devDependency, and check the rendered page in a browser against the export.
  Also when the agent should pull the screen through Stitch MCP and save
  code.html locally, or the user says Stitch, code.html, Google Stitch,
  谷歌 Stitch, 按 Stitch 稿做界面, 画面走样, 像素还原, 不要把 Tailwind 手写成 CSS,
  自动导出, 自动下载, DESIGN_V2, download_file, 接入 Stitch MCP.
---
# 把 Stitch 稿原样搬进界面

> **强制门禁**（本 skill 受 `project-essentials` 的 MANDATORY.md 约束）
> 1. 开始前确认档位（原型 / 曳光弹 / 长期）和条件：[D] 存真实用户数据，[P] 别人能访问。档位不明先问；问不了按曳光弹。
> 2. 本 skill 的关口：G1（说这屏已经按稿做好之前）。截图证据写进 `vibe-coding-loop` 的 G1 表，不另编一套 MUST 编号。
> 3. 任一 MUST 是 FAIL 就停下，报告「未满足：M-xx」和补法，不说「完成」。豁免只认用户原话，记进 `docs/WAIVERS.md`；红线 R-1 到 R-3 不可豁免。
> 4. 没装 `project-essentials` 时，按项目 `AGENTS.md` 的「强制项」执行；两者都没有，先建立 MUST 清单再继续。

## 门口

步骤和交卷证据留在本文件。怎么用这五条，见 [`docs/five-checks.md`](../../docs/five-checks.md)。右列是要做的事。

### 借口本

| 机器人爱说 | 必须这样回 |
| --- | --- |
| 手写一套 CSS 仿一下 | 类名和层级原样搬。构建期编译 Tailwind。 |
| 旧标签贴一层皮，测试才能过 | 保留 name、aria-label、按钮可见文案。层级按稿。测试跟着这些钩子改。 |
| 单测绿了，画面就对了 | 1440×900 和 390×844 各留一张图，按第 5 步对照稿。 |
| 各页自己写按钮 | 稿里第二次出现的块抽成组件，类名仍用稿上的那串。 |
| 原生移动/桌面 App 直接套 WebView 加载 `code.html` 省事 | 原生 App 禁止运行时用 WebView 或请求外网 CDN/字体；以 `DESIGN.md` 和 `preview.png` 为视觉合同，翻译为原生主题色板与共享组件。 |

### 警报清单

看见就停，并做右边的事。前三条是红线，全文在 MANDATORY.md。

| 看见 | 停，然后 |
| --- | --- |
| 密钥在仓库或日志里 | 先移出，按泄露处理。这是红线 R-1。 |
| 没有备份，却要对真实用户数据删除、覆盖或改结构 | 只做可逆的部分。这是红线 R-2。 |
| 没有真实命令输出，却要写 PASS 或「做完了」 | 没有证据就写 FAIL。这是红线 R-3。 |
| 页面要加载 `cdn.tailwindcss.com` 或字体 CDN | 改成本地构建期编译和本地字体或系统字体。运行时零外网。 |
| 还没读过这份 `code.html` 就开始写样式 | 先读稿。没有本地文件就问路径，或按第 0 步用 Stitch MCP 拉。 |
| 把 `generate_screen_from_text` 返回的 UUID 当成已经在画布上 | 先确认画布节点。对不上就按第 0 步换路径，不编一份 HTML。 |

有 Google Stitch 的 `code.html`，要把画面做进项目，或已做的画面相对稿走样时，使用本 skill。稿可以是网页导出的，也可以是 Stitch MCP 拉到本机的。产品有界面、架构还在定的时候，来源决定写在 `architecture-from-idea`；本 skill 从本地那份 `code.html` 开始搬。

**使用地图。** 维护步骤只在 [`NAVIGATION.md`](../../NAVIGATION.md)，这里不重复。

本地没有 `code.html`、Stitch MCP 也拉不到时，停下问，不凭记忆仿。用户明确说这屏不用 Stitch 时，按他的原话做，不把本技能的步骤套上去。视觉方向和排版原则是出稿之前的事。没有 Tailwind 的原生 App 走下面的翻译分支，不套 WebView。

配套 skill：
- 还没选档、还没定 UI 与 core 分开：先用 `architecture-from-idea`。本步不装依赖、不改页面。
- 项目文档里还没有「改画面先打开本 skill」这一行：用 `agent-constraint-docs` 在路由表加一行。步骤不要抄进 `AGENTS.md`。
- 每个画面的实现、测试和合入：`vibe-coding-loop`，一屏一个任务。

不要在本 skill 里写死 Tailwind 的版本号、某条图标库的 API，或某个项目的导出目录。

## 第 0 步：拿到本地 code.html

两条路拿到的是同一份原始 HTML。读完再写代码。目录没给、又拉不下来，就停下问。不凭记忆仿，也不到别的盘上猜。密钥只留在本机 MCP 配置里，不写进仓库、日志或提示词。

### 方案一：网页导出

在 [Google Stitch](https://stitch.google.com/) 里新建项目、做出画面，由人把每个画面导出到本机文件夹。助手只读人给出的路径。每个画面一份 `code.html`。

### 方案二：Stitch MCP 拉到本机

Cursor、Codex、Claude Code、Grok Build、Antigravity、Gemini CLI 接的是同一台远程服务。各客户端的配置在同目录 [`mcp-setup.zh-CN.md`](mcp-setup.zh-CN.md)，英文在 [`mcp-setup.md`](mcp-setup.md)。官方说明：[Stitch via MCP](https://stitch.withgoogle.com/docs/mcp/setup/)。远端地址是 `https://stitch.googleapis.com/mcp`，请求头是 `X-Goog-Api-Key`。

当前会话里还没有这些工具时，先按那份配置接上，新开对话再拉。接上之后可以在对话里设计，并把原始 HTML 和预览图写到本机。这一步不重写各客户端的配置块。

先看当前会话里实际有哪些工具，再选下面一条。官方把两套接口分开写在 [generate-design](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-design/skills/generate-design/SKILL.md)：

- **MCP v2**（有 `canvas_list`、`file_get`、`conversation_send_message`）：用 `conversation_send_message` 生成或修改。然后 `canvas_list` 找出画布上的 SCREEN 节点和 `sourceUri`，用 `file_get` 取出 HTML，写成 `code.html`。超时不要重试同一次生成；改查 `conversation_list` 或再列一次画布。
- **MCP v1**（有 `download_file`、`generate_screen_from_text`、`edit_screens`）：`download_file` 的 `name` 用画面的 `htmlCode.name`，形如 `projects/{projectId}/files/{fileId}`。返回里的 `html` 是原文。有 `screenshot.name` 时再拉预览图，字段是 base64 的 `image`。

不要用 curl 或网页抓取去下 `downloadUrl`。那条地址要凭证，拿回来的是包一层的 JSON，不是原始 HTML。

2026-12-06 在 Antigravity 上对一个 `DESIGN_V2` 画布项目的实测：

- 已经挂在画布上、编号以 `node_` 开头的稿，`download_file` 能拉回完整原始 HTML。
- 同一个 `DESIGN_V2` 项目里，`generate_screen_from_text` 返回的是普通 UUID 句柄。服务端没有把它挂成画布节点，`download_file` 找不到这些新句柄。
- 想免手动导出：新建一个标准项目再生成，或对已有的 `node_` 节点用 `edit_screens` 改，完成后再 `download_file`。走官方 v2 时，生成后先用 `canvas_list` 确认节点在画布上，再 `file_get`。

旧的 v1 项目在 `/mcp/v2` 上被 `canvas_*` 或 `file_*` 拒绝时，按官方说明打开 `https://stitch.withgoogle.com/projects/<projectId>` 升级成画布项目，或另建一个画布项目。这次升级步骤没有在本库里再测一遍。

落盘目录由这一轮约定，不写死某个盘符。每个画面一个目录，里面是 `code.html`，有预览图就放在旁边。把精确路径交给接下来写界面的助手。

做完判据：要搬的每个画面都有一份读过的本地 `code.html` 路径。网页导出的和 MCP 拉下来的，从第 1 步起相同。

## 第 1 步：记下这份稿的三样合同

从每份 `code.html` 记下：

1. HTML 层级（谁包着谁）。
2. 每个节点的 `class` 字符串。
3. 文件里的 `tailwind.config`（颜色、间距、字阶、圆角，以及稿里用到的自定义名字）。

这三样是画面合同。稿里的假文案、假数字不是。业务规则仍在 core，不从稿里长出来。

做完判据：能指出配置块在稿的哪一段，以及至少一个自定义 token 的原名。

## 第 2 步：构建期编译，运行时不请求外网

项目还没有 Tailwind 时：

1. 先写一条短 ADR（背景 / 选项 / 决定 / 后果 / 状态）。背景是稿用工具类，运行时不能请求外网。选项是手写 CSS、运行时 CDN 脚本、本地构建期编译。决定是本地构建期编译：`tailwindcss` 只进 devDependencies。Tailwind CSS 本体是 MIT，仍按项目依赖规则核对许可证、体积和锁文件（`project-essentials` 的依赖一节）。后果是构建多一个开发依赖，产物是静态 CSS。
2. 项目文档若写了「不加任何依赖」，和这条决定冲突：停下来问。用户不同意安装，结论写「未搬」，不交一套手写的近似 CSS。
3. 用项目已有的构建工具接入。是 Vite 就用它的 Tailwind 插件。不是 Vite 就用该构建工具的官方接法。没有前端构建时停下来问，不改用 CDN 脚本。
4. 把稿里的 `tailwind.config` 原样放进项目配置，token 名字不改。配置若写在 CSS 里（Tailwind 4 的常见写法），用官方方式指向这份配置，或把同一批 token 写进主题。不在这里指定主版本号。
5. 扫描范围覆盖搬进去的视图文件。类名写成完整字符串，不在运行时拼接。

构建之后抽查两样东西仍在生成的 CSS 里：一个带方括号的任意值类，一个自定义 token 类。缺了就先改扫描范围或配置接法，不改稿上的类名。

页面源码和构建产物里不出现 `cdn.tailwindcss.com`。稿里的字体若是外网样式表，换成项目已有的本地字体或系统字体栈，不在运行时请求字体 CDN。

做完判据：ADR 路径（新加依赖时）、安装用的锁文件命令和退出码、抽查的两个类名出现在产物里的位置。

## 第 3 步：原样搬一屏

一个画面一个任务。把稿的层级和 `class` 搬进视图组件。框架要 `className` 时只改属性名，不改类名字符串。

只做三件替换：

1. 假文案和假数字换成真实的 state、props 和事件。界面只经 seam 调用 core。
2. `<span class="material-symbols-outlined">…</span>` 换成项目已有的离线图标。还没有就用内联 SVG。不加载 Material Symbols 的字体样式表。
3. 保留测试已经抓住的 `name`、`aria-label` 和按钮可见文案。层级按稿变深时，改测试去抓这些钩子。不把稿压扁去迁就旧选择器。

这一轮没点名的页面不动。

做完判据：列出搬了哪些视图文件；每个文件能对上它的 `code.html`。

## 第 4 步：第二次出现再抽组件

同一份稿里，侧栏、卡片、分段按钮、徽章、按钮这类块第二次出现时，抽成组件再给第二屏用。组件上的类名仍是稿上的那串。第一屏可以先按稿写在页面里。

没抽之前，后一屏不用另一套原始 `<button>` / `<span>` 另起一种样子。

做完判据：重复块要么还只出现一次，要么已经共用一个组件，且类名与稿一致。

## 第 5 步：睁眼核对

jsdom 和单元测试不算排版。改过的画面，用本机真实浏览器或无头浏览器，在 **1440×900** 和 **390×844** 各留一张图。对照物是同一份 `code.html`，用第 2 步的本地 CSS 打开，不是 CDN 预览。

下面四件，画面里有的才查，没有的写「稿上无此项」：

1. 主列向下滚大约 800px。稿上侧栏是 fixed 或 sticky 时，侧栏还在原位。
2. 登录一类的居中卡片仍是一块。输入和主按钮在卡片内满宽。
3. 状态卡片没有被横向挤出或裁切。
4. 勾选、分段按钮、选中态的类名与稿一致，并且截图里看得到。

图放进该任务已有的证据位置（`docs/evidence/` 或 PR）。写上路径和视口。没有图，结论是「结构已搬，画面未核实」，不说还原了，也不编一个百分比。

做完判据：两档视口都有图，或写明被什么挡住（没有浏览器、服务起不来）。被挡住时 G1 这一项是 FAIL，不写成 PASS。

## 第 6 步：稿更新了

用户换了新的 `code.html`：对层级和 class 做差异，只重做变了的画面的第 3 步和第 5 步。不另写一套 CSS 去追。

做完判据：差异列表，加上新的两档截图路径。

## 原生 App 翻译分支（Android Compose / SwiftUI 等无 Tailwind 场景）

网页仍走第 0–6 步，`code.html` 仍是那条路的合同。没有 Tailwind 的原生界面走这一节。两条路并列。这一节不编译 Tailwind，也不改网页那条路的类名。

1. **以 `DESIGN.md` 为唯一色板与字号来源。** 译成原生主题 Token，再做成可复用组件：顶栏、分组卡、底部抽屉、步进器、状态徽章。同目录的 `preview.png` 只用来对照层次。运行时零外网、零 WebView，不加载 `code.html`，也不请求 CDN 或字体。
2. **一个状态色写成三层。** 浅底、深字、一个符号一起出现。不要只靠颜色区分，色名仍用稿上的原名。
3. **过滤设计稿噪点。** 只取布局、层级和色板。不把预览图里的占位照片、示例品名、假版本号或多余图标照搬进产品。假文案换成真实 state。
4. **补齐弹窗与边角屏。** 除了主屏，确认抽屉、设置抽屉、错误态和空态一并纳入视觉合同。确认和设置用表单抽屉，不另起一套稿上没有的样式。
5. **真机可读性与触控底线。** 会随字号变高的容器用 `minHeight`，不用固定死高度。触控热区至少 44dp/pt，视觉可以更小，热区用透明区域补足，两者解开。中文强调用 Bold（700）；SemiBold（600）在中文上几乎看不出加粗。
6. **底部只留一次系统插入区。** 底部抽屉显式处理系统导航条的插入区。脚手架已经垫过的，内层不要再加一段固定留白，避免底部双留白。
7. **组件名单写进决定记录。** 写明这一轮哪些屏共用顶栏、分组卡、底部抽屉、步进器和状态徽章。

做完判据：主题 Token 能对上 `DESIGN.md` 里的色名和字阶；运行时没有 WebView、没有外网字体；确认、设置、错误、空态有落点，或写明稿上无此项。

真机上还会再碰到的系统栏、滚动和键盘，见 [Android、Compose 与国产 ROM](https://github.com/wisdom-km/vibe-coding-knowledge-base/blob/main/tools/android-compose-rom.md)。按大约 100 条和真机物理尺寸设计，见 [按 100 条规模与真机物理现实设计](https://github.com/wisdom-km/vibe-coding-knowledge-base/blob/main/lessons/11-按100条规模与真机物理现实设计.md)。

## 交付前自检

- [ ] 每个要搬的画面都有读过的 `code.html` 路径
- [ ] 新加 Tailwind 时有 ADR；许可证按项目规则核对过；锁文件已更新
- [ ] 产物里抽查过一个任意值类和一个自定义 token 类
- [ ] 源码和产物没有 `cdn.tailwindcss.com`，也没有字体 CDN
- [ ] 只替换了数据、离线图标、测试钩子；类名字符串没改写
- [ ] 两档截图在证据里，或明确写了未核实 / 被阻断
- [ ] 这一轮若是原生 App：没有 WebView、没有运行时外网；Token 对得上 `DESIGN.md`
- [ ] 门口五行警报没有被踩；红线没有写成豁免
- [ ] 若这一步实际用了本 skill：本项目 `SKILL_MAP.md` 有状态、证据和下一步理由。只打开文件不算用过
