# Technical report

English | [简体中文](TECHNICAL.zh-CN.md)

All values in this report were read directly from the distributed TTF binaries with `fonttools`. No value is inferred, estimated, or copied from a specimen description. The machine-readable source is [`data/mosans.json`](../data/mosans.json).

## File inventory

| File | Subfamily | `usWeightClass` | Version | Variable |
| --- | --- | --- | --- | --- |
| `MoSans-Light.ttf` | MoSans Light | 300 | 1.000 | Static |
| `MoSans-Regular.ttf` | MoSans Regular | 400 | 1.000 | Static |
| `MoSans-Medium.ttf` | MoSans Medium | 500 | 1.000 | Static |
| `MoSans-Semibold.ttf` | MoSans Semibold | 600 | 1.000 | Static |
| `MoSans-Bold.ttf` | MoSans Bold | 700 | 1.000 | Static |
| `MoSans-Light-QAlt.ttf` | MoSans Light QAlt | 300 | 1.000 | Static |
| `MoSans-Regular-QAlt.ttf` | MoSans Regular QAlt | 400 | 1.000 | Static |
| `MoSans-Medium-QAlt.ttf` | MoSans Medium QAlt | 500 | 1.000 | Static |
| `MoSans-Semibold-QAlt.ttf` | MoSans Semibold QAlt | 600 | 1.000 | Static |
| `MoSans-Bold-QAlt.ttf` | MoSans Bold QAlt | 700 | 1.000 | Static |

## Common metrics

| Field | Value | Table |
| --- | --- | --- |
| Units per em | 1000 | `head` |
| `usWidthClass` | 5 (Normal) | `OS/2` |
| `fsType` | 8 | `OS/2` |
| Glyphs per file | 30,463 | `maxp` |
| Mapped codepoints | 29,636 | `cmap` |
| Variable font | No | `fvar`, `gvar`, `HVAR` absent |
| Outline format | TrueType | `glyf` / `loca` |
| Italic or oblique cut | None supplied | `head.macStyle`, `OS/2.fsSelection` |

## OpenType features

23 feature tags were found in `GSUB` and `GPOS`: `aalt`, `calt`, `case`, `ccmp`, `dlig`, `dnom`, `frac`, `kern`, `liga`, `lnum`, `locl`, `mark`, `numr`, `onum`, `ordn`, `pnum`, `sinf`, `ss12`, `ss13`, `subs`, `sups`, `tnum`, `zero`.

Observations from the lookup tables:

- `ss12` maps digits to enclosed alphanumerics such as `U+2460` through `U+24EA`.
- `ss13` maps digits to negative circled digits such as `U+2776` through `U+24FF`.
- `tnum` maps digits and space to tabular variants such as `zero.tf` and `space.tf`.
- `onum` maps digits to oldstyle variants such as `zero.osf`.
- `zero` maps zero variants to slashed-zero variants such as `zero.zero`.
- `case` remaps oldstyle digits back to lining forms for use with capitals.
- `liga` and `dlig` have empty direct substitution maps; contextual ligatures are reachable through `calt`.
- `locl` covers localized forms including `i.loclTRK`.

## Character coverage

| Unicode block | Range | Codepoints in block | Covered | Share |
| --- | --- | --- | --- | --- |
| Basic Latin | `0x20`–`0x7e` | 95 | 95 | 100.0% |
| Latin-1 Supplement | `0xa0`–`0xff` | 96 | 96 | 100.0% |
| Latin Ext-A | `0x100`–`0x17f` | 128 | 128 | 100.0% |
| Latin Ext-B | `0x180`–`0x24f` | 208 | 65 | 31.2% |
| IPA Extensions | `0x250`–`0x2af` | 96 | 83 | 86.5% |
| Spacing Modifiers | `0x2b0`–`0x2ff` | 80 | 36 | 45.0% |
| Greek | `0x370`–`0x3ff` | 144 | 80 | 55.6% |
| Cyrillic | `0x400`–`0x4ff` | 256 | 136 | 53.1% |
| Hebrew | `0x590`–`0x5ff` | 112 | 0 | 0.0% |
| Arabic | `0x600`–`0x6ff` | 256 | 0 | 0.0% |
| General Punctuation | `0x2000`–`0x206f` | 112 | 57 | 50.9% |
| Superscripts/Subscripts | `0x2070`–`0x209f` | 48 | 23 | 47.9% |
| Currency | `0x20a0`–`0x20bf` | 32 | 14 | 43.8% |
| Combining Diacritics | `0x300`–`0x36f` | 112 | 56 | 50.0% |
| Arrows | `0x2190`–`0x21ff` | 112 | 17 | 15.2% |
| Math Operators | `0x2200`–`0x22ff` | 256 | 42 | 16.4% |
| Misc Technical | `0x2300`–`0x23ff` | 256 | 3 | 1.2% |
| Box Drawing | `0x2500`–`0x257f` | 128 | 112 | 87.5% |
| Geometric Shapes | `0x25a0`–`0x25ff` | 96 | 16 | 16.7% |
| Misc Symbols | `0x2600`–`0x26ff` | 256 | 5 | 2.0% |
| Dingbats | `0x2700`–`0x27bf` | 192 | 35 | 18.2% |
| Enclosed Alphanum | `0x2460`–`0x24ff` | 160 | 52 | 32.5% |
| CJK Symbols/Punct | `0x3000`–`0x303f` | 64 | 35 | 54.7% |
| Hiragana | `0x3040`–`0x309f` | 96 | 90 | 93.8% |
| Katakana | `0x30a0`–`0x30ff` | 96 | 93 | 96.9% |
| CJK Unified | `0x4e00`–`0x9fff` | 20992 | 20976 | 99.9% |
| CJK Ext-A | `0x3400`–`0x4dbf` | 6592 | 6582 | 99.8% |
| CJK Compat | `0xf900`–`0xfaff` | 512 | 21 | 4.1% |
| Hangul Syllables | `0xac00`–`0xd7af` | 11184 | 0 | 0.0% |
| Halfwidth Kana | `0xff60`–`0xff9f` | 64 | 0 | 0.0% |

Blocks with zero coverage are omitted from the summary table above: Hebrew, Arabic, Hangul Syllables, and Halfwidth Katakana.

## Special glyphs

Glyph names observed in the binaries include `i.loclTRK`, `mi.i.loclTRK`, `w_w_w.liga`, `mi.Q`, `mi.zero`, `mi.zero.hanzi`, `mi.zero.mitype`, `mi.zero.tf`, `mi.zero.sinf`, `mi.zero.dnom`, `mi.zero.numr`, `mi.fraction`, `uni0338.alt`, `zero.zero`, `zero.osf.zero`, `zero.tf.zero`, `zero.dnom.zero`, `zero.numr.zero`, `uni2080.zero`, and `uni2070.zero`.

## QAlt difference

A standard cut and its QAlt cut have identical glyph sets, codepoint coverage, metrics, and feature tables. The only `cmap` difference is `U+0051`, which maps to `Q` in the standard cut and to `mi.Q` in the QAlt cut. The PostScript names are identical, so CSS must distinguish the two by file name.
