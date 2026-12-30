import re
from base64 import b64encode
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "guitar-puuro.html"
LICENSE_FILES = (
    "THIRD_PARTY_NOTICES.md",
    "LICENSE",
    "vendor/alphatab/LICENSE-MPL-2.0.txt",
    "vendor/alphatab/font/Bravura-OFL.txt",
    "vendor/musescore/COPYRIGHT.txt",
    "vendor/musescore/SAMPLE-SOURCES.csv",
    "vendor/freepats/CC0-1.0.txt",
)


def base64_asset(path):
    return b64encode((ROOT / path).read_bytes()).decode("ascii")


def build():
    template = (ROOT / "app.html").read_text(encoding="utf-8")
    alphatab = (ROOT / "vendor/alphatab/alphaTab.min.js").read_text(encoding="utf-8")
    if re.search(r"<(?:/?script\b|!--)", alphatab, re.IGNORECASE):
        raise ValueError("The alphaTab bundle contains markup that cannot be inlined safely.")
    licenses = "\n\n".join(
        f"{path}\n\n{(ROOT / path).read_text(encoding='utf-8')}" for path in LICENSE_FILES
    )
    values = {
        "ALPHATAB_JS": alphatab,
        "BRAVURA_WOFF2": base64_asset("vendor/alphatab/font/Bravura.woff2"),
        "DEMO_GP": base64_asset("demo/puuro-warm-up.gp"),
        "DEFAULT_SF3": base64_asset("vendor/musescore/MuseScore_General_Lite.sf3"),
        "GUITAR_SF3": base64_asset("vendor/freepats/Puuro_Guitars.sf3"),
        "LICENSES": escape(licenses),
    }
    placeholder = r"\{\{([A-Z0-9_]+)\}\}"
    keys = re.findall(placeholder, template)
    if sorted(keys) != sorted(values):
        raise ValueError("The HTML template must contain each asset placeholder exactly once.")

    file = NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=ROOT, delete=False)
    temporary = Path(file.name)
    try:
        with file:
            file.write(re.sub(placeholder, lambda match: values[match[1]], template))
        temporary.replace(OUTPUT)
    finally:
        temporary.unlink(missing_ok=True)

    print(f"Built {OUTPUT.name} ({OUTPUT.stat().st_size / 2**20:.1f} MiB)")


if __name__ == "__main__":
    build()
