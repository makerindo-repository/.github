import base64

from drawing import scenes
from drawing.canvas import (
    box,
    circle,
    group,
    hexagon,
    icon,
    paragraph,
    path,
    polygon,
    signal,
    text,
    wrap,
)
from drawing.config import (
    AMBER,
    COMPANY,
    CORAL,
    GREEN,
    VIOLET,
)
from drawing.layout import (
    COLUMN,
    LOGOS,
    NARROW,
    PITCH,
    WIDE,
    columns_of,
)


def service_icon(theme, kind):
    main, accent, light = theme["blue"], AMBER, "#ffffff"
    if kind == "consult":
        return (
            path("M-32-24H18Q26-24 26-16V6Q26 14 18 14H-8L-22 27V14H-32Q-40 14-40 6V-16Q-40-24-32-24Z", main)
            + "".join(
                circle(x, -5, 4.5, light, f' class="blink" style="animation-delay:{d}s"')
                for x, d in ((-22, 0), (-7, -0.5), (8, -1))
            )
            + group(
                path("M0-15A13 13 0 0 1 7 9V15H-7V9A13 13 0 0 1 0-15Z", accent)
                + path("M-5 20H5", stroke=accent, width=4),
                32,
                14,
                1,
                "bob",
            )
        )
    if kind == "build":
        pins = "".join(path(f"M{p} -36V36M-36 {p}H36", stroke=theme["deep"], width=5) for p in (-14, 0, 14))
        return (
            pins
            + box(-26, -26, 52, 52, main, 9)
            + path("M-7-10L-16 0L-7 10M7-10L16 0L7 10", stroke=light, width=4.5)
            + circle(32, -30, 8, accent, ' class="blink"')
        )
    if kind == "integrate":
        ends = [(-32, -22), (32, -22), (0, 33)]
        links = "".join(
            path(f"M0 0L{x} {y}", stroke=theme["deep"], width=5)
            + signal(f"M{x} {y}L0 0", accent, 6, -i * 0.7, 2.2)
            for i, (x, y) in enumerate(ends)
        )
        return (
            links
            + "".join(circle(x, y, 11, c) for (x, y), c in zip(ends, (GREEN, CORAL, VIOLET)))
            + path(polygon(hexagon(19)), main)
            + path("M-10 0h5l4-7l4 13l3-6h4", stroke=light, width=2.8)
        )
    return (
        path("M-22 0V18Q0 32 22 18V0Z", theme["deep"])
        + path("M0-28L44-8L0 12L-44-8Z", main)
        + group(path("M0 0V24", stroke=accent, width=4) + circle(0, 28, 6, accent), 36, -6, 1, "sway")
    )


def services(theme, narrow):
    items, body = COMPANY["services"], ""
    if narrow:
        for index, (kind, title, note) in enumerate(items):
            y = index * 128 - 5
            body += group(
                path(polygon(hexagon(48)), theme["panel"]) + group(service_icon(theme, kind), 0, 0, 0.66),
                46,
                y + 54,
            )
            body += text(112, y + 34, title, 20, theme["title"], 700) + paragraph(
                112, y + 60, note, 16, theme["ink"], 262
            )
        return NARROW, len(items) * 128 - 18, body
    lines = max(len(wrap(note, 15.5, COLUMN)) for _, _, note in items)
    for index, (kind, title, note) in enumerate(items):
        x = index * PITCH
        body += group(
            path(polygon(hexagon(62)), theme["panel"]) + group(service_icon(theme, kind), 0, 0, 0.9),
            x + 54,
            62,
        )
        body += text(x, 158, title, 18, theme["title"], 700) + paragraph(
            x, 185, note, 15.5, theme["ink"], COLUMN
        )
    return WIDE, int(191 + (lines - 1) * 21.1), body


