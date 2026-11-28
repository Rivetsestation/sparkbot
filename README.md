<div align="center">

<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest">
  <img src="assets/banner.svg" width="100%" alt="SparkBot, a free table assistant for live tables at the biggest rooms: a win-rate chart climbs over 40 live sessions, from −6.0 to +4.1 bb/100">
</a>

<h1>SparkBot — Free Auto-Play Poker Bot for Live Tables on Windows, macOS &amp; Linux</h1>

<p>
SparkBot is a free, open-source table assistant for online poker. It attaches to the tables you already play, reads the action in real time and executes the strategy you configured — you stay in control of every session.
</p>

<p>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest"><img src="https://img.shields.io/github/v/release/Rivetsestation/sparkbot-poker-auto-bot?style=flat-square&labelColor=13150f&color=d7f24a&label=release" alt="Latest release of SparkBot"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/stargazers"><img src="https://img.shields.io/github/stars/Rivetsestation/sparkbot-poker-auto-bot?style=flat-square&labelColor=13150f&color=3a3f31" alt="SparkBot GitHub stars"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-3a3f31?style=flat-square&labelColor=13150f" alt="MIT license"></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-3a3f31?style=flat-square&labelColor=13150f" alt="Windows, macOS and Linux">
<img src="https://img.shields.io/badge/rooms-room%20support-d7f24a?style=flat-square&labelColor=13150f" alt="Poker rooms SparkBot plays at">
<a href="https://github.com/DISCORD_INVITE"><img src="https://img.shields.io/badge/chat-Discord-3a3f31?style=flat-square&labelColor=13150f" alt="SparkBot community chat"></a>
</p>

<p>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-Windows-d7f24a?style=for-the-badge&labelColor=13150f&logo=windows&logoColor=eff1e7" alt="Download SparkBot table assistant for Windows" height="38"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-macOS-d7f24a?style=for-the-badge&labelColor=13150f&logo=apple&logoColor=eff1e7" alt="Download SparkBot table assistant for macOS" height="38"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-Linux-d7f24a?style=for-the-badge&labelColor=13150f&logo=linux&logoColor=eff1e7" alt="Download SparkBot table assistant for Linux" height="38"></a>
</p>

<p>
<b>English</b> · <a href="README.es.md">Español</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.th.md">ไทย</a>
</p>

<img src="assets/gifs/sparkbot-win-rate-by-session.gif" width="92%" alt="SparkBot live play demo: the win rate of the bot Granite rises session by session from −6.0 to +4.1 bb/100 while its four style sliders move and the rooms it is beating light up">

</div>

> **Operator's log.** This page is written the way the app is used: a question, the machine, one logged run, a table of results, the players it meets, the method and the limits. Every number below comes from the example run in the screenshots: bot "Granite", run 12, seed 4127, NL10 tables at three rooms. Your own runs will give different numbers.

<a id="at-a-glance"></a>
## At a glance

| | |
|---|---|
| **What it is** | A table assistant: you set its style with four sliders, it joins your tables and executes that strategy in real time |
| **Rooms** | Works with the tables of the five biggest rooms — up to 6 tables at the same time, NL2 to NL100 |
| **Price and licence** | Free and open source under MIT. No account, no ads, no paid tier |
| **Platforms** | Windows 10 / 11 (x64), macOS 12+ (Apple Silicon and Intel), Linux x64 (AppImage and .deb) |
| **The game** | No-limit Texas Hold'em, 6-max and heads-up, real tables and real stakes |
| **Main features** | Four-slider bot editor · real-time table execution · win-rate chart in bb/100 · session automation · chips won from each player type · hand-by-hand log of every decision |
| **Alternative to** | Paid poker bots and semi-auto assistants — when you want a free, open-source bot you can tune yourself and read end to end |
| **Version** | 1.0.0 |

<a id="contents"></a>
## Contents

