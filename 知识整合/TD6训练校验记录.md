# TD6 做题训练校验

2026-12-06，v1.9.3。

- 实读 TD6 原题 18 页，前十题在 PDF 第 4–5 页；源文件 SHA-256 记入 td-evidence.json。TD6 是原题，无 Rappel、无官方题解标签。
- 最短路径新增 10 题训练卡，顺序为事件热身、密度与变换、矩与常见律。每题有中法起手建议、易错点、难度取舍和折叠核对。1.4 是中档入门必练；1.5(3) 为二轮中档短证；Kaoyan 不布置。
- 核对 Bayes、密度归一化、平方变换、泊松近似、均匀矩、仿射方差等结果；关键分数用有理数独立复算。几何律单独说明从 1 开始，并处理 p=1 的边界。
- 全文为可选取 HTML 与 MathML，非截图。桌面与 390 px 手机 PNG 已检视，页面无横向溢出；1.5 的精确质量与近似分段排版便于手机阅读。
- 浏览器验证 27 道路径题（新增 10＋原 17）、18 个原基础块、12 个原证明列表、33 个已读控件、14 项复习进度。原 Rappel 进度命名空间未变，刷新仍保留旧掌握进度和证明已读状态。
- 新题可全文搜索、从搜索和训练顺序跳转，10 个原 PDF 页链接正确；法语切换正常，无新浏览器脚本或控制台错误。
- 检索检查发现旧增量更新边界只匹配带额外 class 的章节，曾吞掉纯 chapter 容器。改为同时识别纯 chapter，并从共享章节壳渲染器补回缺失的 13 个原课程容器；正文资源保持原资源。连续两次增量构建均保留 13 个容器，原课程搜索结果可正常打开。

浏览器结果：

```json
{
  "training": 10,
  "totalExercises": 27,
  "foundations": 18,
  "proofRows": 12,
  "readControls": 33,
  "stageChecks": 14,
  "pdfPagesVerified": true,
  "mathml": true,
  "progressPreserved": true,
  "proofReadPreserved": true,
  "french": true,
  "search": true,
  "existingCourseNavigation": true,
  "mobile": {
    "viewport": 390,
    "document": 390
  },
  "errors": []
}
```

