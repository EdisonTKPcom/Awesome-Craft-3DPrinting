#!/usr/bin/env python3
"""Workshop-and-printer pixel banner for Awesome Craft 3DPrinting. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "I": ["111", "010", "010", "010", "111"],
    "N": ["101", "111", "111", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "3": ["110", "001", "010", "001", "110"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.extrude{animation:extrude 1.8s steps(2) infinite}
@keyframes extrude{0%,100%{opacity:.4}50%{opacity:1}}
.heat{animation:heat 1.1s steps(2) infinite}
@keyframes heat{0%,100%{opacity:.5}50%{opacity:1}}
</style>
"""

# Workshop wall, warm dusk
wall = ["#1a120c", "#221810", "#2a1c12", "#322014", "#3a2416", "#422818", "#4a2c1a"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
# floor
r(0, 28, W, 6, "#1c1410")
r(0, 28, W, 1, "#3b2a1e")

# Back shelf / pegboard
r(2, 10, 22, 16, "#3f2a1c")
r(2, 10, 22, 1, "#6b4423")
# tools hanging
r(4, 12, 1, 5, "#94a3b8")
r(4, 12, 3, 1, "#64748b")
r(9, 12, 1, 6, "#f59e0b")
r(8, 17, 3, 1, "#b45309")
r(14, 12, 2, 2, "#fb7185", "tw")
r(18, 13, 3, 1, "#64748b")
r(19, 14, 1, 4, "#475569")
# boxes on lower shelf
r(4, 20, 6, 4, "#a16207")
r(11, 21, 5, 3, "#7c2d12")
r(17, 20, 5, 4, "#365314")

# Title: CRAFT 3DPRINTING
title = "CRAFT 3DPRINTING"
tx, ty = 16, 2


def glyph(ch, x, y, col="#fff7ed"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#fff7ed")

# Status LEDs under the title
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#fb923c", "#67e8f9", "#fde68a", "#86efac"][i % 4]
    r(x, 8, 1, 1, col, cls)

# Workbench
r(28, 26, 70, 2, "#78350f")
r(28, 28, 70, 5, "#3b1c14")
r(28, 28, 70, 1, "#9a3412")

# Filament spool on the left of the bench
r(30, 18, 8, 8, "#1e293b")
r(31, 19, 6, 6, "#0f172a")
r(33, 21, 2, 2, "#334155")
# wound filament
r(31, 20, 6, 1, "#f97316", "pulse")
r(31, 23, 6, 1, "#ea580c")
r(32, 19, 1, 6, "#fb923c")
r(35, 19, 1, 6, "#c2410c")
# filament path
r(38, 21, 8, 1, "#f97316")
r(45, 15, 1, 7, "#f97316")
r(45, 14, 10, 1, "#f97316")

# Cartesian printer frame on the bench
# uprights
r(50, 11, 2, 15, "#64748b")
r(78, 11, 2, 15, "#64748b")
# top beam
r(50, 11, 30, 2, "#94a3b8")
# base / bed frame
r(50, 24, 30, 2, "#475569")
# print bed
r(54, 23, 22, 2, "#e2e8f0")
r(55, 23, 20, 1, "#cbd5e1")
# printed part on the bed (a small stepped object, not a logo)
r(62, 20, 6, 3, "#22d3ee")
r(63, 18, 4, 2, "#67e8f9")
r(64, 17, 2, 1, "#a5f3fc", "glow")

# X gantry
r(52, 13, 26, 2, "#cbd5e1")
# print head
r(63, 13, 5, 4, "#334155")
r(64, 17, 3, 1, "#fb923c", "heat")
r(65, 18, 1, 1, "#fde68a", "extrude")
# nozzle glow
r(65, 16, 1, 1, "#f97316", "glow")

# Small control box to the right of the printer
r(84, 18, 10, 8, "#111827")
r(84, 18, 10, 1, "#22d3ee")
# screen
r(86, 20, 6, 4, "#082f49")
r(87, 21, 4, 1, "#22d3ee", "led")
r(87, 23, 2, 1, "#86efac", "led2")
# knobs
r(86, 25, 1, 1, "#94a3b8")
r(91, 25, 1, 1, "#f59e0b")

# Status bar
out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#fdba74">'
    f"&gt; bed heated, layer 1 of 142"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-3dprinting.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
