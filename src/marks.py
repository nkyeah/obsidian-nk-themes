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


def atlas_pieces(dark):
    """Clockwise from blue. The static mark and moving tiles share the same paths."""
    blue, red = ("#7cb5ff", "#ff8a79") if dark else ("#397cfa", "#f46150")
    return (
        f"""<path fill="{blue}" d="M4 41Q5 8 40 4Q46 4 46 10V42Q46 46 42 46H9Q4 46 4 41Z"/>
        <path fill="#a2dbff" d="M23 46Q26 24 46 22V42Q46 46 42 46Z"/>""",
        """<path fill="#ffc339" d="M51 5H65Q91 5 91 31V45Z"/>
        <path fill="#ee9d08" d="M51 5L91 45H62Q51 45 51 34Z"/>
        <path fill="#ffdb76" d="M51 5H66L91 30V45Z"/>""",
        """<path fill="#16a875" d="M51 51Q93 47 92 92Q49 95 51 51Z"/>
        <path fill="#71d495" d="M51 51Q93 47 92 92Z"/>
        <path fill="#c8f7aa" d="M51 51Q71 62 79 79Z"/>""",
        f"""<path fill="{red}" d="M5 51H45V71A20 20 0 0 1 5 71Z"/>
        <path fill="#c3393a" opacity=".48" d="M5 51H45L28 76Z"/>
        <path fill="#ffb38b" d="M5 51H45L25 71Z"/>""",
    )


def atlas(dark):
    return "".join(atlas_pieces(dark))


def aurora(dark):
    """A continuous band. The three overlapping passes have different sheens."""
    sky = "#cdf8ff" if dark else "#a3edff"
    return (
        gradient("ice", sky, "#7392fc", "#4131bb", direction='x1=".2" x2=".8" y2=".85"')
        + gradient("iris", "#dbb6ff", "#9978ff", "#4521bf", direction='x1=".8" x2=".3" y2="1"')
        + gradient("glass", "#80ebff", "#5b86ec", "#8c43ed", direction='x1="1" x2="0" y2=".8"')
        + """
    <path fill="url(#ice)" d="M8 61 28 18C35 5 48 5 57 12L78 30Q57 16 48 38L35 70Q19 96 8 78Q4 70 8 61Z"/>
    <path fill="url(#iris)" d="M27 22Q38 0 55 10L82 28Q95 36 88 52L73 80Q80 61 59 48L33 33Q24 28 27 22Z"/>
    <path fill="url(#glass)" d="M7 72Q15 83 35 72L72 52Q87 43 84 30Q96 40 86 56L71 82Q65 92 51 90L23 86Q10 84 7 72Z"/>
    <path fill="none" stroke="#fff" stroke-width="1.6" opacity=".58"
      d="M10 61 28 22Q37 2 55 12M12 78Q22 82 40 71L72 54Q83 48 85 40M35 33 65 51"/>
    <path fill="#a5ceff" d="M77 1Q77 11 88 11Q77 12 77 22Q75 12 66 11Q76 11 77 1Z"/>
    <circle cx="14" cy="29" r="3" fill="#a683fa"/>"""
    )


def ocean(dark):
    """A droplet with a translucent tide inside and three rising bubbles."""
    base = "#3cbbd5" if dark else "#117f9f"
    return (
        gradient("pool", "#b9ffeb", "#49deca", base, radial=True)
        + gradient("tide", "#75edd3", "#049baf", "#256ab5", direction='x2="0" y2="1"')
        + gradient("foam", "#f2feff", "#8edcec", "#368bcd", radial=True)
        + """
    <path id="drop" d="M7 58C6 39 21 29 35 13Q40 7 46 13C56 25 78 41 78 60C78 101 7 102 7 58Z" fill="url(#pool)"/>
    <path d="M7 58Q22 43 42 54T78 56C81 101 6 102 7 58Z" fill="url(#tide)"/>
    <path d="M8 59Q23 44 42 55T77 56" fill="none" stroke="#d9fff6" stroke-width="2.4"/>
    <path d="M17 46Q19 40 29 31M50 84Q62 82 67 73" fill="none" stroke="white" opacity=".72" stroke-width="4"/>
    <g fill="url(#foam)"><circle cx="75" cy="20" r="12"/><circle cx="87" cy="42" r="5"/>
    <circle cx="56" cy="7" r="4"/></g><circle cx="70" cy="16" r="2.5" fill="#fff"/>"""
    )


