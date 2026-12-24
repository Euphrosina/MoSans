# 技术报告

[English](TECHNICAL.md) | 简体中文

本报告中的全部数值均使用 `fonttools` 直接读取分发的 TTF 二进制文件得出，未做任何推测、估算或依据样张描述反推。机器可读版本见 [`data/mosans.json`](../data/mosans.json)。

## 文件清单

| 文件 | 子家族 | `usWeightClass` | 版本 | 可变 |
| --- | --- | --- | --- | --- |
| `MoSans-Light.ttf` | MoSans Light | 300 | 1.000 | 静态 |
| `MoSans-Regular.ttf` | MoSans Regular | 400 | 1.000 | 静态 |
| `MoSans-Medium.ttf` | MoSans Medium | 500 | 1.000 | 静态 |
| `MoSans-Semibold.ttf` | MoSans Semibold | 600 | 1.000 | 静态 |
| `MoSans-Bold.ttf` | MoSans Bold | 700 | 1.000 | 静态 |
| `MoSans-Light-QAlt.ttf` | MoSans Light QAlt | 300 | 1.000 | 静态 |
| `MoSans-Regular-QAlt.ttf` | MoSans Regular QAlt | 400 | 1.000 | 静态 |
| `MoSans-Medium-QAlt.ttf` | MoSans Medium QAlt | 500 | 1.000 | 静态 |
| `MoSans-Semibold-QAlt.ttf` | MoSans Semibold QAlt | 600 | 1.000 | 静态 |
| `MoSans-Bold-QAlt.ttf` | MoSans Bold QAlt | 700 | 1.000 | 静态 |

## 通用度量

| 字段 | 数值 | 数据表 |
| --- | --- | --- |
| 每 em 单位数 | 1000 | `head` |
| `usWidthClass` | 5（正常） | `OS/2` |
| `fsType` | 8 | `OS/2` |
| 每文件字形数 | 30,463 | `maxp` |
| 已映射码位 | 29,636 | `cmap` |
| 可变字体 | 否，`fvar`、`gvar`、`HVAR` 均缺失 | — |
| 轮廓格式 | TrueType | `glyf` / `loca` |
| 斜体或倾斜体 | 未提供 | `head.macStyle`、`OS/2.fsSelection` |

## OpenType 特性

在 `GSUB` 与 `GPOS` 中共查得 23 个特性标签：`aalt`、`calt`、`case`、`ccmp`、`dlig`、`dnom`、`frac`、`kern`、`liga`、`lnum`、`locl`、`mark`、`numr`、`onum`、`ordn`、`pnum`、`sinf`、`ss12`、`ss13`、`subs`、`sups`、`tnum`、`zero`。

查找表中的观察结果：

- `ss12` 把数字映射为带圈数字，如 `U+2460` 至 `U+24EA`。
- `ss13` 把数字映射为反白带圈数字，如 `U+2776` 至 `U+24FF`。
- `tnum` 把数字与空格映射为等宽变体，如 `zero.tf`、`space.tf`。
- `onum` 把数字映射为旧式数字变体，如 `zero.osf`。
- `zero` 把各种零变体映射为对应的斜杠零，如 `zero.zero`。
- `case` 在搭配大写字母时把旧式数字改回等线形式。
- `liga` 与 `dlig` 的直接替换映射为空，上下文连字通过 `calt` 生效。
- `locl` 覆盖本地化字形，包含 `i.loclTRK`。

## 字符覆盖

| Unicode 区块 | 范围 | 区块码位数 | 已覆盖 | 占比 |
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

零覆盖的区块：希伯来文、阿拉伯文、韩文谚文音节、半角片假名。

## 特殊字形

二进制中观察到的字形名包括 `i.loclTRK`、`mi.i.loclTRK`、`w_w_w.liga`、`mi.Q`、`mi.zero`、`mi.zero.hanzi`、`mi.zero.mitype`、`mi.zero.tf`、`mi.zero.sinf`、`mi.zero.dnom`、`mi.zero.numr`、`mi.fraction`、`uni0338.alt`、`zero.zero`、`zero.osf.zero`、`zero.tf.zero`、`zero.dnom.zero`、`zero.numr.zero`、`uni2080.zero` 与 `uni2070.zero`。

## QAlt 差异

标准版与其 QAlt 版的字形集、码位覆盖、度量与特性表完全一致。`cmap` 中唯一的差异是 `U+0051`：标准版映射到 `Q`，QAlt 版映射到 `mi.Q`。两者 PostScript 名相同，因此在 CSS 中必须按文件名区分。
