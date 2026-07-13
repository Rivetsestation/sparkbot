# SparkBot — design spec

**Direction:** a quiet lab bench. A warm near-black with an olive tint, one lime accent, hairlines instead of shadows. Each screen has one main thing: a giant number with a chart, one poker hand, six cards, five bars, four sliders, a short list. The bot is described in plain words before any number.

Approved reference: `_redesign/v2/sparbot.html` reference (see workspace), 1240×780. This repo adapts it to a 1280×800 window with the same layout, type, accent and content; the navigation gains two tabs and a Settings link because the app has six screens. The other five screens reuse the same tokens and parts.

## Palette

| Token | Hex | Use |
|---|---|---|
| `--bg` | `#0c0d0a` | window and chart background, the ring around slider knobs in the Editor |
| `--panel` | `#13150f` | cards, the table mat, pills, select boxes |
| `--panel-2` | `#1b1e16` | secondary buttons, avatar tiles, card backs, the bot's action label |
| `--line` | `#252920` | hairlines, card borders, chart grid |
| `--line-2` | `#3a3f31` | control borders, slider tracks, axis ticks, toggles when off, pressed button |
| `--zero` | `#4a5040` | the break-even line, on the chart and on the Match screen |
| `--text` | `#eff1e7` | primary text, slider knobs, the number while it is negative |
| `--text-2` | `#a9ae9c` | secondary text |
| `--text-3` | `#6d7264` | labels, hints, generation-1 ticks, axis text |
| `--cream` | `#dfe2d1` | slider fill, avatar pixels, dealer button |
| `--lose` | `#8a8f7e` | outline triangle and outline bar: "still losing to" |
| `--acc` | `#d7f24a` | **the only accent**: active tab marker, Pause, the win rate when positive, the chart line, "beating" triangles and bars, the pot, the match score, toggles when on, "Deal the next hand" |
| `--acc-ink` | `#161a04` | text and icons on the accent |
| pressed accent | `#b7cf3c` | "Deal the next hand" while it is pressed |
| key outline on accent | `#8fa230` | the key hint on the accent button |
| `--card` | `#f1f2ea` | playing-card faces |
| suits | `#15170f` spades · `#e0443e` hearts · `#2f6fe0` diamonds · `#1f9a54` clubs | four-colour deck |

Rules: flat fills only (no colour blends of any kind), no glow, no blurred shadows, no shadows at all. Surfaces are separated by one step in lightness or by a 1px hairline. The area under the chart line is the accent at 7% opacity, flat. Win and loss are told apart by fill, not by a second colour: lime and filled means winning, grey and outlined means losing. Poker room names never appear in the interface.

## Type

**SF Pro** for everything, **SF Mono** for counters and axes. Named by family with the system stack after them, so a published build falls back to the system fonts:

- Sans: `"SF Pro","SF Pro Display","SF Pro Text",-apple-system,BlinkMacSystemFont,"Segoe UI Variable","Segoe UI",system-ui,sans-serif`
- Mono: `"SF Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace`

Tabular figures everywhere (`font-feature-settings:"tnum"`), so counters do not jitter.

| Role | Size / weight | Notes |
|---|---|---|
| Giant number (win rate, "4 of 5") | 108 / 700, −0.02em, line-height .86 | accent when positive, `--text` when negative; unit 20 / 500 in `--text-2` |
| Editor headline | 36 / 700, −0.006em | always two lines: hands and raises on the first, bluffs on the second |
| Card title, Play headline | 31 / 700, −0.004em | "Granite v12", "Granite bets 8 bb." |
| Match score | 52 / 700 | accent |
| Bot name on a card | 24 / 700 | version in `--text-3` / 500 |
| Statement next to the number | 19 / 600 | with a 14 / 400 line under it |
| Big slider title, Match row name | 19 / 600 | |
| Style words | 17 / 600 | "Tight. Patient. Predictable." |
| Slider title, settings row | 15.5 / 500 | |
| Body | 15 / 400, line-height 1.45 | `--text-2` |
| Buttons | 16 / 600 (actions), 15 / 600 (secondary), 14.5 / 600 (accent) | |
| Tabs, pills | 14 / 500, 13.5 / 500 | |
| Hints, status line | 12.5 / 400 | `--text-3` |
| Labels | 11 / 600, uppercase, +0.1em | `--text-3` |
| Mono: axes, counters, stacks, key hints | 11.5–12.5 / 400–500 | |
| Playing-card rank | 26 / 34 / 40, weight 700 | small, board and hole cards |