def clients(theme, narrow):
    width, rows = (NARROW, 4) if narrow else (WIDE, 3)
    tile, gap, height = 156, 12, 68
    body = (
        f'<defs><clipPath id="edge"><rect width="{width}" height="{rows * 80 - 12}"'
        ' rx="14"/></clipPath></defs><style>'
    )
    lines = [LOGOS[row::rows] for row in range(rows)]
    for row, line in enumerate(lines):
        span = len(line) * (tile + gap)
        start, end = (0, -span) if row % 2 == 0 else (-span, 0)
        body += (
            f".r{row}{{animation:r{row} {len(line) * 3.4:g}s linear infinite}}@keyframes"
            f" r{row}{{from{{transform:translateX({start}px)}}to{{transform:translateX({end}px)}}}}"
        )
    body += '</style><g clip-path="url(#edge)">'
    for row, line in enumerate(lines):
        strip = "".join(
            box(i * (tile + gap), 0, tile, height, "#fff", 12)
            + f'<image x="{i * (tile + gap) + 6}" y="9.5" width="144" height="49"'
            f' href="data:image/webp;base64,{base64.b64encode(file.read_bytes()).decode()}"/>'
            for i, file in enumerate(line)
        )
        body += (
            f'<g transform="translate(0 {row * 80})"><g class="r{row}"><g id="s{row}">{strip}</g><use'
            f' href="#s{row}" x="{len(line) * (tile + gap)}"/></g></g>'
        )
    return width, rows * 80 - 12, body + "</g>"


def projects(theme, narrow):
    columns, card, gap, tall = (1, NARROW, 18, 268) if narrow else (2, 414, 18, 268)
    items = COMPANY["projects"]
    body = (
        f'<defs><clipPath id="scene"><path d="M0 18Q0 0 18 0H{card - 18}Q{card} 0 {card}'
        ' 18V140H0Z"/></clipPath></defs>'
    )
    for index, (scene, name, note, tools) in enumerate(items):
        row, column = divmod(index, columns)
        picture = box(0, 0, card, 140, theme["panel2"]) + getattr(scenes, scene)(theme, card)
        inner = box(0, 0, card, tall, theme["card"], 18) + f'<g clip-path="url(#scene)">{picture}</g>'
        inner += (
            text(20, 174, name, 21, theme["title"], 700)
            + paragraph(20, 200, note, 15.5, theme["ink"], card - 44)
            + text(20, 250, tools, 14, theme["muted"], 500)
        )
        body += group(inner, column * (card + gap), row * (tall + gap))
    return columns * card + (columns - 1) * gap, columns_of(len(items), columns) * (tall + gap) - gap, body


def process(theme, narrow):
    items, body = COMPANY["process"], ""
    tops = [theme["sky"], GREEN, AMBER, CORAL]
    lines = max(len(wrap(note, 15.5, COLUMN)) for _, note in items)
    for index, (title, note) in enumerate(items):
        color = tops[index % len(tops)]
        rise = 22 + index * (9 if narrow else 26)
        tower = scenes.block(0, 0, 84, 84, rise, color, theme["blue"], theme["deep"]) + text(
            0, 9 - rise, str(index + 1), 24, "#0b2b40", 800, "middle"
        )
        flag = (
            group(
                path("M0 0V-34", stroke=theme["ink"], width=3) + path("M1-34H26L19-25L26-16H1Z", CORAL),
                26,
                -rise - 2,
                1,
                "bob",
            )
            if index == len(items) - 1
            else ""
        )
        if narrow:
            y = 44 + index * 136
            if index < len(items) - 1:
                line = f"M46 {y + 24}V{y + 136 - 40 - (22 + (index + 1) * 9)}"
                body += path(line, stroke=theme["line"], width=3) + signal(line, AMBER, 6, -index * 0.6, 2.4)
            body += (
                group(tower + flag, 46, y)
                + text(112, y - rise / 2 - 14, title, 21, theme["title"], 700)
                + paragraph(112, y - rise / 2 + 12, note, 16, theme["ink"], 262)
            )
        else:
            x, y = 42 + index * PITCH, 139
            if index < len(items) - 1:
                line = (
                    f"M{x + 46:.0f} {y - rise + 6}C{x + 90:.0f} {y - rise + 6} {x + PITCH - 90:.0f}"
                    f" {y - rise - 20} {x + PITCH - 46:.0f} {y - rise - 20}"
                )
                body += path(line, stroke=theme["sky"], width=3, extra=' stroke-dasharray="1 8"') + signal(
                    line, AMBER, 6, -index * 0.6, 2.4
                )
            body += (
                group(tower + flag, x, y)
                + text(x - 42, 199, title, 21, theme["title"], 700)
                + paragraph(x - 42, 226, note, 15.5, theme["ink"], COLUMN)
            )
    return (NARROW, len(items) * 136 - 66, body) if narrow else (WIDE, int(232 + (lines - 1) * 21.1), body)


