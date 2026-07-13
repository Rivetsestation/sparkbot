<div align="center">

<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest">
  <img src="assets/banner.svg" width="100%" alt="SparkBot，一款免费的实时执行桌面助手，在 the room、the room、the room、the room 和 the room 的真实牌桌上打牌：胜率曲线在 40 个真实session中从 −6.0 一路升到 +4.1 bb/100">
</a>

<h1>SparkBot — 免费的在线扑克桌面助手，支持 Windows、macOS 和 Linux</h1>

<p>
SparkBot 是一款免费开源的桌面助手，替你在最大的几个扑克平台的真实牌桌上打牌。<br>
用四个滑块调好它的风格，指向一张牌桌，它就会自己打：每一手牌、每一条街、每一个决策——全自动。
</p>

<p>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest"><img src="https://img.shields.io/github/v/release/Rivetsestation/sparkbot-poker-auto-bot?style=flat-square&labelColor=13150f&color=d7f24a&label=release" alt="SparkBot 最新版本"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/stargazers"><img src="https://img.shields.io/github/stars/Rivetsestation/sparkbot-poker-auto-bot?style=flat-square&labelColor=13150f&color=3a3f31" alt="SparkBot GitHub 星标数"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-3a3f31?style=flat-square&labelColor=13150f" alt="MIT 许可证"></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-3a3f31?style=flat-square&labelColor=13150f" alt="支持 Windows、macOS 和 Linux">
<img src="https://img.shields.io/badge/rooms-room%20support-d7f24a?style=flat-square&labelColor=13150f" alt="SparkBot 打牌的扑克平台">
<a href="https://github.com/DISCORD_INVITE"><img src="https://img.shields.io/badge/chat-Discord-3a3f31?style=flat-square&labelColor=13150f" alt="SparkBot 社区聊天"></a>
</p>

<p>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-Windows-d7f24a?style=for-the-badge&labelColor=13150f&logo=windows&logoColor=eff1e7" alt="下载 Windows 版 SparkBot 实时执行桌面助手" height="38"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-macOS-d7f24a?style=for-the-badge&labelColor=13150f&logo=apple&logoColor=eff1e7" alt="下载 macOS 版 SparkBot 实时执行桌面助手" height="38"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-Linux-d7f24a?style=for-the-badge&labelColor=13150f&logo=linux&logoColor=eff1e7" alt="下载 Linux 版 SparkBot 实时执行桌面助手" height="38"></a>
</p>

<p>
<a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <b>简体中文</b> · <a href="README.th.md">ไทย</a>
</p>

<img src="assets/gifs/sparkbot-win-rate-by-session.gif" width="92%" alt="SparkBot 真实牌局演示：机器人 Granite 的胜率一个 session 接一个 session 从 −6.0 升到 +4.1 bb/100，四个风格滑块随之移动，被它击败的平台依次亮起">

</div>

> <b>操作者日志。</b>这一页的写法和软件的用法一样：一个问题、一台机器、一次完整记录的运行、一张结果表、它遇到的对手、方法和局限。下面所有数字都来自截图中的示例运行：机器人"Granite"，第 12 次运行，种子 4127，在 the room、the room 和 the room 的 NL10 牌桌。你自己运行得到的数字会不一样。

<a id="at-a-glance"></a>
## 速览

| | |
|---|---|
| **它是什么** | 一个在线扑克桌面助手：你用四个滑块设定它的风格，它替你在 the room、the room、the room、the room 和 the room 的真实无限注德州扑克牌桌上打牌 |
| **平台** | the room、the room、the room、the room 和 the room——同时最多 6 张牌桌，NL2 到 NL100 |
| **价格与许可** | 免费开源，MIT 许可证。无需账号，无广告，无付费版 |
| **操作系统** | Windows 10 / 11（x64）、macOS 12+（Apple Silicon 和 Intel）、Linux x64（AppImage 和 .deb） |
| **游戏** | 无限注德州扑克（no-limit Texas Hold'em），六人桌（6-max）和单挑（heads-up），真实的牌桌和真实的筹码 |
| **主要功能** | 四滑块机器人编辑器 · 在真实牌桌上实时执行 · 以 bb/100 计的胜率曲线 · 独立完成的牌局 session · 从每种玩家类型身上赢到的筹码 · 每个决策的逐手日志 |
| **可替代** | 付费桌面助手和半自动助手——如果你想要一个免费、开源、可以自己调、能从头读到尾的机器人 |
| **版本** | 1.0.0 |

