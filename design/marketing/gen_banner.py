"""Writes the README hero in two forms from one description:

  assets/banner.svg              animated SVG for the README (CSS keyframes only, no scripts, system font stack)
  design/marketing/banner.html   the same drawing with the app's font stack, rendered to assets/banner.png

Run from the repo root:  python design/marketing/gen_banner.py
The curve is the run shown on the Evolve screen (design/app.html, const WR): 40 generations, -6.0 to +4.1 bb/100.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

WR = [-6.0, -5.8, -5.1, -5.6, -5.3, -5.0, -5.4, -4.6, -4.1, -3.6, -4.2, -3.5, -3.4, -2.0, -1.7, -2.1, -0.5, -0.1, 0.1, 0.4,
      0.3, 0.6, 1.5, 1.3, 1.8, 2.1, 2.2, 2.8, 3.0, 3.6, 3.4, 3.7, 3.6, 3.9, 3.8, 3.7, 3.9, 3.9, 3.9, 4.1]
N = len(WR)                      # 40 generations
FIRST_WIN = next(i for i, v in enumerate(WR) if v > 0) + 1   # generation 19

BG, LINE, ZERO = "#0c0d0a", "#252920", "#4a5040"
TEXT, TEXT2, TEXT3, ACC = "#eff1e7", "#a9ae9c", "#6d7264", "#d7f24a"

W, H = 1280, 400
X0, X1, Y0, PX = 64, 1216, 300, 14          # chart: left, right, y of break-even, pixels per bb/100
DUR = 8                                     # seconds per loop
P0, P1, P_OUT, P_BACK = 6.0, 56.0, 92.0, 95.0   # % of the loop: draw starts, draw ends, fade starts, reset


def x(g): return X0 + (g - 1) * (X1 - X0) / (N - 1)
def y(v): return Y0 - v * PX
def pct(g): return P0 + (P1 - P0) * (g - 1) / (N - 1)
def num(v): return ("−" if v < 0 else "+") + f"{abs(v):.1f}"
def f(n): return f"{n:.2f}".rstrip("0").rstrip(".")      # keyframe offsets in %, two decimals (steps are 0.01% apart)


def build(font, mono):
    pts = [(x(g), y(WR[g - 1])) for g in range(1, N + 1)]
    line = " ".join(("M" if i == 0 else "L") + f"{px:.1f} {py:.1f}" for i, (px, py) in enumerate(pts))
    area = f"{line} L{X1} {H} L{X0} {H} Z"

    # the dot rides the curve: one keyframe per generation, linear in between, in step with the curtain
    dot = [f"0%,{f(P0)}%{{transform:translate({pts[0][0]:.1f}px,{pts[0][1]:.1f}px)}}"]
    dot += [f"{f(pct(g))}%{{transform:translate({pts[g - 1][0]:.1f}px,{pts[g - 1][1]:.1f}px)}}" for g in range(2, N)]
    dot += [f"{f(P1)}%,{f(P_BACK)}%{{transform:translate({pts[-1][0]:.1f}px,{pts[-1][1]:.1f}px)}}",
            f"{f(P_BACK + .01)}%,100%{{transform:translate({pts[0][0]:.1f}px,{pts[0][1]:.1f}px)}}"]

    # the big number steps through the generations
    steps = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40]
    css_n, txt_n = [], []
    for i, g in enumerate(steps):
        a = 0.0 if i == 0 else pct(g)
        b = pct(steps[i + 1]) if i + 1 < len(steps) else P_OUT
        if i == 0:      # first value: shown at the start, fades back in at the very end of the loop
            kf = f"0%,{f(b - .01)}%{{opacity:1}}{f(b)}%,{f(P_BACK + 1)}%{{opacity:0}}100%{{opacity:1}}"
        elif i + 1 == len(steps):   # last value: holds, then fades out
            kf = f"0%,{f(a - .01)}%{{opacity:0}}{f(a)}%,{f(P_OUT)}%{{opacity:1}}{f(P_BACK)}%,100%{{opacity:0}}"
        else:
            kf = f"0%,{f(a - .01)}%{{opacity:0}}{f(a)}%,{f(b - .01)}%{{opacity:1}}{f(b)}%,100%{{opacity:0}}"
        css_n.append(f".n{i}{{animation-name:n{i}}}@keyframes n{i}{{{kf}}}")
        v = WR[g - 1]
        txt_n.append(f'<text class="a n{i}" x="{X1}" y="172" text-anchor="end" font-size="116" font-weight="700" '
                     f'fill="{ACC if v > 0 else TEXT}" letter-spacing="-2" opacity="{1 if i == 0 else 0}">{num(v)}'
                     f'<tspan font-size="24" font-weight="500" fill="{TEXT2}" letter-spacing="0" dx="12">bb/100</tspan></text>')

    travel = X1 - X0 + 14
    style = f"""
    text{{font-family:{font};font-variant-numeric:tabular-nums}}
    .m{{font-family:{mono}}}
    .a{{animation-duration:{DUR}s;animation-iteration-count:infinite;animation-timing-function:linear}}
    .o{{transform-box:view-box}}
    .cur{{animation-name:cur}}@keyframes cur{{0%,{f(P0)}%{{transform:translateX(0)}}{f(P1)}%,{f(P_BACK)}%{{transform:translateX({travel}px)}}{f(P_BACK + .01)}%,100%{{transform:translateX(0)}}}}
    .plot{{animation-name:plot}}@keyframes plot{{0%,{f(P_OUT)}%{{opacity:1}}{f(P_BACK)}%{{opacity:0}}{f(P_BACK + 1)}%,100%{{opacity:1}}}}
    .dot{{animation-name:dot}}@keyframes dot{{{''.join(dot)}}}
    .d0{{animation-name:d0}}@keyframes d0{{0%,{f(pct(FIRST_WIN) - .01)}%{{opacity:1}}{f(pct(FIRST_WIN))}%,{f(P_BACK + 1)}%{{opacity:0}}100%{{opacity:1}}}}
    .d1{{animation-name:d1}}@keyframes d1{{0%,{f(pct(FIRST_WIN) - .01)}%{{opacity:0}}{f(pct(FIRST_WIN))}%,{f(P_OUT)}%{{opacity:1}}{f(P_BACK)}%,100%{{opacity:0}}}}
    {''.join(css_n)}
  """
    mark = (f'<g transform="translate(64 40) scale(1.5)"><rect x="2" y="4" width="20" height="17" rx="5" fill="none" stroke="{ACC}" stroke-width="2"/>'
            f'<rect x="7.5" y="10" width="3" height="3" rx=".6" fill="{ACC}"/><rect x="13.5" y="10" width="3" height="3" rx=".6" fill="{ACC}"/>'
            f'<path d="M9 16.5h6" stroke="{ACC}" stroke-width="2" stroke-linecap="round"/></g>')
    off = (f'<g transform="translate(64 261)" fill="none" stroke="{TEXT3}" stroke-width="1.6"><circle cx="8" cy="8" r="7"/><path d="M3.1 12.9 12.9 3.1"/></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">SparkBot: an auto-play poker bot for live tables. Tune it, it plays for you.</title>
  <desc id="d">A win-rate chart climbs over 40 live sessions at PokerStars, GGPoker and 888poker, from minus 6.0 to plus 4.1 big blinds per 100 hands. SparkBot plays the tables while you are away.</desc>
  <style>{style}</style>
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <g class="a plot">
    <path d="{area}" fill="{ACC}" fill-opacity=".07"/>
    <path d="{line}" fill="none" stroke="{ACC}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  </g>
  <rect class="a o cur" x="{X0}" y="214" width="{W}" height="{H - 214}" fill="{BG}"/>
  <line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="{ZERO}"/>
  <text class="m" x="{X1}" y="{Y0 + 26}" text-anchor="end" font-size="17" fill="{TEXT3}">break-even</text>
  <g class="a o dot"><circle class="a d0" r="8.5" fill="{TEXT}" stroke="{BG}" stroke-width="4"/><circle class="a d1" r="8.5" fill="{ACC}" stroke="{BG}" stroke-width="4" opacity="0"/></g>
  {mark}
  <text x="112" y="68" font-size="27" font-weight="600" fill="{TEXT}">SparkBot</text>
  <text x="64" y="142" font-size="47" font-weight="700" fill="{TEXT}">Tune a bot. Evolve it.</text>
  <text x="64" y="196" font-size="47" font-weight="700" fill="{TEXT}">Play against it.</text>
  <text x="64" y="244" font-size="21" fill="{TEXT2}">Auto-play poker bot for live tables · Windows, macOS and Linux</text>
  {off}
  <text x="90" y="275" font-size="18" fill="{TEXT3}">Plays for you at PokerStars, GGPoker, 888poker, partypoker and Winamax.</text>
  {''.join(txt_n)}
  <text x="{X1}" y="206" text-anchor="end" font-size="19" fill="{TEXT2}">win rate by generation</text>
</svg>
"""


SYSTEM = "-apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif"
SYSTEM_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
APP = '"SF Pro","SF Pro Display","SF Pro Text",-apple-system,BlinkMacSystemFont,"Segoe UI Variable","Segoe UI",system-ui,sans-serif'
APP_MONO = '"SF Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'


def tidy(s):   # drop trailing zeros the formatter left in attribute values
    import re
    return re.sub(r"(\d\.\d*?[1-9])0+(?=[\"\s<])", r"\1", s)


svg = tidy(build(SYSTEM, SYSTEM_MONO))
(ROOT / "assets" / "banner.svg").write_text(svg, encoding="utf-8")
html = ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<title>SparkBot — README banner 1280×400 (source of assets/banner.png; written by gen_banner.py)</title>\n"
        "<style>html,body{margin:0;width:1280px;height:400px;overflow:hidden;background:#0c0d0a}svg{display:block}</style>\n"
        "</head>\n<body>\n" + tidy(build(APP, APP_MONO)) + "</body>\n</html>\n")
(ROOT / "design" / "marketing" / "banner.html").write_text(html, encoding="utf-8")
print("banner.svg", len(svg), "bytes; banner.html", len(html), "bytes")
