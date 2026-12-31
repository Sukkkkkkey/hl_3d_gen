# Mini3D · 1 KB 能生成多少种 3D 物体？

给定类别和整数种子，直接生成三角网格。这里记录了从九步解析扩散到几何程序搜索的系列实验。最小的一档里，**J1 用 995 字节的 JavaScript 覆盖 ShapeNetCore 全部 55 类**。演示可离线旋转、换样和导出 OBJ。

[下载全部演示](https://github.com/Sukkkkkkey/hl_3d_gen/archive/refs/heads/main.zip) · [55 类样例](assets/b2.png) · [逐类结果](results/) · [复现实验](REPRODUCE.md)

![同一位 Agent 在三个字节预算下生成飞机、篮子、汽车、椅子、灯、杯子和桌子](assets/series.png)

同一个 Agent，同一视角，seed 399。从上到下是 **997 B、1,908 B、3,462 B** 的生成器。看第二行的杯口、杯把和车轮。到了第三行，灯罩更细，车轮反而不明显了。

## 先玩一分钟

下载 ZIP 并解压，双击 **[index.html](index.html)**。在 GitHub 点 HTML 链接可以查看源码。运行演示只需现代浏览器，部分页面需要支持 gzip `DecompressionStream`。

| 想看什么 | 打开哪个文件 | 建议试一下 |
|---|---|---|
| 同一份设计如何利用更多字节 | [micro/series.html](micro/series.html) | 选 Mug 或 Basket，拖动三个视图一起转 |
| 直接拿走生成器 | [micro/compare.html](micro/compare.html) | 切换 18 个程序，用 JS 保存源码，OBJ 保存网格 |
| 从噪声到形状 | [mini3d.html](mini3d.html) | 拖动 Noise → Shape，观察 9 步中比例与结构的变化 |
| 分数变好，形状会更好吗 | [structure/compare.html](structure/compare.html) | 比较 Pool、Parts 和 Guard 的篮子开口 |

**9,448 B** 的 `series.html` 已经包含图中三个生成器、55 个类名、渲染与导出代码。可单独保存。总导航和大型对比页不计入单文件挑战。

## 从 9 步扩散到 995 字节

最初的问题来自 [Curve398](https://github.com/Adamdad/curve398_latent_diffusion) 的低维扩散思路。我们把“形状如何搭出来”和“同一类别里尺寸怎么变”分开。后来受 [Jiayi Weng 的代码学习实验](https://trinkle23897.github.io/beating-neural-nets/) 启发，开始直接修改生成程序，再让多个 Agent 独立提出几何表示，用相同评测器筛选和组合。

| 阶段 | 主要设计与结果 | 实现与证据 |
|---|---|---|
| [V1 · 16 类](V1.md) | 21 个手工原型，拟合 11 维高斯混合，9 步 DDIM。整个网页 9,583 B | [生成器](mini3d.js) · [指标](results/v1.json) |
| [V2 · 55 类](full55/README.md) | 每类保留两个分量，18 B × 55 = **990 B 拟合参数**。生成器 7,117 B，网页 9,799 B | [生成器](full55/v2.js) · [样例](assets/v2-55.png) |
| [V3 · 纯程序](full55/README.md) | 用轴向联动、截面约束和结构分支替代去噪。源码 9,917 B，gzip 后 4,107 B，网页 8,088 B | [生成器](full55/hl3.js) · [最终规则](full55/rules3.js) · [样例](assets/v3-55.png) |
| [V3+ 与独立设计](refine/README.md) | 一路继续修订共享几何，另一路让 Agent 看训练样本和开发反馈独立设计 | [独立方案](discovery/NOTES.md) · [对比图](assets/refine.png) · [指标](results/dec31/metrics.csv) |
| [Arena · 自动变异](arena/README.md) | 三组独立程序加一组旧版对照，搜索缩放与局部变形。三组新程序在 165 个类别组合里改善了 161 个 | [赛制](arena/PROTOCOL.md) · [对比图](assets/arena.png) · [指标](results/arena31/classes.csv) |
| [Structure · 搜索部件](structure/README.md) | 从多个程序提取布局，在固定预算内移动、增加和删除部件 | [搜索](structure/search.py) · [55 类](assets/snap.png) · [指标](results/struct31/per-class.csv) |
| [Micro · 1 / 2 / 4 KB](micro/README.md) | 三位 Agent 各交三档程序，再做跨程序布局复用、三圈截面和长方体对照 | [混合搜索](micro/fusion.py) · [对比图](assets/micro.png) · [指标](results/micro31/per-class.csv) |

<details>
<summary>展开查看 V1 去噪动画与 V2 / V3 同视角对比</summary>

![V1 解析扩散轨迹与旋转](assets/steps.gif)

V1 一开始就有原型结构，去噪在低维潜空间进行。直接采样同一个混合分布的 MMD² 为 0.1493，优于九步 DDIM 的 0.1731。两者都在 ShapeNetPart 的 16 类上测量。

![V2 与 V3 生成样例](assets/compare.png)

V2、V3 在同一组 55 类测试种子上，MMD² 从 0.19413 降到 0.15691，生成到真实的最近邻距离却从 0.10073 升到 0.11949。[逐类数据](results/test01.json) · [Chamfer 检查](results/chamfer.json)

</details>

## 三个值得复查的结果

### 1 · 分布更准的模型，有时更难认

下表的字节数是 **Micro 裸 JS 的 UTF-8 长度**，含所有布局、数据、随机数和执行代码。类名和 OBJ 接口另加 565 B。每档按 1 KB = 1,000 B 限制。A、B、C 为独立设计，J 将多份程序的候选布局去重，再用训练集选择组合。

| 预算 | B 系列 | 测试 MMD² ↓ | J 系列 | 测试 MMD² ↓ | 类别识别率 B / J |
|---|---:|---:|---:|---:|---:|
| 1 KB | [997 B](micro/b/b1.js) | 0.279214 | [995 B](micro/j1.js) | 0.169032 | 52.23% / 35.82% |
| 2 KB | [1,908 B](micro/b/b2.js) | 0.150118 | [1,994 B](micro/j2.js) | 0.117870 | 50.63% / 37.48% |
| 4 KB | [3,462 B](micro/b/b4.js) | 0.129877 | [3,995 B](micro/j4.js) | 0.109303 | 51.57% / 36.93% |

J 系列各档的分布距离都更低。用真实训练样本做核分类时，B 系列更容易被认出。识别率只是几何特征上的代理测量。把每件样本替换为同尺寸长方体后，B2 的识别率降到 20.51%，说明部件提供了尺寸之外的信息。[对照方法](micro/README.md) · [分类与结构诊断](results/micro31/probe.json)

### 2 · 预算相同，允许编辑部件有用

![Arena B2、Pool、Parts 和 Guard 同视角对比](assets/structure.png)

Pool 和 Equal 都用 **8,156 B**，含类名和 OBJ 接口。共用运行时、轮廓字典和尺寸分布，Equal 允许搜索部件位置与组合。它在 43/55 类上改善，测试 MMD² 从 0.084282 降到 **0.078769**，代价是更多离线候选评估。

放宽预算后，Parts 达到 0.078473，但部分篮子被封住。Guard 加入结构约束后，六类容器的中央下凹检测从 2,054/2,314 提升到 2,314/2,314，MMD² 回升到 0.080181。射线检测只能近似判断开口。[逐类指标](results/struct31/per-class.csv) · [部件对照和局限](structure/README.md)

### 3 · 开发集和测试集会给出不同排序

用三段测试种子重测，V3、V3+、独立程序的 MMD² 依次为 0.165176、0.138773、0.128556。Arena 中开发集选出的 B2 为 0.095039，A3 为 0.091642。两者差值的类别重采样区间跨过零，排名会随类别构成变化。[开发集选择记录](results/arena31/freeze.json) · [配对分析](arena/README.md)

> Arena 的 B2 指第二代变异，Micro 的 B2 指 2 KB 档。两个名字仅在各自实验内有效。浏览修补版 Snap 和 Agent+ 时也请留意，它们是在查看测试结果后改的。

## 用自己的种子生成数据

在仓库根目录使用 Python 3.12。以下命令只依赖仓库内的生成器与[类别计数](results/classes.csv)，无需下载 ShapeNet 或提供令牌。

```bash
python -m pip install -r requirements.txt
python tools/check_release.py
python tools/generate.py b2 .work/demo --count 2 --points 2048
python tools/generate.py j1 .work/j1 --full
```

第一条生成命令每类输出两件，共 110 件，附带表面点云。第二条按原始类别频数生成 52,472 个合成网格。每次指定新输出目录。用 `python tools/generate.py --help` 列出程序，包括 `v2`、`v3`、`agent`、`arena-b2` 和 `parts`。V1 的 16 类另用 [V1 生成脚本](sample.py)。

## 数据与指标

- **数据**　V1 使用 ShapeNetPart。后续使用 [ShapeNetCore v2](https://huggingface.co/datasets/ShapeNet/ShapeNetCore-archive) 的 52,472 条记录，含 51,209 个不同模型 ID。按 ID 哈希划分训练 41,993、开发 5,284、测试 5,195，三组 ID 互斥。合成样本与原件没有一一对应关系。
- **指标**　每个网格按三角形面积采 2,048 点，投到 10³ 网格并取归一化频率的平方根。MMD² 用两个带宽的核衡量同类分布差异，再对类别等权平均。值低说明该特征下分布更近，细小部件、空腔和内部面可能被忽略。
- **随机性**　V2/V3 首轮测试每类用种子 1200–1263。V3+ 起，测试用 1200、2200、3200 起始的三段种子，每段每类 64 件。测试划分跨轮复用。全量统计包含训练样本，和留出测试分开报告。
- **适用范围**　研究对象是有类别条件的粗模。V1/V2 使用解析扩散，V3 及以后直接执行几何程序。手写结构先验、训练数据和开发反馈都影响了程序。网格可能有内面、穿插或断开的部件，未保证水密或可打印。

[复现指南](REPRODUCE.md) 提供数据版本、环境、训练与评测命令。仓库只分发实现、合成预览与评测统计。使用数据前请遵守各来源的访问和非商业研究条款。