## Layout and radii

- Window 1280×800, frameless, Windows 11 controls on the right (46×52 hit areas).
- Top bar 52px with a hairline under it: mark, name, five tabs (Evolve, Play, Bots, Match, Editor), Settings on the right, window controls. The active tab is `--text` with a 6px accent square in front of it.
- Content area 704px, padding 22 / 24 / 6. Status line 44px at the bottom of every screen.
- Evolve, Play, Editor and Settings share one split: a 360px card on the left, 26px gap, 846px open column on the right. Bots and Match use the full 1232px width.
- Radii: cards and the mat 14, buttons and pills 12, select boxes 10, avatar tiles 12 on a 46 unit tile, playing cards 8 to 10, key hints 7, slider tracks 3 to 4, toggles 12.

## Screens (`design/app.html#screen=<id>`)

| id | Screen | The one main thing | Purpose |
|---|---|---|---|
| `evolve` | Evolve (main, approved) | The win rate and its chart | Left card: the bot, its sentence, four sliders with session-1 ticks, "Watch it play". Right: status and Pause, +4.1 bb/100, "Granite is beating the table", the win-rate-by-session chart (session 40 of 60, first winning session 19), the five rooms as pills (▲ beating, ▽ still losing to) |
| `play` | Play | One hand | Left card: what just happened in one sentence, three action buttons with key hints, a one-line reminder of how the bot was built, the match score. Right: the bot's seat, the mat with the pot and the board, your seat, and a row to change the opponent |
| `bots` | Bots | Six cards | Your bot and the five player types: pixel face, name, three style words, one sentence, four small slider bars, and whether your bot is beating it |
| `match` | Match | Five bars | "4 of 5", then one row per player type: face, name, why, a bar from the break-even line (lime to the right, outlined to the left) and the chips won from it in bb/100. The five add up to the win rate |
| `editor` | Editor | Four sliders | Left card: six presets. Right: the bot as a two-line sentence, then the four sliders at full width with plain end labels and generation-1 ticks. While a run is going the sliders move by themselves; Pause hands them back |
| `settings` | Settings | A short list | Left card: "Your seat at the table." and three statements (works at PokerStars and GGPoker, also 888poker, partypoker and Winamax, up to 6 tables at the same time). Right: live play (tables at the same time, hands per session, sessions per run, seed, threads), tables (show cards, four-colour deck, buy-in) and data (folder, update check) |

Demos for GIFs: `#screen=evolve&demo=evolve`, `#screen=play&demo=play`, `#screen=editor&demo=editor`, all driven by `window.__seek(t, dur)`.

Every screen carries the same status line: "Live at PokerStars, GGPoker, 888poker, partypoker and Winamax."

## Components

- **Mark** — a rounded head with two square eyes and a straight mouth, 2px accent stroke on a 24 unit grid. `assets/logo.svg` is the same face as a solid tile: the 512 tile is the head, eyes and mouth are cut in `--acc-ink`.
- **Avatar** — a 5×5 pixel face on a `--panel-2` tile with a `--line-2` outline, one pattern per bot, all in `--cream`.
- **Slider** — 6px track (8px in the Editor), `--cream` fill, a 22px knob (28px in the Editor) with a 4px ring in the surface colour, and a 2px tick that marks generation 1. The value on the right is always a word ("About 1 in 4", "Often", "Rarely", "Not easily").
- **Sentence** — one clause per slider for hands, raises and bluffs. A line can only break between clauses.
- **Chart** — one 2.5px accent line with the area under it at 7%, three grid lines (+4, 0, −4), the break-even line one step brighter, a dashed line down from the current generation, an open dot at the first winning generation, a solid dot at the current one, mono axis labels.
- **Pills** — 36px, `--panel`, 1px `--line-2`. With ▲ or ▽ on Evolve; with the accent square when selected on Play.
- **Buttons** — accent (40px, Pause), secondary (50px, label left and icon right), action (56px, label left and key hint right; dimmed while it is not your turn; darker while pressed).
- **Playing cards** — `--card` face, rank top left in the suit colour, a small suit under it and a large one bottom right; suits are inline SVG paths. Backs are `--panel-2` with the mark in `--line-2`. Empty board places are dashed outlines.
- **Mat** — a `--panel` rectangle with the pot (accent) above five card places. Seats sit above and below it: face, name and stack on the left of the cards, the last action on the right. No oval, no felt.
- **Match bar** — 16px, radius 4, from a 1px `--zero` rule; filled accent to the right for a win, 1.5px `--lose` outline to the left for a loss.
- **Settings row** — 56px with a hairline above; the control on the right is a select box, a toggle (40×24, accent when on) or a mono value.
- **Status line** — a check circle, the live-rooms statement, and on the right a mono counter of hands played.

