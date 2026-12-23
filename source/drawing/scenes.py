from drawing.canvas import (
    box,
    circle,
    group,
    hexagon,
    logo,
    path,
    polygon,
    signal,
    waves,
)
from drawing.config import AMBER, CORAL, GREEN, VIOLET

RADIUS = 86
DEPTH = 24


def island(theme, x, y, top=None):
    points = hexagon(RADIUS, 0.55, 0)
    sides = ""
    for start, shade in ((0, theme["right"]), (1, theme["left"]), (2, theme["right"])):
        (ax, ay), (bx, by) = points[start], points[start + 1]
        sides += path(polygon([(ax, ay), (bx, by), (bx, by + DEPTH), (ax, ay + DEPTH)]), shade)
    return group(sides + path(polygon(points), top or theme["top"]), x, y)


def block(x, y, width, depth, height, top, left, right):
    w, d = width / 2, depth / 4
    return group(
        path(f"M{-w} 0L0 {d}V{d - height}L{-w} {-height}Z", left)
        + path(f"M{w} 0L0 {d}V{d - height}L{w} {-height}Z", right)
        + path(f"M{-w} {-height}L0 {d - height}L{w} {-height}L0 {-d - height}Z", top),
        x,
        y,
    )


def factory(theme):
    body = block(-10, 6, 74, 74, 26, theme["sky"], theme["blue"], theme["deep"]) + block(
        -26, -16, 16, 16, 34, theme["sky"], theme["blue"], theme["deep"]
    )
    body += "".join(
        circle(-26, -56, 6, theme["muted"], f' class="puff" style="animation-delay:{delay}s"')
        for delay in (0, -1, -2)
    )
    return body + block(32, 10, 28, 28, 14, "#ffd694", AMBER, "#d98d1f")


def river(theme):
    body = path("M-64-22Q-20-14-8 4T44 40L62 24Q34 14 24-6T-30-41Z", theme["blue"]) + signal(
        "M-52-30Q-6-18 8 2T54 32", "#fff", 3, seconds=3
    )
    body += (
        path("M36-8V-62", stroke=theme["deep"], width=4)
        + box(27, -66, 18, 13, theme["deep"], 3)
        + path("M36-66L30-78M36-66L42-78", stroke=theme["deep"], width=2)
    )
    return (
        body
        + circle(36, -60, 4, CORAL, ' class="blink"')
        + f'<circle cx="36" cy="-60" r="24" fill="none" stroke="{CORAL}" stroke-width="2" class="ring"/>'
    )


def boat(theme):
    return (
        path("M-26 0H26L17 15H-17Z", theme["deep"])
        + path("M-3-3V-40L22-7Z", "#fff")
        + path("M-7-3V-31L-22-7Z", theme["sky"])
        + path("M-3-3V-44", stroke=theme["deep"], width=2.5)
    )


def sea(theme):
    ripples = "".join(
        path(f"M{x} {y}q7-5 14 0t14 0", stroke="#fff", width=2.2)
        for x, y in ((-54, 4), (18, 26), (24, -24), (-30, -28))
    )
    return ripples + group(boat(theme), 0, 0, 1, "bob")


def pin(color):
    return path("M0 0C-5-10-13-15-13-25A13 13 0 0 1 13-25C13-15 5-10 0 0Z", color) + circle(0, -25, 5, "#fff")


def city(theme):
    body = path("M-60 10L4 42M-22-34L60 8M-42 26L36-20", stroke=theme["line"], width=7)
    body += (
        signal("M-60 10L4 42", AMBER, 4, 0, 2.6)
        + signal("M60 8L-22-34", GREEN, 4, -1, 2.8)
        + signal("M-42 26L36-20", theme["blue"], 4, -0.6, 2.4)
    )
    body += block(-14, -14, 24, 24, 40, theme["sky"], theme["blue"], theme["deep"]) + block(
        12, 26, 22, 22, 22, theme["sky"], theme["blue"], theme["deep"]
    )
    return body + group(pin(CORAL), 40, -10, 0.9, "bob", -1) + group(pin(VIOLET), -44, 6, 0.75, "bob", -2.4)


