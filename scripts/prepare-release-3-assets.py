"""Export the homepage artwork for 3.0 from the app repository (read only).

python3 scripts/prepare-release-3-assets.py --app-repo '/path/to/jikyuchan'
Needs Pillow, fonttools and brotli. The published site needs none of them.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse
import hashlib
import json
import re

from PIL import Image

parser = argparse.ArgumentParser()
parser.add_argument("--app-repo", type=Path, required=True)
app = parser.parse_args().app_repo.resolve()
root = Path(__file__).resolve().parents[1]
images = root / "assets/images"
catalog = "Jikyuchan/Assets.xcassets"
raw = "marketing/app-store/raw/3.0"
manifest = []
jobs = []


def export(*task, **options):
    jobs.append((task, options))


def convert(name, source, width, crop=None, quality=88):
    path = app / source
    picture = Image.open(path)
    picture = picture.convert("RGBA" if "A" in picture.getbands() or "transparency" in picture.info else "RGB")
    original = picture.size
    if crop:
        picture = picture.crop(crop)
    if picture.width > width:
        picture = picture.resize((width, round(picture.height * width / picture.width)), Image.LANCZOS)
    picture.save(images / f"{name}.webp", quality=quality, method=6)
    return ({"asset": f"{name}.webp", "source": source, "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                     "original_dimensions": original, "crop": crop, "dimensions": picture.size})


def asset(name, folder=""):
    return f"{catalog}/{folder}{name}.imageset/{name}.png"


# Characters, exactly as drawn in the app.
for name in ("jikyu_curious", "jikyu_happy", "jikyu_cheering", "jikyu_proud", "jikyu_normal", "okane_thinking", "okane_happy",
             "okane_cheering", "okane_normal", "okane_gentle_surprise", "usajimaru_happy", "usajimaru_curious", "usajimaru_cheering", "usajimaru_proud"):
    export("v3-" + name.replace("usajimaru", "tamepyon").replace("_", "-"), asset(name), 560)

# Clothes are drawn on a canvas 1.4 times the character's, centred on it.
for look, label in (("sheep2027", "sheep"), ("penguinSuit", "penguin"), ("hanten", "hanten"), ("duffleCoat", "duffle"), ("nordicSweater", "nordic")):
    for who in ("jikyuchan", "okaneko", "usajimaru"):
        export(f"v3-wear-{label}-{who.replace('usajimaru', 'tamepyon')}", asset(f"wear_{look}_{who}_cheering", "WinterClothes/"), 700)

for month, flower in enumerate("suisen ume tulip sakura carnation ajisai asagao himawari kikyo cosmos sazanka poinsettia".split(), 1):
    export(f"v3-flower-{month:02}", asset(f"care_flower_{flower}_sake", "Care/"), 144)
export("v3-onigiri", asset("care_onigiri_sake", "Care/"), 200)
export("v3-gamanmaru", asset("gamanmaru_token"), 200)
for name in ("coffee", "headphones", "sneaker", "bag"):
    export(f"v3-product-{name}", f"marketing/app-store/products/{name}.png", 320)
export("v3-room", asset("onboarding_hero_room"), 1672, quality=82)

# Real screens of 3.0 with sample records. Pixels are cropped and scaled only.
export("v3-screen-entrust", f"{raw}/entrust.png", 760)
export("v3-screen-consultation", f"{raw}/consultation.png", 760, (0, 0, 1320, 2130))
export("v3-screen-price", f"{raw}/price.png", 1100, (54, 1106, 1266, 1980))
export("v3-screen-timing", f"{raw}/timing.png", 1100, (58, 1595, 1262, 2332))
export("v3-screen-discover", f"{raw}/discover.png", 1100, (58, 1447, 1262, 1967))
export("v3-screen-records", f"{raw}/discover.png", 1100, (58, 2020, 1262, 2702))
export("v3-screen-points", f"{raw}/points.png", 1100, (60, 706, 1260, 1254))
export("v3-screen-elsewhere", f"{raw}/elsewhere.png", 1100, (60, 1908, 1260, 2488))
export("v3-screen-widget", f"{raw}/widget.png", 1100, (134, 322, 1186, 745))
export("v3-screen-chat", f"{raw}/chat.png", 1100, (50, 640, 1290, 1600))

icon = Image.open(app / f"{catalog}/AppIcon.appiconset/AppIcon.png").convert("RGB")
icon.resize((180, 180), Image.LANCZOS).save(images / "v3-apple-touch-icon.png", optimize=True)
icon.resize((64, 64), Image.LANCZOS).save(images / "v3-favicon.png", optimize=True)
export("v3-app-icon", f"{catalog}/AppIcon.appiconset/AppIcon.png", 160)

# Encoding is the slow part, and Pillow releases the GIL for it.
with ThreadPoolExecutor(6) as pool:
    manifest.extend(pool.map(lambda job: convert(*job[0], **job[1]), jobs))

# Characters speak in the app's own POP face (SIL OFL 1.1). Only the glyphs of the speech bubbles are kept.
from fontTools import subset  # noqa: E402
spoken = "".join(re.findall(r'class="say[^"]*"[^>]*>(.*?)</', "".join((root / page).read_text() for page in ("index.html", "support/index.html"))))
options = subset.Options(flavor="woff2", layout_features=["*"], name_IDs=["*"])
font = subset.load_font(str(app / "Jikyuchan/Fonts/KeinannMaruPOPjp.ttf"), options)
subsetter = subset.Subsetter(options)
subsetter.populate(text=re.sub(r"<[^>]*>", "", spoken) + "。、！？「」…")
subsetter.subset(font)
(root / "assets/fonts").mkdir(exist_ok=True)
subset.save_font(font, str(root / "assets/fonts/keinan-maru-pop.woff2"), options)

(root / "docs/release-3").mkdir(exist_ok=True)
(root / "docs/release-3/asset-sources.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")
print(f"{len(manifest)} images, {sum((images / m['asset']).stat().st_size for m in manifest) // 1024} KiB")
