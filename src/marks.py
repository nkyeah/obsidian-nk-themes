"""Optical line work and small, scalable paper shapes. No external assets."""

from math import cos, pi, sin
from urllib.parse import quote


def gradient(name, *colors, radial=False, direction='x2=".85" y2="1"'):
    tag = "radialGradient" if radial else "linearGradient"
    if radial:
        direction = 'cx=".32" cy=".18" r=".88"'
    stops = "".join(
        f'<stop offset="{i / (len(colors) - 1):.3f}" stop-color="{color}"/>'
        for i, color in enumerate(colors)
    )
    return f'<{tag} id="{name}" {direction}>{stops}</{tag}>'


def eyes(x, y, spacing=11, ink="#152529"):
    return (
        f'<g fill="{ink}" transform="translate({x} {y})">'
        f'<ellipse rx="2.2" ry="4"/><ellipse cx="{spacing}" rx="2.2" ry="4"/></g>'
    )


def atlas(dark):
    # Four different silhouettes sit on one baseline.
    return f"""
    <path fill="{"#79aaff" if dark else "#3478f6"}" d="M4 44A40 40 0 0 1 44 4h2v40q0 2-2 2H4Z"/>
    <circle cx="71" cy="25" r="21" fill="#ffba24"/>
    <path d="M4 50H46V71A21 21 0 0 1 4 71Z" fill="#ff6655"/>
    <path d="M50 50H55Q92 50 92 87V92H87Q50 92 50 55Z" fill="#16b77c"/>
    {eyes(69, 24, 10)}
    """


def aurora(dark):
    # A continuous folded loop, with the changing edges drawn as separate ribbons.
    a = gradient("a", "#a2ebff", "#4389ff", "#4731ce", direction='x2=".3" y2="1"')
    b = gradient("b", "#693aff", "#9172ff", "#f6acdd", direction='x1=".8" y1="1" x2=".2" y2="0"')
    c = gradient("c", "#a5edff", "#5c9bff", "#7f49f3", direction='x1="1" y1=".2" x2="0" y2=".9"')
    return (
        a
        + b
        + c
        + """
    <path fill="url(#a)" d="M5 55 24 19C30 7 41 3 51 8L82 23C67 18 57 26 51 37L30 77C26 86 17 85 12 77L6 67Q2 61 5 55Z"/>
    <path fill="url(#b)" d="M40 6Q47 5 52 9L80 22Q98 31 89 49L73 80C81 57 62 47 45 39L24 29Q19 27 23 20Q29 8 40 6Z"/>
    <path fill="url(#c)" d="M10 74Q17 82 32 75L66 58Q77 53 75 46L89 29Q96 37 89 50L73 81Q66 94 51 91L24 85Q14 83 10 74Z"/>
    <path fill="none" stroke="#fff" opacity=".58" d="M24 22Q30 6 44 7M14 78Q23 83 40 74L67 60"/>
    """
    )


def ocean(dark):
    return (
        gradient("a", "#b4ffeb", "#26dac3", "#02a4af", "#237cc6", radial=True)
        + gradient("b", "#b6edff", "#76baff", "#4576db", radial=True)
        + """
    <circle cx="75" cy="19" r="13" fill="url(#b)"/>
    <circle cx="49" cy="9" r="5" fill="#4ad5ca"/>
    <path fill="url(#a)" d="M19 27C34 10 55 16 67 36S94 63 74 80S15 94 8 68Q2 47 19 27Z"/>
    <path fill="none" stroke="white" opacity=".6" stroke-width="3.5" d="M18 48Q20 36 32 30"/>
    """
        + eyes(40, 48, 14)
    )