def sprout():
    return (
        path("M0 0V-15", stroke="#23906b", width=3)
        + path("M0-9C-11-9-14-16-14-22C-5-22 0-17 0-9Z", GREEN)
        + path("M0-12C11-12 14-19 14-26C5-26 0-20 0-12Z", "#57d9ad")
    )


def farm(theme):
    body = "".join(
        path(f"M{-52 + i * 22} {8 + i * 11}L{8 + i * 22} {-22 + i * 11}", stroke="#b98a5a", width=9)
        for i in range(3)
    )
    for row in range(3):
        for column in range(3):
            body += group(
                sprout(),
                -44 + row * 22 + column * 21,
                5 + row * 11 - column * 10.5,
                0.7,
                "sway",
                -row - column * 0.7,
            )
    return (
        body
        + path("M50 12V-30", stroke=theme["deep"], width=4)
        + box(40, -42, 20, 14, theme["blue"], 3)
        + circle(50, -35, 3, "#fff", ' class="blink"')
    )


def campus(theme):
    body = block(0, 10, 92, 92, 20, theme["sky"], theme["blue"], theme["deep"]) + block(
        0, -8, 36, 36, 34, "#fff", theme["blue"], theme["deep"]
    )
    return (
        body
        + path("M0-42V-78", stroke=theme["deep"], width=2.5)
        + group(path("M0 0H22L16 6L22 12H0Z", CORAL), 1, -78, 1, "sway")
    )


def world(theme):
    dx, dy = 1.5 * RADIUS + 9, 0.866 * 0.55 * RADIUS + 5
    spots = [
        (0, -2 * dy, factory, None),
        (-dx, -dy, campus, None),
        (dx, -dy, river, None),
        (0, 0, None, None),
        (-dx, dy, farm, None),
        (dx, dy, sea, theme["blue"]),
        (0, 2 * dy, city, None),
    ]
    ground = "".join(island(theme, x, y, top) for x, y, _, top in spots)
    links = ""
    for index, (x, y, scene, _) in enumerate(spots):
        if scene:
            d = f"M{x * 0.72:.1f} {y * 0.72:.1f}L{x * 0.2:.1f} {y * 0.2:.1f}"
            links += path(d, stroke=theme["sky"], width=3, extra=' stroke-dasharray="1 7"') + signal(
                d, AMBER, 5, -index * 0.55, 2.8
            )
    things = "".join(group(scene(theme), x, y) if scene else "" for x, y, scene, _ in spots[:6])
    hub = path(polygon(hexagon(30, 0.55, 0)), theme["panel2"], theme["blue"], 2) + group(
        logo(theme, 0, -32, 0.21), 0, 0, 1, "bob"
    )
    return ground + links + things + hub + group(city(theme), 0, 2 * dy)


def mobility(theme, width):
    stops = [(44, 88), (118, 40), (190, 96), (262, 44), (width - 44, 84)]
    body = "".join(
        path(f"M{x} 0V140", stroke=theme["line"], width=1) for x in range(20, width, 34)
    ) + "".join(path(f"M0 {y}H{width}", stroke=theme["line"], width=1) for y in range(18, 140, 34))
    for index, ((ax, ay), (bx, by)) in enumerate(zip(stops, stops[1:])):
        d = f"M{ax} {ay}Q{(ax + bx) / 2} {min(ay, by) - 34} {bx} {by}"
        body += path(d, stroke=theme["blue"], width=3) + signal(d, AMBER, 7, -index * 0.7, 2.6)
    return body + "".join(
        circle(x, y, 17, [theme["blue"], GREEN, VIOLET][i % 3], ' opacity=".22"')
        + circle(x, y, 7, [theme["blue"], GREEN, VIOLET][i % 3])
        for i, (x, y) in enumerate(stops)
    )


