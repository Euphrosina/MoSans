# Contributing to MoSans

English | [简体中文](CONTRIBUTING.zh-CN.md)

Thanks for taking the time to improve MoSans. This document describes how to report problems and how to propose changes.

## Reporting issues

Open an issue with the following information:

- The exact font file name, for example `MoSans-Medium.ttf`.
- The codepoint (such as `U+4E00`) or the exact string that reproduces the problem.
- The operating system, browser or rendering engine, and its version.
- A screenshot when the problem is visual.
- The OpenType feature tags in effect, if any.

Useful issue categories: missing glyph, incorrect mapping, kerning pair, feature behaviour, metric inconsistency, or documentation error.

## Proposing changes

1. Open an issue describing the change before starting substantial work.
2. Fork the repository and create a branch from `main`.
3. Keep changes focused. A single issue per pull request is preferred.
4. If you change a font binary, state the tool and version used, and describe which glyphs or tables changed.
5. If you change a specimen renderer, regenerate the affected images with the commands in the [README](../README.md) and include the resulting files.
6. Verify that the technical reports in `data/mosans.json` still match the binaries.

## Verifying the binaries

```bash
pip install fonttools
python -c "from fontTools.ttLib import TTFont; f=TTFont('fonts/MoSans-Regular.ttf'); print(f['name'].getDebugName(1), f['maxp'].numGlyphs, len(f.getBestCmap()))"
```

Expected output for version 1.000: `MoSans 30463 29636`.

## Style

- Documentation uses GitHub Flavored Markdown with sentence-case headings, fenced code blocks with language hints, and tables for structured data.
- Do not add emoji to documentation or commit messages.
- Do not introduce a second typeface into specimen samples without naming it.
- Keep specimen images free of stretching, outlines, drop shadows, and gradient fills.

## License

By contributing, you agree that your contributions are licensed under the [SIL Open Font License, Version 1.1](LICENSE).
