"""Design tokens. The scene name also identifies its stylesheet and release ZIP."""

from collections.abc import Callable
from dataclasses import dataclass

import scenes

VERSION = "2.0.0"
MIN_APP = "1.10.6"
KEYS = ["bg", "side", "raised", "text", "muted", "accent", "secondary", "border", "hover", "deep"]

SANS = '"Segoe UI Variable", "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
MONO = '"Cascadia Code", "JetBrains Mono", Consolas, "PingFang SC", "Microsoft YaHei", monospace'
BOOK = 'Georgia, "Noto Serif SC", "Songti SC", "Source Han Serif SC", serif'
ROUND = '"Trebuchet MS", "PingFang SC", "Microsoft YaHei", sans-serif'
KAI = '"Palatino Linotype", "Kaiti SC", STKaiti, KaiTi, "Noto Serif SC", serif'
DISPLAY = '"Bahnschrift", "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
ROMAN = 'Baskerville, "Baskerville Old Face", "Noto Serif SC", "Songti SC", Georgia, serif'


@dataclass(frozen=True)
class Theme:
    scene: Callable
    name: str
    title: str
    heading: str
    font: str
    width: int
    leading: float
    radius: int
    inner: int
    dark: str
    light: str

    @property
    def id(self):
        return self.scene.__name__

    def palette(self, mode):
        values = getattr(self, mode).split()
        if len(values) != len(KEYS) or any(len(v) != 6 for v in values):
            raise ValueError(f"Invalid palette: {self.name} ({mode})")
        return dict(zip(KEYS, ("#" + value for value in values)))


COLLECTION = [
    Theme(
        scenes.aurora,
        "NK - Aurora Glass",
        "极光玻璃",
        SANS,
        SANS,
        760,
        1.78,
        18,
        9,
        "141b32 1b233f 232c4a eff4ff b2bedc 81efda c6b1ff 384665 293958 10152b",
        "f6f8ff e9edf9 ffffff 212e49 4d5b78 126259 6140a1 cad5e9 dcebea dfe7f8",
    ),
    Theme(
        scenes.ocean,
        "NK - Abyssal Bloom",
        "深海浮光",
        ROUND,
        SANS,
        740,
        1.82,
        24,
        12,
        "102c3b 163847 1a4050 e3f6f6 abcad3 85eee5 f4bbde 315565 234f5e 0b2331",
        "f3fbfa e1f2f3 ffffff 173e4b 43616b 065f69 794470 bfdbdf cfe9eb d5ebee",
    ),
    Theme(
        scenes.cyber,
        "NK - Neon Circuit",
        "霓虹回路",
        MONO,
        SANS,
        810,
        1.68,
        4,
        3,
        "151526 1d1c33 262441 f4f2ff bcbad8 62ebff ff9fc2 403d65 302d51 100f20",
        "f6f6ff eceafd ffffff 292049 565377 075b79 9d2159 cecbeb e1def9 e2e1f6",
    ),
    Theme(
        scenes.ink,
        "NK - Ink Passage",
        "山水行舟",
        KAI,
        BOOK,
        690,
        1.96,
        2,
        3,
        "1b2628 222f31 293739 e5ece6 b3c4be ffa68e a8d7ce 425151 344342 172123",
        "f8f7f0 eeece2 fffef9 252e2e 555d58 943623 2b605b d3d5c9 e5e5d8 e6e5d9",
    ),
    Theme(
        scenes.grove,
        "NK - Olive Grove",
        "橄榄山谷",
        BOOK,
        SANS,
        726,
        1.86,
        14,
        6,
        "22271e 2b3124 343b2a f5f0d9 c5cbb0 d0e79d ffb885 4a5037 3a472e 1a2117",
        "fff9eb f3edd7 fffdf6 303a23 595e40 42601e 91401f ddd5b6 e7e8c8 eee5c7",
    ),
    Theme(
        scenes.petal,
        "NK - Silk Peony",
        "绢上花影",
        ROMAN,
        SANS,
        714,
        1.87,
        20,
        10,
        "30202e 3b2636 462e40 ffeef1 dfbbcd ffabc4 f0cf97 684259 583348 251824",
        "fffbfa faedef ffffff 482c3b 755360 9d3156 775018 e9cdd6 f7dfe6 f6e3e8",
    ),
    Theme(
        scenes.orbit,
        "NK - Lunar Orbit",
        "月环星图",
        DISPLAY,
        SANS,
        775,
        1.78,
        18,
        8,
        "1c1932 26203f 2e2850 f6efff c1b9df c8b5ff ffc797 493f71 3c3263 16132b",
        "fbf9ff efebfc ffffff 34264f 5e537b 6044a2 8c4020 d7cdec e7e0fb e8e2f8",
    ),
    Theme(
        scenes.atlas,
        "NK - Trail Atlas",
        "山径地图",
        DISPLAY,
        SANS,
        800,
        1.72,
        6,
        4,
        "162622 1c302b 223934 e8f6e6 aacabc ffd27c 9bdfba 3b5449 30483c 111f1b",
        "f6faf3 e4efe4 fffffb 1d382e 425e50 15543c 96351d bdd3c3 d4e7d9 d9e7d9",
    ),
    Theme(
        scenes.tide,
        "NK - Indigo Tide",
        "靛海潮生",
        BOOK,
        BOOK,
        736,
        1.9,
        3,
        4,
        "142338 1c2c44 263851 e9f1ff afc3d9 9edbff ffb897 3e516b 304766 101c30",
        "faf9f3 e8edf1 fffffb 1c2f48 485b72 204e80 974128 c1d0dc dbe5ef dbe5ec",
    ),
    Theme(
        scenes.town,
        "NK - Lantern Lane",
        "灯火小巷",
        ROUND,
        SANS,
        750,
        1.8,
        12,
        7,
        "2b2326 372b2c 433334 fff1de d5bdb5 ffc578 fba4a1 60484b 503b3b 221c21",
        "fff8f0 f7e9db fffffc 412929 704e48 8d351b 65417b e4c8b8 f3deca f1dfd0",
    ),
]