def petal_parts(dark) -> tuple[str, str, str]:
    """Three independent washes, each sharing the flower's centre at (48, 48)."""
    shell = ("#fff2dd", "#ffb9b8", "#bb4167") if dark else ("#ffe1d5", "#f895a3", "#b42a58")
    rouge = ("#ffcab0", "#ff7586", "#a12550") if dark else ("#ffb79d", "#ed5d76", "#8a1746")
    heart = ("#ff9c84", "#d63558", "#80133e") if dark else ("#ff897d", "#c62550", "#711036")

    def wreath(name, paths, petals):
        # Slightly different fan sizes break up the outline at small icon sizes.
        copies = "".join(
            f'<use href="#{name}" transform="rotate({angle}) scale({size})"/>' for angle, size in petals
        )
        return f'<defs><g id="{name}">{paths}</g></defs><g transform="translate(48 48)">{copies}</g>'

    outer = gradient("silk", *shell, direction='x1=".24" x2=".68" y2=".86"') + wreath(
        "fan",
        """
        <path fill="url(#silk)" stroke="#c95869" stroke-width=".6"
          d="M0 0C-8-14-26-21-20-35Q-18-40-12-39Q-9-47-1-43Q7-48 11-40
          Q24-40 18-24Q13-12 0 0Z"/>
        <path fill="#fff2d8" opacity=".84"
          d="M-20-34Q-18-40-12-38Q-8-46-1-42Q7-47 11-39Q20-40 19-30
          Q16-38 9-36Q4-43-2-39Q-8-41-11-35Q-16-37-20-34Z"/>
        <path fill="#9c203d" opacity=".27"
          d="M-12-36Q-8-30-4-17Q-11-30-12-36M7-32Q7-23-3-12Z"/>
        """,
        [(-11, 1), (37, 0.94), (84, 1.03), (129, 0.96), (175, 1), (217, 0.94), (260, 1.02), (304, 0.93)],
    )
    middle = gradient("rouge", *rouge, direction='x1=".6" x2=".25" y2=".84"') + wreath(
        "cup",
        """
        <path fill="url(#rouge)" stroke="#fff4db" stroke-width=".85"
          d="M1 1C-2-10-22-12-17-26Q-15-33-8-30Q-4-37 4-32
          C11-35 18-29 16-22Q14-9 1 1Z"/>
        <path fill="#ffd5b6"
          d="M-17-26Q-14-33-8-30Q-4-37 4-32Q15-35 16-23Q13-30 5-28
          Q-5-29-6-21Q-9-29-17-26Z"/>
        <path fill="#aa1f44" opacity=".58" d="M-14-25Q-8-27-5-17Q-9-22-14-25M8-24Q3-23 1-12Z"/>
        """,
        [(7, 1), (70, 0.91), (127, 0.98), (190, 0.92), (245, 0.99), (306, 0.88)],
    )
    core = gradient("carmine", *heart, direction='x2=".28" y2=".76"') + wreath(
        "curl",
        """
        <path fill="url(#carmine)" stroke="#ffddb9" stroke-width="1"
          d="M-1 2C-9-7-17-11-13-18Q-11-23-5-21Q0-26 5-20Q15-21 11-10L-1 2Z"/>
        <path fill="#ffb596" d="M-13-15Q-5-24 5-16Q-2-17-7-10Q-7-15-13-15"/>
        """,
        [(27, 1), (95, 0.96), (171, 0.9), (239, 1), (310, 0.86)],
    )
    gold = wreath(
        "anther",
        """
        <path d="M0 0Q-3-6 0-12" fill="none" stroke="#ffc45a" stroke-width="1.4"/>
        <ellipse cy="-12" rx="1.7" ry="2.6" fill="#ffe68e"/>
        """,
        [
            (0, 1),
            (42, 0.78),
            (82, 0.98),
            (120, 0.86),
            (157, 1),
            (206, 0.8),
            (243, 1),
            (284, 0.82),
            (322, 0.91),
        ],
    )
    gold += (
        '<circle cx="48" cy="48" r="5" fill="#ffb637"/><circle cx="47" cy="47" r="2.5" fill="#fff5b0"/>'
    )
    return outer, middle, core + gold


def petal(dark):
    return "".join(petal_parts(dark))


def ink(dark):
    """An off-centre, open whirl of concentric pen strokes."""
    color = "#f2f2f2" if dark else "#181818"
    strokes = []
    for i in range(9):
        r = 41 - 2.9 * i
        # Vary the length and centre of each stroke to open the lower edge.
        a, b = -0.43 + i * 0.16, 5.04 + i * 0.09
        cx, cy = 46 + i * 0.62, 48 + 0.38 * i
        strokes.append(
            f'<path stroke-width="{2.4 - i * 0.115:.2f}" '
            f'd="M{cx + r * cos(a):.2f} {cy + r * sin(a):.2f} A{r:.2f} {r:.2f} 0 1 1 '
            f'{cx + r * cos(b):.2f} {cy + r * sin(b):.2f}"/>'
        )
    return (
        f'<g fill="none" stroke="{color}" transform="rotate(43 48 48)">{"".join(strokes)}</g>'
        f'<circle cx="81" cy="58" r="6" fill="{color}"/>'
    )


