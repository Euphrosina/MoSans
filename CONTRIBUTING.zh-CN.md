# 参与贡献

[English](CONTRIBUTING.md) | 简体中文

感谢你花时间改进 MoSans。本文档说明如何报告问题与提交改动。

## 报告问题

提交 issue 时请附上以下信息：

- 准确的字体文件名，例如 `MoSans-Medium.ttf`。
- 复现问题所需的码位（如 `U+4E00`）或完整字符串。
- 操作系统、浏览器或渲染引擎及其版本。
- 若为视觉问题，请附截图。
- 生效中的 OpenType 特性标签（如有）。

常见分类：缺字、映射错误、字距对、特性行为、度量不一致、文档错误。

## 提交改动

1. 开始较大改动前，先开一个 issue 说明意图。
2. Fork 仓库，并从 `main` 建立分支。
3. 保持改动聚焦，建议一个 pull request 只处理一个问题。
4. 若改动了字体二进制，请说明所用工具与版本，并列出变更的字形或数据表。
5. 若改动了样张渲染脚本，请按中文 README 中的命令重新生成受影响的图片，并一并提交。
6. 确认 `data/mosans.json` 中的技术报告仍与二进制一致。

## 校验二进制

```bash
pip install fonttools
python -c "from fontTools.ttLib import TTFont; f=TTFont('fonts/MoSans-Regular.ttf'); print(f['name'].getDebugName(1), f['maxp'].numGlyphs, len(f.getBestCmap()))"
```

1.000 版的预期输出为 `MoSans 30463 29636`。

## 文档与代码风格

- 文档使用 GitHub Flavored Markdown：标题采用句式大小写或中文习惯、代码块带语言标注、结构化数据用表格。
- 文档与提交信息中不使用 emoji。
- 样张样本中若引入第二种字体，必须标注名称。
- 样张图不得拉伸、压扁、加描边、加投影或使用渐变填充。

## 许可证

提交贡献即表示你同意你的贡献依据 [SIL 开源字体许可证 1.1 版](LICENSE) 授权。
