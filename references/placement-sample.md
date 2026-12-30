# 27 篇发表论文的主图和支持图

这是面向生物医学成像、算法比较和应用验证选取的一组实例。每篇配一对可点击的原始图号，便于学习作者如何区分主要结论与追查材料。对照仅描述论文出版时的编排。本文没有编辑决策信息、眼动实验或读者评分。样本非随机，图的职责由一次人工编码给出，混合图可能有多种合理解读。

**怎么用。** 从相近问题选一对，再打开原文核对。想看正反证据如何共存，先看 AQuA 和新生儿影像迁移。想看重复坐标如何保持可读性，先看 μSAM 和 RetiME。要核对分割结果如何改变后续判断，看空间转录组分割基准。别忽略反例，抗抑郁药暴露监测把关键的混杂检验直接放在主图 4。

## 观察到的分工

| 单一首要职责 | 主图 | Extended Data | Supplementary |
|---|---:|---:|---:|
| M 设计、原理、样本构成 | 37 | 20 | 76 |
| B 方法表现与比较 | 53 | 7 | 7 |
| O 生物读数、临床结果或应用选择 | 40 | 6 | 31 |
| V 图像实例或个案 | 10 | 27 | 39 |
| X 队列、亚组或次指标分解 | 6 | 45 | 109 |
| R 稳健性、消融或压力测试 | 2 | 25 | 58 |
| 合计 | 148 | 130 | 320 |

B 和 O 占 93/148 张主图。V、X 和 R 在 18/19 篇有扩展图的论文中占扩展图的比例高于各自的主图，在 18/21 篇定位到补图的论文中也有同样方向。按篇计算后取中位数，主图中 B 与 O 合计 66.7%，扩展图中 V、X 与 R 合计 75.0%，补图中这三类合计 66.7%。一个补充文件含 67 张图，因此要区分按图和按篇的数字。

27 篇中 18 篇的图 1 从设计或机制开始。观察全部 148 张主图的首个字母组或无字母整图，51 张从图像、空间图或关系图进入，47 张从定量图进入，46 张从设计进入，4 张从表格进入。有独立定量坐标的混合起点优先算定量。

| 中位数 [第 25, 75 百分位] | 字母组 | 含定量图的组 | 独立统计坐标区 |
|---|---:|---:|---:|
| 全部 148 张主图 | 4 [2, 6] | 2 [1, 4] | 4 [1, 8] |
| 其中 11 篇 Nature Biomedical Engineering 的 63 张 | 4 [3, 7] | 3 [2, 5] | 6 [3, 9] |
| 其中含统计图的 115 张 | 4 [3, 7] | 3 [2, 4.5] | 6 [3, 9] |

采用含端点的线性分位数。在 367 个含定量图的字母组中，109 个含有顺序意义的曲线，95 个含柱或条，39 个含箱线图，36 个含双变量散点。仅一个组跨条件连接个体。该计数允许同组有多个标签。样本内的稀少不排除在需要追踪个体时采用连线。

## 每篇有几张主图

逐篇计数，图一算在内。所有 27 篇和其中的 11 篇 NBME 的中位数均为 6。

| 主图数 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| 27 篇 | 1 | 4 | 7 | 12 | 2 | 1 |
| 11 篇 NBME | 0 | 3 | 1 | 4 | 2 | 1 |

按篇选题、按图比较容量，两个口径分开。19/27 篇落在 5–6 张。NBME 子样本中是 5/11 篇。11 篇里有 8 篇另列了扩展图，在这 8 篇中扩展图的中位数为 6。选文中成像、计算和临床研究的图形负担不同。见[同题材子集与五图示例](planning-a-figure-set.md)。

## 逐篇查看

数字链接到主图原页。ED 指扩展图，S 指补图。ED 页码按论文 PDF 首页起算，S 按补充 PDF 的图注所在页定位。部分原稿需要机构访问。末栏是对未来设计的建议。

