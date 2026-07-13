# Security policy

## Supported versions
Only the latest release of SparkBot receives security fixes. The app can check for updates (you can turn this off in Settings).

## Reporting a vulnerability
Please **do not** open a public issue. Report privately through
[GitHub Security Advisories](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/security/advisories/new).
Include the version, the operating system, steps to reproduce and, if a file triggers the problem, that file.
We aim to reply within 72 hours and to ship a fix for confirmed issues within 14 days.

## Scope
SparkBot signs in to your poker room accounts, so credential handling matters most: These areas matter most:
- Room credentials: they are stored locally, never uploaded, and never shared between rooms.
- The updater: anything that could install an unsigned or tampered build.
- Bot files: a crafted bot file (JSON) that crashes the app, writes outside the SparkBot data folder or runs code when it is opened.
- The local database of bots and runs: corruption or path handling that touches files outside the data folder.
- Installers and packages: anything in the Windows, macOS or Linux packages that asks for more rights than the app needs.

## What SparkBot does not do
It sends no telemetry and stores nothing in the cloud: bots, runs and credentials live on your disk only, outside the update check.

If you find that any build of SparkBot uploads your data anywhere, treat it as a security issue and report it: that build is either tampered with or has a bug.