def geofence(theme, width):
    x = width * 0.34
    body = "".join(
        f'<circle cx="{x:g}" cy="70" r="62" fill="none" stroke="{theme["blue"]}" stroke-width="3"'
        f' class="ring" style="animation-delay:{delay}s"/>'
        for delay in (0, -1, -2)
    )
    body += circle(x, 70, 40, theme["blue"], ' opacity=".18"') + group(pin(theme["blue"]), x, 84, 1.25, "bob")
    for row, color in enumerate((GREEN, GREEN, AMBER)):
        y = 24 + row * 33
        body += (
            box(width * 0.58, y, 130, 25, theme["top"], 7)
            + circle(width * 0.58 + 15, y + 12.5, 7, color)
            + box(width * 0.58 + 30, y + 9, 84 - row * 16, 7, theme["line"], 3.5)
        )
        body += path(f"M{width * 0.58 + 11.5:g} {y + 12.5}l2.5 3l5-5.5", stroke="#fff", width=2)
    return body


def irrigation(theme, width):
    body = (
        box(0, 92, width, 48, "#8a6242")
        + box(0, 92, width, 7, "#a97b55")
        + path(f"M0 26H{width}", stroke=theme["deep"], width=7)
    )
    for index, x in enumerate(range(46, width - 90, 62)):
        body += path(f"M{x} 26V36", stroke=theme["deep"], width=7) + circle(
            x, 44, 4, theme["blue"], f' class="drop" style="animation-delay:{-index * 0.45}s"'
        )
        body += group(sprout(), x, 94, 1.25, "sway", -index)
    x = width - 50
    return (
        body
        + path(f"M{x} 66V124", stroke="#e8eef2", width=6)
        + box(x - 21, 44, 42, 28, theme["blue"], 6)
        + path(f"M{x - 13} 58h6l4-7l5 14l4-7h7", stroke="#fff", width=2.4)
    )


def flood(theme, width):
    water = path(waves(width, 90), theme["blue"], extra=' class="flow"')
    body = group(group(water, 0, 0), 0, 84, 1, "tide") + box(width * 0.2, 12, 30, 122, "#fff", 4)
    body += "".join(
        box(
            width * 0.2 + (3 if tick % 2 else 13), 20 + tick * 14, 14, 5, CORAL if tick < 3 else theme["deep"]
        )
        for tick in range(8)
    )
    x = width * 0.7
    body += (
        path(f"M{x:g} 134V44", stroke=theme["deep"], width=7)
        + path(f"M{x - 16:g} 34H{x + 16:g}L{x + 11:g} 48H{x - 11:g}Z", theme["deep"])
        + box(x - 10, 16, 20, 18, CORAL, 7)
    )
    return body + "".join(
        f'<circle cx="{x:g}" cy="26" r="46" fill="none" stroke="{CORAL}" stroke-width="3" class="ring"'
        f' style="animation-delay:{delay}s"/>'
        for delay in (0, -1.5)
    )


def voyage(theme, width):
    route = f"M20 34Q{width * 0.3} 4 {width * 0.5} 34T{width - 34} 46"
    body = (
        path(route, stroke=theme["muted"], width=2.5, extra=' stroke-dasharray="2 8"')
        + signal(route, AMBER, 6, 0, 5)
        + group(pin(CORAL), width - 34, 46, 0.8)
    )
    body += group(group(boat(theme), 0, 0, 1.25, "bob"), width * 0.42, 82)
    return (
        body
        + group(path(waves(width, 60), theme["blue"], extra=' class="flow"'), 0, 98)
        + group(
            path(waves(width, 40, 6), theme["deep"], extra=' class="flow" style="animation-duration:4.6s"'),
            -14,
            116,
        )
    )


def vitals(theme, width):
    beat = "h34l8-12l9 12h12l9-46l14 78l11-44l7 12h20"
    d = "M0 74" + beat * 3 + f"H{width}"
    body = (
        "".join(path(f"M0 {y}H{width}", stroke=theme["line"], width=1) for y in range(20, 140, 24))
        + path(d, stroke=theme["blue"], width=3.5)
        + signal(d, CORAL, 6, 0, 3.4)
    )
    heart = path("M0 14C-20 0-16-16-6-16C-2-16 0-13 0-10C0-13 2-16 6-16C16-16 20 0 0 14Z", CORAL)
    return body + circle(width - 44, 38, 26, theme["top"]) + group(heart, width - 44, 40, 1, "bob")
