"""Build, validate and package offline Obsidian themes with Python 3.9+."""

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path
from textwrap import indent
from urllib.parse import unquote
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))
from marks import atlas_layers, illustration, petal_parts, svg_url
from peony import ornaments
from themes import COLLECTION, MIN_APP, SANS, VERSION


def css(spec):
    blocks = [f"/* {spec.name} | {spec.title} | v{spec.version} | MIT License */"]
    for mode in ("dark", "light"):
        palette = spec.palette(mode)
        props = {f"nk-{key}": value for key, value in palette.items()}
        props["nk-code"] = "var(--nk-deep)" if mode == "dark" else "var(--nk-side)"
        props["nk-radius"] = f"{spec.radius}px"
        props["nk-inner"] = f"{spec.inner}px"
        props["file-line-width"] = f"{spec.width}px"
        props["line-height-normal"] = spec.leading
        props["font-text-theme"] = spec.font
        props["font-interface-theme"] = SANS
        props["inline-title-font"] = spec.heading
        props.update({f"h{i}-font": spec.heading for i in range(1, 7)})
        rows = [f"  --{key}: {value};" for key, value in props.items()]
        blocks.append(f"body.theme-{mode} {{\n" + "\n".join(rows) + "\n}")
    blocks.append((SRC / "common.css").read_text(encoding="utf8").strip())
    sheets = [SRC / "navigation.css"]
    if spec.id != "grove":  # Grove has a vertical bookmark in the punched margin.
        sheets.append(SRC / "reading.css")
    if spec.id == "petal":
        blocks.append(ornaments())
        sheets.append(SRC / "styles" / "petal-ui.css")
    sheets.append(SRC / "styles" / f"{spec.id}.css")
    styles = "\n\n".join(sheet.read_text(encoding="utf8").strip() for sheet in sheets)
    blocks.append("@media screen {\n" + indent(styles, "  ") + "\n}")
    # Some marks deliberately keep the same ink in both schemes.
    for mode in ("dark", "light"):
        art = illustration(spec.id, mode)
        tiles = ""
        if spec.id == "atlas":
            tiles = f"\n  --nk-atlas-tiles: {atlas_layers(mode)};"
        if spec.id == "petal":
            layers = reversed(petal_parts(mode == "dark"))
            tiles = "\n  --nk-corolla: " + ",\n    ".join(svg_url(piece) for piece in layers) + ";"
        blocks.append(
            f"body.theme-{mode} :is(.mod-header, .cm-sizer, .empty-state-container)::before "
            f"{{\n  --nk-cover: {art};{tiles}\n}}"
        )
    return "\n\n".join(blocks) + "\n"


def luminance(color):
    channels = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return sum(v * w for v, w in zip(linear, (0.2126, 0.7152, 0.0722)))


def validate(spec):
    for mode in ("dark", "light"):
        colors = spec.palette(mode)
        for surface in ("bg", "side", "raised", "hover", "deep"):
            for ink in ("text", "muted", "accent", "secondary"):
                a, b = sorted(luminance(colors[k]) for k in (surface, ink))
                ratio = (b + 0.05) / (a + 0.05)
                if ratio < 4.5:
                    raise SystemExit(f"{spec.id} {mode} {ink} on {surface}: {ratio:.2f} < 4.5")


def validate_stylesheet(name, stylesheet, *, tile_count=0):
    urls = re.findall(r'url\("data:image/svg\+xml,([^"]+)"\)', stylesheet)
    if stylesheet.count('--nk-cover: url("data:image/svg+xml,') != 2 or len(urls) != 2 + tile_count:
        raise SystemExit(f"{name}: missing dark or light artwork")
    for data in urls:
        image = ElementTree.fromstring(unquote(data))
        if image.get("viewBox") != "0 0 96 96":
            raise SystemExit(f"{name}: wrong mark aspect ratio")
    if re.search(r"@import|url\(\s*['\"]?(?:https?:)?//", stylesheet, re.IGNORECASE):
        raise SystemExit(f"{name}: unexpected network dependency")


def files(spec):
    manifest = {
        "name": spec.name,
        "version": spec.version,
        "minAppVersion": MIN_APP,
        "author": "nkyeah",
        "authorUrl": "https://github.com/nkyeah",
    }
    versions = {"2.0.0": "1.10.6", "3.0.0": "1.10.6", "4.0.0": "1.10.6"}
    if spec.id == "petal":
        versions["4.1.0"] = "1.10.6"
    if spec.id == "grove":
        versions["4.2.0"] = "1.10.6"
    versions["4.3.0"] = "1.10.6"
    versions[spec.version] = MIN_APP
    if spec.id in ("aurora", "ocean", "cyber"):
        versions = {"1.1.0": "1.10.6", **versions}
    stylesheet = css(spec)
    validate_stylesheet(spec.name, stylesheet, tile_count={"atlas": 8, "petal": 6}.get(spec.id, 0))
    return {
        "theme.css": stylesheet,
        "manifest.json": json.dumps(manifest, indent=2) + "\n",
        "versions.json": json.dumps(versions, indent=2) + "\n",
    }


def package(output):
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for spec, paths in output:
        with zipfile.ZipFile(
            dist / f"{spec.id}-{spec.version}.zip", "w", zipfile.ZIP_DEFLATED
        ) as archive:
            for p in paths:
                archive.write(p, Path(spec.name) / p.name)
            archive.write(ROOT / "LICENSE", Path(spec.name) / "LICENSE")
    if len(output) != len(COLLECTION):
        return
    with zipfile.ZipFile(
        dist / f"NK-Obsidian-Themes-{VERSION}.zip", "w", zipfile.ZIP_DEFLATED
    ) as bundle:
        for _, paths in output:
            for p in paths:
                bundle.write(p, p.relative_to(ROOT))
        # Link to the preview gallery without adding several MB to the theme bundle.
        readme = (ROOT / "README.md").read_text(encoding="utf8")
        remote = f"https://raw.githubusercontent.com/nkyeah/obsidian-nk-themes/v{VERSION}/"
        bundle.writestr("README.md", readme.replace("](screenshots/", f"]({remote}screenshots/"))
        bundle.write(ROOT / "LICENSE", "LICENSE")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on stale generated files")
    parser.add_argument("--package", action="store_true", help="Write release ZIPs in dist/")
    parser.add_argument(
        "--theme", choices=[t.id for t in COLLECTION], help="Build only this theme, without a bundle"
    )
    args = parser.parse_args()
    if len(COLLECTION) != len({t.id for t in COLLECTION}) or len(COLLECTION) != len(
        {t.name for t in COLLECTION}
    ):
        raise SystemExit("Duplicate theme ID or name")
    output = []
    for spec in COLLECTION:
        if args.theme and spec.id != args.theme:
            continue
        validate(spec)
        folder = ROOT / "themes" / spec.name
        if not args.check:
            folder.mkdir(parents=True, exist_ok=True)
        paths = []
        for filename, content in files(spec).items():
            target = folder / filename
            if args.check:
                if not target.exists() or target.read_text(encoding="utf8") != content:
                    raise SystemExit(
                        f"Out of date: {target.relative_to(ROOT)}. Run python scripts/build.py --theme {spec.id}"
                    )
            else:
                target.write_bytes(content.encode("utf8"))
            paths.append(target)
        output.append((spec, paths))
        print("OK", spec.name, spec.version)
    if args.package:
        package(output)
        print("Packages:", ROOT / "dist")


if __name__ == "__main__":
    main()
