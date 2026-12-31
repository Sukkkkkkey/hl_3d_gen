# Mini3D / 55 · 2026-12-30

[九步扩散 V2](v2.html) · [纯代码 V3](v3.html) · [几何定义](recipe.js) · [最终启发式](rules3.js) · [批量生成](synthetic.py)

两个 HTML 文件都能独立离线使用。选择类别和整数 seed，Next 换样，拖动旋转，双击复位，OBJ 导出。V2 可以回放第 0–9 步。V3 的 Orbit 只旋转视角，需要支持 gzip DecompressionStream 的浏览器。测试用 QuickJS 模拟页面对象并独立解压核对，未操作真实浏览器。

| 交付 | 拟合参数 | 手工几何 | 原始内核 | gzip -9 内核 | 离线 HTML |
|---|---:|---|---:|---:|---:|
| V2 | 990 B | 3,185 B 放样表 | 7,117 B | 4,348 B | 9,799 B |
| V3 | 无参数表 | 包含在程序中 | 9,917 B | 4,107 B | 8,088 B |

V2 的 1 KB 目标只计实际存下的学习参数。55 类各 18 个 ASCII 字节，连同几何共 4,175 B。V3 代码含坐标、阈值、类别分支和经反馈调整的规则，知识没有消失。JS 源文件直接定义 `generate(classIndex,seed)`、`obj(mesh)` 和 `classes`，无推理依赖。V3 的原始 JS 是 [hl3.js](hl3.js)。两者独立压缩后 V3 小 241 B。页面大小的差异还包括 V3 把整个脚本压缩后内嵌、V2 直接嵌入源码，以及控件差异。

## 数据

