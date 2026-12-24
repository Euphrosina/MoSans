# Character coverage report

English | [简体中文](GLYPHS.zh-CN.md)

Source: `cmap` of `fonts/MoSans-Regular.ttf`, read with `fonttools`. Machine-readable form: [`data/mosans.json`](../data/mosans.json).

Total mapped codepoints: **29,636**. Total glyphs: **30,463**.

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

## Notes on coverage

- Basic Latin, Latin-1 Supplement, and Latin Extended-A are complete.
- CJK Unified Ideographs covers 20,976 of 20,992 codepoints in the block; CJK Extension A covers 6,582 of 6,592.
- Hiragana covers 90 of 96, Katakana 93 of 96, and CJK Symbols and Punctuation 35 of 64.
- Cyrillic covers 136 of 256, Greek 80 of 144, and General Punctuation 57 of 112.
- Box Drawing covers 112 of 128, Math Operators 42 of 256, and Arrows 17 of 112.
- Hebrew, Arabic, Hangul Syllables, and Halfwidth Katakana are not covered.
- Enclosed Alphanumerics covers 52 of 160; the stylistic sets `ss12` and `ss13` substitute digit glyphs into circled and negative circled forms.

## Specimen verification

The conventional specimen lists only characters that the cmap actually covers. Characters missing from the font are skipped by `scripts/render_specimen.py` and reported to standard error. If you render a specimen without the font binaries, the six quantitative checks and all outline-dependent checks are considered pending, not passed.
