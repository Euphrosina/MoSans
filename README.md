> [!CAUTION]
> 
> This fork repository is to archive MoSans (https://github.com/Euphrosina/MoSans), a typeface controversial with its usage of open source licensing on glyphs appropriating commercial typefaces: MiSans (Hanyi) and Favorit (Dinamo).
>
> 此派生仓库旨在归档 MoSans (https://github.com/Euphrosina/MoSans); 该字体存在争议于试图使用开源许可协议但其字形盗用自商业字体 MiSans (汉仪) 和 Favorit (Dinamo).

## IMPORTANT/重要: On PR behaviours of original author / 关于原作者的公关行为

***(en)***

Since the copyright dispute of the typefaces was discovered, the original author of this font series has been consistently blocking related questions and has now very likely hidden one of the involved repos, *Tinglu Wenkai* (https://github.com/Euphrosina/TingLuWenKai, archived as https://github.com/Scratchbin/TingLuWenKai-archive-261226-1). At the same time, the original author has been trying to defend themself by alleged unfortunate backgrounds that are clearly suspicious according to open-source information discovered.

**Caution is strongly advised on some behaviours in this series of copyright disputes.**

The speech suppression mentioned above includes:

- Closing the repository's issues and discussions;
- Closing comment sections of related videos;
- Blocking questioners' accounts on Bilibili.

***(zh-CN)***

该系列字体的原作者自被发现版权争议起一向阻止相关质疑声且至今已经极可能隐藏涉事库之一「汀鹭文楷」(https://github.com/Euphrosina/TingLuWenKai, 存档为 https://github.com/Scratchbin/TingLuWenKai-archive-261226-1). 同时，该作者试图自辩以既有不幸人设其明显可疑据已被发掘的开源信息。

**本人强烈建议谨慎看待该系列版权争议中部分人员的表现。**

上述控评例如：

- 关闭存储库的议题区与讨论区；
- 关闭相关视频的评论渠道；
- 拉黑质疑者账号于哔哩哔哩。

Original readme text below. / 以下是原介绍文本。

# MoSans

English | [简体中文](README.zh-CN.md)

[![License: OFL 1.1](https://img.shields.io/badge/license-OFL--1.1-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.000-informational.svg)](CHANGELOG.md)
[![Weights](https://img.shields.io/badge/weights-5-informational.svg)](#typeface-family)
[![Glyphs](https://img.shields.io/badge/glyphs-30%2C463-informational.svg)](#technical-specification)
[![Unicode](https://img.shields.io/badge/codepoints-29%2C636-informational.svg)](#character-coverage)
[![Variable](https://img.shields.io/badge/variable--font-no-lightgrey.svg)](#variable-font-status)
[![Release](https://img.shields.io/badge/release-v1.000-green.svg)](https://github.com/Euphrosina/MoSans/releases/tag/v1.000)

MoSans is an open-source, modern sans-serif typeface family designed for Latin, Chinese, Cyrillic, and Greek text. It ships as five statically drawn weights, with an additional QAlt cut for each weight. Every specimen, metric, and character count in this repository is derived from the font binaries themselves.

> [!NOTE]
> MoSans is a static font family. It has no `fvar`, `gvar`, or `HVAR` table and therefore no variable axes. All five weights are separate, independently drawn outline files.

## Table of contents

- [Overview](#overview)
- [Typeface family](#typeface-family)
- [Design](#design)
- [Installation](#installation)
- [Release packages](#release-packages)
- [Usage](#usage)
- [OpenType features](#opentype-features)
- [Character coverage](#character-coverage)
- [Variable font status](#variable-font-status)
- [QAlt cuts](#qalt-cuts)
- [Specimens](#specimens)
- [Technical specification](#technical-specification)
- [Repository layout](#repository-layout)
- [Building the specimens](#building-the-specimens)
- [Contributing](#contributing)
- [Support](#support)
- [License](#license)

## Overview

MoSans is built on a 1000 units-per-em grid. Each of the ten distributed files contains 30,463 glyphs covering 29,636 Unicode codepoints. The family uses a normal width class (5), so there are no condensed or expanded cuts, and no italic or oblique cut is supplied.

The family was made for mixed-script setting: Chinese and Latin share a stable height relationship, the apertures stay open at small sizes, and stroke terminals are flat so that characters do not clog at text sizes. Five weights give a complete hierarchy from body copy to display without synthetic bolding or interpolation.

| Property | Value |
| --- | --- |
| Family name | MoSans |
| Version | 1.000 |
| Formats | TrueType (`*.ttf`) |
| Weights | 5 (300, 400, 500, 600, 700) |
| Width class | 5 (Normal) |
| Units per em | 1000 |
| Glyphs per file | 30,463 |
| Unicode codepoints | 29,636 |
| OpenType features | 23 |
| Variable font | No |
| Embedding | `fsType` 8 (editable embedding permitted) |

## Typeface family

Every row corresponds to a real file in [`fonts/`](fonts). The PostScript name of a QAlt cut is identical to its standard counterpart; the two are distributed separately for comparison.

| Subfamily | Weight | PostScript name | File | Variable |
| --- | --- | --- | --- | --- |
| Light | 300 | `MoSans-Light` | `MoSans-Light.ttf` | No |
| Regular | 400 | `MoSans-Regular` | `MoSans-Regular.ttf` | No |
| Medium | 500 | `MoSans-Medium` | `MoSans-Medium.ttf` | No |
| Semibold | 600 | `MoSans-Semibold` | `MoSans-Semibold.ttf` | No |
| Bold | 700 | `MoSans-Bold` | `MoSans-Bold.ttf` | No |
| Light QAlt | 300 | `MoSans-Light` | `MoSans-Light-QAlt.ttf` | No |
| Regular QAlt | 400 | `MoSans-Regular` | `MoSans-Regular-QAlt.ttf` | No |
| Medium QAlt | 500 | `MoSans-Medium` | `MoSans-Medium-QAlt.ttf` | No |
| Semibold QAlt | 600 | `MoSans-Semibold` | `MoSans-Semibold-QAlt.ttf` | No |
| Bold QAlt | 700 | `MoSans-Bold` | `MoSans-Bold-QAlt.ttf` | No |

Recommended pairings: Light 300 for large display and captions, Regular 400 for body copy, Medium 500 for emphasis, Semibold 600 for subheads, Bold 700 for headlines.

## Design

- **Skeleton.** A 1000-unit grid with open counters and flat stroke terminals. Corners are kept restrained rather than fully rounded.
- **Weight.** Five discrete, separately drawn outlines. There is no synthetic bold, no interpolation, and no weight axis.
- **Scripts.** Latin (Basic, Latin-1 Supplement, Latin Extended-A and parts of B), Cyrillic, Greek, CJK Unified Ideographs, CJK Extension A, Hiragana, Katakana, punctuation, arrows, mathematical operators, and box drawing.
- **Numerals.** Lining and oldstyle figures, proportional and tabular figures, slashed zero, fractions, numerators, denominators, superiors, inferiors, scientific inferiors, and ordinals.
- **Alternates.** Two stylistic sets for circled and negative circled digits, localized forms (including `i.loclTRK`), and contextual alternates.

## Installation

1. Download `MoSans-1.000-fonts.zip` from the [v1.000 release](https://github.com/Euphrosina/MoSans/releases/tag/v1.000), or take individual files from [`fonts/`](fonts), or clone this repository:

   ```bash
   git clone https://github.com/Euphrosina/MoSans.git
   cd MoSans
   ```

2. Install `MoSans-Regular.ttf` and the weights you need using your operating system font manager.
3. For web projects, copy the `fonts/` directory into your static assets and declare the faces in CSS.

Because the QAlt cuts share a PostScript name with their standard counterparts, avoid installing both variants system-wide at the same time. Load one of them explicitly by file in CSS when you need the alternate Q.

## Release packages

Prebuilt archives are attached to the [v1.000 release](https://github.com/Euphrosina/MoSans/releases/tag/v1.000). The automatically generated "Source code" archives contain the full repository.

| Asset | Contents |
| --- | --- |
| `MoSans-1.000-fonts.zip` | Ten original TTF files, `LICENSE`, bilingual README files, `INSTALL.md` and `安装说明.txt` |
| `MoSans-1.000-specimens.zip` | Five specimen images, offline HTML specimen, render scripts, technical reports and analysis data |
| `SHA256SUMS.txt` | Checksums for both archives |

Verify a download before installing:

```bash
sha256sum -c SHA256SUMS.txt
```

## Usage

Declare each weight with a separate `@font-face` rule. Do not rely on `font-weight: bold` synthesis.

```css
@font-face {
  font-family: "MoSans";
  font-style: normal;
  font-weight: 300;
  font-display: swap;
  src: url("fonts/MoSans-Light.ttf") format("truetype");
}

@font-face {
  font-family: "MoSans";
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url("fonts/MoSans-Regular.ttf") format("truetype");
}

body {
  font-family: "MoSans", sans-serif;
  font-weight: 400;
  font-size: 16px;
  line-height: 1.45;
  font-feature-settings: "kern" 1;
}

.data-table {
  font-feature-settings: "tnum" 1, "zero" 1;
}
```

To use the alternate Q, declare it as a distinct family:

```css
@font-face {
  font-family: "MoSans QAlt";
  font-weight: 400;
  src: url("fonts/MoSans-Regular-QAlt.ttf") format("truetype");
}

.brand-q { font-family: "MoSans QAlt", sans-serif; }
```

Stylistic sets for circled numerals:

```css
.circled  { font-feature-settings: "ss12" 1; }
.negative { font-feature-settings: "ss13" 1; }
```

## OpenType features

All 23 features were read from the `GSUB` and `GPOS` tables of the distributed files. `liga` and `dlig` have empty direct substitution maps; contextual substitutions (for example `w_w_w.liga`) are reached through `calt`.

| Tag | Description |
| --- | --- |
| `aalt` | Access All Alternates |
| `calt` | Contextual Alternates |
| `case` | Case-Sensitive Forms |
| `ccmp` | Glyph Composition / Decomposition |
| `dlig` | Discretionary Ligatures |
| `dnom` | Denominators |
| `frac` | Fractions |
| `kern` | Kerning |
| `liga` | Standard Ligatures |
| `lnum` | Lining Figures |
| `locl` | Localized Forms |
| `mark` | Mark Positioning |
| `numr` | Numerators |
| `onum` | Oldstyle Figures |
| `ordn` | Ordinals |
| `pnum` | Proportional Figures |
| `sinf` | Scientific Inferiors |
| `ss12` | Stylistic Set 12: circled digits |
| `ss13` | Stylistic Set 13: negative circled digits |
| `subs` | Subscript |
| `sups` | Superscript |
| `tnum` | Tabular Figures |
| `zero` | Slashed Zero |

## Character coverage

Coverage is measured from the `cmap` table of `MoSans-Regular.ttf`. The full machine-readable report is in [`data/mosans.json`](data/mosans.json) and in [`docs/GLYPHS.md`](docs/GLYPHS.md).

| Unicode block | Range | Codepoints in block | Covered | Share |
| --- | --- | --- | --- | --- |
| Basic Latin | `0x20`–`0x7E` | 95 | 95 | 100.0% |
| Latin-1 Supplement | `0xA0`–`0xFF` | 96 | 96 | 100.0% |
| Latin Ext-A | `0x100`–`0x17F` | 128 | 128 | 100.0% |
| Latin Ext-B | `0x180`–`0x24F` | 208 | 65 | 31.2% |
| IPA Extensions | `0x250`–`0x2AF` | 96 | 83 | 86.5% |
| Spacing Modifiers | `0x2B0`–`0x2FF` | 80 | 36 | 45.0% |
| Greek | `0x370`–`0x3FF` | 144 | 80 | 55.6% |
| Cyrillic | `0x400`–`0x4FF` | 256 | 136 | 53.1% |
| Hebrew | `0x590`–`0x5FF` | 112 | 0 | 0.0% |
| Arabic | `0x600`–`0x6FF` | 256 | 0 | 0.0% |
| General Punctuation | `0x2000`–`0x206F` | 112 | 57 | 50.9% |
| Superscripts/Subscripts | `0x2070`–`0x209F` | 48 | 23 | 47.9% |
| Currency | `0x20A0`–`0x20BF` | 32 | 14 | 43.8% |
| Combining Diacritics | `0x300`–`0x36F` | 112 | 56 | 50.0% |
| Arrows | `0x2190`–`0x21FF` | 112 | 17 | 15.2% |
| Math Operators | `0x2200`–`0x22FF` | 256 | 42 | 16.4% |
| Misc Technical | `0x2300`–`0x23FF` | 256 | 3 | 1.2% |
| Box Drawing | `0x2500`–`0x257F` | 128 | 112 | 87.5% |
| Geometric Shapes | `0x25A0`–`0x25FF` | 96 | 16 | 16.7% |
| Misc Symbols | `0x2600`–`0x26FF` | 256 | 5 | 2.0% |
| Dingbats | `0x2700`–`0x27BF` | 192 | 35 | 18.2% |
| Enclosed Alphanum | `0x2460`–`0x24FF` | 160 | 52 | 32.5% |
| CJK Symbols/Punct | `0x3000`–`0x303F` | 64 | 35 | 54.7% |
| Hiragana | `0x3040`–`0x309F` | 96 | 90 | 93.8% |
| Katakana | `0x30A0`–`0x30FF` | 96 | 93 | 96.9% |
| CJK Unified | `0x4E00`–`0x9FFF` | 20992 | 20976 | 99.9% |
| CJK Ext-A | `0x3400`–`0x4DBF` | 6592 | 6582 | 99.8% |
| CJK Compat | `0xF900`–`0xFAFF` | 512 | 21 | 4.1% |
| Hangul Syllables | `0xAC00`–`0xD7AF` | 11184 | 0 | 0.0% |
| Halfwidth Kana | `0xFF60`–`0xFF9F` | 64 | 0 | 0.0% |

Notable gaps: Hebrew, Arabic, Hangul syllables, and halfwidth katakana have zero covered codepoints. Latin Extended-B, IPA Extensions, Greek, and Cyrillic are partial.

## Variable font status

MoSans is **not** a variable font. All ten files were checked for `fvar`, `gvar`, `HVAR`, and `avar` tables; none are present. There are no axes, no named instances, and no interpolation between the five weights. The width class is a single value (5), so width variation is not available either.

Do not construct a weight slider by interpolating or by applying CSS `font-weight` between 300 and 700; browsers will either snap to a real file or synthesize a fake bold. Use the five real files instead.

## QAlt cuts

Each weight has a QAlt variant. The only difference between a standard cut and its QAlt cut is the glyph mapped to `U+0051` (LATIN CAPITAL LETTER Q), which points to the alternate glyph `mi.Q`. Glyph counts, codepoint coverage, metrics, features, and the PostScript name are otherwise identical.

| Standard | QAlt |
| --- | --- |
| `Q` from `MoSans-Regular.ttf` | `Q` from `MoSans-Regular-QAlt.ttf` |

## Specimens

Five specimen images are included. The first two are the conventional single-column light and dark specimens; the remaining three are styled studies.

| File | Description |
| --- | --- |
| `specimen-light.png` | Conventional specimen, light background, five fixed sections |
| `specimen-dark.png` | Conventional specimen, dark background, for reversal and small-size checks |
| `specimen-contrast.png` | Comparison style, two-column Light 300 versus Bold 700 |
| `specimen-newspaper.png` | Editorial and paper style clipping with label track and reversed block |
| `specimen-mixcard.png` | Mixed-script comparison card and typography specification sheet |

<img src="specimens/specimen-light.png" width="420" alt="MoSans conventional specimen on a light background">
<img src="specimens/specimen-dark.png" width="420" alt="MoSans conventional specimen on a dark background">

An offline, self-contained HTML specimen with interactive controls is available at [`docs/MoSans-Mobile.html`](docs/MoSans-Mobile.html). It embeds subsetted WOFF2 data and can be opened directly from the file system without a server or network connection.

## Technical specification

| Field | Value | Source |
| --- | --- | --- |
| Family | `MoSans` | `name` ID 1 |
| Subfamily | Light / Regular / Medium / Semibold / Bold | `name` ID 2 |
| PostScript name | `MoSans-<Subfamily>` | `name` ID 6 |
| Version | 1.000 | `name` ID 5 |
| `usWeightClass` | 300 / 400 / 500 / 600 / 700 | `OS/2` |
| `usWidthClass` | 5 | `OS/2` |
| `unitsPerEm` | 1000 | `head` |
| `fsType` | 8 | `OS/2` |
| `numGlyphs` | 30,463 | `maxp` |
| Mapped codepoints | 29,636 | `cmap` |
| Variable tables | none | `fvar`, `gvar`, `HVAR` |
| Feature tags | 23 | `GSUB` / `GPOS` |

Special glyphs observed in the binaries include zero variants (`zero`, `zero.zero`, `zero.tf`, `zero.osf`, `zero.dnom`, `zero.numr`), `uni0338.alt`, `i.loclTRK`, `mi.i.loclTRK`, `w_w_w.liga`, `mi.Q`, and `mi.zero.hanzi`.

## Repository layout

```text
MoSans/
├── .github/FUNDING.yml          Support link configuration
├── CHANGELOG.md                 Release history
├── CHANGELOG.zh-CN.md           Release history (Chinese)
├── CONTRIBUTING.md              Contribution guidelines
├── CONTRIBUTING.zh-CN.md         Contribution guidelines (Chinese)
├── LICENSE                      SIL Open Font License 1.1
├── README.md                    English documentation
├── README.zh-CN.md               Chinese documentation
├── data/mosans.json             Machine-readable font analysis
├── docs/
│   ├── GLYPHS.md                Character coverage report
│   ├── GLYPHS.zh-CN.md          Character coverage report (Chinese)
│   ├── TECHNICAL.md             Full technical report
│   ├── TECHNICAL.zh-CN.md        Full technical report (Chinese)
│   ├── MoSans-Mobile.html       Offline interactive specimen
│   └── wechat-pay.png           Support QR code
├── fonts/                       Ten original TTF files
├── scripts/                     Specimen renderers
└── specimens/                   Five specimen images
```

## Building the specimens

The renderers require Python 3, `Pillow`, `fonttools`, and `numpy` (for the paper grain in the newspaper specimen).

```bash
pip install Pillow fonttools numpy
```

Generate the conventional light and dark specimens:

```bash
python scripts/render_specimen.py fonts/MoSans-Regular.ttf   --name MoSans --version 1.000   --license "OFL-1.1" --out specimen
```

This writes `specimen-light.png` and `specimen-dark.png`, each at 2x resolution with the five fixed sections in order and a shared left edge. Missing characters are skipped and reported to standard error, so the character set section only lists glyphs the font actually covers.

Additional renderers:

```bash
python scripts/render_specimen.py fonts/MoSans-Light.ttf   --font2 fonts/MoSans-Bold.ttf --style contrast --out specimen-contrast
python scripts/render_newspaper.py
python scripts/render_mixcard.py
```

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Bug reports about missing glyphs, kerning, or feature behaviour should include the font file name, the codepoint or string, and the rendering environment.

## Support

If MoSans is useful to you, you can buy me a cup of milk tea. This is optional and is not linked to any license grant or support commitment.

<img src="docs/wechat-pay.png" width="240" alt="WeChat Pay QR code">

## License

MoSans is released under the [SIL Open Font License, Version 1.1](LICENSE). The fonts may be used, studied, modified, and redistributed under the terms of that license. `MoSans` is declared as the Reserved Font Name.

The specimen images and documentation in this repository are part of the same project and are provided under the same license, except where a third-party asset is explicitly credited.
