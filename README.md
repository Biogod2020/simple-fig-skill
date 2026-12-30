# Simple Fig Skill

简洁的科研论文绘图 skill：**短标题、必要的就地标注、具体的机制和真实证据；详细解释放图注。** 简洁不等于稀疏或没有文字。

适合方法流程、实验比较、真实图片与定量结果组合。保留克制的机器学习论文风格，融入 nature-skills 中有价值的证据组织、视觉层级与最终尺寸检查；不是 ICLR 或 Nature 官方模板。

![Evidence-led layout — synthetic counts, not research results](examples/evidence-design.svg)

上图只演示设计：主结果占据上半部，下方分别解释对照设计与失效边界，保留负向子组。**所有数字都是人为构造的演示值，不是实验结果。** [图注与数据说明](examples/evidence-design.md)。

## 全篇默认 5–6 张主图

作者明确指定数量时按指定值执行。改一张图时保留已定的全篇结构。Extended Data 和 Supplementary Figures 分开计数。[五图与六图实操](references/planning-a-figure-set.md)包含真实文献分布、载量比较、统计图选择、标注与最终检查。所选 27 篇中 19 篇有 5–6 张主图，这个默认值是作者偏好。

## 先决定哪些证据值得占主图

让读者一眼看到主要比较、变化幅度和会改变结论的条件。完整分层和核查细节可以单独展开。大改稿时可从下面三处开始。若已明确全篇 5 张，给迁移脚本加上 `--main-count 5` 可检查新清单是否恰好含 F1 至 F5。下方单图示例不指定总数。

- [主图、扩展图和补图怎样分工](references/main-and-supporting-figures.md)给出删图试验、图像与定量结果的阅读顺序、成稿检查方法。
- [27 篇论文的主图与支持图配对](references/placement-sample.md)可直接定位原文图号。附[逐篇编码](references/placement-sample.tsv)，区分字母分图、带定量结果的分图和实际坐标区。
- [迁移检查脚本](scripts/check_figure_map.py)根据人工填写的[三张示例表](examples/figure-map/)查漏项。把已标明会改变结论的证据只放进补图时会报错。可用已有 Python 3.10+ 运行，无需额外依赖。

```bash
python scripts/check_figure_map.py examples/figure-map/before.tsv examples/figure-map/after.tsv examples/figure-map/moves.tsv
```

## 其他制图经验