def cyber(dark):
    """Two offset signal traces. End caps stay visible when the icon is small."""
    ink, glint = ("#c2f79c", "#59cca4") if dark else ("#145636", "#279c82")
    bars = []
    for i, height in enumerate((9, 20, 40, 16, 49, 82, 61, 25, 38, 20, 8)):
        x = 8 + i * 8
        start = 48 - height / 2
        bars.append(
            f'<path d="M{x} {start:.1f}v{height * 0.62:.1f}" stroke="{ink}"/>'
            f'<path d="M{x} {start + height * 0.62 + 2:.1f}V{start + height + 2:.1f}" stroke="{glint}"/>'
        )
    return f'<g stroke-width="4.5" stroke-linecap="butt">{"".join(bars)}</g>'


def orbit(dark):
    light = "#a0bcff" if dark else "#8298d2"
    return (
        gradient("globe", "#fff", "#c5d9ff", light, "#485b99", "#1b244e", radial=True)
        + gradient("edge", "#7996db", "#f3f8ff", "#718cc7")
        + f"""
    <g transform="rotate(-30 48 48)">
    <ellipse cx="48" cy="48" rx="51" ry="13" fill="none" stroke="url(#edge)" stroke-width="3"/>
    <circle cx="48" cy="48" r="32" fill="url(#globe)"/>
    <path d="M17 42Q49 35 79 42M17 48Q49 40 79 48" fill="none" stroke="#e8f3ff" opacity=".22" stroke-width="2"/>
    <path d="M-3 48C-2 65 98 65 99 48" fill="none" stroke="url(#edge)" stroke-width="4.3"/>
    <path d="M0 52Q21 68 84 59" fill="none" stroke="{light}" stroke-width="1.4"/>
    <circle cx="86" cy="58" r="4.8" fill="#8098fc"/>
    </g>
    <path fill="{light}" d="M17 6Q17 16 27 16Q17 16 17 27Q16 16 6 16Q16 16 17 6Z"/>
    <circle cx="84" cy="76" r="2.8" fill="{light}"/>"""
    )


def town(dark):
    """A sunrise over two hills, built from three overlapping ink washes."""
    terra, ridge = ("#fc9567", "#df754a") if dark else ("#d36b3e", "#a4442d")
    rays = []
    for i in range(11):
        a = pi * (1.0 + i / 10)
        length = 44 if i % 2 else 40
        rays.append(
            f"M{48 + 32 * cos(a):.2f} {51 + 32 * sin(a):.2f}"
            f"L{48 + length * cos(a):.2f} {51 + length * sin(a):.2f}"
        )
    return (
        gradient("day", "#ffd476", "#ffab59", terra, direction='x2="0" y2="1"')
        + f"""
    <path fill="none" stroke="{terra}" stroke-width="3.8" d="{"".join(rays)}"/>
    <path fill="url(#day)" d="M22 54A26 26 0 1 1 74 54Z"/>
    <path fill="{terra}" d="M5 63Q24 50 51 61Q67 67 91 59Q66 76 44 68Q21 61 5 68Z"/>
    <path fill="{ridge}" d="M12 75Q26 66 47 74T85 73Q68 87 44 81Q27 74 12 79Z"/>
    <path stroke="{terra}" d="M36 88h19" stroke-width="3"/>"""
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
    """An engraved swell beneath a small amber moon."""
    ink, sea = ("#c8d6ff", "#7faceb") if dark else ("#283d77", "#3e77ba")
    waves = []
    for i in range(8):
        y = 48 + 5 * i
        waves.append(f"M5 {y}C30 {y - 5} 29 {y - 37} 50 {y - 29}S69 {y + 5} 91 {y - 16}")
    return (
        gradient("indigo", ink, sea, ink, direction='x2="1" y2=".3"')
        + f'<path d="{"".join(waves)}" stroke="url(#indigo)" stroke-width="2.75" fill="none"/>'
        + '<circle cx="71" cy="16" r="9" fill="#dea766"/>'
    )


MARKS = {f.__name__: f for f in (atlas, aurora, ocean, petal, ink, cyber, orbit, town, grove, tide)}


def svg_url(paths):
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" '
        'stroke-linecap="round" stroke-linejoin="round">' + paths + "</svg>"
    )
    return 'url("data:image/svg+xml,' + quote(" ".join(svg.split()), safe="/ =:.,()-") + '")'


def illustration(key, mode):
    return svg_url(MARKS[key](mode == "dark"))


def atlas_layers(mode):
    origins = ((0, 0), (48, 0), (48, 48), (0, 48))
    return ",\n    ".join(
        svg_url(f'<g transform="scale(2) translate({-x} {-y})">{piece}</g>')
        for piece, (x, y) in zip(atlas_pieces(mode == "dark"), origins)
    )
