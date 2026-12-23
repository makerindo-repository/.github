import math
import re
from html import escape

from drawing.config import (
    FONT,
    MEDIA,
    MOTION,
)


def text(x, y, content, size, color, weight=400, anchor="start"):
    return (
        f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{color}"'
        f' text-anchor="{anchor}">{escape(content)}</text>'
    )


def text_width(content, size):
    narrow, wide = "iIjltf.,:;'|!()[] r", "mwMW@%"
    return size * sum(
        0.31 if c in narrow else 0.86 if c in wide else 0.68 if c.isupper() else 0.57 for c in content
    )


def fill_lines(content, size, width):
    lines = [""]
    for word in content.split(" "):
        longer = f"{lines[-1]} {word}".strip()
        if lines[-1] and text_width(longer, size) > width:
            lines.append(word)
        else:
            lines[-1] = longer
    return lines


def wrap(content, size, width):
    lines = fill_lines(content, size, width)
    while len(lines) > 1:
        width -= 4
        tighter = fill_lines(content, size, width)
        if len(tighter) > len(lines) or max(text_width(line, size) for line in tighter) > width:
            break
        lines = tighter
    return lines


def paragraph(x, y, content, size, color, width, weight=400, anchor="start", leading=1.36):
    return "".join(
        text(x, y + row * size * leading, line, size, color, weight, anchor)
        for row, line in enumerate(wrap(content, size, width))
    )


def group(content, x=0, y=0, scale=1, motion="", delay=0):
    inner = f'<g class="{motion}" style="animation-delay:{delay:g}s">{content}</g>' if motion else content
    return f'<g transform="translate({x:g} {y:g}) scale({scale:g})">{inner}</g>'


def path(d, fill="none", stroke="none", width=0, extra=""):
    outline = (
        f' stroke="{stroke}" stroke-width="{width:g}" stroke-linecap="round" stroke-linejoin="round"'
        if width
        else ""
    )
    return f'<path d="{d}" fill="{fill}"{outline}{extra}/>'


def circle(x, y, radius, fill, extra=""):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{fill}"{extra}/>'


def box(x, y, width, height, fill, radius=0):
    return f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" rx="{radius:g}" fill="{fill}"/>'


def signal(d, color, width, delay=0, seconds=4):
    return path(
        d,
        stroke=color,
        width=width,
        extra=(
            ' class="run" pathLength="100"'
            f' style="animation-delay:{delay:g}s;animation-duration:{seconds:g}s"'
        ),
    )


def polygon(points):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + "Z"


def hexagon(radius, squash=1, turn=30):
    return [
        (
            radius * math.cos(math.radians(turn + 60 * i)),
            radius * squash * math.sin(math.radians(turn + 60 * i)),
        )
        for i in range(6)
    ]


def waves(width, height, crest=5):
    d = "M-40 0" + "".join(f"q10 {-crest} 20 0t20 0" for _ in range(int(width // 40) + 3))
    return d + f"V{height}H-40Z"


def icon(name, x, y, size, color):
    shape = re.search(r'<path d="([^"]+)"', (MEDIA / "icons" / f"{name}.svg").read_text()).group(1)
    return f'<path transform="translate({x:g} {y:g}) scale({size / 24:g})" fill="{color}" d="{shape}"/>'


def logo(theme, x, y, scale):
    nodes = [(0, -154), (131, -78), (131, 77), (0, 153), (-131, 77), (-131, -78)]
    body = path(polygon(nodes), stroke=theme["deep"], width=9) + "".join(
        circle(a, b, 17, theme["blue"]) for a, b in nodes
    )
    body += path("M0-122L102-63V8H-102V-63Z", theme["deep"]) + path(
        "M-102 8H102V61L0 121L-102 61Z", theme["blue"]
    )
    body += path(
        "M-102 8H-62Q-52 8-47-3L-28-45Q-21-57-19-43L-16 43Q-13 57-7 43L36-45Q43-57 45-43L49-3Q50 8 62 8H102",
        stroke="#fff",
        width=15,
    )
    return group(body, x, y, scale)


def render(width, height, body, label):
    style = (
        f'@font-face{{font-family:M;src:url(data:font/woff2;base64,{FONT}) format("woff2");font-weight:200'
        " 800}text{font-family:M,system-ui,sans-serif}"
    )
    used = "".join(
        line
        for line in MOTION.splitlines(True)
        if line[0] == "@" or f'class="{line[1 : line.index("{")]}"' in body
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}"'
        f' height="{height}" role="img" aria-label="{escape(label)}">'
        f"<title>{escape(label)}</title><style>{style}{used}</style>{body}</svg>"
    )