<a id="contents"></a>
## 目录

1. [问题](#the-question)
2. [安装：下载与安装](#setup)
3. [步骤：三步上手](#procedure)
4. [操作者日志：第 12 次运行，"Granite"](#operator-log)
5. [结果：session 数据表](#results)
6. [它遇到的五种玩家类型](#player-types)
7. [方法：调参是怎么进行的](#method)
8. [看它打牌](#watching)
9. [局限与使用守则](#limits)
10. [图版：全部六个界面](#plates)
11. [与其他工具对比](#compared)
12. [大家用它做什么](#use-cases)
13. [常见问题](#faq)
14. [下一步](#roadmap) · [技术栈](#built-with) · [参与贡献](#contributing) · [许可与免责声明](#licence) · [理性游戏](#responsible-play)

<a id="the-question"></a>
## 1. 问题

一个只用四个简单滑块描述的桌面助手，能不能在最大平台的真实牌桌上磨出利润？你能不能逐手看到这一切发生？

SparkBot 的机器人就是这四个数字，仅此而已。软件用文字而不是百分比来展示它们。

| 滑块 | 决定什么 | 最左端 | 最右端 | Granite，第 1 个 → 第 40 个 session |
|---|---|---|---|---|
| **玩多少手牌** | 用哪些起手牌入池 | 几乎不玩 | 每手都玩 | 约一半 → 约四分之一 |
| **多常加注** | 是下注、加注，还是只跟注 | 从不 | 一有机会就加 | 有时 → 经常 |
| **多常诈唬** | 没牌时会不会下注 | 从不 | 一直诈唬 | 经常 → 很少 |
| **多容易弃牌** | 别人朝它下注时它会不会放弃 | 从不弃牌 | 遇注即弃 | 容易 → 不容易 |

软件会把前三个滑块概括成一句话。示例运行的第 1 个 session 是<i>"约一半的牌都玩，时不时加注，经常诈唬。"</i>第 40 个 session 则是<i>"玩的牌少，加注凶，很少诈唬。"</i>第二句话不是谁写的，是机器人自己在牌桌上找出来的。

<a id="setup"></a>
## 2. 安装：下载与安装

一个桌面应用。你在软件内登录自己的平台账号——平台看到的是来自你机器的一次正常会话。

| 系统 | 下载 | 说明 |
|---|---|---|
| **Windows 10 / 11**（x64） | [SparkBot-Setup-1.0.0-x64.exe](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) · [便携版 .zip](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | 安装包，或可在任意文件夹运行的便携版 zip |
| **macOS 12+**（Apple Silicon 和 Intel） | [SparkBot-1.0.0-universal.dmg](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | 拖到"应用程序"文件夹 |
| **Linux**（x64） | [SparkBot-1.0.0-x86_64.AppImage](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) · [sparkbot_1.0.0_amd64.deb](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | 对 AppImage 执行 `chmod +x`，或运行 `sudo apt install ./sparkbot_1.0.0_amd64.deb` |

校验值见[发布页](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest)中的 `SHA256SUMS.txt`。

<b>系统要求：</b>64 位处理器（核心越多，能同时驱动的牌桌越多）、4 GB 内存、200 MB 可用磁盘空间。不需要显卡，也没有任何东西在云端运行。

<a id="procedure"></a>
## 3. 步骤：三步上手

1. <b>调参。</b>打开 *Editor*（编辑器），选一个预设（Rock、Maniac、Calling station、TAG、Shark），或者直接拖动四个滑块。看看顶部那句话，那就是用大白话描述的你的机器人。
2. <b>连接。</b>打开 *Settings*（设置），登录你的 the room、the room、the room、the room 或 the room 账号，选好级别和牌桌数量。
3. <b>让它打。</b>按下 *Play*。SparkBot 加入牌桌、坐下、开打：每一手牌、每一条街、每一个决策都会记录在案。

<a id="operator-log"></a>
## 4. 操作者日志：第 12 次运行，"Granite"

<img src="assets/screenshots/sparkbot-live-win-rate-chart.png" width="100%" alt="SparkBot 的 Evolve 界面：左侧是带四个风格滑块的机器人 Granite v12，胜率 +4.1 bb/100，右侧是到第 40 个 session（共 60 个）的逐 session 胜率曲线">

<p align="center"><sub>图 1. 第 12 次运行第 40 个 session 时的 Evolve 界面。左：机器人。右：逐 session 胜率。下：它正在击败的平台（▲）和仍然输钱的那个（▽）。</sub></p>

```text
RUN 12   bot: Granite   seed: 4127   NL10, 6 tables
rooms:  room A and B, the room (1), the room (1)
plan:   60 sessions x 250,000 hands, buy-in 100 bb

ses 01   −6.0 bb/100   Start. Plays about half its hands, bluffs a lot, folds easily. Loses everywhere.
ses 08   −4.6          First ▲. Now takes chips at the room.
ses 13   −3.4          ▲ the room. Bluffing has started to fall (55 → 48).
ses 17   −0.5          Biggest single step of the run: +1.6 in one session. ▲ the room.
ses 19   +0.1          First winning session.
ses 28   +2.8          ▲ the room. Down to about 1 hand in 4.
ses 34   +3.9          Plateau. Six sessions between +3.7 and +3.9.
ses 40   +4.1          Best so far: "Plays few hands, raises hard, rarely bluffs."
                       ▽ the room regs still ahead. 20 sessions to go. 10,000,000 hands played.
```

<b>观察。</b>这次运行并没有让机器人变得更聪明，而是让它不再做三件亏钱的事：玩太多手牌、对从不弃牌的对手诈唬、面对一直下注的对手轻易弃牌。

<a id="results"></a>
## 5. 结果：session 数据表

滑块位置从 0（最左端）到 100（最右端）。胜率单位为每 100 手赢得的大盲数。

| Session | 胜率 | 玩牌 | 加注 | 诈唬 | 弃牌 | 从哪里赢筹码 |
|---:|---:|---:|---:|---:|---:|---|
| 1 | −6.0 | 47 | 36 | 55 | 71 | 无 |
| 5 | −5.3 | 45 | 41 | 53 | 66 | 无 |
| 10 | −3.6 | 41 | 47 | 50 | 59 | the room |
| 15 | −1.7 | 38 | 53 | 43 | 53 | the room、the room |
| 19 | **+0.1** | 33 | 58 | 35 | 48 | the room、the room、the room |
| 20 | +0.4 | 33 | 59 | 33 | 47 | the room、the room、the room |
| 25 | +1.8 | 29 | 63 | 28 | 43 | the room、the room、the room |
| 30 | +3.6 | 25 | 68 | 19 | 39 | the room、the room、the room、the room |
| 35 | +3.8 | 24 | 68 | 18 | 38 | the room、the room、the room、the room |
| 40 | **+4.1** | 24 | 69 | 17 | 38 | the room、the room、the room、the room |

这 +4.1 是怎么来的，逐个玩家类型拆开看（*Match* 界面）。五行加起来就是总胜率。

| 玩家类型 | Granite v12 从它身上赢 | 原因 |
|---|---:|---|
| Calling station | +2.3 bb/100 | 总给 Granite 的大牌买单 |
| Maniac | +1.6 bb/100 | 对着不会弃牌的牌诈唬 |
| Rock | +0.5 bb/100 | 放弃小底池，大底池又赢得少 |
| TAG | +0.2 bb/100 | 几乎打平：风格相同，牌也相同 |
| Shark | −0.5 bb/100 | 在诈唬上压制一个很少诈唬的机器人 |
| **合计** | **+4.1 bb/100** | |

<img src="assets/screenshots/sparkbot-results-by-player-type.png" width="100%" alt="SparkBot 的 Match 界面：Granite v12 从五种玩家类型中的四种身上赢到筹码，每种玩家一根条，从 Calling station 的 +2.3 到 Shark 的 −0.5 bb/100">

<p align="center"><sub>图 2. Match 界面：每种玩家类型一根条，在所有真实牌桌上汇总衡量。</sub></p>

<a id="player-types"></a>
## 6. 它遇到的五种玩家类型

牌桌上到处都是常客（regulars）。SparkBot 把他们分成五种类型，每一种都只是同样四个滑块的一组设定。

| 类型 | 玩牌 · 加注 · 诈唬 · 弃牌 | 三个词概括 | 怎么打 | Granite 怎么赢他们 |
|---|---|---|---|---|
| **Rock**（石头/紧弱型） | 12 · 22 · 4 · 78 | 紧。耐心。好读。 | 等大牌，其余全弃 | 拿下小底池。他们终于下注时，就相信他们 |
| **Maniac**（疯子） | 82 · 90 · 74 · 12 | 松。凶。无所畏惧。 | 几乎每手都加注，经常诈唬 | 少弃牌。让他们朝你的好牌下注 |
| **Calling station**（跟注站） | 68 · 10 · 6 · 6 | 好奇。黏人。被动。 | 几乎每注都跟，就想看你的牌 | 永远别诈唬他们。好牌就下注，而且下大一点 |
| **TAG**（紧凶型） | 22 · 66 · 24 · 46 | 挑剔。直接。稳健。 | 紧凶（tight-aggressive）：玩的牌少，打得凶 | 这里没有便宜可占。没牌就别挡他们的路 |
| **Shark**（鲨鱼/高手） | 30 · 62 · 38 · 44 | 平衡。狡猾。耐心。 | 强牌和诈唬混着打 | 最难对付的那个。Granite v12 目前还没赢下他们 |

<img src="assets/screenshots/sparkbot-player-type-profiles.png" width="100%" alt="SparkBot 的 Bots 界面：六张卡片，分别是 Granite v12 和五种玩家类型 Rock、Maniac、Calling station、TAG、Shark，每张都有风格描述和四条小滑块">

<p align="center"><sub>图 3. Bots（机器人）界面。先是你的机器人，然后是常客们。</sub></p>

<a id="method"></a>
## 7. 方法：调参是怎么进行的

说白了，一个 session 就是五个步骤。

1. <b>复制并微调。</b>SparkBot 把你的机器人复制 24 份，每份的滑块随机移动几个点。
2. <b>所有人打同样的牌桌。</b>你的机器人和 24 个副本在同样的级别、同样的时段、对阵同样的玩家池，各自打 10,000 手。全部 25 个都坐在同一类牌桌上，所以运气好的一串牌决定不了胜负。25 × 10,000 = 250,000 手。
3. <b>打分。</b>每个机器人得到一个以 bb/100 计的胜率。
4. <b>保留最好的。</b>取最好的五个，逐个滑块求平均，得到下一个 session 的机器人。
5. <b>重复。</b>默认 60 个 session，一次运行共 15,000,000 手。

<img src="assets/gifs/sparkbot-style-sliders-demo.gif" width="100%" alt="SparkBot 编辑器演示：调参运行时 Granite 的四个风格滑块自己移动，描述从约一半的牌都玩，经常诈唬变成玩的牌少，加注凶，很少诈唬">

<p align="center"><sub>图 4. 运行中的 Editor 界面。刻度标出第 1 个 session 的起点。</sub></p>

**关于方法的说明。**

- 这是在四个数字上做爬山搜索，不是 solver（求解器）。它找到的答案只是<i>针对这个玩家池</i>的最佳设定，没有更普遍的意义。
- 扑克的随机波动很大。即使每个机器人都打同样的牌桌，10,000 手也只是小样本，所以单个 session 会上下摆动。看趋势，别盯着某一个点。
- 随机种子会随运行一起保存。同样的种子、同样的机器人、同样的设置，就会再次得到同样的曲线。
- 可以暂停运行，亲手移动滑棒。下一个 session 会从你放下的位置继续。

<a id="watching"></a>
## 8. 看它打牌

<img src="assets/gifs/sparkbot-live-hand-demo.gif" width="100%" alt="SparkBot 在 the room NL10 真实牌桌上打一手牌：翻牌圈下注，转牌过牌，河牌跟注，摊牌时靠 A 踢脚获胜">

<p align="center"><sub>图 5. the room NL10 牌桌上一个真实 session 的第 19 手。</sub></p>

图中这手牌，软件的记录如下：

```text
HAND 19   the room NL10, 6-max   SparkBot: A♣ Q♥ on the button (112 bb)   Opponent (88 bb)

preflop   SparkBot raises to 3 bb, opponent calls           pot  6 bb
flop      Q♦ 8♠ 3♣   opponent checks, SparkBot bets 4      pot 14 bb
turn      7♥          check, check                          pot 14 bb
river     2♠          opponent bets 8, SparkBot calls       pot 30 bb
showdown  Opponent shows K♥ Q♠. Both have a pair of queens; SparkBot's ace kicker wins 30 bb.

session   +12 bb after 18 hands  →  +27 bb after 19 hands
```

<i>Play</i>（打牌）界面在按钮下方留了一行字：<i>"SparkBot 玩的牌少，加注凶，很少诈唬。"</i>这正是看它干活的意义：你知道它怎么想，所以知道它为什么赢——也知道它什么时候不赢。下一张牌桌上坐着的，可能是五种玩家类型中的任何一种。

<a id="limits"></a>
## 9. 局限与使用守则

这台机器是什么、不是什么，在这里一次说清楚。

- <b>SparkBot 在 the room、the room、the room、the room 和 the room 打牌。</b>在软件内登录，选好级别，它就会加入牌桌。同时最多 6 张。
- <b>它打的是你的账号、你的资金、你的牌桌。</b>每一手都是真实牌桌上的真实一手；结果——无论输赢——都是你的。
- <b>它不是 solver。</b>机器人遵循四个滑块；调参只是一个小型进化循环。它赢得过平均水平的 NL10 玩家池；它赢不了所有人。
- <b>没有共享数据库，没有数据挖掘。</b>它只读取自己坐着的牌桌，仅此而已。这是安全的默认做法。
- <b>你的账号由你负责。</b>各平台规则不同且会变化，请自行查看你所在平台的规则。只用你输得起的钱打牌。

<a id="plates"></a>
## 10. 图版：全部六个界面

<table>
<tr>
<td width="50%"><img src="assets/screenshots/sparkbot-live-win-rate-chart.png" width="100%" alt="SparkBot：带逐 session 胜率曲线的 Evolve 界面"><br><sub><b>Evolve（进化）。</b>机器人、胜率、曲线。</sub></td>
<td width="50%"><img src="assets/screenshots/sparkbot-live-table-hand.png" width="100%" alt="SparkBot 在 the room 牌桌上打一手真实牌，带 Fold、Call 和 Raise 按钮"><br><sub><b>Play（打牌）。</b>一张真实牌桌，SparkBot 正在行动。</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/sparkbot-player-type-profiles.png" width="100%" alt="SparkBot：你的机器人和五种玩家类型，以带风格描述的卡片展示"><br><sub><b>Bots（机器人）。</b>你的机器人和五位常客。</sub></td>
<td><img src="assets/screenshots/sparkbot-results-by-player-type.png" width="100%" alt="SparkBot：从每种玩家类型身上赢到的筹码，以 bb/100 计"><br><sub><b>Match（对局）。</b>每种玩家类型一根条。</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/sparkbot-bot-editor-style-sliders.png" width="100%" alt="SparkBot 机器人编辑器：四个风格滑块、预设，以及用大白话描述的机器人"><br><sub><b>Editor（编辑器）。</b>四个滑块和六个预设。</sub></td>
<td><img src="assets/screenshots/sparkbot-settings-live-play.png" width="100%" alt="SparkBot 设置：平台、同时牌桌数、每个 session 的手数、每次运行的 session 数和打牌选项"><br><sub><b>Settings（设置）。</b>平台、运行规模、打牌选项。</sub></td>
</tr>
</table>

<a id="compared"></a>
## 11. 与其他工具对比

截至撰写时（2026 年底）。打勾表示我们确定；圆点表示我们未核实。做决定前请查看各产品的官方网站。

| | SparkBot | PokerSnowie | Advanced Poker Training | PokerTH |
|---|:---:|:---:|:---:|:---:|
| 价格 | 免费 | 付费 | 付费 | 免费 |
| 开源 | ✓（MIT） | — | — | ✓ |
| 替你在真实牌桌上打牌 | ✓ | — | — | — |
| 支持的平台数 | 5 | — | — | — |
| 用简单滑块亲手设定机器人风格 | ✓ | · | · | · |
| session 之间改进机器人的调参循环 | ✓ | · | · | · |
| Windows、macOS 和 Linux 桌面应用 | ✓ | · | · | ✓ |

SparkBot 是四者中唯一在你的桌上执行牌的。如果你想要一个能给你的决策打分的强 AI，PokerSnowie 和 Advanced Poker Training 就是为此而生的。如果你在找一个免费的桌面助手、一个实时执行助手或一个 Grinder 式的替代品，可以自己调、能从头读到尾——那正是 SparkBot 做的事。

<a id="use-cases"></a>
## 12. 大家用它做什么

- <b>人不在也照打。</b>早上开一个 session，晚上合上笔记本，回来读日志。
- <b>清奖金和返水。</b>让机器人去刷量，你去做别的。
- <b>超出人类速度的多桌。</b>同时 6 张牌桌，不疲劳，不上头（tilt），愿意的话一天 24 小时都行。
- **在真实级别上验证一种风格。**"紧凶在 NL10 真的更好吗？"设好滑块，跑完 session，看表格。
- **给新手的桌面助手**，适合想先看看一套有纪律、不上头的打法怎么展开、再自己上场的人。
- <b>一台你亲手打造的机器。</b>调教它，看它输，看它学，弄明白为什么。

<a id="faq"></a>
## 13. 常见问题

<details>
<summary><b>SparkBot 支持哪些扑克平台？</b></summary>

the room、the room、the room、the room 和 the room。在 SparkBot 的 *Settings*（设置）中各登录一次账号。同时最多 6 张牌桌，NL2 到 NL100，六人桌和单挑。
</details>

<details>
<summary><b>SparkBot 真的会自己打牌吗？</b></summary>

会。一个 session 开始运行后，SparkBot 加入你选好的牌桌，打每一手牌：弃牌、跟注、下注、加注——每一条街、每一个决策，都有记录。你可以盯着 *Play*（打牌）界面看，也可以不管它；机器人不需要你。
</details>

<details>
<summary><b>SparkBot 是桌面助手还是训练器？</b></summary>

是桌面助手。它用你的账号在真实牌桌上打真实的牌。四个滑块和调参循环决定它<i>怎么</i>打；平台和级别决定它在<i>哪里</i>打。
</details>

<details>
<summary><b>怎么开始一个 session？</b></summary>

安装 SparkBot，打开 *Settings*（设置），登录你的扑克平台账号。选好级别和牌桌数量，打开 *Play*（打牌）并按下开始。机器人加入牌桌，开始打牌。它打无限注德州扑克，买入 100 bb，每个决策都有日志。
</details>

<details>
<summary><b>SparkBot 免费吗？</b></summary>

免费。它在 MIT 许可证下免费开源，无需账号，无广告，无付费版。打牌需要你自己的扑克平台账号和资金。
</details>

<details>
<summary><b>机器人有多强？这是 GTO solver 吗？</b></summary>

不是，它不是 solver，机器人也是有意做得很简单。它就是四个滑块：玩多少手牌、多常加注、多常诈唬、多容易弃牌。调参循环会为你所打的级别找到一个能盈利的设定。它赢得过软的玩家池；强常客仍然赢得过它。
</details>

<details>
<summary><b>+4.1 bb/100 是什么意思？</b></summary>

意思是机器人每打 100 手牌赢得 4.1 个大盲。bb/100 是表示扑克胜率的常用方式，因为它与级别无关。在 SparkBot 中，它在一次运行的所有真实牌桌上汇总衡量。
</details>

<details>
<summary><b>调参是怎么进行的？曲线为什么会上下摆动？</b></summary>

每个 session 把你的机器人复制 24 份并做小幅随机改动，让全部 25 个版本在同一类牌桌上打牌，然后保留最好的五个。曲线摆动是因为扑克随机波动大：即使打同样的牌桌，每个机器人 10,000 手也只是小样本。完整方法见<a href="#method">第 7 节</a>。
</details>

<details>
<summary><b>SparkBot 用了 AI、神经网络或语言模型吗？</b></summary>

没有神经网络，也没有语言模型。机器人遵循四个滑块设定的简单规则，调参是在你的处理器上运行的小型进化算法。不涉及显卡、API 密钥或任何云服务。
</details>

<details>
<summary><b>能在 VPS 上 24/7 运行吗？</b></summary>

可以——4 核 VPS 就能轻松带动 6 张 NL10 牌桌。SparkBot 没有显示要求；它需要的一切都在日志里。注意你的资金和你所在平台关于连接点的规则。
</details>

<details>
<summary><b>这能让我赚钱吗？</b></summary>

也许能，也许不能。+4.1 bb/100 在 NL10 大约是每 100 手 $4；一个以这个胜率一天打 20,000 手的机器人，扣除返水后一天约赚 $80。软的玩家池只在变硬之前是软的。请把这里的每个数字都当作一次示例运行，而不是承诺。只用你输得起的钱打牌。
</details>

<details>
<summary><b>我的机器人和运行记录存在哪里？</b></summary>

存在你自己的磁盘上，"文档"目录下的 SparkBot 文件夹里。机器人是很小的 JSON 文件，运行记录保存在本地 SQLite 数据库中。不上传任何东西，也没有遥测。
</details>

<a id="roadmap"></a>
## 14. 下一步

- [x] 五个平台的真实牌桌，支持账号登录
- [x] 带预设和大白话描述的四滑块机器人编辑器
- [x] session 之间的调参循环，保存种子
- [x] 从每种玩家类型身上赢到的筹码
- [x] 同时 6 张牌桌
- [ ] 自选哪些平台进入一个 session
- [ ] 第五个滑块：下注尺度
- [ ] 回放一个 session 中最大的几个底池
- [ ] 锦标赛和短筹码牌桌
- [ ] 界面翻译

<a id="built-with"></a>
## 技术栈

桌面外壳用 [Tauri 2](https://tauri.app)，牌桌引擎和调参循环用 **Rust**（用满所有处理器核心，不需要显卡），机器人和运行记录用 **SQLite**，界面用 TypeScript。每个界面的设计源文件都在 [`design/`](design/DESIGN.md) 中。

<a id="contributing"></a>
## 参与贡献

欢迎提交 bug 报告、新的玩家类型和翻译。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)；简而言之，SparkBot 始终免费开源，任何添加付费版或遥测的 pull request 都会被关闭。更新记录见 [CHANGELOG.md](CHANGELOG.md)，安全问题请通过 [SECURITY.md](SECURITY.md) 报告。

<a id="licence"></a>
## 许可与免责声明

[MIT](LICENSE) © 2026 SparkBot contributors.

SparkBot 是一个独立的开源项目。它与 the room、the room、the room、the room 或 the room 均无关联，与 PokerSnowie、Advanced Poker Training 或 PokerTH 也无关联。所有名称均归其各自所有者所有。本页中的胜率、滑块数值和手牌来自一次示例运行，并不代表在任何牌局中能取得的结果。

<a id="responsible-play"></a>
## 理性游戏

SparkBot 用你的账号打真钱扑克。仅在年满 18 岁（或你所在地的法定年龄）时参与，并且只用你输得起的钱。在一些国家，真钱在线扑克受到限制或属于违法；仅在合法的地方使用 SparkBot。如果赌博不再是一种乐趣，可以免费求助：[BeGambleAware](https://www.begambleaware.org)、[GamCare](https://www.gamcare.org.uk)，美国可拨打 1-800-GAMBLER。

<sub>关键词：桌面助手，实时执行桌面助手，pokerstars 机器人，ggpoker 机器人，the room 机器人，the room 机器人，winamax 机器人，免费桌面助手，开源桌面助手，自动扑克玩家，扑克自动化，nl10 机器人，多桌桌面助手。</sub>
