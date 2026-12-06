# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The mill board as it is: a wooden board with its three squares, every
point numbered, the white and black pieces, Emkay's last move marked (a ring
where it went, a dashed line from where it came, a cross where it took),
and the pieces still to place beside it. One plain SVG - 800 x 500 lying,
480 x 960 standing - no scripts, no filters."""
from xml.sax.saxutils import escape

from .engine import MILLS, POINTS, at, count

BG = "#17110c"
FONT = "font-family=\"DejaVu Sans, Arial, sans-serif\""
GOLD = "#f6c453"


def _defs():
    return ('<defs>'
            '<linearGradient id="wood" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9a466"/>'
            '<stop offset="0.5" stop-color="#c68e52"/><stop offset="1" stop-color="#a8723c"/></linearGradient>'
            '<radialGradient id="pw" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffffff"/>'
            '<stop offset="0.6" stop-color="#ece6d8"/><stop offset="1" stop-color="#c9c0ab"/></radialGradient>'
            '<radialGradient id="pb" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#7a7a88"/>'
            '<stop offset="0.45" stop-color="#2b2b33"/><stop offset="1" stop-color="#0c0c10"/></radialGradient>'
            '<radialGradient id="glow" cx="30%" cy="10%" r="90%"><stop offset="0" stop-color="#4a3420" stop-opacity="0.7"/>'
            f'<stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>'
            '</defs>')


def _piece(x, y, r, side):
    rim = "#8a8170" if side == "w" else GOLD
    return (f'<circle cx="{x:.1f}" cy="{y + r * 0.15:.1f}" r="{r:.1f}" fill="#000" fill-opacity="0.35"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#p{side})" stroke="{rim}" stroke-width="{r * 0.09:.1f}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.62:.1f}" fill="none" stroke="{rim}" stroke-opacity="0.55" '
            f'stroke-width="{r * 0.06:.1f}"/>')


def _board(g, x0, y0, size):
    cell = size / 7.5
    pos = {p: (x0 + (c + 0.75) * cell, y0 + (r + 0.9) * cell) for p, (c, r) in POINTS.items()}
    out = [f'<rect x="{x0}" y="{y0}" width="{size}" height="{size}" rx="{size * 0.04:.0f}" fill="url(#wood)" '
           f'stroke="#6b4423" stroke-width="4"/>']
    for m in MILLS:
        (xa, ya), (xc, yc) = pos[m[0]], pos[m[2]]
        out.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xc:.1f}" y2="{yc:.1f}" stroke="#3b2412" '
                   f'stroke-width="{max(3, size / 120):.1f}" stroke-linecap="round"/>')
    board = g["board"]
    last = g.get("last")
    for p, (x, y) in pos.items():
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{cell * 0.13:.1f}" fill="#3b2412"/>')
    if last and last[0]:
        (xa, ya), (xb, yb) = pos[last[0]], pos[last[1]]
        out.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{GOLD}" '
                   f'stroke-width="{cell * 0.07:.1f}" stroke-dasharray="{cell * 0.12:.1f} {cell * 0.1:.1f}"/>')
    for p, (x, y) in pos.items():
        side = at(board, p)
        if side:
            out.append(_piece(x, y, cell * 0.34, side))
    if last:
        x, y = pos[last[1]]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{cell * 0.44:.1f}" fill="none" stroke="{GOLD}" '
                   f'stroke-width="{cell * 0.06:.1f}"/>')
        if last[2]:
            x, y = pos[last[2]]
            d = cell * 0.2
            out.append(f'<path d="M{x - d:.1f} {y - d:.1f} L{x + d:.1f} {y + d:.1f} M{x + d:.1f} {y - d:.1f} '
                       f'L{x - d:.1f} {y + d:.1f}" stroke="#d6453d" stroke-width="{cell * 0.08:.1f}" stroke-linecap="round"/>')
    fs = cell * 0.22
    for p, (x, y) in pos.items():
        # the number just above the point, to the side away from the board's middle
        c, r = POINTS[p]
        dx = cell * (0.32 if c > 3 or (c == 3 and r > 3) else -0.32)
        tx, ty = x + dx, y - cell * 0.36
        out.append(f'<rect x="{tx - fs * 0.75:.1f}" y="{ty - fs * 0.85:.1f}" width="{fs * 1.5:.1f}" height="{fs * 1.1:.1f}" '
                   f'rx="{fs * 0.3:.1f}" fill="#f3dfbf" fill-opacity="0.85"/>')
        out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="{fs:.0f}" '
                   f'font-weight="bold" fill="#3b2412" {FONT}>{p}</text>')
    return "".join(out)


def _hand(x, y, n, side, r, per_row=9):
    return "".join(_piece(x + (i % per_row) * r * 2.3, y + (i // per_row) * r * 2.3, r, side) for i in range(n))


def _player(g, words, side, x, y, w, name):
    panel = words.get("panel", {})
    on_board = count(g["board"], side)
    hand = g["hand"][side]
    out = [_piece(x + 18, y, 16, side),
           f'<text x="{x + 44}" y="{y + 8}" font-size="24" font-weight="bold" fill="#f3e6d3" {FONT}>{escape(name)}</text>',
           f'<text x="{x + w}" y="{y + 9}" text-anchor="end" font-size="30" font-weight="bold" fill="#f3e6d3" {FONT}>'
           f'{on_board + hand}</text>']
    if hand:
        out.append(_hand(x + 12, y + 40, hand, side, 11))
        out.append(f'<text x="{x + 12 + min(hand, 9) * 25.3 + 4}" y="{y + 45}" font-size="14" fill="#c9a77c" {FONT}>'
                   f'{escape(panel.get("to_place", ""))}</text>')
    return "".join(out)


def _banner(g, words, x, y, w):
    panel = words.get("panel", {})
    if g.get("over"):
        text, colour = panel.get(g["over"], ""), GOLD if g["over"] == "won" else "#f3e6d3"
    elif g.get("take"):
        text, colour = panel.get("take", ""), "#ff8a7a"
    else:
        text, colour = panel.get("your_turn", ""), "#c9a77c"
    return (f'<text x="{x + w / 2}" y="{y}" text-anchor="middle" font-size="26" font-weight="bold" fill="{colour}" '
            f'{FONT}>{escape(text)}</text>')


def _title(title, x, y, size, anchor="start"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="bold" letter-spacing="4" '
            f'fill="{GOLD}" {FONT}>{escape(title.upper())}</text>')


def compose(g, words, title="MILL", portrait=False):
    panel = words.get("panel", {})
    human, emkay = g["human"], "b" if g["human"] == "w" else "w"
    if portrait:
        W, H = 480, 960
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', _defs(),
                 f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#glow)"/>',
                 _title(title, W / 2, 62, 34, "middle"),
                 _player(g, words, emkay, 24, 120, W - 48, panel.get("emkay", "Emkay")),
                 _board(g, 20, 220, W - 40),
                 _player(g, words, human, 24, 730, W - 48, panel.get("you", "You")),
                 _banner(g, words, 0, 900, W), "</svg>"]
    else:
        W, H = 800, 500
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', _defs(),
                 f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#glow)"/>',
                 _board(g, 20, 20, 460),
                 _title(title, 510, 64, 36),
                 _player(g, words, emkay, 510, 130, 270, panel.get("emkay", "Emkay")),
                 _player(g, words, human, 510, 280, 270, panel.get("you", "You")),
                 _banner(g, words, 510, 450, 270), "</svg>"]
    return "".join(parts)