def stack(theme, narrow):
    body, width = "", NARROW if narrow else WIDE
    y = 0
    for row, (label, tools) in enumerate(COMPANY["stack"].items()):
        columns = 3 if narrow else 6
        body += text(0, y + (20 if narrow else 48), label, 18, theme["title"], 700)
        for index, (name, title) in enumerate(tools.items()):
            line, column = divmod(index, columns)
            x, top = (
                (63 + column * 127, y + 76 + line * 100)
                if narrow
                else (PITCH + 52.5 + column * 105, y + 42 + line * 104)
            )
            tile = path(polygon(hexagon(33)), theme["panel"]) + icon(
                name, -14, -14, 28, COMPANY["colors"].get(name, theme["ink"])
            )
            body += group(tile, x, top, 1, "bob", -(row * 0.8 + index * 0.55)) + text(
                x, top + 52, title, 14, theme["ink"], 500, "middle"
            )
        y += columns_of(len(tools), columns) * (100 if narrow else 104) + (62 if narrow else 0)
    return width, y - (28 if narrow else 2), body


def timeline(theme, narrow):
    items, body = list(COMPANY["timeline"].items()), ""
    columns = 1 if narrow else 4
    rows = columns_of(len(items), columns)
    if narrow:
        width, height = NARROW, rows * 108 - 10
        spots = [(20, 26 + index * 108) for index in range(len(items))]
        d = f"M20 0V{height - 20}"
    else:
        lines = max(len(wrap(note, 15, COLUMN - 14)) for _, note in items)
        tall = 125 + lines * 20.4
        width, height = WIDE, int(rows * tall - 40)
        spots = [(15 + index % 4 * PITCH, 24 + index // 4 * tall) for index in range(len(items))]
        d = "M0 24"
        for row in range(rows - 1):
            y = 24 + row * tall
            d += (
                f"H806A24 24 0 0 1 830 {y + 24:g}V{y + tall - 68:g}A24 24 0 0 1 806 {y + tall - 44:g}H24A22"
                f" 22 0 0 0 24 {y + tall:g}"
            )
        d += f"H{WIDE}"
    body += path(d, stroke=theme["line"], width=5) + signal(d, AMBER, 7, 0, 9)
    colors = [theme["blue"], GREEN, VIOLET, CORAL]
    for index, ((x, y), (year, note)) in enumerate(zip(spots, items)):
        body += group(
            path(polygon(hexagon(17)), colors[index % 4]) + path(polygon(hexagon(7)), "#fff"),
            x,
            y,
            1,
            "pop",
            index * 0.9,
        )
        if narrow:
            body += text(56, y + 9, year, 25, theme["title"], 700) + paragraph(
                56, y + 34, note, 15.5, theme["ink"], 316
            )
        else:
            body += text(x - 15, y + 54, year, 26, theme["title"], 700) + paragraph(
                x - 15, y + 78, note, 15, theme["ink"], COLUMN - 14
            )
    return width, height, body