| 序 | 论文 | 主图入口 | 支持图核查 | 可迁移的做法 |
|---|---|---|---|---|
| 1 | [VirTues](https://doi.org/10.1038/s41586-026-10884-y) | [3](https://www.nature.com/articles/s41586-026-10884-y/figures/3) · 分割与细胞类型比较旁放局部掩膜 | [ED3](https://www.nature.com/articles/s41586-026-10884-y#Fig8)（p.23）· 乳腺癌队列逐排给分数、曲线和图像 | 全队列读者先比同一指标，再逐队列查差异。 |
| 2 | [SpillOT](https://doi.org/10.1038/s41592-026-03263-y) | [4](https://www.nature.com/articles/s41592-026-03263-y/figures/4) · 胰腺图像与校正前后的 CD8 病程读数 | [ED1](https://www.nature.com/articles/s41592-026-03263-y#Fig6)（p.18）· 换用具体细胞检查 CD8 通道污染 | 生物判断一旦改变，两种读法应保留在同一张主图。 |
| 3 | [SPACER](https://doi.org/10.1038/s41551-026-01804-6) | [5](https://www.nature.com/articles/s41551-026-01804-6/figures/5) · 组织位置与相同克隆型在区域间的得分 | [ED5](https://www.nature.com/articles/s41551-026-01804-6#Fig11)（p.22）· 三份 Xenium–TCR 的细胞类型与克隆分布 | 配对有生物身份依据时才连线，来源图谱另查。 |
| 4 | [空间转录组分割基准](https://doi.org/10.1038/s41592-026-03272-x) | [5](https://www.nature.com/articles/s41592-026-03272-x/figures/5) · 分割选择如何改变邻域关系等下游读数 | [S17](https://static-content.springer.com/esm/art%3A10.1038%2Fs41592-026-03272-x/MediaObjects/41592_2026_3272_MOESM1_ESM.pdf#page=32)（p.32）· 网格状伪影实例 | 下游影响要在主文可见，具体失败纹理另给大图。 |
| 5 | [AQuA](https://doi.org/10.1038/s41551-025-01421-9) | [3](https://www.nature.com/articles/s41551-025-01421-9/figures/3) · 质控判断与病理医师的一致性，包括不一致象限 | [ED1](https://www.nature.com/articles/s41551-025-01421-9#Fig8)（p.22）· 分歧病例的真实切片 | 不能把不一致的存在与频率一起移走。 |
| 6 | [SpatialZoomer](https://doi.org/10.1038/s41551-026-01800-w) | [6](https://www.nature.com/articles/s41551-026-01800-w/figures/6) · 任务得分、耗时与内存随规模的变化 | [ED9](https://www.nature.com/articles/s41551-026-01800-w#Fig15)（p.30）· 分解到数据与计算过程的资源占用 | 影响采用的代价留在主图，硬件和阶段细账另列。 |
| 7 | [STED-FM](https://doi.org/10.1038/s41592-026-03358-6) | [6](https://www.nature.com/articles/s41592-026-03358-6/figures/6) · 自动采集的操作结果、图像及对应线剖面 | [ED3](https://www.nature.com/articles/s41592-026-03358-6#Fig9)（p.29）· 采集参数的优化机制 | 把曲线贴近被测结构，算法分支单独解释。 |
| 8 | [HistoPlexer](https://doi.org/10.1038/s42256-025-01074-y) | [5](https://www.nature.com/articles/s42256-025-01074-y/figures/5) · 组织分区图配免疫表型分布 | [ED4](https://www.nature.com/articles/s42256-025-01074-y#Fig10)（p.21）· 免疫区域的详细标注 | 保留决定统计量的空间对象，另交代区域边界如何画。 |
| 9 | [VirtualMultiplexer](https://doi.org/10.1038/s42256-024-00889-5) | [3](https://www.nature.com/articles/s42256-024-00889-5/figures/3) · 相同标志逐行摆放真实和虚拟染色及质量评价 | [ED3](https://www.nature.com/articles/s42256-024-00889-5#Fig9)（p.20）· 展开阳性和阴性细胞强度分布 | 先用同一行让图像和统计量对上，再检查阈值基础。 |
| 10 | [CellSAM](https://doi.org/10.1038/s41592-025-02879-w) | [2](https://www.nature.com/articles/s41592-025-02879-w/figures/2) · 细胞类别、模型差异、人工参照与真实例图 | [ED1](https://www.nature.com/articles/s41592-025-02879-w#Fig4)（p.13）· 点、框等提示策略比较 | 先交代换方法会改变什么，再解释实现选项。 |
| 11 | [μSAM](https://doi.org/10.1038/s41592-024-02580-4) | [4](https://www.nature.com/articles/s41592-024-02580-4/figures/4) · 九个电镜数据集使用相同坐标语法，另给局部实例 | [ED5](https://www.nature.com/articles/s41592-024-02580-4#Fig11)（p.24）· 展开更多模型与设置的电镜比较 | 重复坐标可以密，前提是读者只需学一次比较方法。 |
| 12 | [Cellpose3](https://doi.org/10.1038/s41592-025-02595-5) | [2](https://www.nature.com/articles/s41592-025-02595-5/figures/2) · 细胞去噪后的成像对照与分割表现 | [ED8](https://www.nature.com/articles/s41592-025-02595-5#Fig14)（p.21）· 收益最大和最小的图像及总体位置 | 两端个案应交代选法和在总体中的位置。 |
| 13 | [Cellpose 2.0](https://doi.org/10.1038/s41592-022-01663-4) | [3](https://www.nature.com/articles/s41592-022-01663-4/figures/3) · 同一图像在不同标注量下的预测和学习曲线 | [ED5](https://www.nature.com/articles/s41592-022-01663-4#Fig10)（p.16）· 学习率与训练轮数 | 按读者可支配的标注量讲结果，超参数另查。 |
| 14 | [ETSAM](https://doi.org/10.1038/s41467-026-77962-7) | [3](https://www.nature.com/articles/s41467-026-77962-7/figures/3) · 同一切面横向比较分割方法 | [S5](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-77962-7/MediaObjects/41467_2026_77962_MOESM1_ESM.pdf#page=6)（p.6）· 三个正交切面复核空间连续性 | 画面保持成对，用另一视角回答单独的问题。 |
| 15 | [VersaMammo](https://doi.org/10.1038/s41551-026-01799-0) | [2](https://www.nature.com/articles/s41551-026-01799-0/figures/2) · 92 次实验的总比较，同时给内外部结果 | [ED1](https://www.nature.com/articles/s41551-026-01799-0#Fig9)（p.19）· 68 次内部验证的完整排名矩阵 | 总体比较不能混掉验证性质，逐任务排名另列。 |
| 16 | [新生儿影像迁移](https://doi.org/10.1038/s41551-026-01812-6) | [4](https://www.nature.com/articles/s41551-026-01812-6/figures/4) · 逐院分诊改变量，零点两侧都可见 | [ED6](https://www.nature.com/articles/s41551-026-01812-6#Fig10)（p.22）· 纳入先前排除的医院后重算 | 主结果中存在的反向个体要可见，替代纳入规则单列。 |
| 17 | [数字前列腺模型](https://doi.org/10.1038/s41551-026-01839-9) | [3](https://www.nature.com/articles/s41551-026-01839-9/figures/3) · 诊断和预测性能以及随访带来的变化 | [ED2](https://www.nature.com/articles/s41551-026-01839-9#Fig7)（p.21）· 模态缺失和共现分布 | 在主图指明输入条件，完整缺失组合放到核验页。 |
| 18 | [脑数字孪生](https://doi.org/10.1038/s41551-026-01823-3) | [4](https://www.nature.com/articles/s41551-026-01823-3/figures/4) · 环境暴露因素与模型表型的关联 | [S7](https://static-content.springer.com/esm/art%3A10.1038%2Fs41551-026-01823-3/MediaObjects/41551_2026_1823_MOESM1_ESM.pdf#page=26)（p.26）· 调整扫描参数后重新估计 | 只要控制分析不改变结论，便可单独展开。 |
| 19 | [RetiME](https://doi.org/10.1038/s41551-026-01822-4) | [2](https://www.nature.com/articles/s41551-026-01822-4/figures/2) · 多疾病关联用统一符号及参照线 | [S4](https://static-content.springer.com/esm/art%3A10.1038%2Fs41551-026-01822-4/MediaObjects/41551_2026_1822_MOESM1_ESM.pdf#page=47)（p.47）· 逐年龄层核查另一风险读数 | 大量重复坐标能共存，解释方式必须稳定。 |
| 20 | [脊髓损伤后血流控制](https://doi.org/10.1038/s41551-026-01777-6) | [6](https://www.nature.com/articles/s41551-026-01777-6/figures/6) · 实验设计、功能结局和组间差异 | [S13](https://static-content.springer.com/esm/art%3A10.1038%2Fs41551-026-01777-6/MediaObjects/41551_2026_1777_MOESM1_ESM.pdf#page=9)（p.9）· 单项步态参数 | 先给总体功能意义，再拆到组成指标。 |
| 21 | [Oracle 麻醉预测](https://doi.org/10.1038/s41551-026-01847-9) | [3](https://www.nature.com/articles/s41551-026-01847-9/figures/3) · 医师和模型在同一预测任务上的误差分布 | [ED5](https://www.nature.com/articles/s41551-026-01847-9#Fig9)（p.24）· 展开医师测试的个别病例 | 用总体支持比较，用个案展示判断发生在哪里。 |
| 22 | [抗抑郁药暴露监测](https://doi.org/10.1038/s41551-026-01830-4) | [6](https://www.nature.com/articles/s41551-026-01830-4/figures/6) · 睡眠潜伏期和脑电信号的关联 | [ED1](https://www.nature.com/articles/s41551-026-01830-4#Fig7)（p.19）· 分频段和分组散点 | 承担解释的关联留在主图，频段分解另列。混杂检验本身占主图 4。 |
| 23 | [ROSIE](https://doi.org/10.1038/s41467-025-62346-0) | [2](https://www.nature.com/articles/s41467-025-62346-0/figures/2) · 同位置组织、预测和实测信号，旁列标志表现 | [S5](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-62346-0/MediaObjects/41467_2025_62346_MOESM1_ESM.pdf#page=7)（p.7）· 放大局部，比较两种滑窗步长 | 全景与定量证据同读，重复技术细节按需放大。 |
| 24 | [CADS](https://doi.org/10.1038/s41467-026-78732-1) | [3](https://www.nature.com/articles/s41467-026-78732-1/figures/3) · 一套结构顺序显示各部位的 Dice | [S27](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-78732-1/MediaObjects/41467_2026_78732_MOESM1_ESM.pdf#page=71)（p.71）· 保持同一顺序，换成边界距离 HD95 | 换指标时复用顺序和颜色。若指标反转结论，主图也要说清。 |
| 25 | [Omnipose](https://doi.org/10.1038/s41592-022-01639-4) | [5](https://www.nature.com/articles/s41592-022-01639-4/figures/5) · 三维分割的图像、几何和性能曲线 | [ED9](https://www.nature.com/articles/s41592-022-01639-4#Fig15)（p.25）· 三维分割错误定位 | 主图给出几何规则，扩展图让读者核对失败部位。 |
| 26 | [医学图像生成与公平性](https://doi.org/10.1038/s41591-024-02838-6) | [4](https://www.nature.com/articles/s41591-024-02838-6/figures/4) · 灵敏度和公平性差距落到同一坐标系 | [ED6](https://www.nature.com/articles/s41591-024-02838-6#Fig11)（p.24）· 按亚组拆开误分类 | 两个端点有取舍时要放在一起，分层追因放在下一层。 |
| 27 | [SPIDER](https://doi.org/10.1038/s41467-026-76973-8) | [2](https://www.nature.com/articles/s41467-026-76973-8/figures/2) · 原始图、参照、方法结果和分布 | [S4](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-76973-8/MediaObjects/41467_2026_76973_MOESM1_ESM.pdf#page=5)（p.5）· 代表性恢复图像及局部信号 | 先给图像和群体证据，单例细节不挤占比较空间。 |

## 怎样复核

[编码表](placement-sample.tsv)每行一篇，含原刊 DOI 和定位链接。27 篇涵盖 Nature Biomedical Engineering 11 篇、Nature Methods 8 篇、Nature Communications 4 篇、Nature Machine Intelligence 2 篇、Nature 和 Nature Medicine 各 1 篇。沿用同一组样本，论文之间可能共享作者或方法。不要将这些计数解读为投稿要求、录用规律或相互独立的试验。

- 三个 roles 字段每个字符代表一张编号图，按上表编码。未定位标为横杠。补图按补充 PDF 中的图注顺序排列，SPACER 依次为 Note 1 的图 1 和 Note 2 的图 1–13。主图和扩展图的页码为 PDF 图页，补图为图注页。核对了 25 份出版社补充 PDF，其中 21 份定位到编号图。SpillOT 和 Cellpose 2.0 仅定位到报告清单。表、视频、源数据和补充文件说明未计入。
- first 每个字符对应一张主图的开头，I 为图像或空间、关系图，M 为设计，T 为表格，Q 为定量。groups、plots、windows 按空格分开各主图，逗号分开同图的各定量组。无定量组以横杠表示。groups 包括无定量结果的组。无字母整图按一组处理，用 z 指代整图定量。
- plots 中小写字母为分图，大写字母为图型。P 跨组个体连线，G 同行短连接，C 类别汇总折线，L 有序曲线，B 柱或条，X 箱线，A 双变量散点，H 热图或矩阵，D 分组点或单端点棒棒糖，I 点和区间，V 小提琴，O 其他。叠在柱、箱或曲线上的点不再记作 D。windows 按同一顺序记录每个定量组内的独立坐标区数。微型线剖面计入，原始照片、纯示意、表格与单独的空间定位或嵌入图不计。复杂嵌套视图的划分带有判断。
- 逐篇检查原图和图注再借鉴，尤其留意不同人群、替代终点与主要结果的关系。针对新的期刊或任务重新核对适用性。[返回主图和补图的取舍方法](main-and-supporting-figures.md)。
