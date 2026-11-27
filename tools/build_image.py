#!/usr/bin/env python3
"""Build the front page for make.fun news-image-20261127.

Pure Python standard library only (zlib + struct for PNG encoding).
Draws a 1024x1024 newspaper front page with a built-in 5x7 bitmap font.
Fully deterministic: no network, no randomness, no timestamps.
"""

import os
import struct
import sys
import zlib

W = 1024
H = 1024

PAPER = (247, 243, 234)
INK = (22, 22, 22)
GREY = (96, 93, 84)
DARK = (52, 56, 66)
SKY1 = (178, 188, 198)
SKY2 = (148, 160, 175)
SKY3 = (118, 132, 150)
RAIN = (210, 218, 226)
CLOUD = (74, 80, 92)
BALLOON = (178, 60, 52)
BOLT = (232, 196, 66)

# ---------------------------------------------------------------- font ----
# 5x7 bitmap font. Each glyph is 7 rows of 5 characters ('#' = ink).
FONT = {
    'A': (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'B': ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    'C': (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    'D': ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    'E': ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    'F': ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    'G': (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    'H': ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'I': (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'J': ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    'K': ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    'L': ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    'M': ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    'N': ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    'O': (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'P': ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    'Q': (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    'R': ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    'S': (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    'T': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    'U': ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'V': ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'W': ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    'X': ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    'Y': ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    'Z': ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    'a': (".....", ".....", ".###.", "....#", ".####", "#...#", ".###."),
    'b': ("#....", "#....", "####.", "#...#", "#...#", "#...#", "####."),
    'c': (".....", ".....", ".####", "#....", "#....", "#....", ".####"),
    'd': ("....#", "....#", ".####", "#...#", "#...#", "#...#", ".###."),
    'e': (".....", ".....", ".###.", "#...#", "#####", "#....", ".###."),
    'f': ("..##.", ".#...", ".#...", "####.", ".#...", ".#...", ".#..."),
    'g': (".....", ".###.", "#...#", "#...#", ".###.", "....#", ".##.."),
    'h': ("#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"),
    'i': ("..#..", ".....", ".##..", "..#..", "..#..", "..#..", ".###."),
    'j': ("...#.", ".....", "..##.", "...#.", "...#.", "...#.", "##..."),
    'k': ("#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."),
    'l': (".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'm': (".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"),
    'n': (".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"),
    'o': (".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."),
    'p': (".....", ".....", "####.", "#...#", "#...#", "####.", "#...."),
    'q': (".....", ".....", ".####", "#...#", "#...#", ".####", "....#"),
    'r': (".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."),
    's': (".....", ".....", ".####", "#....", ".###.", "....#", "####."),
    't': (".#...", ".#...", "####.", ".#...", ".#...", ".#...", "..##."),
    'u': (".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"),
    'v': (".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'w': (".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", ".#.#."),
    'x': (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"),
    'y': (".....", "#...#", "#...#", "#...#", ".####", "....#", ".###."),
    'z': (".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"),
    '0': (".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."),
    '1': ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    '2': (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    '3': ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    '4': ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    '5': ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    '6': (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    '7': ("#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."),
    '8': (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    '9': (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    ' ': (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    '.': (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ',': (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    '!': ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    '?': (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    ':': (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ';': (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    '-': (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    chr(8212): (".....", ".....", ".....", "#####", "#####", ".....", "....."),
    '(': ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ')': (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    '/': ("....#", "....#", "...#.", "...#.", "..#..", ".#...", "#...."),
    '&': (".###.", "#...#", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"),
    '%': ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.#.#", "#.###"),
    '$': ("..#..", ".####", "#.#.#", ".###.", "..#.#", "####.", "..#.."),
    '"': (".#.#.", ".#.#.", ".#.#.", ".....", ".....", ".....", "....."),
    '+': (".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."),
    '=': (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    '*': (".....", "#.#.#", ".###.", "#####", ".###.", "#.#.#", "....."),
    '@': (".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."),
    '#': (".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."),
    '_': (".....", ".....", ".....", ".....", ".....", ".....", "#####"),
    '~': (".....", ".....", ".##.#", "#.#..", ".....", ".....", "....."),
    '<': ("...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."),
    '>': (".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."),
}

NORMALISE = {chr(8217): "'", chr(8216): '"', chr(8221): '"', chr(8220): '"'}


def glyph(ch):
    ch = NORMALISE.get(ch, ch)
    return FONT.get(ch, FONT['?'])


# -------------------------------------------------------------- canvas ----
class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def fill(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            n = x1 - x0
            self.px[base:base + n * 3] = bytes(color) * n

    def hline(self, x, y, w, color, t=1):
        self.fill(x, y, w, t, color)

    def vline(self, x, y, h, color, t=1):
        self.fill(x, y, t, h, color)

    def disc(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, color)

    def line(self, x0, y0, x1, y1, color):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy


# ---------------------------------------------------------------- text ----
def text_width(s, scale):
    return sum(6 * scale if ch != ' ' else 6 * scale for ch in s) - scale


def draw_text(cv, x, y, s, scale, color):
    cx = x
    for ch in s:
        g = glyph(ch)
        for row in range(7):
            bits = g[row]
            for col in range(5):
                if bits[col] == '#':
                    cv.fill(cx + col * scale, y + row * scale, scale, scale, color)
        cx += 6 * scale
    return cx


def draw_text_centered(cv, cx, y, s, scale, color):
    x = cx - text_width(s, scale) // 2
    draw_text(cv, x, y, s, scale, color)


def wrap_text(s, scale, max_width):
    """Greedy word wrap. Returns a list of lines."""
    lines = []
    for para in s.split('\n'):
        words = para.split(' ')
        cur = ''
        for word in words:
            trial = word if not cur else cur + ' ' + word
            if text_width(trial, scale) <= max_width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                # hard-split an over-long word
                while text_width(word, scale) > max_width:
                    cut = max_width // (6 * scale)
                    lines.append(word[:cut])
                    word = word[cut:]
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_block(cv, x, y, s, scale, max_width, color, leading=6):
    lines = wrap_text(s, scale, max_width)
    for ln in lines:
        draw_text(cv, x, y, ln, scale, color)
        y += 7 * scale + leading
    return y


def rule(cv, y, x0=36, x1=988, thick=3):
    cv.hline(x0, y, x1 - x0, INK, thick)


# ------------------------------------------------------------- artwork ----
def draw_storm_scene(cv, x, y, w, h):
    """Storm clouds over a city skyline with rain and a parade balloon."""
    cv.fill(x, y, w, h, SKY1)
    cv.fill(x, y + h // 3, w, h - h // 3, SKY2)
    cv.fill(x, y + (2 * h) // 3, w, h - (2 * h) // 3, SKY3)
    # clouds (kept fully inside the scene so they never cover the deck text)
    for (cx, cy, r) in [(x + 90, y + 48, 26), (x + 150, y + 42, 34), (x + 210, y + 52, 24),
                        (x + 620, y + 46, 30), (x + 690, y + 40, 36), (x + 760, y + 52, 26),
                        (x + 400, y + 56, 28), (x + 460, y + 44, 22)]:
        cv.disc(cx, cy, r, CLOUD)
    cv.fill(x + 60, y + 52, 190, 20, CLOUD)
    cv.fill(x + 580, y + 48, 220, 20, CLOUD)
    cv.fill(x + 370, y + 58, 130, 18, CLOUD)
    # lightning bolt
    bolt = [(x + 830, y + 52), (x + 806, y + 80), (x + 826, y + 80),
            (x + 800, y + 112), (x + 822, y + 80), (x + 802, y + 80)]
    for i in range(len(bolt) - 1):
        cv.line(bolt[i][0], bolt[i][1], bolt[i + 1][0], bolt[i + 1][1], BOLT)
        cv.line(bolt[i][0] + 1, bolt[i][1], bolt[i + 1][0] + 1, bolt[i + 1][1], BOLT)
    # parade balloon, drifting low
    bx, by = x + 330, y + 74
    cv.disc(bx, by, 26, BALLOON)
    cv.fill(bx - 26, by - 8, 52, 16, BALLOON)
    cv.disc(bx - 26, by, 10, BALLOON)
    cv.disc(bx + 26, by, 10, BALLOON)
    cv.fill(bx - 4, by + 24, 8, 6, BALLOON)
    cv.line(bx, by + 30, bx + 14, by + 50, INK)
    # rain, slanted streaks
    for rx in range(x + 12, x + w - 8, 26):
        for ry in range(y + 66, y + h - 48, 44):
            cv.line(rx, ry, rx - 7, ry + 20, RAIN)
    # skyline (heights capped so no building rises above the scene)
    base = y + h
    heights = [86, 120, 70, 150, 96, 132, 64, 108, 142, 78, 116, 88, 126, 72, 104, 138, 82]
    heights = [min(hh, h - 56) for hh in heights]
    bx0 = x
    bw = w // len(heights)
    for i, hh in enumerate(heights):
        top = base - hh
        cv.fill(bx0 + i * bw + 2, top, bw - 4, hh, DARK)
        # lit windows
        for wy in range(top + 10, base - 10, 18):
            for wx in range(bx0 + i * bw + 8, bx0 + (i + 1) * bw - 6, 14):
                if (wx * 7 + wy * 13) % 5 < 2:
                    cv.fill(wx, wy, 5, 7, (232, 214, 150))
    cv.fill(x, base - 6, w, 6, INK)


# -------------------------------------------------------------- layout ----
def build(path):
    cv = Canvas(W, H, PAPER)
    mx = 36
    right = 988

    # dateline
    draw_text(cv, mx, 26, "FRIDAY, 27 NOVEMBER 2026", 2, INK)
    r = "WORLD EDITION  -  ONE PAGE, THE WHOLE DAY"
    draw_text(cv, right - text_width(r, 2), 26, r, 2, INK)
    rule(cv, 50)

    # masthead
    draw_text_centered(cv, W // 2, 66, "THE WORLD TODAY", 9, INK)
    draw_text_centered(cv, W // 2, 142, "THE DAY'S WORLD NEWS, IN ONE PAGE", 2, GREY)
    rule(cv, 168, thick=4)
    cv.hline(mx, 176, right - mx, INK, 1)

    # ---- lead story ----
    y = 192
    draw_text(cv, mx, y, "UNITED STATES  -  THANKSGIVING STORM", 2, INK)
    y += 22
    y = draw_block(cv, mx, y, "NEARLY A MILLION HOMES\nDARK ON THANKSGIVING", 5, right - mx, INK, leading=4)
    y += 4
    y = draw_block(
        cv, mx, y,
        "A powerful nor'easter lashes the US East Coast, knocking out power to more "
        "than 900,000 homes and businesses and forcing the Macy's Thanksgiving Day "
        "Parade - in its 100th year - to be postponed for the first time ever.",
        2, right - mx, INK, leading=5)
    y += 6
    draw_storm_scene(cv, mx, y, right - mx, 128)
    y += 128 + 8
    y = draw_block(
        cv, mx, y,
        "Rain lashes Manhattan as the parade is put off to Saturday. (Illustration)",
        2, right - mx, GREY, leading=4)
    y += 2
    rule(cv, y)
    y += 12

    # ---- row 2: two columns ----
    col_w = (right - mx - 24) // 2
    y2 = y
    x2 = mx + col_w + 24
    # column A: Kuwait
    yy = y2
    draw_text(cv, mx, yy, "MIDDLE EAST", 2, INK)
    yy += 20
    yy = draw_block(cv, mx, yy, "TWO ITALIANS KILLED IN DRONE STRIKE ON KUWAIT BASE", 3,
                    col_w, INK, leading=3)
    yy = draw_block(
        cv, mx, yy,
        "Tehran is blamed for the attack on an air-defence site; Iran denies "
        "responsibility. The victims were technicians for Rheinmetall Italia.",
        2, col_w, INK, leading=3)
    # column B: Trump / Putin
    yy2 = y2
    draw_text(cv, x2, yy2, "WASHINGTON - MOSCOW", 2, INK)
    yy2 += 20
    yy2 = draw_block(cv, x2, yy2, "TRUMP SAYS HE ASKED PUTIN TO END AGGRESSION IN EUROPE", 3,
                     col_w, INK, leading=3)
    yy2 = draw_block(
        cv, x2, yy2,
        "The US president says he made the plea in China last week, as he and NATO "
        "chief Mark Rutte urge Moscow not to widen the war.",
        2, col_w, INK, leading=3)
    y = max(yy, yy2)
    cv.vline(mx + col_w + 12, y2, y - y2, GREY, 1)
    rule(cv, y + 4)
    y += 16

    # ---- row 3: three columns ----
    cols = 3
    cw = (right - mx - 2 * 20) // cols
    starts = [mx, mx + cw + 20, mx + 2 * (cw + 20)]
    y3 = y
    items = [
        ("BRUSSELS",
         "EU SUMMIT ENDS WITH NO BUDGET DEAL",
         "Leaders fail to agree the 2028-2034 budget after 12 hours of talks. "
         "24 states back a EUR 45bn loan for Ukraine in 2027."),
        ("KYIV",
         "RUSSIA FIRES 155 DRONES AT UKRAINE OVERNIGHT",
         "Air defences down 110; strikes hit 27 sites and one man is killed."),
        ("SHANGHAI",
         "CHINA STOCKS POST BIGGEST GAIN IN TWO YEARS",
         "Shanghai jumps 3.7% as Beijing pledges market support. Brent crude "
         "nears $98 a barrel."),
    ]
    y_end = y3
    for i, (kick, head, deck) in enumerate(items):
        xx = starts[i]
        yy = y3
        draw_text(cv, xx, yy, kick, 2, INK)
        yy += 20
        yy = draw_block(cv, xx, yy, head, 3, cw, INK, leading=3)
        yy = draw_block(cv, xx, yy, deck, 2, cw, INK, leading=3)
        y_end = max(y_end, yy)
    for i in (1, 2):
        cv.vline(starts[i] - 10, y3, y_end - y3, GREY, 1)
    y = y_end
    rule(cv, y + 4)
    y += 16

    # ---- in brief ----
    draw_text(cv, mx, y, "IN BRIEF", 2, INK)
    y += 20
    y = draw_block(
        cv, mx, y,
        "GAZA - Israeli strikes kill 10 Palestinians across Gaza, hospital "
        "officials say.  EBOLA - Congo's outbreak passes 12,000 cases; 5,904 dead.",
        2, right - mx, INK, leading=4)
    y += 4
    rule(cv, y)
    y += 10
    draw_text_centered(
        cv, W // 2, y,
        "THE WORLD TODAY - 27 NOV 2026 - SOURCES: REUTERS, THE TIMES, AL JAZEERA, KYIV POST",
        2, GREY)
    assert y + 14 <= H, "layout overflow: %d" % y

    write_png(cv, path)


# ----------------------------------------------------------------- png ----
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)
    return out


def write_png(cv, path):
    raw = bytearray()
    for yy in range(cv.h):
        raw.append(0)
        raw += cv.px[yy * cv.w * 3:(yy + 1) * cv.w * 3]
    comp = zlib.compress(bytes(raw), 9)
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0))
    png += _chunk(b"IDAT", comp)
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")
    build(os.path.abspath(out))
    print("wrote %s (%d bytes)" % (os.path.abspath(out), os.path.getsize(os.path.abspath(out))))


if __name__ == "__main__":
    main()
