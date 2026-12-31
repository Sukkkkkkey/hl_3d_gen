# 复现 Mini3D

[回到项目首页](README.md) · [离线导航](index.html) · [类别与数量](results/classes.csv) · [测试结果](results/)

可以只运行生成器，也可以用获准访问的 ShapeNet 数据重新拟合和评测。下列命令从仓库根目录运行。HTML 演示不需要 Python、数据集或本地服务器。

## 1　离线核验与生成

实验环境为 Linux、Python 3.12.12、NumPy 2.3.3、QuickJS 1.19.4。建议使用独立环境。某些平台的 QuickJS 安装需要 C 编译器。

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tools/check_release.py
python tools/generate.py --help
python tools/generate.py b2 .work/demo --count 2 --points 2048
python tools/generate.py j1 .work/j1 --full
```

[核验脚本](tools/check_release.py) 检查冻结程序的 SHA-256、主要字节预算、每个类别在 seed 399 的网格与可重复性、本地文档链接和主要测试均值。脚本用 QuickJS 执行源码，不包含浏览器下载操作或全量重训。

[批量生成](tools/generate.py) 支持 48 个 55 类程序。默认每类一件，`--count N` 指定每类件数，`--full` 按原实验频数生成 52,472 件。两种参数互斥。默认每类首个 seed 为 10000 × (类号 + 1)，可用 `--seed` 修改第一类的首个值。后续类别仍步进 10,000。输出目录必须是新路径。

| 输入示例 | 对应实现 |
|---|---|
| `v2`、`v3`、`plus`、`agent`、`detail` | 两分量 DDIM、HL3、V3+、独立程序、展示修补版 |
| `arena-a3`、`arena-b2` | Arena 的变异程序 |
| `pool`、`equal`、`parts`、`guard`、`snap` | 部件搜索阶段的独立程序 |
| `b2`、`j1`、`j4` | Micro 的小字节版本 |

### 读一把合成椅子

输出目录包含 `manifest.json` 和按 synset 命名的 55 个 NPZ。顶点是 float32，三角面用物体内部从零开始的 uint16 索引。+Y 向上，最长轴长度归一到 1。可选的 `data` 为表面点云。

```python
import numpy as np

with np.load(".work/demo/03001627.npz", allow_pickle=False) as z:
    i = 0
    v = z["vertices"][slice(*z["voff"][i:i+2])]
    f = z["faces"][slice(*z["foff"][i:i+2])]
    points = z["data"][i]
    print(int(z["seeds"][i]), v.shape, f.shape, points.shape)
```

在实验环境中，以上 J1 全量命令复现了 [55 个分片的参考摘要](results/micro31/j1-manifest.json)。在仓库根可按以下方式核对。不同运行时的浮点实现和压缩库版本可能改变文件字节。

```python
from pathlib import Path
import hashlib, json

ref = json.loads(Path("results/micro31/j1-manifest.json").read_bytes())
for row in ref["shards"]:
    file = Path(".work/j1") / (row["synset"] + ".npz")
    assert hashlib.sha256(file.read_bytes()).hexdigest() == row["sha256"], file
