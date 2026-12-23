from drawing.canvas import box, group, hexagon, path, polygon, signal, text
from drawing.config import AMBER, COMPANY, CORAL, GREEN, LIVE, VIOLET
from drawing.layout import LOGOS, MONTHS, NARROW, PITCH, TOTAL, WIDE, columns_of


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
