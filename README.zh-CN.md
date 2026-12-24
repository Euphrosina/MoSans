# MoSans

[English](README.md) | 简体中文

[![License: OFL 1.1](https://img.shields.io/badge/license-OFL--1.1-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.000-informational.svg)](CHANGELOG.md)
[![Weights](https://img.shields.io/badge/weights-5-informational.svg)](#字体家族)
[![Glyphs](https://img.shields.io/badge/glyphs-30%2C463-informational.svg)](#技术规格)
[![Unicode](https://img.shields.io/badge/codepoints-29%2C636-informational.svg)](#字符覆盖)
[![Variable](https://img.shields.io/badge/variable--font-no-lightgrey.svg)](#可变字体状态)
[![Release](https://img.shields.io/badge/release-v1.000-green.svg)](https://github.com/Euphrosina/MoSans/releases/tag/v1.000)

MoSans 是一套开源现代无衬线字体家族，面向拉丁字母、中文、西里尔字母与希腊字母的混排场景。家族提供五个独立绘制的静态字重，每个字重另附一个 QAlt 版本。本仓库中的全部样张、度量数据与字符统计均直接读取字体二进制文件得出。

> [!NOTE]
> MoSans 是静态字体家族，不含 `fvar`、`gvar`、`HVAR` 表，因此没有任何可变轴。五个字重均为分别绘制的独立轮廓文件。

## 目录

- [项目简介](#项目简介)
- [字体家族](#字体家族)
- [设计说明](#设计说明)
- [安装](#安装)
- [发布包下载](#发布包下载)
- [使用](#使用)
- [OpenType 特性](#opentype-特性)
- [字符覆盖](#字符覆盖)
- [可变字体状态](#可变字体状态)
- [QAlt 版本](#qalt-版本)
- [字体样张](#字体样张)
- [技术规格](#技术规格)
- [仓库结构](#仓库结构)
- [生成样张](#生成样张)
- [参与贡献](#参与贡献)
- [支持](#支持)
- [许可证](#许可证)

## 项目简介

MoSans 采用 1000 单位每 em 的设计网格。分发的十个文件中，每个都含 30,463 个字形，覆盖 29,636 个 Unicode 码位。宽度等级为 5（正常），因此没有窄体或宽体，也不提供斜体或倾斜体。

这套字体为多文种混排而设计：中文与拉丁字母保持稳定的高度关系，字腔在小字号下依然开敞，笔画端点平直，正文尺寸下不易糊成一团。五个字重覆盖从正文到标题的完整层级，无需伪粗，也没有插值。

| 项目 | 数值 |
| --- | --- |
| 字体家族名 | MoSans |
| 版本 | 1.000 |
| 格式 | TrueType（`*.ttf`） |
| 字重 | 5 个（300、400、500、600、700） |
| 宽度等级 | 5（正常） |
| 每 em 单位数 | 1000 |
| 每文件字形数 | 30,463 |
| Unicode 码位数 | 29,636 |
| OpenType 特性 | 23 项 |
| 可变字体 | 否 |
| 嵌入许可 | `fsType` 8（允许可编辑嵌入） |

## 字体家族

下表每一行都对应 [`fonts/`](fonts) 中的一个真实文件。QAlt 版本与其标准版本共用同一 PostScript 名，因此以独立文件分发，便于对比选用。

| 子家族 | 字重 | PostScript 名 | 文件 | 可变 |
| --- | --- | --- | --- | --- |
| Light | 300 | `MoSans-Light` | `MoSans-Light.ttf` | 否 |
| Regular | 400 | `MoSans-Regular` | `MoSans-Regular.ttf` | 否 |
| Medium | 500 | `MoSans-Medium` | `MoSans-Medium.ttf` | 否 |
| Semibold | 600 | `MoSans-Semibold` | `MoSans-Semibold.ttf` | 否 |
| Bold | 700 | `MoSans-Bold` | `MoSans-Bold.ttf` | 否 |
| Light QAlt | 300 | `MoSans-Light` | `MoSans-Light-QAlt.ttf` | 否 |
| Regular QAlt | 400 | `MoSans-Regular` | `MoSans-Regular-QAlt.ttf` | 否 |
| Medium QAlt | 500 | `MoSans-Medium` | `MoSans-Medium-QAlt.ttf` | 否 |
| Semibold QAlt | 600 | `MoSans-Semibold` | `MoSans-Semibold-QAlt.ttf` | 否 |
| Bold QAlt | 700 | `MoSans-Bold` | `MoSans-Bold-QAlt.ttf` | 否 |

推荐用法：Light 300 用于大字号展示与图注，Regular 400 用于正文，Medium 500 用于强调，Semibold 600 用于副标题，Bold 700 用于标题。

## 设计说明

- **骨架**：1000 单位网格，字腔开敞，笔画端点平直，转角保持克制而非完全圆化。
- **字重**：五个离散、分别绘制的轮廓。没有伪粗、没有插值、没有字重轴。
- **文种**：拉丁字母（基本拉丁、Latin-1 补充、拉丁扩展 A 及扩展 B 的一部分）、西里尔字母、希腊字母、CJK 统一汉字、CJK 扩展 A、平假名、片假名、标点、箭头、数学运算符与制表符。
- **数字**：等线与旧式数字、比例与表格数字、斜杠零、分数、分子、分母、上标、下标、科学下标与序数。
- **替代字形**：两组带圈数字的样式集、本地化字形（含 `i.loclTRK`）与上下文替代。

## 安装

1. 从 [v1.000 Release](https://github.com/Euphrosina/MoSans/releases/tag/v1.000) 下载 `MoSans-1.000-fonts.zip`，或从 [`fonts/`](fonts) 取单个文件，或克隆本仓库：

   ```bash
   git clone https://github.com/Euphrosina/MoSans.git
   cd MoSans
   ```

2. 通过操作系统的字体管理工具安装 `MoSans-Regular.ttf` 及需要的字重。
3. Web 项目中，把 `fonts/` 目录复制到静态资源目录，并在 CSS 中声明字体。

QAlt 版本与标准版本的 PostScript 名相同，不建议在系统里同时安装两者。需要替代 Q 时，在 CSS 中按文件名显式加载其中一个。

## 发布包下载

预打包文件已附在 [v1.000 Release](https://github.com/Euphrosina/MoSans/releases/tag/v1.000) 页面；GitHub 自动生成的 "Source code" 压缩包包含完整仓库。

| 文件 | 内容 |
| --- | --- |
| `MoSans-1.000-fonts.zip` | 十个原始 TTF、`LICENSE`、中英 README、`INSTALL.md` 与 `安装说明.txt` |
| `MoSans-1.000-specimens.zip` | 五张样张图、离线 HTML 样张、渲染脚本、技术报告与检测数据 |
| `SHA256SUMS.txt` | 两个压缩包的校验和 |

安装前可先校验：

```bash
sha256sum -c SHA256SUMS.txt
```

Windows PowerShell 可用 `Get-FileHash MoSans-1.000-fonts.zip -Algorithm SHA256` 比对。

## 使用

每个字重需要单独的 `@font-face` 规则。不要依赖 `font-weight: bold` 让浏览器合成粗体。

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

使用替代 Q 时，将其声明为独立的字体家族：

```css
@font-face {
  font-family: "MoSans QAlt";
  font-weight: 400;
  src: url("fonts/MoSans-Regular-QAlt.ttf") format("truetype");
}

.brand-q { font-family: "MoSans QAlt", sans-serif; }
```

带圈数字的样式集：

```css
.circled  { font-feature-settings: "ss12" 1; }
.negative { font-feature-settings: "ss13" 1; }
```

## OpenType 特性

全部 23 项特性均读取自分发文件的 `GSUB` 与 `GPOS` 表。`liga` 与 `dlig` 的直接替换映射为空，上下文连字（例如 `w_w_w.liga`）通过 `calt` 生效。

| 标签 | 说明 |
| --- | --- |
| `aalt` | 全部替代字形（Access All Alternates） |
| `calt` | 上下文替代（Contextual Alternates） |
| `case` | 大小写敏感字形（Case-Sensitive Forms） |
| `ccmp` | 字形组合与分解（Glyph Composition / Decomposition） |
| `dlig` | 自由连字（Discretionary Ligatures） |
| `dnom` | 分母（Denominators） |
| `frac` | 分数（Fractions） |
| `kern` | 字距调整（Kerning） |
| `liga` | 标准连字（Standard Ligatures） |
| `lnum` | 等线数字（Lining Figures） |
| `locl` | 本地化字形（Localized Forms） |
| `mark` | 记号定位（Mark Positioning） |
| `numr` | 分子（Numerators） |
| `onum` | 旧式数字（Oldstyle Figures） |
| `ordn` | 序数（Ordinals） |
| `pnum` | 比例数字（Proportional Figures） |
| `sinf` | 科学下标（Scientific Inferiors） |
| `ss12` | 样式集 12：带圈数字 |
| `ss13` | 样式集 13：反白带圈数字 |
| `subs` | 下标（Subscript） |
| `sups` | 上标（Superscript） |
| `tnum` | 表格数字（Tabular Figures） |
| `zero` | 斜杠零（Slashed Zero） |

## 字符覆盖

覆盖率依据 `MoSans-Regular.ttf` 的 `cmap` 表实测。完整的机器可读报告见 [`data/mosans.json`](data/mosans.json) 与 [`docs/GLYPHS.zh-CN.md`](docs/GLYPHS.zh-CN.md)。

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

需要注意的空缺：希伯来文、阿拉伯文、韩文谚文音节与半角片假名均无任何覆盖。拉丁扩展 B、IPA 扩展、希腊文与西里尔文为部分覆盖。

## 可变字体状态

MoSans **不是**可变字体。十个文件均已检查 `fvar`、`gvar`、`HVAR` 与 `avar` 表，全部缺失。没有可变轴、没有命名实例，五个字重之间也不存在插值。宽度等级只有一个固定值（5），因此同样不提供宽度变化。

不要用字重滑块配合 CSS `font-weight` 在 300 与 700 之间取值来模拟插值：浏览器只会跳到某个真实文件，或合成伪粗。请直接使用五个真实文件。

## QAlt 版本

每个字重都有一个 QAlt 版本。标准版与 QAlt 版之间唯一的差别是 `U+0051`（LATIN CAPITAL LETTER Q，大写字母 Q）所映射的字形：QAlt 版指向替代字形 `mi.Q`。字形数、码位覆盖、度量、特性与 PostScript 名除此之外完全一致。

| 标准版 | QAlt 版 |
| --- | --- |
| `MoSans-Regular.ttf` 的 `Q` | `MoSans-Regular-QAlt.ttf` 的 `Q` |

## 字体样张

仓库附带五张样张图。前两张为常规单栏样张的浅色与深色版本，其余三张为风格化研究。

| 文件 | 说明 |
| --- | --- |
| `specimen-light.png` | 常规样张，浅底深字，五个固定区块 |
| `specimen-dark.png` | 常规样张，深底浅字，用于检验反白与小字号 |
| `specimen-contrast.png` | 对照风，双栏并置 Light 300 与 Bold 700 |
| `specimen-newspaper.png` | 编辑风与纸样风的剪报版式，含标签轨与反白块 |
| `specimen-mixcard.png` | 中英混排对比卡与排版规范图 |

<img src="specimens/specimen-light.png" width="420" alt="浅色背景下的 MoSans 常规字体样张">
<img src="specimens/specimen-dark.png" width="420" alt="深色背景下的 MoSans 常规字体样张">

另有离线自包含的交互式 HTML 样张 [`docs/MoSans-Mobile.html`](docs/MoSans-Mobile.html)，内嵌子集化 WOFF2 数据，可直接从文件系统打开，无需服务器或网络连接。

## 技术规格

| 字段 | 数值 | 来源 |
| --- | --- | --- |
| 家族名 | `MoSans` | `name` ID 1 |
| 子家族名 | Light / Regular / Medium / Semibold / Bold | `name` ID 2 |
| PostScript 名 | `MoSans-<子家族名>` | `name` ID 6 |
| 版本 | 1.000 | `name` ID 5 |
| `usWeightClass` | 300 / 400 / 500 / 600 / 700 | `OS/2` |
| `usWidthClass` | 5 | `OS/2` |
| `unitsPerEm` | 1000 | `head` |
| `fsType` | 8 | `OS/2` |
| `numGlyphs` | 30,463 | `maxp` |
| 已映射码位 | 29,636 | `cmap` |
| 可变字体表 | 无 | `fvar`、`gvar`、`HVAR` |
| 特性标签 | 23 项 | `GSUB` / `GPOS` |

在二进制中观察到的特殊字形包括零的各类变体（`zero`、`zero.zero`、`zero.tf`、`zero.osf`、`zero.dnom`、`zero.numr`）、`uni0338.alt`、`i.loclTRK`、`mi.i.loclTRK`、`w_w_w.liga`、`mi.Q` 与 `mi.zero.hanzi`。完整报告见 [`docs/TECHNICAL.zh-CN.md`](docs/TECHNICAL.zh-CN.md)。

## 仓库结构

```text
MoSans/
├── .github/FUNDING.yml          支持入口配置
├── CHANGELOG.md                 发布记录
├── CHANGELOG.zh-CN.md           发布记录（中文）
├── CONTRIBUTING.md              贡献指南
├── CONTRIBUTING.zh-CN.md        贡献指南（中文）
├── LICENSE                      SIL 开源字体许可证 1.1
├── README.md                    英文文档
├── README.zh-CN.md              本文档
├── data/mosans.json             机器可读的字体检测数据
├── docs/
│   ├── GLYPHS.md                字符覆盖报告
│   ├── GLYPHS.zh-CN.md         字符覆盖报告（中文）
│   ├── TECHNICAL.md             完整技术报告
│   ├── TECHNICAL.zh-CN.md       完整技术报告（中文）
│   ├── MoSans-Mobile.html       离线交互式样张
│   └── wechat-pay.png          收款码
├── fonts/                      十个原始 TTF 文件
├── scripts/                    样张渲染脚本
└── specimens/                  五张样张图
```

## 生成样张

渲染脚本依赖 Python 3、`Pillow`、`fonttools`，报纸样张的纸纹另需 `numpy`。

```bash
pip install Pillow fonttools numpy
```

生成常规浅色与深色样张：

```bash
python scripts/render_specimen.py fonts/MoSans-Regular.ttf \
  --name MoSans --version 1.000 \
  --license "OFL-1.1" --out specimen
```

该命令输出 `specimen-light.png` 与 `specimen-dark.png`，均为 2 倍图，五个区块顺序固定并共用一条左边界。字体缺失的字符会被跳过并在标准错误中告警，因此字符集总览只列出字体真正覆盖的字。

其余渲染脚本：

```bash
python scripts/render_specimen.py fonts/MoSans-Light.ttf \
  --font2 fonts/MoSans-Bold.ttf --style contrast --out specimen-contrast
python scripts/render_newspaper.py
python scripts/render_mixcard.py
```

## 参与贡献

参见 [`CONTRIBUTING.zh-CN.md`](CONTRIBUTING.zh-CN.md)。提交缺字、字距或特性行为的问题时，请附上字体文件名、码位或字符串，以及渲染环境。

## 支持

如果 MoSans 对你有帮助，可以请我喝杯奶茶。这完全自愿，与任何授权授予或支持承诺无关。

<img src="docs/wechat-pay.png" width="240" alt="微信支付收款码">

## 许可证

MoSans 依据 [SIL 开源字体许可证 1.1 版](LICENSE) 发布。字体可依该许可证条款使用、研究、修改与再分发。`MoSans` 声明为保留字体名称（Reserved Font Name）。

本仓库中的样张图与文档同属该项目，除明确标注来源的第三方素材外，同样适用该许可证。