[ShapeNetCore.v2.zip](https://huggingface.co/datasets/ShapeNet/ShapeNetCore-archive) 版本 `6305b350216d5d5aa6572d1e59e39ea97c4ea4bf`，26,793,802,707 B。访问需符合原作者授权，非商业研究使用。下载需要已获访问权的 Hugging Face 账号，参见[凭据与路径](../REPRODUCE.md)。官方 HEAD 校验发布者的长度和摘要，CDN 直连 Range。读取 ZIP64 目录、taxonomy、全部 256³ 实体网格及 5 份补救 OBJ，缓存区段 621,345,747 B。校验已读条目的 CRC。未下载完整归档或自行重算整个 ZIP 的 SHA。

[目录核对](catalog.py) 得到 52,472 个类别/模型条目，256³ 与 OBJ 路径一一对应，55 个顶层类别，51,209 个不同模型 ID。按 SHA-256("mini55:"+model_id) 的前 8 个十六进制字符模 10，0–7 训练，8 开发，9 测试。三组条目 41,993 / 5,284 / 5,195，独立 ID 40,984 / 5,151 / 5,074，每组覆盖全部类别。这是自定义分组，非官方划分。

[surface.cc](surface.cc) 解析 RLE，取六邻域表面，按物体 CRC32(类别/模型,398) 初始化 MT19937，有放回采样 2,048 个体素中心。3 个空网格和 2 个零跨度样本用原始三角面面积采样回填，修正 OBJ 与体素的轴序。对每件按包围盒中心和最长边归一化，转到 Y 朝上、X 为前后方向。未修复所有源模型姿态。原始几何不随演示分发。

## 两种生成方法

**V2** 从 16 类版本的手工放样扩展到全部 55 类。按训练点的分位数拟合 X、Y 各四段与 Z 半轴两段的对数伸缩，保留结构位。飞机、汽车、椅子、灯、桌子有两种原型，按点密度的平方根直方图匹配。其他类别二均值聚类。两个高斯分量各有十个 4 位均值、一个结构位，每个分量 7 字节，另给三个轴各 1 字节共享标准差及 1 字节混合比例。11 维 VE 解析后验、方差 64/4^t、8 次半步加一次后验输出。八分量对照重新拟合同样的 55 类，沿用 V1 的量化和采样方法，需 10,120 B 参数，内核 16,285 B。

**V3** 参考 Jiayi Weng 的 [Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/) 中通过失败反馈直接修改程序的思路。无神经网络、梯度下降、查找训练样本或推理参数表。此处没有扩散过程。以 V2 共享的人写几何作为起点，按开发集错误编辑代码，gzip 无损压缩最终程序。使用训练数据的形状比例和开发反馈，不能称为零数据。

| 代码 | 观察与修改 | 开发 MMD² ↓ |
|---|---|---:|
| [HL0](rules0.js) | 各段独立均匀扰动，变化不足 | 0.44445 |
| [HL1](rules1.js) | 同一轴先整体伸缩，再加局部变化 | 0.19283 |
| [HL2](rules2.js) | 刚性家电限制形变，圆形截面联动，修正瘦长物体比例 | 0.17909 |
| [HL3](rules3.js) | 撤回对车、罐等过强约束，增加无把篮子、无靠背长凳等结构分支 | 0.17053 |

## 冻结后评测

开发每类 24 个 seed 200–223，最终测试每类 64 个 seed 1200–1263，所有方法同种子和解码约定。各类等权。以 2,048 个三角面面积点（NumPy seed 2026）在 10³ 网格三线性累积，频率开平方得到特征。d 为 1 减特征内积。经验 MMD² 含自相似项，核为 exp(−d/0.1) 和 exp(−d/0.4) 的平均。两个方向分别同类找最近邻再平均。多样性为类内不同样本的平均 d，测试集为 0.33661。

| 方法 | MMD² ↓ | 真实到生成 ↓ | 生成到真实 ↓ | 多样性 |
|---|---:|---:|---:|---:|
| 首原型 | 0.58842 | 0.27300 | 0.08504 | 0 |
| 八分量 DDIM | 0.17857 | 0.14555 | 0.10015 | 0.17664 |
| V2 | 0.19413 | 0.15024 | 0.10073 | 0.16681 |
| HL0 | 0.42146 | 0.21327 | 0.08855 | 0.04349 |
| V3 / HL3 | 0.15691 | 0.14570 | 0.11949 | 0.25967 |

V2 参数比八分量对照少 90.2%，MMD² 高约 8.7%。V3 在 36/55 类 MMD² 低于 V2，整体低 19.2%，但生成到真实的最近距离更大。第二项独立几何检查取前 512 点、双向最近点平方距离均值的一半之和。按同类最近物体平均，真实到生成 V2/V3 为 0.004689 / 0.004671，生成到真实为 0.003015 / 0.003330。单次拆分，最小测试类只有 3 件。手工原型、源数据和生成网格表面采样不同，内部面也会参与。没有证据证明学习规则普遍胜过扩散。

## 复做

从仓库根启动。沿用 [V1 依赖](../requirements.txt)，另用 g++ 11.4，补充 Chamfer 使用镜像内 PyTorch 2.6.0+cu124。下列命令默认已准备好数据。首次运行请先按[复现指南](../REPRODUCE.md)制备数据。产物默认拒绝覆盖，复做输出用新目录。

```bash
source ./paths.sh
export PYTHONPATH="$PWD/full55:$PWD:$PWD/.deps:$PWD/.deps/js:$PWD/.deps/io"
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=3 PYTHONDONTWRITEBYTECODE=1

# 已制备时跳过以下四行。新制备先指定新的 CORE。
# python full55/catalog.py
# g++ -O3 -std=c++17 -fPIC -shared full55/surface.cc -o .deps/surface.so
# python full55/prepare.py
# python full55/recover.py

python full55/train.py
for n in 0 1 2 3; do python full55/compile3.py rules$n.js hl$n; done
python full55/pack55.py
python -m unittest -v test_full test_mini

# 下面为新一轮复现。不要复用已有输出名。
mkdir -p "$VT" "$VOUT"
python full55/artifacts.py "$VOUT/packed"
python full55/train.py --baseline
python full55/score.py dev0 dev v2 hl0
for n in 1 2 3; do python full55/score.py dev$n dev hl$n; done
python full55/inspect_dev.py dev0 dev1 dev2 dev3
python full55/score.py test01 test fixed gmm8 v2 hl0 hl3
python full55/chamfer.py
python full55/gallery.py "$VOUT/gallery3"
for v in v2 v3; do python full55/synthetic.py $v "$VOUT/corpus-$v"; done
python full55/audit.py "$VOUT/corpus-v2" "$VOUT/corpus-v3"
```

## 使用合成网格

运行完成后会在 VOUT 下生成 corpus-v2 和 corpus-v3，每套含 manifest.json 和 55 个按 synset 命名的 NPZ。每类计数与源类别一致。每件由类别和随机数生成，没有与原模型逐件对应。可以在 synthetic.py 追加 --points 2048 另存点云。数组中 vertices 是 float32，faces 是各物体内从 0 开始的 uint16 三角索引。单件取法如下。

```python
from pathlib import Path
import os, numpy as np
from synthetic import get
folder = Path(os.environ['VOUT']) / 'corpus-v3'
with np.load(folder / '03001627.npz', allow_pickle=False) as shard:
    v, f = get(shard, 0)
    seed = int(shard['seeds'][0])
```

Cellphone 和 Telephone 复用一个造型函数。最初每类都从 10000 开始，V3 出现 831 对跨类别相同网格。最终语料从 10000 × (类号+1) 开始，不同类别使用不相交的随机数区间。模型及同种子测试保持冻结。精确去重仅检查顶点和三角面字节，不能检出近似重复。表面可能有穿插、部件间间隙和内部面，不承诺单连通、水密或适合制造。