def petal(dark):
    """Overlapping lobes with a folded lip and a small gold stamen cluster."""
    outer = ("#ffcbbd", "#ec8595", "#a83760") if dark else ("#ffd4c3", "#f9949b", "#b52955")
    inner = ("#ffdfc2", "#ff8890", "#b63455") if dark else ("#ffe0bf", "#ff8586", "#c63755")
    art = gradient("silk", *outer, direction='x1=".25" x2=".65" y2=".92"')
    art += gradient("coral", *inner, direction='x1=".65" x2=".28" y2=".94"')
    art += """
    <defs>
      <g id="fan">
        <path fill="url(#silk)" d="M48 51C38 40 19 34 24 16Q27 6 37 9
          Q42 0 50 6Q61 1 66 12C73 27 62 41 48 51Z"/>
        <path fill="#fff3df" opacity=".4" d="M27 16Q29 7 38 11Q43 3 50 8Q60 3 65 13
          Q57 7 51 11Q43 6 40 14Q34 11 27 16"/>
      </g>
      <path id="fold" fill="url(#coral)" d="M48 51Q25 42 30 24Q34 16 42 20Q50 11 56 19
        Q64 17 65 26C65 38 57 46 48 51Z"/>
      <g id="stamen" fill="#ffdf8a">
        <path stroke="#ffe6a8" stroke-width="1.5" d="M48 49L49 38"/>
        <circle cx="49" cy="38" r="2.3"/>
      </g>
    </defs>"""
    for shape, count, angle in [("fan", 7, 9), ("fold", 5, 32), ("stamen", 9, 3)]:
        for i in range(count):
            art += f'<use href="#{shape}" transform="rotate({angle + i * 360 / count:.1f} 48 48)"/>'
    return art + '<circle cx="48" cy="48" r="6" fill="#ffbd56"/>'


def ink(dark):
    color = "#f2f2f2" if dark else "#181818"
    rings = []
    for i in range(19):
        a = i * pi / 19
        x, y = 48 + 10 * cos(2 * a), 48 + 10 * sin(2 * a)
        rings.append(
            f'<ellipse transform="translate({x:.2f} {y:.2f}) rotate({i * 180 / 19:.2f})" rx="35" ry="19"/>'
        )
    return f'<g fill="none" stroke="{color}" stroke-width="1.65">{"".join(rings)}</g>'


def cyber(dark):
    ink = "#b7eb91" if dark else "#164832"
    art = ""
    for i in range(12):
        x = 7.3 + i * 7.4
        h = 5 + 55 * (0.5 + 0.5 * sin(i * 0.64 - 1.12)) ** 2 + 14 * (i / 11)
        y = 48 - h / 2 + 5 * sin(i * 0.62)
        art += f'<rect x="{x:.1f}" y="{y:.1f}" width="4.9" height="{h:.1f}" rx="2.45" fill="{ink}"/>'
    return art


def orbit(dark):
    fill = (
        ["#fff", "#d0e4ff", "#536497", "#151d39", "#a6b2d3"]
        if dark
        else ["#fff", "#d5e3ff", "#8ea5df", "#344377", "#1d284f"]
    )
    return (
        gradient("metal", *fill, radial=True)
        + gradient("edge", "#7089c6", "#f5fbff", "#405487")
        + """
    <g transform="rotate(-31 48 48)">
    <ellipse cx="48" cy="48" rx="48" ry="12" fill="none" stroke="url(#edge)" stroke-width="3"/>
    <circle cx="48" cy="48" r="33" fill="url(#metal)"/>
    <path d="M1 47C0 63 96 63 95 47" fill="none" stroke="url(#edge)" stroke-width="3.6"/>
    <circle cx="85" cy="59" r="5" fill="#729fff"/>
    </g>"""
    )


