from drawing import scenes
from drawing.canvas import (
    box,
    group,
    hexagon,
    logo,
    paragraph,
    path,
    polygon,
    signal,
    text,
    text_width,
    wrap,
)
from drawing.config import AMBER, COMPANY
from drawing.layout import FOUNDED, NARROW, TOTAL, WIDE


def frame(theme, width, height, body):
    return (
        f'<defs><linearGradient id="sky" x2="1" y2="1"><stop stop-color="{theme["panel"]}"/><stop offset="1"'
        f' stop-color="{theme["panel2"]}"/></linearGradient><clipPath id="edge"><rect width="{width}"'
        f' height="{height}" rx="22"/></clipPath></defs><g'
        f' clip-path="url(#edge)">{box(0, 0, width, height, "url(#sky)")}{body}</g>'
    )


def rotating(theme, x, y, size):
    lines = COMPANY["rotating"]
    share, seconds = 100 / len(lines), len(lines) * 2.8
    shown, leaving, gone = share * 0.14, share * 0.86, share
    frames = (
        "0%{opacity:0;transform:translateY(12px)}"
        f"{shown:.1f}%,{leaving:.1f}%{{opacity:1;transform:none}}"
        f"{gone:.1f}%,100%{{opacity:0;transform:translateY(-12px)}}"
    )
    style = f".word{{opacity:0;animation:word {seconds:g}s infinite}}@keyframes word{{{frames}}}"
    still = "@media(prefers-reduced-motion:reduce){.word.first{opacity:1}}"
    words = "".join(
        f'<g class="word{" first" if i == 0 else ""}"'
        f' style="animation-delay:{i * 2.8 - 0.4:.1f}s">{text(x, y, line, size, theme["title"], 700)}</g>'
        for i, line in enumerate(lines)
    )
    return f"<style>{style}{still}</style>{words}"


def hero(theme, narrow):
    size, left, limit = (38, 24, 340) if narrow else (54, 38, 370)
    width, height = (NARROW, 650) if narrow else (WIDE, 450)
    lines = wrap(COMPANY["slogan"], size, limit)
    top = 112 if narrow else 158
    body = text(left + 1, top - size * 1.12, COMPANY["name"], 17, theme["blue"], 700)
    body += "".join(
        text(left, top + row * size * 1.08, line, size, theme["title"], 700) for row, line in enumerate(lines)
    )
    below = top + len(lines) * size * 1.08
    body += paragraph(left + 1, below, COMPANY["pitch"], 17.5, theme["ink"], limit)
    body += rotating(theme, left + 1, below + 17.5 * 1.36 * len(wrap(COMPANY["pitch"], 17.5, limit)) + 14, 19)
    spot = (190, 462, 0.8) if narrow else (622, 236, 0.94)
    return width, height, frame(theme, width, height, body + group(scenes.world(theme), *spot))


def heading(key):
    def draw(theme, narrow):
        title, note = (line.format(projects=TOTAL, founded=FOUNDED) for line in COMPANY["headings"][key])
        width, size = (NARROW, 27) if narrow else (WIDE, 33)
        lines = wrap(title, size, width - 58)
        base = 60
        body = group(logo(theme, 0, 0, 0.125), 20, 49, 1)
        body += "".join(
            text(52, base + row * size * 1.15, line, size, theme["title"], 700)
            for row, line in enumerate(lines)
        )
        after = 52 + text_width(lines[0], size) * 1.06 + 20
        if len(lines) == 1 and width - after > 60:
            beat = f"M{after:.0f} 49H{width - 58}l6-10l8 20l7-15l4 5H{width}"
            body += path(beat, stroke=theme["line"], width=3) + signal(beat, AMBER, 4)
        low = base + (len(lines) - 1) * size * 1.15 + 29
        body += paragraph(52, low, note, 17, theme["muted"], width - 58)
        return width, int(low + (len(wrap(note, 17, width - 58)) - 1) * 23 + 14), body

    return draw


def closing(theme, narrow):
    title, note, action = COMPANY["closing"]
    width, height, size, limit = (NARROW, 420, 34, 332) if narrow else (WIDE, 300, 44, 480)
    lines = wrap(title, size, limit)
    body = "".join(
        text(28, 68 + row * size * 1.12, line, size, "#fff", 700) for row, line in enumerate(lines)
    )
    y = 68 + len(lines) * size * 1.12 + 4
    body += paragraph(28, y, note, 17.5, "#d5ebf9", limit)
    y += len(wrap(note, 17.5, limit)) * 24 + 4
    label = f"{action}: {COMPANY['email']}"
    length = text_width(label, 17) + 44
    body += box(28, y, length, 50, AMBER, 25) + text(
        28 + length / 2, y + 31, label, 17, "#0b2b40", 700, "middle"
    )
    body += paragraph(28, y + 82, COMPANY["address"], 14, "#a9d3ee", limit)
    spots = (
        [(250, 372, 34), (312, 372, 34), (344, 318, 34)]
        if narrow
        else [
            (690, 104, 58),
            (794, 104, 58),
            (638, 194, 58),
            (742, 194, 58),
            (846, 194, 58),
            (690, 284, 58),
            (794, 284, 58),
        ]
    )
    hexes = "".join(
        group(
            path(polygon(hexagon(r)), "#fff", extra=f' opacity="{0.10 + i % 3 * 0.05:.2f}"'),
            x,
            y,
            1,
            "pop",
            i * 1.1,
        )
        for i, (x, y, r) in enumerate(spots)
    )
    mark = (
        ""
        if narrow
        else group(logo(dict(theme, deep="#0b3350", blue="#4db8f5"), 0, 0, 0.46), 742, 150, 1, "bob")
    )
    return (
        width,
        height + 32,
        (
            '<defs><linearGradient id="deep" x2="1" y2="1"><stop stop-color="#0f4a70"/><stop offset="1"'
            f' stop-color="#1f86c9"/></linearGradient><clipPath id="edge"><rect width="{width}"'
            f' height="{height}" rx="22"/></clipPath></defs><g transform="translate(0 32)"><g'
            f' clip-path="url(#edge)">{box(0, 0, width, height, "url(#deep)")}{hexes}{mark}{body}</g></g>'
        ),
    )
