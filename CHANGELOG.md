# Changelog

English | [简体中文](CHANGELOG.zh-CN.md)

All notable changes to MoSans are documented in this file. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) conventions and [Semantic Versioning](https://semver.org/spec/v2.0.0.html) is used for the family version where applicable.

## [1.000] - 2026-12-25

Initial open-source release.

### Added

- Five static weights: Light 300, Regular 400, Medium 500, Semibold 600, Bold 700.
- Five QAlt cuts with an alternate glyph for `U+0051` (LATIN CAPITAL LETTER Q).
- 30,463 glyphs per file covering 29,636 Unicode codepoints, including CJK Unified Ideographs, CJK Extension A, Hiragana, Katakana, Latin, Cyrillic, and Greek.
- 23 OpenType features, including tabular and oldstyle figures, fractions, ordinals, slashed zero, and stylistic sets `ss12` and `ss13`.
- Five specimen images and an offline interactive HTML specimen.
- Reproducible specimen renderers under `scripts/`.
- Machine-readable font analysis in `data/mosans.json`.

### Notes

- The family is static. No variable font tables or axes are present.
- No italic or oblique cut is supplied; do not synthesize one.
