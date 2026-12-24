# 更新记录

[English](CHANGELOG.md) | 简体中文

MoSans 的重要变更记录于此。格式参照 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) 惯例，字体版本在适用处采用 [语义化版本](https://semver.org/spec/v2.0.0.html)。

## [1.000] - 2026-12-25

首次开源发布。

### 新增

- 五个静态字重：Light 300、Regular 400、Medium 500、Semibold 600、Bold 700。
- 五个 QAlt 版本，`U+0051`（大写字母 Q）使用替代字形。
- 每文件 30,463 个字形，覆盖 29,636 个 Unicode 码位，包含 CJK 统一汉字、CJK 扩展 A、平假名、片假名、拉丁、西里尔与希腊文字。
- 23 项 OpenType 特性，含表格数字、旧式数字、分数、序数、斜杠零与样式集 `ss12`、`ss13`。
- 五张样张图与一份离线交互式 HTML 样张。
- `scripts/` 下可复现的样张渲染脚本。
- `data/mosans.json` 中的机器可读字体检测数据。

### 说明

- 本家族为静态字体，不含可变字体表或可变轴。
- 未提供斜体或倾斜体，请勿合成斜切。