```

## 2　准备真实数据

V1 使用 [ShapeNetPart](V1.md)，对应命令在该页。V2 及后续采用 [ShapeNetCore-archive](https://huggingface.co/datasets/ShapeNet/ShapeNetCore-archive) 内的 `ShapeNetCore.v2.zip`，固定修订版 `6305b350216d5d5aa6572d1e59e39ea97c4ea4bf`。请遵守原数据的授权与非商业研究条件。仓库不提供原始文件或访问凭据。

在已获访问权的环境里设置 `HF_TOKEN`，也可在仓库根目录创建仅自己可读的 `.hf_token`。凭据只用于 Hugging Face 源站的 HEAD 请求，该请求读取标准代理设置。后续数据通过 HTTPS 直连 CDN，按 ZIP 区段请求，需支持 HTTP Range。下载和评测使用不同的代码路径。

```bash
source ./paths.sh
export PYTHONPATH="$PWD/full55:$PWD"
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=3 PYTHONDONTWRITEBYTECODE=1
python full55/catalog.py
g++ -O3 -std=c++17 -fPIC -shared full55/surface.cc -o .deps/surface.so
python full55/prepare.py
python full55/recover.py
python -m unittest -v test_full test_mini
```

[paths.sh](paths.sh) 默认在 `.work` 下分开存储数据、运行结果和调试输出。需要换盘时，可在首次 source 前导出 `MINI3D_HOME`。已有缓存可直接指定 `CORE`，跳过下载和制备。也可以单独指定 `D`（ShapeNetPart）、`VOUT` 和 `VT`。初次制备使用新目录，脚本会拒绝覆盖已有文件。

[数据准备](full55/prepare.py) 对 256³ 实体体素取六邻域表面，每件采 2,048 点。5 个异常样本由 [recover.py](full55/recover.py) 从原始 OBJ 补足。对模型 ID 计算 `SHA-256("mini55:" + model_id)`，取前 8 位十六进制转整数模 10。0–7 训练、8 开发、9 测试。这是项目自定义划分。

## 3　重新拟合、搜索和评测

完整复现使用 Linux、Bash、g++ 11.4 和匹配环境的 PyTorch。原实验使用 PyTorch 2.6.0+cu124、单张 A100 80 GB。PyTorch 需按本机环境单独安装。部分搜索要用 CUDA。重跑会重建仓库中的 JS 和 HTML，建议在独立检出目录执行并保留原始提交用于对照。

1. 依照 [V2 / V3 复做](full55/README.md#复做) 先重建两分量和八分量对照，评测 HL0–HL3，再生成整库。V3+ 需要其中的 `$VOUT/dev3.json` 和 `$VOUT/corpus-v3`。
2. 后续各阶段在根目录用下列脚本运行。以已提交的 Agent 源码作为固定起点，重放搜索、打包、评测和全量核验。每个新运行都要用未占用的名称。脚本内的 `verify` 用于复核已经完整跑过的输出目录，首次检出请用 `run`。
3. Structure 和 Micro 的对照表分别读取 `arena31` 和 `struct31` 下的历史测试统计。以下命令用已发布的冻结结果作为参照，新生成的运行保存在带 `-r2` 后缀的目录。若仅重跑 Micro，在制备好 CORE 后，只需要复制 struct31 的参照。

```bash
source ./paths.sh
bash refine/replay.sh run dec31-r2
bash arena/replay.sh run arena31-r2
mkdir -p "$VOUT/arena31" "$VOUT/struct31"
cp -n results/arena31/{a,b,c}-test.json "$VOUT/arena31/"
bash structure/replay.sh run struct31-r2
cp -n results/struct31/{parts,guard}-test.json "$VOUT/struct31/"
bash micro/replay.sh run micro31-r2
```

### 读结果

- [V1](results/v1.json) 与 [V2 / V3](results/test01.json) 为单段测试结果，种子范围分别为 398–461、1200–1263。V2 / V3 的 `macro` 数组前四项依次是 MMD²、真到生、生到真、多样性。
- [V3+](results/dec31/metrics.csv) 同时有测试与全量结果，比较留出集时选 `split=test`。后续参见 [Arena](results/arena31/classes.csv)、[Structure](results/struct31/per-class.csv) 和 [Micro](results/micro31/per-class.csv)。同一程序的测试均值对 55 类等权。三段种子只衡量生成随机性，无法覆盖重新设计程序的变动。
- [测量代码](arena/measure.py) 的特征距离为 1 减归一化平方根直方图的内积。MMD² 包含对角项，核取 exp(−d/0.1) 和 exp(−d/0.4) 的均值。最近邻的两个方向分别反映覆盖与偏离。补充 Chamfer 用 512 点做双向平方距离。具体选择规则、失败案例和事后修补参见各阶段 README。