def town(dark):
    # A hand-cut, uneven sun printed in a single ink.
    ink = "#f49f74" if dark else "#d16840"
    ends = [
        (50, 4),
        (65, 12),
        (82, 16),
        (85, 32),
        (93, 47),
        (84, 64),
        (79, 81),
        (61, 84),
        (48, 94),
        (33, 84),
        (16, 81),
        (11, 64),
        (3, 51),
        (9, 34),
        (16, 18),
        (34, 11),
    ]
    strokes = ""
    for i, (x, y) in enumerate(ends):
        angle = i * pi / 8
        dx, dy = 3.4 * cos(angle), 3.4 * sin(angle)
        strokes += f"M{x - dx:.1f} {y - dy:.1f}l{2 * dx:.1f} {2 * dy:.1f}L{48 + 13 * sin(angle):.1f} {48 - 13 * cos(angle):.1f}Z"
    return (
        f'<circle cx="48" cy="48" r="25" fill="{ink}"/><path d="{strokes}" stroke="{ink}" fill="{ink}" stroke-width="2.6"/>'
        + eyes(46, 46, 13, "#38241f")
    )


def grove(dark):
    """An olive cutting with fine veins, two fruits and a low sun."""
    shadow, mid, light = ("#589672", "#99c77c", "#c7db82") if dark else ("#245344", "#559456", "#a9bb56")
    stem = "#b6c890" if dark else "#506b37"
    ink = "#718568" if dark else "#395143"
    return (
        gradient("leaf", light, mid, shadow, direction='x1="1" y1="0" x2=".2" y2="1"')
        + gradient("fruit", "#bfcc7c", "#708943", ink, radial=True)
        + f"""
    <circle cx="26" cy="21" r="14.5" fill="#efb952"/>
    <path d="M19 88Q29 68 52 51Q68 39 74 20 M37 64Q36 49 27 39M48 54Q58 64 79 62
      M29 73Q23 65 13 61 M57 46Q56 32 51 26M38 63Q48 75 62 76"
      fill="none" stroke="{stem}" stroke-width="2.6"/>
    <path d="M67 35Q62 11 88 3Q91 26 67 35ZM36 58Q11 55 7 30Q36 31 36 58Z"
      fill="url(#leaf)"/>
    <path fill="{mid}" d="M56 45Q41 33 48 10Q66 22 56 45ZM58 60Q69 44 94 53Q80 70 58 60Z"/>
    <path fill="{light}" d="M28 73Q9 76 1 55Q21 53 28 73ZM44 70Q63 64 77 82Q51 89 44 70Z"/>
    <path d="M67 35Q72 22 82 12M36 58Q28 44 16 37M56 45L51 21M58 60L83 55M28 73L10 60M44 70L67 79"
      stroke="#f7f5c9" opacity=".75" fill="none" stroke-width="1.35"/>
    <path d="M52 52Q68 49 77 39M38 64L36 79" stroke="{stem}" stroke-width="1.9" fill="none"/>
    <ellipse cx="80" cy="38" rx="7" ry="10" transform="rotate(44 80 38)" fill="url(#fruit)"/>
    <ellipse cx="35" cy="82" rx="6.6" ry="9.5" transform="rotate(14 35 82)" fill="url(#fruit)"/>
    <path d="M24 90h-9M7 90H4M56 90h-9" stroke="{stem}" opacity=".65" stroke-width="2"/>"""
    )


def tide(dark):
    ink = "#a4caff" if dark else "#2a5289"
    waves = ""
    for i in range(10):
        waves += f"M6 {40 + i * 4}c19 {5 - i * 2} 26 {-52 + i * 2} 46 {-24 + i * 2}S73 {35 + i * 2} 90 {20 + i * 4}"
    return f'<path d="{waves}" stroke="{ink}" stroke-width="2.4" fill="none"/>'


MARKS = {f.__name__: f for f in (atlas, aurora, ocean, petal, ink, cyber, orbit, town, grove, tide)}


def illustration(key, mode):
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" '
        'stroke-linecap="round" stroke-linejoin="round">' + MARKS[key](mode == "dark") + "</svg>"
    )
    return 'url("data:image/svg+xml,' + quote(" ".join(svg.split()), safe="/ =:.,()-") + '")'