## Motion

- **Evolve demo (7 s).** The run plays from generation 1 to 40 in 5 s at a steady pace: the line grows, the number steps through each generation and turns from `--text` to the accent at generation 19, the sentence and the slider words change, the knobs glide away from their ticks, pills flip from ▽ to ▲ (Rock at 8, Calling station at 13, Maniac at 17, TAG at 28), the hand counter adds 250,000 per generation. One second on the screenshot state, then a 0.7 s rewind to generation 1.
- **Play demo (7 s).** One hand from the flop: bet 4, call, turn, check, river, the bot bets 8, call, the bot's cards flip, the pot slides to your stack and the match score counts from +12 to +27. The cursor presses "Deal the next hand", the table dips out and the first frame comes back in.
- **Editor demo (6 s).** The same run seen from the sliders: four knobs move, words and the headline follow, then the rewind.
- All three loops are seamless: the state at `t = dur` equals the state at `t = 0`.
- **Banner (8 s, CSS keyframes only).** A flat cover slides off the chart from left to right, a dot rides the line with one keyframe per generation, and the big number steps through fourteen values. Everything fades and resets in the last 8% of the loop.

## Assets and rendering

- From the workspace root: `python _design-system/render.py sparkbot-poker-auto-bot` (one job: `... sparkbot-poker-auto-bot <job>`). From inside the repo: `python design/render.py .` The copy in `design/render.py` is unchanged. Both read `design/render.json`: 6 screenshots at 2x, 3 GIFs at 960px and 15 fps, `assets/banner.png` (1280×400 at 2x, frozen at t = 6 s) and `assets/social-preview.png` (1280×640).
- `python design/marketing/gen_banner.py` writes `assets/banner.svg` (animated, system font stack, no scripts) and `design/marketing/banner.html` (the same drawing with the app's font stack, the source of `banner.png`). Run it before rendering if the banner changes.
- `python _design-system/make_ico.py sparkbot-poker-auto-bot` (from the workspace root) writes `assets/icon.ico` from `assets/logo.svg` in ten sizes, 16 to 256px.
- One data set feeds everything: `WR` (win rate of generations 1 to 40) and `DNA` (the four sliders of each generation) at the top of the script in `design/app.html`. The same `WR` list is repeated in `gen_banner.py` and `marketing/social.html`. Change it in all three.

| File | Source | Size |
|---|---|---|
| `assets/screenshots/sparkbot-live-win-rate-chart.png` | `#screen=evolve` | 2560×1600 |
| `assets/screenshots/sparkbot-live-table-hand.png` | `#screen=play` | 2560×1600 |
| `assets/screenshots/sparkbot-player-type-profiles.png` | `#screen=bots` | 2560×1600 |
| `assets/screenshots/sparkbot-results-by-player-type.png` | `#screen=match` | 2560×1600 |
| `assets/screenshots/sparkbot-bot-editor-style-sliders.png` | `#screen=editor` | 2560×1600 |
| `assets/screenshots/sparkbot-settings-live-play.png` | `#screen=settings` | 2560×1600 |
| `assets/gifs/sparkbot-win-rate-by-session.gif` | `#screen=evolve&demo=evolve` | 960×600, 7 s |
| `assets/gifs/sparkbot-live-hand-demo.gif` | `#screen=play&demo=play` | 960×600, 7 s |
| `assets/gifs/sparkbot-style-sliders-demo.gif` | `#screen=editor&demo=editor` | 960×600, 6 s |

## Fonts and images

- The Apple fonts (SF Pro, SF Mono) are used for the renders only and are **not in this repo**. The HTML and CSS name the families and nothing else: there are no font files, no font-face rules and no web-font links here. At render time `render.py` adds a local stylesheet that lives outside the repo (see its docstring: the `APPLE_FONTS_CSS` environment variable, or the font folder next to the repos). Without it the pages fall back to the system stack, which is what a published build shows on Windows and Linux.
- Apple licenses these fonts for mock-ups of software that runs on Apple platforms. SparkBot also targets Windows and Linux, so decide before publishing whether to keep these renders or re-render with the system fonts.
- Everything else is drawn in HTML and inline SVG: the mark, the pixel faces, the playing cards and suits, the chart, the icons. There are no photographs and no third-party images in this repo, and no screenshots of any poker client.
- `assets/banner.svg` uses `-apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif` and no external resources.

## Verify before publishing

1. **The example run is illustrative.** The win rates of sessions 1 to 40 (−6.0 to +4.1 bb/100, first winning session 19), the slider values per session, the sessions at which each player type is first beaten (8, 13, 17, 28) and the per-type split (+2.3, +1.6, +0.5, +0.2, −0.5) were written for the design, not produced by a real run. Replace them with a real run in `design/app.html`, `gen_banner.py`, `marketing/social.html`, README.md (experiment log, generation table, match table, at-a-glance), the translated READMEs, llms.txt and the bug-report placeholder, then re-render.
2. **The method is a plan.** 24 copies per session, 25 versions × 10,000 hands = 250,000 hands, the same kind of tables for every version, the best five averaged, 60 sessions (15,000,000 hands). Make the README, llms.txt and CHANGELOG match what the engine really does.
3. **"Same seed, same run"** only holds if the simulation is deterministic regardless of the number of processor threads. Test it before keeping the sentence.
4. **Player-type slider values** (Rock 12·22·4·78, Maniac 82·90·74·12, Calling station 68·10·6·6, TAG 22·66·24·46, Shark 30·62·38·44) and the "how to beat it" lines are general poker heuristics. Check them against real results of the engine, in particular that the Shark is in fact the hardest of the five.
5. **Words for slider positions.** "About 1 in 4" is shown for 22 to 28, "Often" for 55 to 79, and so on (`WORD` and `sentence` in `app.html`). Tie them to what the bot really does, for example the share of hands it voluntarily plays at a six-seat table.
6. **Heads-up play with six-seat sliders.** A bot that plays one hand in four at a six-seat table must play more hands heads-up or it is trivially beaten. Decide how the sliders translate to two players and say so in the Editor or the README.
7. **The Play hand** was checked with a script: A♣ Q♥ against K♥ Q♠ on Q♦ 8♠ 3♣ 7♥ 2♠ is a pair of queens each and the ace kicker wins; stacks plus pot equal 200 bb at every step (112/88 → 127/73).
8. **Room rules (late 2026)** in README section 9 and the FAQ come from secondary sources: GGPoker bans all third-party software beside its client (announced 15 Oct 2026, detection from 1 Dec 2026); CoinPoker bans HUDs, trackers, solvers and trainers (from 9 Jun 2026); WPT Global prohibits third-party software; partypoker is reported to ban solvers and equity tools while its client runs; PokerStars permits only the tools on its published list. Re-check each room's own pages the week you publish.
9. **Comparison table.** PokerSnowie "paid", Advanced Poker Training "paid" and "tells you which of your plays were mistakes", PokerTH "free", "open source" and "Windows, macOS and Linux": confirm on each product's site. The dots are things that were not checked.
10. **Product facts that do not exist yet:** release asset names, system requirements (4 GB RAM, 200 MB disk), the data folder (`Documents/SparkBot`), bots as JSON files, runs in SQLite, room connections for live play and the update check being the only network requests.
11. **Package IDs and listings** (`SparkBot.SparkBot` on winget, `sparkbot` on Scoop and Homebrew, `io.github.Rivetsestation.SparkBot` on Flathub, an itch.io page) do not exist until you submit them.
12. **The name.** Search for existing products and trademarks called "SparkBot" before publishing.
13. **Communities and legal remarks in REPO_SETUP.md** (subreddit names, the Two Plus Two software section, Poker-Red, EducaPoker, PokerGuru, Pantip, and the notes on the law in India, mainland China, Thailand and Arab countries) were written from memory. Check each before posting.
14. **Help links:** begambleaware.org, gamcare.org.uk and 1-800-GAMBLER (US) were not opened from this machine.
