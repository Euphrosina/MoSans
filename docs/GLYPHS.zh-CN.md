# 字符覆盖报告

[English](GLYPHS.md) | 简体中文

数据来源：`fonts/MoSans-Regular.ttf` 的 `cmap` 表，使用 `fonttools` 读取。机器可读形式见 [`data/mosans.json`](../data/mosans.json)。

已映射码位总数：**29,636**。字形总数：**30,463**。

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

## 覆盖情况说明

- 基本拉丁、Latin-1 补充与拉丁扩展 A 为完整覆盖。
- CJK 统一汉字覆盖该区块 20,992 个码位中的 20,976 个；CJK 扩展 A 覆盖 6,592 个中的 6,582 个。
- 平假名覆盖 96 个中的 90 个，片假名覆盖 96 个中的 93 个，CJK 符号与标点覆盖 64 个中的 35 个。
- 西里尔文覆盖 256 个中的 136 个，希腊文覆盖 144 个中的 80 个，通用标点覆盖 112 个中的 57 个。
- 制表符覆盖 128 个中的 112 个，数学运算符覆盖 256 个中的 42 个，箭头覆盖 112 个中的 17 个。
- 希伯来文、阿拉伯文、韩文谚文音节与半角片假名未覆盖。
- 带圈字母数字覆盖 160 个中的 52 个；`ss12` 与 `ss13` 会把数字字形替换为带圈及反白带圈形式。

## 样张核验

常规样张只列出 `cmap` 真正覆盖的字符。`scripts/render_specimen.py` 会跳过字体缺失的字符并在标准错误中告警。若在没有字体二进制的情况下渲染样张，六项量化条目以及所有依赖轮廓与实测的自检项都必须标记为待验，不得视为已通过。