- **作者偏好与返工总结**：[完整记录](references/session-lessons.md)。专业简洁，不走手绘风；普通文字默认纯黑、常规字重；增加信息密度时补机制和证据，保留认可版做局部修订。
- **资源图集与不完整年度**：[本轮经验](references/session-lessons.md#6-2026-10-11资源图集与检索图的进一步经验)、[通用画法](references/evidence-design.md#resource-galleries-and-time-trends)。按主流技术和真实图像可读性选实例；YTD 与完整年度区分，保留真实值；资源 gallery 与检索证据按科学问题分图。
- **部分年度示例**：[可编辑图与虚构数据说明](examples/partial-year-trends.md)。纯黑普通文字，数据曲线保留颜色；完整年度线到 2025，2026 年内观测作为独立空心点。
- **具体 agent 方法图**：[操作指南](references/agent-method-figures.md)。展示工具作用、中间对象、检查与修订；机器人参与真实流程；总览与后续方法图各讲一个问题。
- **13 篇范文的设计模式**：[图号与来源](references/paper-patterns.md)。逐篇区分 NBME、Nature Methods、ICLR、NeurIPS 和预印本，记录借鉴什么、不能移植什么。
- **密集而可读的导出**：[混合矢量/位图](references/export-and-check.md#hybrid-vectorraster-figures)。点阵和图像可以嵌入 PNG，文字与流程保持矢量；不靠删点缩小文件。

历史上的“三/四张主图”“流程占 2/5”“高度放大 1.5 倍”“改用环形图”均作为局部决策记录，**不是所有任务的硬性模板**。27 篇是有针对性的版式比较样本，频数不代表期刊配额。

## 已有设计基础

| 保留 Simple Fig | 吸收并改写的设计方法 |
|---|---|
| 短标题、无横幅、解释放图注 | 一个核心问题，各面板承担不同证据角色 |
| 原图优先、SVG 可编辑 | 主结果突出，配合必要对照与失效边界 |
| 默认克制配色，不重染科学图像 | 跨面板语义一致，可选协调色系、共享图例 |
| 轻量、按需读取、无新增运行依赖 | 物理宽度 PDF、小字号与文字碰撞检查 |

没有照搬强制选择 Python/R、全局偏好持久化、安装钩子或外部图像 API，也没有引入一整套依赖。对“统一截断纵轴”“每列独立归一化”等规则作了限制，避免美化导致误读。详见[更新记录](CHANGELOG.md)和[来源署名](THIRD_PARTY_NOTICES.md)。

## 使用

将完整仓库放入使用方的技能目录。例如在 Codex 中：

```bash
git clone https://github.com/Biogod2020/simple-fig-skill.git ~/.codex/skills/simple-fig-skill
```

已经以 git clone 安装的版本，在该目录执行 `git pull --ff-only`；复制安装则更新完整目录，不只替换 SKILL.md。

示例请求：

> 使用 $simple-fig-skill，根据这些结果和原图素材重画论文图。保留真实图像，围绕核心结论安排主结果、必要对照和失败边界，每个面板只留一条短标题。按 180 mm 宽设计，输出可编辑 SVG、PDF、图注与检查记录。

技能入口是 [SKILL.md](SKILL.md)。按任务选择布局，**不固定图数或面板数**；不自行发布文件、安装依赖、改变实验或把演示数据当作证据。已有的 Python/R 绘图流程可以继续使用。

## 工具与参考

- [原有风格指南](references/style-guide.md)：标题、配色、留白与字号。
- [证据与出版设计](references/evidence-design.md)：面板角色、版式、色系和图形选择，复杂设计时按需读取。
- [定量比较实战指南](references/quantitative-comparisons.md)：经典图型、观测点与均值、紧凑布局、显著性标记，以及保留已认可设计的小幅修改。
- [导出与检查](references/export-and-check.md)：浏览器导出、实际宽度、检查边界与 LaTeX。
- [SVG 工具](scripts/svg_figure.py)、[新示例源码](scripts/make_evidence_example.py)与[可编辑 SVG](examples/evidence-design.svg)。
- [原示例](examples/example.svg)与[LaTeX 模板](assets/preview.tex)仍然保留。

```bash
# 原调用方式保持兼容：布局预览。
python scripts/make_example.py --out build/example.svg
node scripts/render_svg.cjs build/example.svg

# 新示例：按指定宽度输出 PDF，同时检查印刷布局。
python scripts/make_evidence_example.py --out build/evidence-design.svg
node scripts/render_svg.cjs build/evidence-design.svg \
  --width-mm 180 --min-font-pt 7 --strict
```

Python 3.10+ 绘图工具只用标准库。PDF/PNG 导出仍需已有的 Node、Playwright 与 Chromium；LaTeX 预览需相应编译器。环境变量见导出说明。

`--width-mm` 控制 **PDF 的实际宽度**；PNG 仍是原 viewBox 分辨率的屏幕预览，不自动成为投稿所需 DPI 的位图。默认 7 pt 是可调的检查阈值，不是期刊通用要求。直接把双栏图缩成单栏图，可能仍需重新排版。

## 验证与边界

```bash
python -m unittest discover -s tests
RUN_RENDER_TESTS=1 python -m unittest discover -s tests
```

第二条还运行浏览器测试。覆盖原有文本转义、无效几何、图片字节保留、旋转/平移越界与外部素材检查，以及新示例复现、物理宽度、缩放/tspan 字号、打印样式、碰撞和严格模式。

碰撞检查是文字包围盒启发式，可能误报；`--strict` 让需复核项返回非零状态。它**不检测所有文字与数据图形的碰撞，也不自动验证子图对齐、字体替代、图像 DPI 或统计结论**。最终仍需检查实际 PDF 与数据来源。脚本不会为了通过检查自行隐藏内容。

本仓库不包含未发表数据、真实生物图像或私有环境。原有设计参考来自 [nature-skills](https://github.com/Yuan1z0825/nature-skills)；改写的设计指南保留 Apache-2.0 许可与署名，新工具和示例独立实现，不依赖该仓库安装。新增的会话经验与[论文设计索引](references/paper-patterns.md)为独立整理，不打包原论文 PDF、截图或图标，也不表示期刊/作者为本 skill 背书。
