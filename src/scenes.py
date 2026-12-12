"""Small, deterministic landscape illustrations. One local SVG per scheme."""

from math import cos, pi, sin
from random import Random
from urllib.parse import quote


def path(d, fill="none", stroke=None, width=1, opacity=1):
    line = f' stroke="{stroke}" stroke-width="{width}"' if stroke else ""
    alpha = f' opacity="{opacity}"' if opacity != 1 else ""
    return f'<path d="{d}" fill="{fill}"{line}{alpha}/>'


def dot(x, y, r, color, opacity=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" opacity="{opacity}"/>'


def gradient(name, colors, direction='x2="0" y2="1"'):
    tag = "linearGradient" if direction else "radialGradient"
    stops = "".join(
        f'<stop offset="{round(i / (len(colors) - 1), 3)}" stop-color="{c}"/>'
        for i, c in enumerate(colors)
    )
    return f'<{tag} id="{name}" {direction}>{stops}</{tag}>'


def group(transform, contents):
    return f'<g transform="{transform}">{contents}</g>'


def sky(*colors):
    return gradient("sky", colors) + path("M0 0H900V156H0Z", "url(#sky)")


def stars(rng, count, color="#fff", height=130):
    flecks = "".join(f"M{rng.randrange(900)} {rng.randrange(height)}h.1" for _ in range(count))
    return path(flecks, stroke=color, width=1.4, opacity=0.65)


def birds(x, y, color):
    return group(
        f"translate({x} {y})",
        path(
            "M0 0q8 -1 11 4q2 -6 12 -8M28 9q6 -1 9 3q3 -5 9 -5M53 -4q4 -1 7 2q2 -5 8 -6",
            stroke=color,
            width=1.6,
        ),
    )


def ridge(rng, base, variation, color, step=10):
    def point(x):
        h = base + variation * (sin(x / 73) + 0.53 * sin(x / 32) + 0.23 * cos(x / 12))
        return f"{x} {round(h + rng.uniform(-3, 3))}"

    return path("M" + " ".join(point(x) for x in range(0, 901, step)) + "V156H0Z", color)


def aurora(dark, rng):
    art = sky(*(["#0a1136", "#245283", "#73cbc4"] if dark else ["#8485d9", "#89dcdf", "#ffefd7"]))
    art += stars(rng, 126)
    art += gradient("a", ["#7c55fc", "#61f5e7", "#cdffe7"], 'x2=".2" y2="1"')
    art += gradient("b", ["#7664ff", "#c49bff", "#61ffe1"], 'x2=".1" y2="1"')
    for i in range(16):
        d = f"M-10 {66 - i * 3}C180 {125 - i * 7} 218 {-70 - i * 2} 411 {17 - i * 3}S715 {134 - i * 3} 920 {-9 - i * 5}"
        art += path(d, stroke="url(#a)", width=3 + i, opacity=round(0.54 / (i + 1), 3))
    for i in range(12):
        d = f"M130 {86 - i * 4}Q308 {-9 - i * 4} 423 {48 - i * 4}T916 {39 - i * 5}"
        art += path(d, stroke="url(#b)", width=4 + i, opacity=round(0.44 / (i + 1), 3))
    art += dot(690, 38, 20, "#fffaed", 0.15) + dot(690, 38, 13, "#ffffed")
    art += ridge(rng, 95, 16, "#43548c" if dark else "#687cb2")
    art += path(
        "M0 76L128 114 214 60 241 79 262 71 354 110 488 78 599 115 740 76 900 106V156H0",
        "#283963" if dark else "#416397",
    )
    art += path(
        "M181 81L214 60 241 79 262 71 286 88 259 78 250 87 217 68 222 81 206 73Z M452 87L488 78 522 89 487 83Z",
        "#cbecff",
    )
    art += gradient(
        "lake", ["#8eebdf", "#5265ae", "#242654"] if dark else ["#e7fff3", "#8dd5dc", "#736abb"]
    )
    art += path("M0 111H900V156H0Z", "url(#lake)")
    art += path(
        "".join(
            f"M{rng.randrange(150, 750)} {rng.randrange(113, 156)}h{rng.randrange(6, 64)}"
            for _ in range(46)
        ),
        stroke="#aefbeb",
        opacity=0.58,
    )
    for edge in [0, 900]:
        forest = "M0 97V128H310Z M0 122V156H195Z"
        for x in range(0, 260, 8):
            y = 105 + x // 12
            h = int((260 - x) * rng.uniform(0.06, 0.32))
            forest += f"M{x} {y - h}l-7 {h + 1}h14Z"
        art += group(
            f"translate({edge} 0) scale({-1 if edge else 1} 1)",
            path(forest, "#0d193a" if dark else "#233e68"),
        )
    return art


def ocean(dark, rng):
    art = sky(*(["#125574", "#103759", "#0a1838"] if dark else ["#9dede5", "#52c2d2", "#2d6e9e"]))
    art += path(
        "M180 0L50 156H97L230 0ZM243 0L117 156H136L261 0ZM310 0L200 156H382L430 0ZM668 0L571 156H625L723 0",
        "#bffffd",
        opacity=0.085,
    )
    art += stars(rng, 86, "#c7fbff", 156)
    art += gradient("bell", ["#fffbee", "#8cf4fa", "#4bafdf", "#5e6cc2"])
    art += gradient("coral", ["#fff8db", "#ffb9d6", "#ce8ceb", "#976ace"])
    for x, y, s, angle, g in [
        (62, 25, 0.68, 26, "coral"),
        (242, 72, 0.38, -30, "bell"),
        (389, 12, 1.23, -19, "bell"),
        (582, 65, 0.55, 18, "coral"),
        (724, 20, 0.85, 26, "bell"),
        (856, 97, 0.42, 33, "coral"),
    ]:
        jelly = dot(0, 32, 69, "#9ffbfc", 0.055) + dot(0, 32, 56, "#9ffbfc", 0.075)
        for i in range(-5, 6):
            d = f"M{i * 7} 40q{rng.randrange(-30, 5)} 30 0 52t-7 {rng.randrange(32, 93)}"
            jelly += path(
                d, stroke="#fbe1fa" if i % 2 else "#acffff", width=3 if abs(i) < 2 else 1.2, opacity=0.78
            )
        jelly += path("M-45 44C-48 -17 44 -15 45 44Q0 60 -45 44Z", f"url(#{g})", "#e8ffff", 1.3, 0.94)
        jelly += path("M-45 44Q0 28 45 44Q0 61 -45 44Z", "#fff9dc", opacity=0.76)
        jelly += path(
            "M-32 38Q-31 12 -5 2Q-16 12 -12 36M13 37Q18 15 2 1Q32 10 32 39",
            stroke="#fff",
            width=1.4,
            opacity=0.65,
        )
        jelly += path("M-35 19Q-26 6 -10 5", stroke="#fff", width=3.5, opacity=0.75)
        art += group(f"translate({x} {y}) scale({s}) rotate({angle})", jelly)
    for _ in range(24):
        x, y, r = rng.randrange(900), rng.randrange(156), rng.randrange(2, 7)
        art += path(f"M{x} {y}a{r} {r} 0 1 0 .01 0", stroke="#c2ffff", opacity=0.6)
    return art


def cyber(dark, rng):
    art = sky(*(["#171548", "#653389", "#ff6595"] if dark else ["#7079ff", "#fd92ba", "#ffdf8b"]))
    art += stars(rng, 85)
    art += gradient("sun", ["#fff495", "#ff5f8c"])
    art += '<clipPath id="orb"><circle cx="507" cy="69" r="59"/></clipPath>'
    art += (
        '<g clip-path="url(#orb)">'
        + path(
            "M430 8H580V46H430Z" + "".join(f"M430 {48 + i * 9}h150v{8 - i}H430Z" for i in range(8)),
            "url(#sun)",
        )
        + "</g>"
    )
    for layer, color in enumerate(["#773d89", "#332665", "#100e31"]):
        x = 0
        while x < 900:
            w = rng.randrange(12, 46)
            y = 109 - int(rng.uniform(0.25, 1) * min(101, 20 + abs(x - 507) * 0.29)) + layer * 5
            art += path(f"M{x} 119V{y}h{w}V119Z", color)
            if layer and y < 90:
                neon = rng.choice(["#73ffff", "#ff639f", "#be99ff"])
                art += path(f"M{x + 5} {y}v-13m0 13h{w - 7}v{110 - y}", stroke=neon, width=1.6)
                art += path(
                    "".join(f"M{x + 5} {k}h{w // 3}" for k in range(y + 6, 110, 6)),
                    stroke=neon,
                    width=2,
                    opacity=0.72,
                )
            x += w + rng.randrange(1, 10)
    art += path("M0 116H900V156H0Z", "#1c1643")
    art += path(
        "M0 117H900M0 121H900M0 128H900M0 139H900M0 155H900"
        + "".join(f"M{450 + i * 38} 117l{i * 43} 39" for i in range(-12, 13)),
        stroke="#48efff",
        opacity=0.64,
    )
    art += path("M0 145L900 121M0 149L900 122", stroke="#ff60a9", width=2)
    return art


def ink(dark, rng):
    art = sky(*(["#384951", "#95a8a4", "#d0c4a4"] if dark else ["#dddccd", "#fdf9e9", "#e5e3d9"]))
    art += dot(576, 56, 38, "#ef7050" if dark else "#c34b38")
    for i, c in enumerate(["#92a29a", "#667e79", "#354f50", "#182f33"]):
        y = 83 + i * 20
        points = []
        for x in range(0, 901, 5):
            v = sin(x / 45 + i * 2) + sin(x / 90 - 1 + i) + cos(x / 17 + i) * 0.33 + sin(x / 6) * 0.1
            points.append(f"{x} {int(y + v * (25 if x < 360 or x > 700 else 9) + rng.randrange(-4, 4))}")
        art += path("M" + " ".join(points) + "V156H0Z", c, opacity=0.86)
        if i < 3:
            art += path(f"M0 {y + 1}q240 -28 410 1t500 -10V156H0Z", "#fffde9", opacity=0.31)
    art += path(
        "M0 111Q330 100 511 112T900 109V156H0", "#f5efdb" if not dark else "#bcc8be", opacity=0.91
    )
    art += path("M0 83Q89 88 175 121T332 148L362 156H0ZM900 91L710 141 622 156H900Z", "#1b3536")
    for x in [16, 34, 84, 96, 129, 764, 772, 822, 859, 875]:
        h = rng.randrange(22, 58)
        tree = path(f"M0 9V-{h}", stroke="#102629", width=2)
        for a in range(0, h, 7):
            tree += path(f"M0 -{a + 12}l-{(h - a) // 3} 15l{(h - a) * 2 // 3} -4Z", "#172d2c")
        art += group(f"translate({x} {int(100 + min(x, 900 - x) * 0.24)})", tree)
    art += path("M470 131q22 3 48 -1l-8 6h-33Z M487 129l1 -29 13 24Z", "#203336")
    art += path("M453 139h71m-52 4h32M329 123h85m144 -3h88", stroke="#465c59", opacity=0.64)
    return art + birds(384, 42, "#233938") + birds(250, 22, "#233938")


def grove(dark, rng):
    if dark:
        colors = ["#49385d", "#cf6a6c", "#fdc587"]
        hills = ["#9b5268", "#723e5c", "#56344d", "#302a48", "#20203a"]
    else:
        colors = ["#ffc074", "#ffe2a3", "#fff7d7"]
        hills = ["#eb9c52", "#d46d3e", "#9a9e56", "#607548", "#274f41"]
    art = sky(*colors) + dot(269, 60, 41, "#fff4c4")
    art += path(
        "M0 40q92 2 100 -11t95 1l-17 4 95 5ZM643 38l49 -7q12 -19 41 -10q27 -9 45 6l122 10Z",
        "#fffbdc",
        opacity=0.58,
    )
    art += ridge(rng, 91, 13, hills[0], 30)
    art += path("M0 73Q89 55 349 108T900 65V156H0", hills[1])
    art += path("M0 120Q290 99 472 80T900 114V156H0", hills[2])
    art += path("M0 97Q151 62 388 125T900 84V156H0", hills[3])
    art += path(
        "M580 78C694 95 327 103 472 134L573 156H454C231 100 668 94 570 78", "#ffdb94", opacity=0.95
    )
    art += path("M0 129Q202 103 458 156H0ZM900 104Q738 100 566 156H900Z", hills[4])
    art += path(
        "".join(f"M{600 + i * 27} 156Q{685 + i * 23} 123 {791 + i * 11} 109" for i in range(11)),
        stroke=hills[2],
        width=3,
        opacity=0.6,
    )
    for x, y, s in [
        (143, 95, 1.5),
        (171, 95, 1.1),
        (188, 97, 0.88),
        (472, 82, 0.94),
        (489, 80, 1.21),
        (501, 80, 0.83),
        (630, 80, 1.25),
        (649, 82, 0.74),
        (782, 129, 2),
        (816, 125, 2.5),
        (848, 122, 1.7),
        (70, 133, 2.4),
    ]:
        tree = path("M0 0V-11", stroke="#332636", width=2) + path(
            "M0 -39C5 -30 12 -4 0 -5C-10 -5 -5 -28 0 -39", hills[-1]
        )
        art += group(f"translate({x} {y}) scale({s})", tree)
    for x, y, s in [(510, 79, 0.8), (532, 78, 1.3), (574, 79, 0.9)]:
        house = path("M0 0V-19L12 -29 26 -19V0", "#fff2c9") + path("M26 0V-19H50V0", "#eaac67")
        house += path("M-3 -18L11 -31H39L53 -18H25L11 -27 1 -18Z", "#ac412b")
        house += path("M10 0v-11h5V0M31 -14h4v6h-4ZM40 -14h4v6h-4Z", "#4c3341")
        art += group(f"translate({x} {y}) scale({s})", house)
    return art + birds(338, 33, hills[-1])


def petal(dark, rng):
    art = sky(*(["#37243f", "#713958", "#a55d74"] if dark else ["#f2bfc7", "#ffdfd3", "#fff0dc"]))
    art += dot(443, 78, 65, "#ffdfb8" if dark else "#fff6d9", 0.93)
    art += path("M370 78a73 73 0 1 0 .01 -1", stroke="#ffecbc", width=1.5)
    art += stars(rng, 48, "#fff6cc", 156)
    for flip in [False, True]:
        spray = path(
            "M0 137Q106 51 257 61T388 28Q384 70 246 65T0 160M92 91Q105 39 199 9Q118 42 104 94M224 63Q273 88 291 133Q266 90 210 62",
            "#512c42",
        )
        for x, y, a in [
            (60, 104, 30),
            (84, 87, -75),
            (113, 49, -45),
            (169, 30, 0),
            (209, 62, -48),
            (215, 66, 134),
            (256, 90, -24),
            (276, 103, 120),
            (322, 59, -30),
            (300, 65, 62),
            (375, 38, -67),
            (20, 139, 86),
        ]:
            leaf = path("M0 0Q16 -26 53 -8Q34 9 0 0", "#39635a" if x % 2 else "#647954") + path(
                "M0 0L45 -8", stroke="#ecd995"
            )
            spray += group(f"translate({x} {y}) rotate({a})", leaf)
        for x, y, s in [
            (33, 110, 1.34),
            (103, 75, 0.73),
            (120, 111, 0.93),
            (165, 22, 1.16),
            (233, 62, 1.27),
            (282, 113, 0.74),
            (315, 55, 0.63),
            (366, 34, 0.41),
        ]:
            flower = ""
            for j in range(7):
                color = rng.choice(["#fad0cc", "#fff3e8", "#f99da8", "#ffe7da"])
                flower += group(
                    f"rotate({j * 51 + rng.randrange(12)})",
                    path("M0 0C-22 -13 -19 -39 -5 -33L0 -30C15 -44 23 -14 0 0Z", color, "#d87286", 0.7)
                    + path("M0 0L-6 -20 -1 -9 4 -16Z", "#d54a70"),
                )
            flower += dot(0, 0, 9, "#c2385c")
            for j in range(13):
                flower += dot(round(7 * cos(j * 2.4)), round(7 * sin(j * 2.4)), 1.6, "#ffdb78")
            spray += group(f"translate({x} {y}) scale({s})", flower)
        art += group("translate(900 156) rotate(180)" if flip else "translate(0 0)", spray)
    for x, y, a in [
        (379, 110, 20),
        (424, 89, -35),
        (487, 28, 80),
        (474, 111, -11),
        (399, 50, 128),
        (524, 75, -38),
        (320, 151, 214),
        (686, 129, -32),
        (127, 139, -50),
    ]:
        art += group(f"translate({x} {y}) rotate({a})", path("M0 0Q12 -16 23 -9Q22 3 0 0", "#e66584"))
    return art


def orbit(dark, rng):
    art = sky(*(["#100e29", "#231a49", "#403472"] if dark else ["#8d99da", "#c3bcea", "#fee2cf"]))
    art += stars(rng, 138, height=156)
    for x, y, r in [(113, 31, 6), (219, 119, 4), (406, 42, 6), (806, 79, 5), (674, 11, 4), (42, 95, 3)]:
        art += path(
            f"M{x - r} {y}l{r - 1} -1 1 -{r + 4} 1 {r + 4} {r - 1} 1 -{r - 1} 1 -1 {r + 4} -1 -{r + 4}Z",
            "#fffde5",
        )
    art += path(
        "M0 113Q429 -24 900 82M0 145Q404 14 900 94M129 156Q396 -5 763 0", stroke="#fff0d2", opacity=0.48
    )
    art += gradient("moon", ["#fff6e9", "#f59f88", "#a84d6a"], 'x2=".9" y2=".4"')
    art += gradient("planet", ["#fff6c0", "#f3b074", "#bd5f89", "#512e69"], 'x2=".3" y2="1"')
    art += dot(175, 65, 31, "url(#moon)") + dot(778, 93, 15, "url(#moon)") + dot(351, 111, 5, "#e59b7b")
    ring = ""
    for a, b, c, w in [
        (184, 31, "#ff9e83", 2),
        (170, 28, "#ffe1af", 7),
        (150, 24, "#ffbf9d", 2),
        (138, 21, "#ef978d", 3),
    ]:
        ring += path(f"M-{a} 0a{a} {b} 0 0 0 {a * 2} 0", stroke=c, width=w)
    planet = dot(0, 0, 81, "#fab799", 0.12) + group("scale(1 -1)", ring) + dot(0, 0, 67, "url(#planet)")
    planet += '<clipPath id="p"><circle r="67"/></clipPath><g clip-path="url(#p)">'
    for i in range(10):
        planet += path(
            f"M-76 {i * 11 - 61}q80 21 152 0",
            stroke="#fff3b5" if i % 2 else "#b84c75",
            width=rng.choice([2, 3, 9]),
            opacity=0.4,
        )
    planet += "</g>" + ring
    return art + group("translate(540 77) rotate(-16)", planet)


def atlas(dark, rng):
    base, land, ink, route = (
        ["#182e31", "#2c4c46", "#a1cf9b", "#ffd175"]
        if dark
        else ["#dceadc", "#b8d3b0", "#306853", "#ba4326"]
    )
    art = path("M0 0H900V156H0Z", base)
    for x, y, a in [(129, 22, -13), (422, 170, 12), (810, 42, -17)]:
        lines = ""
        for i in range(1, 18):
            pts = []
            for j in range(55):
                t = j * 2 * pi / 55
                r = (
                    i
                    * 9
                    * (1 + 0.15 * sin(3 * t + 0.07 * i) + 0.08 * cos(6 * t) + 0.036 * cos(9 * t + i / 7))
                )
                pts.append(f"{round(1.39 * r * cos(t))} {round(0.81 * r * sin(t))}")
            lines += path(
                "M" + " ".join(pts) + "Z",
                land if i == 1 else "none",
                ink,
                1.75 if i % 5 == 0 else 0.9,
                0.63,
            )
        art += group(f"translate({x} {y}) rotate({a})", lines)
    art += path(
        "".join(f"M{i} 0v156" for i in range(0, 900, 52)) + "M0 52H900M0 104H900",
        stroke=ink,
        opacity=0.3,
    )
    track = "M-5 119L115 82 214 105 319 46 403 68 471 37 588 95 704 66 795 101 910 39"
    art += path(track, stroke=base, width=9) + path(track, stroke=route, width=4)
    for x, y in [(115, 82), (319, 46), (471, 37), (588, 95), (795, 101)]:
        art += dot(x, y, 10, base) + dot(x, y, 8, route) + dot(x, y, 4, base)
    art += (
        dot(55, 45, 29, base) + path("M55 21L67 61 55 51 43 61Z", ink) + path("M55 21V51L43 61Z", route)
    )
    return art


def tide(dark, rng):
    art = sky(*(["#1a3159", "#7a7491", "#e09a79"] if dark else ["#f2d4ac", "#faecd1", "#fcdb9a"]))
    art += dot(343, 61, 43, "#ffe3a1" if dark else "#db5c41")
    art += path(
        "M0 23H265q28 7 -13 7H158q-18 4 0 6h43q33 7 -19 7H0ZM465 54h201q25 -2 6 -5h-66q-22 -6 12 -7h282v17H465Z",
        "#fff4cd",
        opacity=0.73,
    )
    art += path("M0 102L176 71 247 94 455 102 594 35 682 83 777 46 900 92V156H0", "#47668c")
    art += path("M532 65L594 35 653 67 604 51 616 68 593 53 569 68 576 55Z", "#fff2d2")
    for x, y, s in [(458, 108, 1.1), (391, 93, 0.56), (676, 99, 0.71)]:
        art += group(
            f"translate({x} {y}) scale({s})",
            path("M-33 0H34L21 9H-19Z M0 0V-47H2V0", "#2c3454")
            + path("M-3 -4H-28L-3 -43ZM6 -4H26L6 -38Z", "#fff5d3"),
        )
    for i, col in enumerate(["#427e9c", "#17557a", "#15375b", "#112842"]):
        y = 100 + i * 18
        waves = f"M-130 {y}" + "q60 -32 113 -4t112 4" * 5
        art += path(waves + "v110H-130Z", col)
        art += path(waves, stroke="#fff4d7", width=3)
        art += group("translate(0 7)", path(waves, stroke="#c1ddd3", opacity=0.8))
    wave = path(
        "M0 156C131 127 98 -4 216 19C255 25 268 56 251 71Q221 41 207 70C195 104 241 131 327 156Z",
        "#153458",
    )
    for i in range(7):
        wave += path(
            f"M{8 + i * 29} 158C{121 + i * 10} 117 {100 + i * 11} {23 + i * 5} 218 {27 + i * 4}",
            stroke="#83c6ca" if i % 2 else "#f4ead0",
            width=2 + i % 3,
        )
    wave += path(
        "M97 78Q146 -12 229 19Q268 28 264 79L252 61 248 82 233 62 220 74 215 57 193 67 202 48 170 62 179 44 142 66 144 50Z",
        "#fff4d8",
    )
    for _ in range(26):
        wave += dot(rng.randrange(119, 288), rng.randrange(8, 82), rng.randrange(1, 4), "#fff9e5")
    art += wave + group("translate(900 52) scale(-.7 .7)", wave)
    return art + birds(403, 31, "#152e4c")


def town(dark, rng):
    colors = ["#172544", "#494471", "#e08477"] if dark else ["#89b7d2", "#ffceb7", "#fbdeae"]
    art = sky(*colors) + stars(rng, 66, height=86) + dot(645, 32, 20, "#fff3c9")
    art += path(
        "M0 97L39 87 125 91 247 57 378 99 515 48 660 94 768 65 900 102V156H0Z", "#585074", opacity=0.56
    )
    wall = (
        ["#75374a", "#365171", "#9c5346", "#423755", "#5b4155"]
        if dark
        else ["#c95c47", "#4f888b", "#ecac56", "#8b6481", "#dc825d"]
    )
    x = -17
    while x < 900:
        w = rng.choice([64, 80, 96])
        y = rng.randrange(52, 101)
        roof = "#231e37" if dark else "#543347"
        home = path(f"M0 156V{y}L{w // 2} {y - 34} {w} {y}V156Z", rng.choice(wall))
        home += path(
            f"M0 {y}l{w // 2} -34 {w // 2} 34v5l-{w // 2} -31L0 {y + 5}M9 {y - 6}v-25h10v18", roof
        )
        home += dot(w // 2, y - 9, 6, "#ffd58c" if dark else roof)
        home += path(f"M0 {y + 3}h{w}M0 148h{w}", stroke=roof, width=3)
        for col in range(10, w - 8, 16):
            for row in range(y + 10, 141, 26):
                c = (
                    rng.choice(["#ffdb93", "#ffad5b", "#402942"])
                    if dark
                    else rng.choice(["#694052", "#393456", "#ffe5a6"])
                )
                home += path(f"M{col} {row}h10v15h-10Z", c)
                home += path(f"M{col} {row + 5}h10m-5 -5v15m-7 1h14", stroke=roof)
        art += group(f"translate({x} 0)", home)
        x += w
    for x in [126, 432, 730]:
        art += path(f"M{x} 156v-54m-5 0h10l3 -13h-16Z", "#ffda91", roof, 3) + dot(
            x, 95, 17, "#ffc769", 0.15
        )
    return art + birds(306, 25, roof)


def illustration(scene, mode):
    art = scene(mode == "dark", Random(62))
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 156" '
        'stroke-linecap="round" stroke-linejoin="round">' + art + "</svg>"
    )
    return 'url("data:image/svg+xml,' + quote(svg, safe="/ =:.,()-") + '")'
