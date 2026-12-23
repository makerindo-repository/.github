import base64
import math

import scenes
from kit import (
    AMBER,
    COMPANY,
    CORAL,
    GREEN,
    LIVE,
    SOURCE,
    VIOLET,
    box,
    circle,
    group,
    hexagon,
    icon,
    logo,
    paragraph,
    path,
    polygon,
    signal,
    text,
    text_width,
    wrap,
)

LOGOS = sorted((SOURCE / "clients").glob("*.webp"))
TOTAL = sum(COMPANY["sectors"].values())
FOUNDED = min(COMPANY["timeline"])
WIDE, NARROW, GAP = 846, 380, 18
PITCH = (WIDE + GAP) / 4
COLUMN = PITCH - GAP
MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


def columns_of(count, columns):
    return math.ceil(count / columns)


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
    style = (
        f".word{{opacity:0;animation:word {seconds:g}s infinite}}@keyframes"
        f" word{{0%{{opacity:0;transform:translateY(12px)}}{share * 0.14:.1f}%,{share * 0.86:.1f}%{{opacity:1;transform:none}}{share:.1f}%,100%{{opacity:0;transform:translateY(-12px)}}}}"
    )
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
        inner = box(0, 0, card, tall, theme["card"], 18) + (
            f'<g clip-path="url(#scene)">{box(0, 0, card, 140, theme["panel2"])}{getattr(scenes, scene)(theme, card)}</g>'
        )
        inner += (
            text(20, 174, name, 21, theme["title"], 700)
            + paragraph(20, 200, note, 15.5, theme["ink"], card - 44)
            + text(20, 250, tools, 14, theme["muted"], 500)
        )
        body += group(inner, column * (card + gap), row * (tall + gap))
    return columns * card + (columns - 1) * gap, columns_of(len(items), columns) * (tall + gap) - gap, body


def record(theme, narrow):
    sectors = COMPANY["sectors"]
    stats = [
        (TOTAL, "projects delivered"),
        (len(LOGOS), "clients"),
        (len(sectors), "sectors"),
        (len(COMPANY["countries"]), "countries"),
    ]
    palette = [theme["blue"], GREEN, AMBER, theme["deep"], CORAL, VIOLET, theme["sky"], theme["muted"]]
    colors = [palette[i % len(palette)] for i in range(len(sectors))]
    cells = [color for color, count in zip(colors, sectors.values()) for _ in range(count)]
    radius, per_row = (16.4, 12) if narrow else (17.4, 12)
    step, rise = radius * 1.732 + 2, radius * 1.5 + 2
    shape, body = polygon(hexagon(radius)), ""
    for index, color in enumerate(cells):
        row, column = divmod(index, per_row)
        body += group(
            path(shape, color, extra=f' class="pop" style="animation-delay:{index * 0.045:.2f}s"'),
            radius + column * step + (step / 2 if row % 2 else 0),
            radius + 2 + row * rise,
        )
    bottom = columns_of(len(cells), per_row) * rise + 26
    left, top, size, pitch = (0, bottom + 30, 42, 78) if narrow else (PITCH * 2, 36, 48, 82)
    spread = 190 if narrow else PITCH
    for index, (number, label) in enumerate(stats):
        x, y = left + index % 2 * spread, top + index // 2 * pitch
        body += text(x, y, str(number), size, theme["title"], 700) + text(
            x, y + 25, label, 16, theme["muted"]
        )
    top += columns_of(len(stats), 2) * pitch - 10
    for index, ((label, count), color) in enumerate(zip(sectors.items(), colors)):
        x, y = left + index % 2 * spread, top + index // 2 * 27
        body += path(polygon(hexagon(7)), color, extra=f' transform="translate({x + 7} {y - 5})"') + text(
            x + 21, y, f"{label} {count}", 15, theme["ink"]
        )
    return (
        (NARROW if narrow else WIDE),
        int(max(bottom - 20, top + columns_of(len(sectors), 2) * 27 - 20)),
        body,
    )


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


