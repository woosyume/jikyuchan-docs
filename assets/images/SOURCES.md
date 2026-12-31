# Supplied artwork provenance

## 3.0 artwork — current page (2026-12-31)

All `v3-*` files come from the app repository through `scripts/prepare-release-3-assets.py`: characters, clothes, flowers, room and icon from `Jikyuchan/Assets.xcassets`, products and screens from `marketing/app-store`. They are cropped, scaled and encoded as WebP only; nothing is redrawn, generated or relettered. Screens are real captures of 3.0 with sample records and invented shops. Sources, crops and hashes: [asset manifest](../../docs/release-3/asset-sources.json). `v3-og.png` is a capture of [og.html](../../docs/release-3/og.html), made from the same files.

`assets/fonts/keinan-maru-pop.woff2` is a subset of KeinannMaruPOPjp (Copyright (c) 2026 Yattyann; portions derived from Genei Pople, KNBobohei and Keinan Pop JP), licensed under the [SIL Open Font License 1.1](https://openfontlicense.org/).

The LINE sticker files below are still in use and unchanged. Everything else below belongs to earlier pages and is no longer served.

## Official LINE stickers (2026-10-15)

`line-sticker-{morning,okaneko,tamepyon,friends}.webp` and their `-animated.webp` variants come directly from the static PNG / animated APNG URLs exposed by [LINE STORE product 37139155](https://line.me/S/sticker/37139155). Selected sticker IDs: `911235737`, `911235753`, `911235754`, `911235760`. They match the four attached designs. No image generation, redraw, cropping, resizing, wording change, or expression change. Static versions are official static previews, explicitly identified as such in the UI. Animated versions preserve all displayed RGBA frame content, timings, dimensions (370×300) and original finite playback. Lossless WebP conversion only; original remote files remain untouched. Detailed source URLs, original hashes, sizes and frame durations: [asset manifest](../../docs/line-stickers/assets.json).

## Social sharing image

`og-jikyuchan-released.png` is the active OG / X image (1536×1024). Edited with the built-in imagegen tool from `og-jikyuchan-20261026.png` to replace the dated prerelease badge with `好評配信中`. The original source files remain intact.

`og-jikyuchan-20261026.png` is derived from the original below. Only the pink release badge lettering was changed to `2026年10月26日 / 公開予定` by local font rendering with `scripts/render-share-release.py` (LogoTypeGothic). Characters, room, composition, and all pixels outside the badge text region are unchanged. No AI image generation. This dated file is retained as a historical source; it is no longer the active OG / X image.

`og-jikyuchan.png`: user-supplied `ChatGPT Image Oct 4, 2026, 11_49_30 AM.png` from `/Users/woosyume/Desktop/jikyuchan-images/`. Original1536×1024 composition and decoded pixels retained; PNG compressed losslessly without cropping, redrawing, or upscaling. Used only by Open Graph / X metadata, not as page artwork.

All artwork is cropped from the user's approved attachments. Original character crops are preserved. The background-only Tamepyon edit is documented below. Original source boards are not bundled. Matching independent high-resolution/transparent exports were not found; cream backgrounds are preserved. Full-size WebP files are lossless and pixel-identical to the source crops. Smaller responsive candidates are downsampled only. HTML supplies section copy, Hero values, and current character names.

| Asset | Source attachment | Crop (left, top, right, bottom) | Size |
| --- | --- | --- | --- |
| `hero-room.webp` | ChatGPT Image Oct 4, 2026, 10_31_56 AM.png | `(278, 45, 652, 310)` | 374 × 265 |
| `jikyuchan.webp` | ChatGPT Image Oct 4, 2026, 10_32_19 AM.png | `(222, 95, 419, 280)` | 197 × 185 |
| `okaneko.webp` | ChatGPT Image Oct 4, 2026, 10_32_19 AM.png | `(654, 96, 862, 280)` | 208 × 184 |
| `tamepyon.webp` | ChatGPT Image Oct 4, 2026, 10_47_09 PM.png (panel 22) | `(819, 818, 964, 938)` | 145 × 120 |
| `jikyuchan-normal.webp` | ChatGPT Image Oct 4, 2026, 10_32_24 AM.png | `(437, 52, 560, 162)` | 123 × 110 |
| `jikyuchan-happy.webp` | ChatGPT Image Oct 4, 2026, 10_32_24 AM.png | `(593, 50, 739, 163)` | 146 × 113 |
| `jikyuchan-thinking.webp` | ChatGPT Image Oct 4, 2026, 10_32_24 AM.png | `(751, 47, 895, 164)` | 144 × 117 |
| `gamanmaru.webp` | ChatGPT Image Oct 4, 2026, 10_32_24 AM.png | `(1297, 48, 1506, 199)` | 209 × 151 |
| `gaman-friends.webp` | ChatGPT Image Oct 4, 2026, 10_31_56 AM.png | `(24, 842, 325, 925)` | 301 × 83 |
| `price-room.webp` | ChatGPT Image Oct 4, 2026, 10_31_56 AM.png | `(23, 579, 173, 727)` | 150 × 148 |
| `choice-room.webp` | ChatGPT Image Oct 4, 2026, 10_31_56 AM.png | `(347, 588, 478, 725)` | 131 × 137 |
| `goal-room.webp` | ChatGPT Image Oct 4, 2026, 10_31_56 AM.png | `(347, 822, 438, 921)` | 91 × 99 |
| `reading-room.webp` | ChatGPT Image Oct 4, 2026, 10_31_56 AM.png | `(300, 993, 406, 1140)` | 106 × 147 |
| `discovery-friends.webp` | ChatGPT Image Oct 4, 2026, 10_31_56 AM.png | `(425, 1043, 642, 1100)` | 217 × 57 |
| `room-day.webp` | ChatGPT Image Oct 4, 2026, 10_32_19 AM.png | `(625, 622, 832, 757)` | 207 × 135 |
| `room-night.webp` | ChatGPT Image Oct 4, 2026, 10_32_19 AM.png | `(1083, 622, 1288, 757)` | 205 × 135 |
| `app-home.webp` | ChatGPT Image Oct 4, 2026, 10_32_24 AM.png | `(389, 680, 572, 997)` | 183 × 317 |
| `app-saved.webp` | ChatGPT Image Oct 4, 2026, 10_32_24 AM.png | `(770, 680, 953, 997)` | 183 × 317 |
| `app-collection.webp` | ChatGPT Image Oct 4, 2026, 10_32_24 AM.png | `(1340, 680, 1523, 997)` | 183 × 317 |
| `insight-night-art.webp` | ChatGPT Image Oct 4, 2026, 10_32_27 AM.png | `(659, 558, 838, 773)` | 179 × 215 |
| `insight-wait-art.webp` | ChatGPT Image Oct 4, 2026, 10_32_27 AM.png | `(249, 593, 435, 773)` | 186 × 180 |
| `insight-shopping-art.webp` | ChatGPT Image Oct 4, 2026, 10_32_27 AM.png | `(452, 591, 636, 773)` | 184 × 182 |
| `app-icon.webp` | ChatGPT Image Oct 4, 2026, 10_32_19 AM.png | `(40, 622, 192, 770)` | 152 × 148 |
| `icon-night.webp` | ChatGPT Image Oct 4, 2026, 10_32_27 AM.png | `(662, 257, 703, 296)` | 41 × 39 |
| `icon-shopping.webp` | ChatGPT Image Oct 4, 2026, 10_32_27 AM.png | `(460, 254, 496, 295)` | 36 × 41 |

`apple-touch-icon.png` is the original 152×148px app-icon crop centered in a152×152px canvas (no upscaling). `favicon.png` is a64×64px downsample.

Responsive derivatives: `hero-room-320.webp`, `jikyuchan-100.webp`, `okaneko-104.webp`, `tamepyon-112.webp`, `jikyuchan-normal-64.webp`, `jikyuchan-happy-74.webp`, `jikyuchan-thinking-72.webp`, `gamanmaru-106.webp`.

`icon-night.svg` and `icon-shopping.svg` are manually authored simple vector icons following the Share Card Master's crescent/bag shapes and colors; no character tracing. Their old WebP crops remain available as provenance/reference, but are not served by the page. The wordmark is HTML text and the Apple symbol is inline SVG.

App repository assets were inspected but rejected where face/pose/props/composition differed. See `docs/asset-audit-before.md` and `docs/retina-quality-report.md` for remaining source gaps.

Tamepyon update (2026-10-06): the homepage now uses the upright-eared pink rabbit holding a carrot from panel 22 of the user-supplied sticker specification. Only the illustration area was cropped; lettering and animation-strip examples were excluded. The full-size WebP is an exact RGB source crop, and the 112×93 candidate is downsampled. No character generation, redraw, or upscaling. Existing character lineup styling is unchanged.


## Tamepyon background adjustment (2026-10-06)

Active homepage assets: `tamepyon-light.webp` (145×120) and `tamepyon-light-112.webp` (112×93). The built-in image editing tool lightened the panel-22 crop's yellow background, sparkle decorations and green ground patch to match the other character portraits' pale cream backgrounds. The original `tamepyon.webp` and its derivative remain available as provenance. Layout, displayed image dimensions, alt text and character copy are unchanged. Full prompt and tool details: [background edit record](../../docs/tamepyon-background-edit.md).

These two edited assets are maintained separately from `scripts/extract-assets.py` so rerunning original-source extraction does not overwrite the background adjustment.

## Release 1.0 authentic app screenshots (2026-10-07)

`release-price-history.webp` and `release-visual-summary.webp` are lossless rectangular excerpts of actual Simulator screenshots from the adjacent, read-only app repository. They render QA fixture records through real app components; they are not design-board mockups or reconstructed HTML screens. Exact source paths, sizes and crop coordinates are in [screenshot-sources.json](../../docs/release-1/screenshot-sources.json). No repainting, text replacement, invented values or upscaling. Visible captions identify app excerpts and sample records.

The two homepage discovery messages are exact title/subtitle pairs from `Jikyuchan/Core/PriceDecisionInsights.swift` (lines 133 and 183 at audit time). They are presented as website speech cards, not screen replicas.

## Product-story redesign — active assets (2026-10-07)

This section describes the current page; the earlier Release 1.0 notes above document the preceding layout. The old illustrated Hero and HTML insight letters are no longer served. Existing character portraits, favicon and social metadata remain in use.

The five approved high-resolution exports are `web_deposit.png`, `web_price_watch.png`, `web_choice.png`, `web_discovery.png`, and `web_goal.png` in the user's `Desktop/jikyuchan-images/homepages` folder. Full-size WebP and 800/1200px derivatives retain alpha, with quality 90 encoding. Desktop originals are untouched. Mobile choice excerpts crop the same approved illustration into three scenes; they do not redraw characters or change expressions.

The current authentic UI excerpts use the attached `11_32_21`, `11_32_49`, `11_32_46`, and `11_32_36` Simulator captures, plus the app repository's actual consultation and summary captures. Decorative phones and charts within the five illustrations are storytelling artwork, never identified as screenshots. All real UI excerpts preserve the original crop pixels losslessly, and visible captions identify the actual app and example records. No UI reconstruction, fake data, text replacement, synthetic app chrome or AI generation was added. There is no suitable actual Goal capture in the audited sources; its section uses `web_goal` artwork without a fabricated screen.

Exact filenames, dimensions, crop coordinates, original SHA-256 hashes and encoding settings: [current asset manifest](../../docs/product-redesign/asset-sources.json). Reproduction: `scripts/prepare-product-assets.py`. Byte-for-byte screenshot and original-file checks: [preservation QA](../../docs/product-redesign/preservation-qa.json).

## Support illustration (2026-10-17)

`support-friends.png` (1536×1024) was generated with the built-in imagegen tool using the two user-attached reference boards: `character-sample.png` and `ChatGPT Image Oct 4, 2026, 10_47_09 PM.png`. It is a new support illustration, not an exact crop of either board. The three original character identities, warm cream/pink/sage palette and brown hand-drawn outlines guided the result; the friends gather around a pink envelope. No lettering or app UI is included. The generated PNG is copied unchanged into the project; CSS fades its edges into the page. User source files remain untouched.
