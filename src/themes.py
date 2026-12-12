"""Palettes, type and proportions for the ten installable themes."""

from dataclasses import dataclass

VERSION = "3.0.0"
MIN_APP = "1.10.6"
KEYS = ["bg", "side", "raised", "text", "muted", "accent", "secondary", "border", "hover", "deep"]
SANS = '"Inter Variable", Inter, "Segoe UI Variable", "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif'
ROUND = '"Google Sans Flex", "Segoe UI Variable", "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif'
BOOK = 'Georgia, "Songti SC", "Noto Serif SC", "Source Han Serif SC", "Songti TC", serif'
ROMAN = '"Iowan Old Style", "Palatino Linotype", "Noto Serif SC", "Songti SC", Georgia, serif'


@dataclass(frozen=True)
class Theme:
    id: str
    name: str
    title: str
    family: str
    heading: str
    font: str
    width: int
    leading: float
    radius: int
    inner: int
    dark: str
    light: str

    def palette(self, mode):
        values = getattr(self, mode).split()
        if len(values) != len(KEYS) or any(len(v) != 6 for v in values):
            raise ValueError(f"Invalid palette: {self.name} ({mode})")
        return dict(zip(KEYS, ("#" + value for value in values)))


COLLECTION = [
    Theme(
        "atlas",
        "NK - Trail Atlas",
        "拼色",
        "play",
        ROUND,
        SANS,
        758,
        1.78,
        24,
        12,
        "171a20 1d222c 232a35 e9ecf3 b2bece a2c6ff 90dfbb 343d49 263e63 1d222c",
        "ffffff f0f4fa ffffff 21252b 505b69 174fa8 17684c dfe4ed d8e7ff f0f4fa",
    ),
    Theme(
        "aurora",
        "NK - Aurora Glass",
        "棱光",
        "play",
        ROUND,
        SANS,
        746,
        1.82,
        20,
        10,
        "18181f 20202a 282735 f3f1fd bbb8ce c1b7ff 8de0ec 3d3b4a 383352 20202a",
        "ffffff f4f3fc ffffff 222330 56576d 5040b1 126673 e4e3f0 e6e3ff f4f3fc",
    ),
    Theme(
        "ocean",
        "NK - Abyssal Bloom",
        "浮游",
        "play",
        ROUND,
        ROUND,
        734,
        1.8,
        24,
        14,
        "131d20 19262b 202d33 e6f5f6 adc6ca 80ded6 a4cafb 324348 1f4546 19262b",
        "fcffff eef7f7 ffffff 182e32 465c61 056455 2f5296 d9e8e8 d1eeed eef7f7",
    ),
    Theme(
        "petal",
        "NK - Silk Peony",
        "花序",
        "play",
        ROMAN,
        SANS,
        714,
        1.85,
        19,
        11,
        "201a1e 292227 332a2e f5ecef d1bdc6 ffafbf eec397 4b3b43 53313f 292227",
        "fffdfc fbf3f4 ffffff 34262c 68555b 9c3057 885020 eee0e2 fbe1e8 fbf3f4",
    ),
    Theme(
        "ink",
        "NK - Ink Passage",
        "墨线",
        "studio",
        SANS,
        SANS,
        724,
        1.82,
        14,
        8,
        "212121 181818 2b2b2b f4f4f4 bcbcbc ececec 9ed3c7 3e3e3e 353535 181818",
        "ffffff f8f8f8 ffffff 202020 595959 171717 156150 e7e7e7 eaeaea f8f8f8",
    ),
    Theme(
        "cyber",
        "NK - Neon Circuit",
        "脉冲",
        "studio",
        SANS,
        SANS,
        796,
        1.72,
        12,
        7,
        "16181a 101213 232629 eceef0 b7bec0 b7eb91 9adfcc 34383b 303934 101213",
        "ffffff f6f8f6 ffffff 202421 555c57 275f36 135f69 e2e8e4 e2eee5 f6f8f6",
    ),
    Theme(
        "orbit",
        "NK - Lunar Orbit",
        "银环",
        "studio",
        SANS,
        SANS,
        750,
        1.78,
        16,
        9,
        "17191e 101216 22252b edeef4 b5bccb aac4ff c9bafd 343842 2b3548 101216",
        "fefeff f4f6fa ffffff 21242c 555968 304f9b 5b498b e2e4ec e3e9f5 f4f6fa",
    ),
    Theme(
        "town",
        "NK - Lantern Lane",
        "暖阳",
        "paper",
        BOOK,
        BOOK,
        714,
        1.91,
        14,
        8,
        "262624 1f1f1e 30302d f4f1e9 c5c2b9 f8ae90 dad0b1 42423e 46352d 1f1f1e",
        "faf9f5 f0efe9 fffefa 282722 5d5a52 923e21 5d5831 e4e1d8 eae3d9 f0efe9",
    ),
    Theme(
        "grove",
        "NK - Olive Grove",
        "青芽",
        "paper",
        ROMAN,
        SANS,
        732,
        1.85,
        16,
        9,
        "20241e 1b1e19 282d25 eef1e6 bdc5b3 c3e0a3 f2c697 40463c 364432 1b1e19",
        "fafbf6 f0f2ea fffffb 252c23 565f4d 3b612f 845124 e0e5d9 e2e9d8 f0f2ea",
    ),
    Theme(
        "tide",
        "NK - Indigo Tide",
        "蓝调",
        "paper",
        BOOK,
        BOOK,
        704,
        1.94,
        12,
        7,
        "1b2027 151a20 252b34 e9edf2 b8c0ce a4caff f4c392 38404b 2b3949 151a20",
        "fafaf8 eff1f3 ffffff 232a33 4c5968 214d8b 76462d e0e4e7 dfe8f3 eff1f3",
    ),
]
