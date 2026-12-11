"""Generate the profile banner and info card as animated SVGs.

Run:  python scripts/gen_art.py
Writes assets/banner.svg and assets/info-card.svg. Edit the INFO list to update the card.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

BG, BAR, BORDER = "#0b1220", "#111a2e", "#1f2a44"
TEXT, DIM = "#cbd5e1", "#64748b"
ACCENT, ACCENT2 = "#38bdf8", "#a78bfa"   # sky blue + violet
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

USER = "aayan@github"
NAME = "AAYAN EHSAN"
TAGLINE = "> security tooling // recon // cyber law"

INFO = [
    ("Role", "Informatics @ UT Austin, Class of '28"),
    ("Prev", "Security Research Intern @ Mobasi AI"),
    ("Track", "Human-Centered Data Science"),
    ("Minor", "Statistics & Data Science"),
    ("Cert", "Elements of Computing"),
    ("Focus", "Recon, vuln scanning, security tooling"),
    ("Stack", "Python, Nmap, sockets, threading"),
    ("Into", "Cyber law & where policy meets code"),
    ("Built", "network-vuln-scanner, ransomware-recovery-sim"),
    ("Home", "Frisco, TX -> Austin, TX"),
    ("Contact", "linkedin.com/in/aayan-ehsan"),
]

# Scales of justice: security + law.
ART = r"""
        |
   .----+----.
   |    |    |
  / \   |   / \
 /___\  |  /___\
        |
        |
    ____|____
   |_________|
""".strip("\n").split("\n")

# 5x7 pixel font for the name
GLYPHS = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    " ": ["000"] * 7,
}


def window(w, h, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT2}"/>
  </linearGradient>
</defs>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>
<path d="M0.5 12.5a12 12 0 0 1 12-12h{w-25}a12 12 0 0 1 12 12v19.5h-{w-1}z" fill="{BAR}"/>
<circle cx="22" cy="16" r="6" fill="#f87171"/><circle cx="42" cy="16" r="6" fill="#fbbf24"/><circle cx="62" cy="16" r="6" fill="#4ade80"/>
<text x="{w/2}" y="20" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{DIM}">{escape(title)}</text>
{body}
</svg>
'''


def typed(x, y, text, begin, dur, size=15, fill=TEXT, cid="t"):
    """Text revealed left to right like typing, using a SMIL clip animation."""
    width = len(text) * size * 0.62 + 4
    return f'''<clipPath id="{cid}"><rect x="{x}" y="{y-size}" height="{size*1.5}" width="0">
  <animate attributeName="width" from="0" to="{width:.0f}" begin="{begin}s" dur="{dur}s" fill="freeze" calcMode="discrete" values="{';'.join(str(round(width*i/len(text))) for i in range(len(text)+1))}" keyTimes="{';'.join(f'{i/len(text):.4f}' for i in range(len(text)+1))}"/>
</rect></clipPath>
<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" clip-path="url(#{cid})" xml:space="preserve">{escape(text)}</text>'''


def prompt(x, y, cmd, begin, cid):
    p = f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="15" xml:space="preserve"><tspan fill="{ACCENT}">{USER}</tspan><tspan fill="{DIM}"> ~ $ </tspan></text>'
    return p + typed(x + (len(USER) + 5) * 15 * 0.62, y, cmd, begin, 0.04 * len(cmd) + 0.2, cid=cid)


def banner():
    w, h = 900, 230
    cell, gap = 11, 1
    cols = sum(len(GLYPHS[c][0]) + 1 for c in NAME) - 1
    ox = (w - cols * cell) / 2
    oy = 82
    rects, shadow = [], []
    x = ox
    for i, ch in enumerate(NAME):
        g = GLYPHS[ch]
        for r, row in enumerate(g):
            for c, bit in enumerate(row):
                if bit == "1":
                    px, py = x + c * cell, oy + r * cell
                    shadow.append(f'<rect x="{px+3}" y="{py+3}" width="{cell-gap}" height="{cell-gap}"/>')
                    rects.append(f'<rect x="{px}" y="{py}" width="{cell-gap}" height="{cell-gap}"/>')
        x += (len(g[0]) + 1) * cell
    name = f'''<g opacity="0">
  <animate attributeName="opacity" from="0" to="1" begin="1.1s" dur="0.6s" fill="freeze"/>
  <g fill="{ACCENT2}" opacity="0.35">{''.join(shadow)}</g>
  <g fill="url(#g)">{''.join(rects)}</g>
</g>'''
    tag_y = oy + 7 * cell + 42
    cursor_x = 28 + len(TAGLINE) * 15 * 0.62 + 4
    cursor = f'''<rect x="{cursor_x:.0f}" y="{tag_y-13}" width="9" height="17" fill="{ACCENT}" opacity="0">
  <animate attributeName="opacity" values="0;1;0" dur="1s" begin="3.6s" repeatCount="indefinite"/>
</rect>'''
    body = (prompt(28, 60, "whoami --banner", 0.2, "c1") + name
            + typed(28, tag_y, TAGLINE, 2.0, 1.6, fill=TEXT, cid="c2") + cursor)
    return window(w, h, "aayan@github: ~", body)


def info_card():
    w = 900
    lh = 21
    top = 92
    h = top + lh * (len(INFO) + 2) + 60
    out = [prompt(28, 60, "whoami --verbose", 0.2, "p1")]
    # ascii art, left
    art_top = top + 52
    art = "".join(
        f'<text x="40" y="{art_top + i*lh}" font-family="{FONT}" font-size="15" fill="{ACCENT}" xml:space="preserve">{escape(l)}</text>'
        for i, l in enumerate(ART))
    out.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="1s" dur="0.6s" fill="freeze"/>{art}</g>')
    # info, right
    x = 270
    lines = [f'<text x="{x}" y="{top}" font-family="{FONT}" font-size="15" font-weight="bold"><tspan fill="{ACCENT}">aayan</tspan><tspan fill="{TEXT}">@</tspan><tspan fill="{ACCENT2}">ehsan</tspan></text>',
             f'<text x="{x}" y="{top+lh*0.85}" font-family="{FONT}" font-size="15" fill="{DIM}">-----------</text>']
    for i, (k, v) in enumerate(INFO):
        y = top + lh * (i + 1.9)
        lines.append(
            f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="15" xml:space="preserve" opacity="0">'
            f'<animate attributeName="opacity" from="0" to="1" begin="{1.2 + i*0.12:.2f}s" dur="0.3s" fill="freeze"/>'
            f'<tspan fill="{ACCENT}" font-weight="bold">{escape(k + ":"):<9}</tspan><tspan fill="{TEXT}"> {escape(v)}</tspan></text>')
    out += lines
    sy = top + lh * (len(INFO) + 2.1)
    palette = ["#0b1220", "#f87171", "#4ade80", "#fbbf24", "#38bdf8", "#a78bfa", "#22d3ee", "#cbd5e1"]
    out.append("".join(f'<rect x="{x + i*24}" y="{sy}" width="22" height="14" fill="{c}" stroke="{BORDER}"/>' for i, c in enumerate(palette)))
    return window(w, h, "aayan@github: ~ (neofetch)", "\n".join(out))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "info-card.svg").write_text(info_card())
    print("wrote", OUT / "banner.svg", OUT / "info-card.svg")