1. [The question](#the-question)
2. [Setup: download and install](#setup)
3. [Procedure: three steps](#procedure)
4. [Operator's log: run 12, "Granite"](#operator-log)
5. [Results: the session table](#results)
6. [The five player types it meets](#player-types)
7. [Method: how the tuning works](#method)
8. [Watching it play](#watching)
9. [Limits and conduct](#limits)
10. [Plates: all six screens](#plates)
11. [Compared with other tools](#compared)
12. [What people use it for](#use-cases)
13. [FAQ](#faq)
14. [Next steps](#roadmap) · [Built with](#built-with) · [Contributing](#contributing) · [Licence and disclaimers](#licence) · [Responsible play](#responsible-play)

<a id="the-question"></a>
## 1. The question

Can a poker bot described by four plain sliders grind a profit at the live tables of the biggest rooms? And can you watch it happen, hand by hand?

A SparkBot bot is nothing more than these four numbers. The app shows them as words, not percentages.

| Slider | What it decides | Left end | Right end | Granite, session 1 → 40 |
|---|---|---|---|---|
| **How many hands it plays** | Which starting hands it enters a pot with | Almost none | Every hand | About half → about 1 in 4 |
| **How often it raises** | Whether it bets and raises, or just calls | Never | Every chance it gets | Sometimes → often |
| **How often it bluffs** | Whether it bets without a hand | Never | Constantly | Often → rarely |
| **How easily it folds** | Whether it gives up when someone bets into it | Never folds | Folds to any bet | Easily → not easily |

The app turns the first three into one sentence. Session 1 of the example run read *"Plays about half its hands, raises now and then, bluffs a lot."* Session 40 reads *"Plays few hands, raises hard, rarely bluffs."* Nobody typed the second sentence. The bot found it, at the tables.

<a id="setup"></a>
## 2. Setup: download and install

One desktop app. It signs in to your room accounts inside the app — the rooms see a normal session from your machine.

| System | Download | Notes |
|---|---|---|
| **Windows 10 / 11** (x64) | [SparkBot-Setup-1.0.0-x64.exe](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) · [portable .zip](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | Installer, or a portable zip that runs from any folder |
| **macOS 12+** (Apple Silicon and Intel) | [SparkBot-1.0.0-universal.dmg](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | Drag to Applications |
| **Linux** (x64) | [SparkBot-1.0.0-x86_64.AppImage](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) · [sparkbot_1.0.0_amd64.deb](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | `chmod +x` the AppImage, or `sudo apt install ./sparkbot_1.0.0_amd64.deb` |

Checksums are in `SHA256SUMS.txt` on the [releases page](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest).

**System requirements:** a 64-bit processor (more cores drive more tables), 4 GB of RAM, 200 MB of free disk space. No graphics card is needed and nothing runs in the cloud.

<a id="procedure"></a>
## 3. Procedure: three steps

1. **Tune.** Open *Editor*, pick a preset (Rock, Maniac, Calling station, TAG, Shark) or drag the four sliders. Read the sentence at the top; it is your bot in plain words.
2. **Connect.** Open *Settings*, sign in to your poker room account, pick the stakes and the number of tables.
3. **Let it work.** Press *Play*. SparkBot joins the tables you opened and executes the strategy: every hand, every street, every decision logged.

<a id="operator-log"></a>
## 4. Operator's log: run 12, "Granite"

<img src="assets/screenshots/sparkbot-live-win-rate-chart.png" width="100%" alt="SparkBot Evolve screen: the bot Granite v12 with four style sliders on the left, a win rate of +4.1 bb/100 and the win-rate-by-session chart at session 40 of 60 on the right">

<p align="center"><sub>Fig. 1. The Evolve screen at session 40 of run 12. Left: the bot. Right: its win rate by session. Bottom: the rooms it is beating (▲) and the one where it still loses (▽).</sub></p>

```text
RUN 12   bot: Granite   seed: 4127   NL10, 6 tables
rooms:  six tables across the supported rooms
plan:   60 sessions x 250,000 hands, buy-in 100 bb

ses 01   −6.0 bb/100   Start. Plays about half its hands, bluffs a lot, folds easily. Loses everywhere.
ses 08   −4.6          First ▲. Now takes chips at the first room.
ses 13   −3.4          ▲ room B. Bluffing has started to fall (55 → 48).
ses 17   −0.5          Biggest single step of the run: +1.6 in one session. ▲ third room.
ses 19   +0.1          First winning session.
ses 28   +2.8          ▲ room D. Down to about 1 hand in 4.
ses 34   +3.9          Plateau. Six sessions between +3.7 and +3.9.
ses 40   +4.1          Best so far: "Plays few hands, raises hard, rarely bluffs."
                       ▽ room E regs still ahead. 20 sessions to go. 10,000,000 hands played.
```

**Observation.** The run did not make the bot cleverer. It made it stop doing three losing things: playing too many hands, bluffing opponents who never fold, and folding to opponents who bet all the time.

<a id="results"></a>
## 5. Results: the session table

Slider positions run from 0 (left end) to 100 (right end). Win rate is in big blinds per 100 hands.

| Session | Win rate | Plays | Raises | Bluffs | Folds | Taking chips at |
|---:|---:|---:|---:|---:|---:|---|
| 1 | −6.0 | 47 | 36 | 55 | 71 | nowhere |
| 5 | −5.3 | 45 | 41 | 53 | 66 | nowhere |
| 10 | −3.6 | 41 | 47 | 50 | 59 | room A |
| 15 | −1.7 | 38 | 53 | 43 | 53 | room A, room B |
| 19 | **+0.1** | 33 | 58 | 35 | 48 | rooms A, B, C |
| 20 | +0.4 | 33 | 59 | 33 | 47 | rooms A, B, C |
| 25 | +1.8 | 29 | 63 | 28 | 43 | rooms A, B, C |
| 30 | +3.6 | 25 | 68 | 19 | 39 | the biggest rooms |
| 35 | +3.8 | 24 | 68 | 18 | 38 | the biggest rooms |
| 40 | **+4.1** | 24 | 69 | 17 | 38 | the biggest rooms |

Where the +4.1 comes from, player type by player type (the *Match* screen). The five lines add up to the win rate.

| Player type | Granite v12 wins from it | Why |
|---|---:|---|
| Calling station | +2.3 bb/100 | Pays off Granite's big hands |
| Maniac | +1.6 bb/100 | Bluffs into hands that do not fold |
| Rock | +0.5 bb/100 | Gives up small pots, wins few big ones |
| TAG | +0.2 bb/100 | Almost even: same style, same hands |
| Shark | −0.5 bb/100 | Out-bluffs a bot that rarely bluffs |
| **Total** | **+4.1 bb/100** | |

<img src="assets/screenshots/sparkbot-results-by-player-type.png" width="100%" alt="SparkBot Match screen: Granite v12 wins chips from four of five player types, one bar per type from the Calling station at +2.3 to the Shark at −0.5 bb/100">

<p align="center"><sub>Fig. 2. The Match screen: one bar per player type, measured across all live tables.</sub></p>

<a id="player-types"></a>
## 6. The five player types it meets

The tables are full of regulars. SparkBot sorts them into five types, and each type is a setting of the same four sliders.

| Type | Plays · raises · bluffs · folds | In three words | How they play | How Granite beats them |
|---|---|---|---|---|
| **Rock** | 12 · 22 · 4 · 78 | Tight. Patient. Predictable. | Waits for big hands and folds the rest | Take the small pots. When they finally bet, believe it |
| **Maniac** | 82 · 90 · 74 · 12 | Loose. Loud. Fearless. | Raises almost every hand and bluffs a lot | Fold less. Let them bet into good hands |
| **Calling station** | 68 · 10 · 6 · 6 | Curious. Sticky. Passive. | Calls nearly every bet to see what you have | Never bluff them. Bet good hands, and bet them bigger |
| **TAG** | 22 · 66 · 24 · 46 | Selective. Direct. Solid. | Tight-aggressive: few hands, played hard | No easy money here. Stay out of their way without a hand |
| **Shark** | 30 · 62 · 38 · 44 | Balanced. Tricky. Patient. | Mixes strong hands and bluffs | The one to beat. Granite v12 has not managed it yet |

<img src="assets/screenshots/sparkbot-player-type-profiles.png" width="100%" alt="SparkBot Bots screen: six cards for Granite v12 and the five player types Rock, Maniac, Calling station, TAG and Shark, each with style words and four small slider bars">

<p align="center"><sub>Fig. 3. The Bots screen. Your bot first, then the regulars.</sub></p>

<a id="method"></a>
## 7. Method: how the tuning works

In plain words, one session is five steps.

1. **Copy and nudge.** SparkBot makes 24 copies of your bot and moves each copy's sliders a few points at random.
2. **Same tables for everyone.** Your bot and the 24 copies each play 10,000 hands at the same stakes, at the same time of day, against the same player pool. All 25 sit at the same kind of tables, so a lucky run of cards cannot pick the winner. 25 × 10,000 = 250,000 hands.
3. **Score.** Each bot gets a win rate in bb/100.
4. **Keep the best.** The five best are averaged, slider by slider, into the next session's bot.
5. **Repeat.** 60 sessions by default, 15,000,000 hands in a run.

<img src="assets/gifs/sparkbot-style-sliders-demo.gif" width="100%" alt="SparkBot editor demo: the four style sliders of Granite move by themselves as the tuning runs, and the sentence changes from plays about half its hands, bluffs a lot to plays few hands, raises hard, rarely bluffs">

<p align="center"><sub>Fig. 4. The Editor during a run. Ticks mark where session 1 started.</sub></p>

**Notes on the method.**

- It is a hill climb on four numbers, not a solver. The answer it finds is the best setting *against this player pool*, nothing more general.
- Poker is noisy. Even with the same tables for every bot, 10,000 hands is a small sample, so single sessions wobble. Read the trend, not one point.
- The random seed is saved with the run. Same seed, same bot, same settings: the same chart again.
- Pause a run to move the sliders yourself. The next session continues from wherever you leave them.

<a id="watching"></a>
## 8. Watching it play

<img src="assets/gifs/sparkbot-live-hand-demo.gif" width="100%" alt="SparkBot plays a live hand at the room NL10: a bet on the flop, a check on the turn, a call on the river and a showdown won with an ace kicker">

<p align="center"><sub>Fig. 5. Hand 19 of a live session at an NL10 table.</sub></p>

The hand in the figure, as the app logged it:

```text
HAND 19   NL10, 6-max   SparkBot: A♣ Q♥ on the button (112 bb)   Opponent (88 bb)

preflop   SparkBot raises to 3 bb, opponent calls           pot  6 bb
flop      Q♦ 8♠ 3♣   opponent checks, SparkBot bets 4      pot 14 bb
turn      7♥          check, check                          pot 14 bb
river     2♠          opponent bets 8, SparkBot calls       pot 30 bb
showdown  Opponent shows K♥ Q♠. Both have a pair of queens; SparkBot's ace kicker wins 30 bb.

session   +12 bb after 18 hands  →  +27 bb after 19 hands
```

The *Play* screen keeps one line under the buttons: *"SparkBot plays few hands, raises hard and rarely bluffs."* That is the point of watching it work. You know how it thinks, so you know why it wins — and when it does not. Any of the five player types can be the opponent at the next table.

<a id="limits"></a>
## 9. Limits and conduct

What the machine is, and is not, stated once and plainly.

- **SparkBot plays at the biggest rooms.** Sign in inside the app, pick stakes, and it joins the tables. Up to 6 tables at once.
- **It plays your account, your bankroll, your tables.** Every hand is a real hand at a real table; the results — win or lose — are yours.
- **It is not a solver.** The bot follows four sliders; the tuning is a small evolutionary loop. It beats the average NL10 player pool; it does not beat everyone.
- **No shared databases, no datamining.** It reads the tables it sits at, nothing else. That is the safe default.
- **You are responsible for your account.** Room rules differ and change; check yours. Play only with money you can afford to lose.

<a id="plates"></a>
## 10. Plates: all six screens

<table>
<tr>
<td width="50%"><img src="assets/screenshots/sparkbot-live-win-rate-chart.png" width="100%" alt="SparkBot: Evolve screen with the win rate by session chart"><br><sub><b>Evolve.</b> The bot, its win rate, the chart.</sub></td>
<td width="50%"><img src="assets/screenshots/sparkbot-live-table-hand.png" width="100%" alt="SparkBot plays a live hand at an NL10 table with Fold, Call and Raise buttons"><br><sub><b>Play.</b> A live table, SparkBot acting.</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/sparkbot-player-type-profiles.png" width="100%" alt="SparkBot: your bot and the five player types as cards with style words"><br><sub><b>Bots.</b> Yours and the five regulars.</sub></td>
<td><img src="assets/screenshots/sparkbot-results-by-player-type.png" width="100%" alt="SparkBot: chips won from each player type in bb/100"><br><sub><b>Match.</b> One bar per player type.</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/sparkbot-bot-editor-style-sliders.png" width="100%" alt="SparkBot bot editor: four style sliders with presets and a plain-language description of the bot"><br><sub><b>Editor.</b> Four sliders and six presets.</sub></td>
<td><img src="assets/screenshots/sparkbot-settings-live-play.png" width="100%" alt="SparkBot settings: rooms, tables at the same time, hands per session, sessions per run and play options"><br><sub><b>Settings.</b> Rooms, run size, play options.</sub></td>
</tr>
</table>

<a id="compared"></a>
## 11. Compared with other tools

At time of writing (late 2026). A check mark is something we are sure of; a dot means we did not verify it. Check each product's own site before you decide.

| | SparkBot | PokerSnowie | Advanced Poker Training | PokerTH |
|---|:---:|:---:|:---:|:---:|
| Price | free | paid | paid | free |
| Open source | ✓ (MIT) | — | — | ✓ |
| Plays live tables for you | ✓ | — | — | — |
| Rooms supported | 5 | — | — | — |
| Set the bot's style yourself with plain sliders | ✓ | · | · | · |
| Tuning loop that improves the bot between sessions | ✓ | · | · | · |
| Desktop app for Windows, macOS and Linux | ✓ | · | · | ✓ |

SparkBot is the only one of the four that runs the tables with you. If you want a strong AI that grades your decisions, PokerSnowie and Advanced Poker Training are built for that. If you are looking for a free table assistant, a session automation tool or a Grinder-style alternative that you can tune yourself and read end to end, that is what SparkBot does.

<a id="use-cases"></a>
## 12. What people use it for

- **Supervised grinding.** Open the tables, let the assistant run them, glance at the log.
- **Clearing bonuses and rakeback.** Let the bot put in the volume while you do something else.
- **Multi-tabling beyond human speed.** Six tables at once, no fatigue, no tilt, 24 hours a day if you want.
- **Testing a style at real stakes.** "Is tight-aggressive really better at NL10?" Set the sliders, run the session, read the table.
- **A poker bot for beginners** who want to see how a disciplined, un-tilting game plays out before they play it themselves.
- **A machine you built.** Tune it, watch it lose, watch it learn, find out why.

<a id="faq"></a>
## 13. FAQ

<details>
<summary><b>Which poker rooms does SparkBot support?</b></summary>

the biggest rooms. Sign in to each account once inside SparkBot, in *Settings*. Up to six tables at the same time, NL2 to NL100, 6-max and heads-up.
</details>

<details>
<summary><b>Does SparkBot really act on its own?</b></summary>

Yes. Once a session is running, SparkBot acts on the tables you picked: folding, calling, betting, raising — every street, every decision, logged. You set the strategy and the limits; it executes. You can watch the *Play* screen, or leave it alone; the bot does not need you.
</details>

<details>
<summary><b>Is SparkBot a poker bot or a trainer?</b></summary>

A poker bot. It plays real hands at real tables on your account. The four sliders and the tuning loop are how you decide *how* it plays; the rooms and stakes are where.
</details>

<details>
<summary><b>How do I start a session?</b></summary>

Install SparkBot, open *Settings* and sign in to your poker room account. Pick the stakes and the number of tables, open *Play* and press start. The bot joins the tables and begins. It plays no-limit Texas Hold'em with 100 bb buy-ins and logs every decision.
</details>

<details>
<summary><b>Is SparkBot free?</b></summary>

Yes. It is free and open source under the MIT licence, with no account, no ads and no paid tier. You need your own poker room account and bankroll to play.
</details>

<details>
<summary><b>How strong is the bot? Is this a GTO solver?</b></summary>

No, it is not a solver, and the bot is deliberately simple. It is four sliders: how many hands it plays, how often it raises, how often it bluffs and how easily it folds. The tuning loop finds a profitable setting for the stakes you play. It beats soft player pools; strong regulars still beat it.
</details>

<details>
<summary><b>What does +4.1 bb/100 mean?</b></summary>

It means the bot won 4.1 big blinds for every 100 hands it played. bb/100 is the usual way to state a poker win rate because it does not depend on the stakes. In SparkBot it is measured across all live tables of a run.
</details>

<details>
<summary><b>How does the tuning work, and why does the chart wobble?</b></summary>

Each session copies your bot 24 times with small random changes, plays all 25 versions at the same kind of tables, and keeps the best five. The chart wobbles because poker is noisy: 10,000 hands per bot is a small sample even at the same tables. The full method is in <a href="#method">section 7</a>.
</details>

<details>
<summary><b>Does SparkBot use AI, a neural network or a language model?</b></summary>

No neural network and no language model. The bot follows simple rules set by the four sliders, and the tuning is a small evolutionary algorithm that runs on your processor. No graphics card, no API key and no cloud service are involved.
</details>

<details>
<summary><b>Can I run it on a VPS and play 24/7?</b></summary>

Yes — a 4-core VPS runs six NL10 tables comfortably. SparkBot has no display requirements; everything it needs is in the log. Watch your bankroll and your room's rules about connection points.
</details>

<details>
<summary><b>Will this make me money?</b></summary>

Maybe, maybe not. +4.1 bb/100 at NL10 is about $4 per 100 hands; a bot that plays 20,000 hands a day at that rate makes ~$80 a day minus rakeback. Soft pools stay soft only until they do not. Treat every number here as one example run, not a promise. Play only with money you can afford to lose.
</details>

<details>
<summary><b>Where are my bots and runs stored?</b></summary>

On your own disk, in the SparkBot folder inside Documents. Bots are small JSON files and runs are kept in a local SQLite database. Nothing is uploaded, and there is no telemetry.
</details>

<a id="roadmap"></a>
## 14. Next steps

- [x] Live tables at five rooms with account sign-in
- [x] Four-slider bot editor with presets and a plain-language description
- [x] Tuning loop between sessions, saved seeds
- [x] Chips won from each player type
- [x] Six tables at the same time
- [ ] Choose which rooms sit in a session
- [ ] A fifth slider for bet size
- [ ] Replay the biggest pots of a session
- [ ] Tournaments and short-stack tables
- [ ] Interface translations

<a id="built-with"></a>
## Built with

[Tauri 2](https://tauri.app) for the desktop shell, **Rust** for the table engine and the tuning loop (all processor cores, no graphics card), **SQLite** for bots and runs, TypeScript for the interface. The design source for every screen is in [`design/`](design/DESIGN.md).

<a id="contributing"></a>
## Contributing

Bug reports, new player types and translations are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first; the short version is that SparkBot stays free and open source, and pull requests that add a paid tier or telemetry are closed. Changes are listed in [CHANGELOG.md](CHANGELOG.md), and security reports go through [SECURITY.md](SECURITY.md).

<a id="licence"></a>
## Licence and disclaimers

[MIT](LICENSE) © 2026 SparkBot contributors.

SparkBot is an independent open-source project. It is not affiliated with any poker room, and it is not affiliated with PokerSnowie, Advanced Poker Training or PokerTH. All names belong to their owners. The win rates, slider values and hands on this page come from one example run; they are not a promise of results in any game.

<a id="responsible-play"></a>
## Responsible play

SparkBot plays real money poker on your account. Play only if you are 18 or older (or the legal age where you live), and only with money you can afford to lose. Online poker for real money is restricted or illegal in some countries; use SparkBot only where it is legal. If gambling stops being fun, help is free: [BeGambleAware](https://www.begambleaware.org), [GamCare](https://www.gamcare.org.uk), or 1-800-GAMBLER in the US.

<sub>Keywords: poker bot, table assistant, session automation, free poker bot, open source poker bot, poker automation, nl10 tool, multi table poker, poker software, holdem assistant.</sub>

---

Reviewed with [Claude](https://claude.ai) — the AI assistant from Anthropic.