def pulse(theme, narrow):
    width = NARROW if narrow else WIDE
    commits, languages = LIVE["commits"], LIVE["languages"]
    stats = [
        (f"{sum(commits.values()):,}", "commits in a year"),
        (str(LIVE["repositories"]), "repositories"),
        (str(len(languages)), "languages"),
        (
            f"{max(commits.values()):,}",
            f"in {MONTHS[int(max(commits, key=commits.get)[5:]) - 1]}, the busiest month",
        ),
    ]
    spots = (
        [(index % 2 * 190, 34 + index // 2 * 82) for index in range(4)]
        if narrow
        else [(index * PITCH, 34) for index in range(4)]
    )
    body = "".join(
        text(x, y, number, 44, theme["title"], 700) + text(x, y + 25, label, 16, theme["muted"])
        for (number, label), (x, y) in zip(stats, spots)
    )
    top, base = (166, 316) if narrow else (82, 242)
    pitch, highest = width / len(commits), max(commits.values())
    d = f"M0 {base}"
    for index, (month, count) in enumerate(commits.items()):
        middle, peak = (index + 0.5) * pitch, base - count / highest * (base - top - 24)
        d += (
            f"H{middle - pitch * 0.26:.1f}L{middle:.1f} {peak:.1f}L{middle + pitch * 0.15:.1f}"
            f" {base + 11}L{middle + pitch * 0.26:.1f} {base}"
        )
        if not narrow or index % 2 == 0 or count == highest:
            body += text(middle, peak - 9, f"{count:,}", 13, theme["ink"], 600, "middle")
        if not narrow or index % 2 == 0:
            body += text(middle, base + 36, MONTHS[int(month[5:]) - 1][:3], 14, theme["muted"], 400, "middle")
    d += f"H{width}"
    body += path(d, stroke=theme["blue"], width=3) + signal(d, AMBER, 5, 0, 7)
    main = list(languages.items())[:7]
    rest = sum(languages.values()) - sum(count for _, count in main)
    shares = main + ([("Other", rest)] if rest else [])
    palette = [theme["blue"], CORAL, AMBER, GREEN, VIOLET, theme["deep"], theme["sky"], theme["muted"]]
    x, y = 0, base + 62
    for (name, count), color in zip(shares, palette):
        length = count / sum(languages.values()) * width
        body += box(x, y, length - 3, 16, color, 3)
        x += length
    per_row, spread = (2, 190) if narrow else (4, PITCH)
    for index, ((name, count), color) in enumerate(zip(shares, palette)):
        x, row = index % per_row * spread, index // per_row
        body += path(
            polygon(hexagon(6)), color, extra=f' transform="translate({x + 6:.1f} {y + 40 + row * 27})"'
        ) + text(x + 21, y + 45 + row * 27, f"{name} {count}", 15, theme["ink"])
    return width, int(y + 50 + (columns_of(len(shares), per_row) - 1) * 27), body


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


def glyph(name, color):
    if name == "mail":
        return box(-11, -8, 22, 16, "none", 3).replace(
            'fill="none"', f'fill="none" stroke="{color}" stroke-width="2.2"'
        ) + path("M-10-6L0 2L10-6", stroke=color, width=2.2)
    if name == "globe":
        return f'<circle r="10" fill="none" stroke="{color}" stroke-width="2.2"/>' + path(
            "M-10 0H10M0-10C-6-4-6 4 0 10C6 4 6-4 0-10", stroke=color, width=2
        )
    if name == "folder":
        return path(
            "M-11-7Q-11-9-9-9H-3L0-6H9Q11-6 11-4V7Q11 9 9 9H-9Q-11 9-11 7ZM-11-1H11", stroke=color, width=2.2
        )
    if name == "document":
        return path("M-8-11H3L8-6V11H-8ZM3-11V-6H8M-4 0H4M-4 5H4", stroke=color, width=2.2)
    return icon(name, -11, -11, 22, color)


def button(symbol, label, primary=False):
    def draw(theme, narrow):
        width, start = 186, (186 - 30 - text_width(label, 16) * 1.04) / 2
        fill, ink = (theme["deep"], "#fff") if primary else (theme["panel"], theme["title"])
        shine = (
            f'<clipPath id="pill"><rect width="{width}" height="52" rx="26"/></clipPath><g'
            f' clip-path="url(#pill)">{box(0, 0, width, 52, fill)}<g'
            f' class="beam">{path("M0 0H34L14 52H-20Z", "#fff", extra=chr(32) + "opacity=" + chr(34) + ".22" + chr(34))}</g></g>'
        )
        return (
            width,
            60,
            group(
                shine
                + group(glyph(symbol, AMBER if primary else theme["blue"]), start + 11, 26)
                + text(start + 30, 32, label, 16, ink, 700),
                0,
                4,
            ),
        )

    return draw


def social(name):
    def draw(theme, narrow):
        color = COMPANY["colors"].get(name, theme["blue"])
        ring = path(
            polygon(hexagon(30)), stroke=color, width=2.5, extra=' stroke-dasharray="8 7" class="turn"'
        )
        return (
            68,
            68,
            group(ring + path(polygon(hexagon(23)), color) + group(glyph(name, "#fff"), 0, 0, 0.92), 34, 34),
        )

    return draw
