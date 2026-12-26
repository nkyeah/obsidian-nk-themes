"""Original Silk Peony ornaments, embedded once per stylesheet."""

from urllib.parse import quote
from xml.etree import ElementTree


def _ornament(width, height, paths):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        'stroke-linecap="round" stroke-linejoin="round">' + paths + "</svg>"
    )
    ElementTree.fromstring(svg)
    return "url('data:image/svg+xml," + quote(" ".join(svg.split()), safe='/ =:.,()"-') + "')"


# A matched pair of arching sprays. Their ends meet behind the corolla.
SPRAY = _ornament(
    380,
    88,
    """
    <g id="branch">
      <path fill="none" stroke="#be875c" stroke-width="1.25"
        d="M12 45Q36 43 69 53Q104 63 130 49Q153 37 171 46
        M63 51Q90 49 99 32T130 22M74 53Q63 36 46 34M109 56Q134 54 145 67
        M99 32Q96 24 88 19M132 48Q139 45 145 32"/>
      <path fill="#7b8970" d="M62 49Q54 27 31 33Q43 48 62 49M74 51Q56 50 51 66Q67 64 74 51
        M114 55Q125 52 135 38Q117 38 114 55M87 46Q92 38 89 27Q76 29 87 46"/>
      <path fill="#afae80" d="M96 55Q77 53 71 68Q86 68 96 55M108 24Q118 9 135 15Q124 24 108 24
        M92 41Q104 32 118 34Q107 44 92 41"/>
      <path fill="#c66972" d="M147 41Q149 18 165 22Q162 37 147 41M126 55Q147 51 153 64Q136 66 126 55
        M103 56Q114 59 119 75Q96 73 103 56M65 43Q78 39 78 25Q65 29 65 43"/>
      <path fill="none" stroke="#ffe0b7" opacity=".7" stroke-width=".85"
        d="M37 35L59 46M103 58L116 72M78 64L92 57M151 37L160 26M118 52L131 41"/>
      <g fill="#dd8892"><circle cx="86" cy="17" r="4"/><circle cx="53" cy="59" r="2.5"/>
        <circle cx="146" cy="29" r="3.8"/><circle cx="145" cy="68" r="3.2"/></g>
      <path fill="#d3a45f" d="M11 40L16 45L11 50L6 45ZM138 10Q139 17 145 17Q139 18 138 24Q137 18 131 17Q137 17 138 10"/>
      <g fill="#b8874d"><circle cx="26" cy="51" r="1.5"/><circle cx="94" cy="68" r="2"/>
        <circle cx="60" cy="24" r="1.8"/><circle cx="152" cy="50" r="2"/></g>
    </g><use href="#branch" transform="translate(380 0) scale(-1 1)"/>
    """,
)

SPRIG = _ornament(
    54,
    32,
    """
    <path stroke="#b88c65" stroke-width="1.1" fill="none" d="M2 26Q33 27 49 5M25 22Q34 20 48 23M35 18Q40 10 33 4"/>
    <path fill="#839672" d="M21 23Q8 21 6 14Q20 12 21 23M33 19Q28 29 15 31Q19 21 33 19"/>
    <path fill="#b4a474" d="M32 17Q21 18 20 8Q33 5 32 17M37 16Q43 9 53 17Q44 20 37 16"/>
    <g fill="#ca5671"><circle cx="48" cy="23" r="3.4"/><circle cx="33" cy="5" r="2.4"/>
      <path d="M44 12Q42 4 51 3Q53 11 44 12"/></g>
    <path fill="#eb98a2" d="M44 12Q38 8 45 3L48 6Z"/>
    """,
)

FLORET = _ornament(
    32,
    32,
    """
    <defs><path id="p" d="M16 16C9 12 8 2 14 3L16 4L18 3C24 2 23 12 16 16"/></defs>
    <g fill="#cb5978"><use href="#p"/><use href="#p" transform="rotate(72 16 16)"/>
      <use href="#p" transform="rotate(144 16 16)"/><use href="#p" transform="rotate(216 16 16)"/>
      <use href="#p" transform="rotate(288 16 16)"/></g>
    <circle cx="16" cy="16" r="5.2" fill="#972d56"/><circle cx="16" cy="16" r="3.2" fill="#ffe19d"/>
    """,
)

# A fine bookmark with a small enamel clasp and two lengths of knotted thread.
TASSEL = _ornament(
    36,
    98,
    """
    <path fill="none" stroke="#b87846" stroke-width="1.25"
      d="M18 0V38Q18 48 11 55M18 40Q19 48 24 51M18 22Q-4 14 7 6Q12 3 18 22Q28 -1 31 9Q34 18 18 22"/>
    <path fill="#b24b68" d="M18 11Q10 15 18 28Q26 15 18 11M16 21Q4 10 2 20Q1 26 16 26
      M20 21Q34 9 34 21Q33 27 20 26M18 25Q3 21 8 33Q12 39 18 25Q26 39 29 32Q32 23 18 25"/>
    <path fill="#ee9598" d="M18 13Q16 21 18 22Q22 15 18 13M8 20L15 24L5 22M29 20L22 24L31 22"/>
    <circle cx="18" cy="24" r="4.6" fill="#efc574" stroke="#a36137"/>
    <circle cx="18" cy="24" r="1.9" fill="#fff0c4"/>
    <path fill="#c65174" d="M10 56Q3 68 7 87L16 85Q11 76 13 56Z"/>
    <path fill="#d58282" d="M24 51Q23 66 19 90L31 93Q27 74 27 51Z"/>
    <path stroke="#923151" fill="none" d="M11 58Q8 72 10 86M25 54Q22 77 23 91M26 57L27 92"/>
    <g fill="#c9974e"><circle cx="11" cy="55" r="3.6"/><circle cx="25" cy="51" r="3.8"/></g>
    """,
)


def ornaments():
    return (
        "body.theme-light, body.theme-dark {\n"
        f"  --nk-sprig: {SPRIG};\n  --nk-spray: {SPRAY};\n  --nk-floret: {FLORET};\n  --nk-tassel: {TASSEL};\n"
        "}"
    )
