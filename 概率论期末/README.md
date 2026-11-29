# 概率论期末复习

[GitHub Pages](https://n1cola5f.github.io/theorie-mesure/final/) 提供第 9–13 章的法语原文考纲、必掌握证明和模拟卷工作版。网页用 PDF 原页生成逐页矢量图，目录使用原文标题与编号，PDF 下载保留源文件字节。

本地课程目录中，原件与 `build.py` 同目录。使用 Python 3.12 或更新版本和 PyMuPDF 重新生成 `site/final/`。

```sh
python 概率论期末/build.py
```

GitHub `main` 分支的原件位于 `final/pdf/`。在仓库根目录运行以下命令即可更新 `final/`，发布时将该目录同步到 `gh-pages`。

```sh
python 概率论期末/build.py --pdfs final/pdf --output final
```
