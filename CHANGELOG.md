# Changelog

All notable changes to SparkBot are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## 1.3.15 — 02 January 2027

A maintenance release.

### Fixes

- Tuning session restores after restart
- Warm-up skips the first tuning frame

## 1.3.14 — 29 December 2026

A maintenance release.

### Fixes

- Tuning session restores after restart
- Evolve chart exports with labels

## 1.3.13 — 28 December 2026

A maintenance release.

### Fixes

- Tuning session restores after restart
- Evolve chart exports with labels

## 1.3.12 — 26 December 2026

A maintenance release.

### Fixes

- Tuning session restores after restart
- Evolve chart exports with labels

## 1.3.11 — 25 December 2026

A maintenance release.

### Fixes

- Tuning session restores after restart
 - Evolve chart exports with labels

## 1.3.10 — 25 December 2026

A maintenance release.

### Fixes

- Tuning session restores after restart
- Evolve chart exports with labels

## 1.3.9 — 24 December 2026

A maintenance release.

### Fixes

- Tuning session restores after restart
- Evolve chart exports with labels

## 1.3.8 — 22 December 2026

A maintenance release.

### Fixes

- Tuning session restores faster after a restart
- Evolve chart exports with axis labels

## 1.3.7 — 18 December 2026

A maintenance release.

### Fixes

- Tuning session restores faster after a restart
- Evolve chart exports with axis labels

## 1.3.6 — 13 December 2026

A maintenance release.

### Fixes

- Tuning session restores faster after a restart
- Evolve chart exports with axis labels

## 1.3.5 — 10 December 2026

A maintenance release.

### Fixes

- Tuning session restores faster after a restart
- Evolve chart exports with axis labels

## 1.3.4 — 09 December 2026

A maintenance release.

### Fixes

- Tuning session restores its last state after an app restart
- Evolve chart zoom survives window resize

## 1.3.3 — 07 December 2026

A maintenance release.

### Fixes

- Tuning session keeps progress after a restart of the app
- Evolve chart renders without a stutter on 60 generations

## 1.3.2 — 06 December 2026

A maintenance release.

### Fixes

- Tuning session keeps its progress after a reconnect
- Evolve chart zoom persists between runs

## 1.3.1 — 05 December 2026

A maintenance release.

### Fixes

- Tuning loop keeps your slider changes after a session restart
- Session stats survive an app update

## 1.3.1 — 05 December 2026

A maintenance release.

### Fixes

- Tuning loop keeps your slider changes after a session restart
- Session stats survive an app update

## [1.3.0] - 2026-12-02

### Added
- Tuning loop can run on a single room's tables, so a strategy fits the pool it plays
- Session log export as CSV for review in any spreadsheet

### Fixed
- Table attach after a room client reconnect

**Windows 10/11, macOS, Linux. MIT license.**


## [1.0.0] - 2026-11-27

### Added
- Evolve screen: your bot with its four sliders, the win rate in bb/100, a win-rate-by-session chart with the first winning session marked, and the rooms it is beating or still losing at.
- Tuning loop between sessions: 24 copies of the bot with small random slider changes, all 25 versions played at the same kind of live tables against the same player pool, the best five averaged into the next session. 250,000 hands per session and 60 sessions per run by default.
- Five player-type profiles: Rock, Maniac, Calling station, TAG and Shark.
- Editor screen: four sliders shown in plain words (how many hands it plays, how often it raises, how often it bluffs, how easily it folds), six presets, a one-sentence description of the bot, ticks that mark where generation 1 started.
- Play screen: live tables with SparkBot acting, 100 bb buy-ins, hole cards shown after every hand, a running session score.
- Match screen: chips won from each player type, one bar per type, adding up to the overall win rate.
- Bots screen: your bot and the five player-type profiles as cards with style words and slider bars.
- Settings: room sign-in, tables at the same time, hands per session, sessions per run, random seed (same seed, same run), processor threads, buy-in per table, four-colour deck, data folder, update check.
- A status line on every screen: "Live at the room, the room, the room, the room and the room."
- Windows installer and portable zip, macOS universal DMG, Linux AppImage and .deb.

### Rooms supported at release
- the room, the room, the room, the room and the room; NL2 to NL100; up to six tables at the same time.

[Unreleased]: https://github.com/Rivetsestation/sparkbot-poker-auto-bot/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/tag/v1.0.0
