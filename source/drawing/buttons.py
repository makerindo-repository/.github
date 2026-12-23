from drawing.canvas import box, group, hexagon, icon, path, polygon, text, text_width
from drawing.config import AMBER, COMPANY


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
        beam = path("M0 0H34L14 52H-20Z", "#fff", extra=' opacity=".22"')
        shine = (
            f'<clipPath id="pill"><rect width="{width}" height="52" rx="26"/></clipPath>'
            f'<g clip-path="url(#pill)">{box(0, 0, width, 52, fill)}<g class="beam">{beam}</g></g>'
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
