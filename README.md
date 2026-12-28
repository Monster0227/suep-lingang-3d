# 林荫下的校园｜上海电力大学临港校区三维模型

**SUEP Lingang Campus 3D**　·　Monster0227　·　Blender 5.3 / Cycles　·　非官方建筑可视化作品

[**▶ 40 秒横屏导览**](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/video/lingang-campus.mp4)　 ·　 [四个独立模型](#models)　 ·　 [五组校园图集](#gallery)　 ·　 [建模工具](tools/campus_share.py)

[![上海电力大学临港校区三维模型导览，点击打开完整版](images/tour.webp)](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/video/lingang-campus.mp4)

上方为 9 秒无声片段。点击画面可打开或下载 [完整介绍片](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/video/lingang-campus.mp4)，含配乐，1920 × 1080，24 fps，约 35 MiB。画面全部来自三维模型。

| 00:00 | 00:08 | 00:14 | 00:22 | 00:30 |
| --- | --- | --- | --- | --- |
| 校门与图文信息中心 | 教学楼与绿地 | 球场与体育馆 | 活动中心与拱桥 | 双层连廊与生活区 |

Explore Shanghai University of Electric Power’s Lingang campus through a 40-second film, 20 renders and four editable GLB models. Each model opens independently.

<a id="models"></a>

## 分区模型 · 选一处，转着看

完整校园的 Blender 工程文件约 **165 MiB**。打开全景时，建筑、树木、地表和灯光会一起加载，实际占用的内存还会增加。为了让普通笔记本也方便浏览和拆解，我把适合单独研究的部分做成了独立的 GLB。想看校园整体空间，可以先看导览片；想研究构造，点下面的模型就能从任意角度观察。

| 综合体育馆 · 建筑外观 | 室外篮球场 · 运动场地 |
| :--- | :--- |
| [![综合体育馆 · 建筑外观](images/gym-study.jpg)](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/gym.glb) | [![室外篮球场 · 运动场地](images/courts-study.jpg)](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/courts.glb) |
| [**旋转查看 ↗**](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/gym.glb)　·　[下载 GLB ↓](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/gym.glb) | [**旋转查看 ↗**](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/courts.glb)　·　[下载 GLB ↓](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/courts.glb) |
| 5.24 MiB · 8 个网格 | 543 KiB · 2 个网格 |
| 在大纲视图隐藏 `Fins`，比较百叶后面的通窗。沿立面转到入口，放大观察门夹与拉手。 | 从上方看 15 片场地的排列。切换 `Hoops`，单独查看篮架与场地划线。 |

| 人行拱桥 · 滨水空间 | 双层连廊 · 西岸楼梯 |
| :--- | :--- |
| [![人行拱桥 · 滨水空间](images/arch-study.jpg)](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/arch.glb) | [![双层连廊 · 西岸楼梯](images/stair-study.jpg)](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/stair.glb) |
| [**旋转查看 ↗**](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/arch.glb)　·　[下载 GLB ↓](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/arch.glb) | [**旋转查看 ↗**](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/stair.glb)　·　[下载 GLB ↓](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/stair.glb) |
| 2.33 MiB · 4 个网格 | 580 KiB · 9 个网格 |
| 隐藏 `Deck` 看钢拱和斜腹杆的关系。灯线在 `Lighting` 中，可单独选中。 | 转到侧面查看两处休息平台。隐藏 `Rails` 与 `Posts`，观察踏步与梯梁怎样衔接。 |

在线预览使用 [Khronos glTF Viewer](https://github.com/KhronosGroup/glTF-Sample-Viewer)。也可在 Blender 中选择「文件 → 导入 → glTF 2.0」，在大纲视图点击眼睛图标显隐构件。四张模型配图均由导出的 GLB 重新导入后渲染。每个文件独立居中，使用内置基础材质，无需查找贴图。多个文件导入同一场景时需自行摆放。

<a id="gallery"></a>

## 校园图集 · 五组视角

### 01　校门与主轴

从一号门沿主轴向前，图文信息中心的方形轮廓正好落在前池中央。俯瞰和贴近水面的两个机位，能看出这条轴线是怎样组织校园空间的。

| 全校鸟瞰 | 一号门校名墙 |
| --- | --- |
| ![全校鸟瞰](images/campus.jpg) | ![一号门校名墙](images/gate.jpg) |

| 主轴上空看图文信息中心 | 前池与玻璃幕墙倒影 |
| --- | --- |
| ![主轴上空看图文信息中心](images/axis.jpg) | ![前池与玻璃幕墙倒影](images/library.jpg) |

### 02　教学区与林下步道

走到楼下，镜头从立面转向花境、自行车和树下的阴影。弯道把前庭和教学楼入口连在一起。

| 教学楼前庭与草坡 | 树荫下的步道与单车 |
| --- | --- |
| ![教学楼前庭与草坡](images/garden.jpg) | ![树荫下的步道与单车](images/breeze.jpg) |

| 校园花台 | 从教学区转向室外球场 |
| --- | --- |
| ![校园花台](images/love.jpg) | ![从教学区转向室外球场](images/courts.jpg) |

### 03　田径场与综合体育馆

俯视时最显眼的是跑道的弧线。把视角降到起跑线，顺着直道看向场边，就能看到体育馆的遮阳翼片和内退门厅。

| 八道跑道与足球场 | 起跑线与看台 |
| --- | --- |
| ![八道跑道与足球场](images/lap2.jpg) | ![起跑线与看台](images/track.jpg) |

| 体育馆转角与水平百叶 | 门廊、灯带与玻璃入口 |
| --- | --- |
| ![体育馆转角与水平百叶](images/arena2.jpg) | ![门廊、灯带与玻璃入口](images/gym.jpg) |

### 04　学生活动中心与冬涟河

同一座红楼，近看能看到立面的折角，退到河对岸又能看到屋檐与倒影围出的轮廓。入夜后，拱桥的两道灯线与水中倒影相接。

| 活动中心临水折面 | 对岸看活动中心 |
| --- | --- |
| ![活动中心临水折面](images/brick.jpg) | ![对岸看活动中心](images/evening.jpg) |

| 入夜后的玻璃门厅 | 人行拱桥与水面倒影 |
| --- | --- |
| ![入夜后的玻璃门厅](images/lit.jpg) | ![人行拱桥与水面倒影](images/lagoon.jpg) |

### 05　双层连廊与生活区

从踏步向上看，再移到河面上空，能把栏杆灯带和桥面转折对应起来。最后回望校园主轴，与开场的视角呼应。

| 西岸红钢楼梯 | 双层连廊与两岸平台 |
| --- | --- |
| ![西岸红钢楼梯](images/climb.jpg) | ![双层连廊与两岸平台](images/bridge.jpg) |

| 生活区楼群与窗灯 | 夜色中的校园主轴 |
| --- | --- |
| ![生活区楼群与窗灯](images/homeglow.jpg) | ![夜色中的校园主轴](images/eve.jpg) |

## 校园分区导读

| 区域 | 识别标记 | 适合交流的内容 |
| --- | --- | --- |
| 校门与主轴 | G1、图文前庭 | 校名墙、柱廊、广场铺装 |
| 图文信息中心 | A0 | 门厅、台阶、前池倒影 |
| 公共教学区 | A1–A3 | 教学楼外立面、空中连廊、林下步道 |
| 院系与交流区 | A6、A7、A9、B1–B3、B5 | 建筑体量、遮阳与材质 |
| 学生活动中心 | B4 | 红色折面、玻璃入口、临水草坡 |
| 体育区 | D2、D3、室外球场 | 体育馆入口、看台、跑道 |
| 生活与服务区 | A8、B6、C1–C13、Z1、EXP2 | 住宅立面、窗灯与街景 |
| 实训及配套区 | E1–E3 | 园区布局与建筑体量 |
| 河道与桥梁 | 冬涟河、双层连廊 | 桥梁造型、灯光与水面 |
| 道路与绿化 | 校内路网、近岸绿地、外围林带 | 草坡、树群、路缘和步行体验 |

标记用于辨认本项目的模型分组。区域表不代表校方正式楼号，也不代表可公开导出的对象清单。

## Blender 分区清理工具

[分区清理脚本](tools/campus_share.py) 采用 [MIT 许可](tools/LICENSE)。在 Blender 5.3 的「脚本」工作区打开 Python 文件，按以下顺序操作。

1. 将单场景工程另存为 `campus.share-work.blend`。大工程建议先把要分享的构件追加到空场景，再另存。保持 `CLEAN = False` 运行，查看旁边的 `campus.share-work.private-audit` 文件夹。两份 CSV 分别记录集合与贴图路径，切勿上传。
2. 新建只含已检查网格的集合，例如「外立面示例」。保存副本。将脚本顶部改为下列配置，保持末尾导出行被注释，切到物体模式运行。

```python
CLEAN = True
AREA = "体育区"
COLLECTIONS = {"外立面示例"}
APPROVED_IMAGES = set()
```

3. **清理会在内存中删除所有原对象和集合**，只重建指定集合及子集合内通过检查的可见静态网格。区域名仅用于标注，实际范围取决于集合。脚本排除隐藏项、关键词命中项、实例及多数修改器，烘焙当前帧世界变换，按 `Campus_Building_001` 编号，递归清理孤立数据。仍有用户或假用户的数据可能留在工作文件中。
4. 检查几何、位置与材质。脚本保留世界坐标，若需隐藏原位置，请事先将整个分区平移到局部原点。贴图默认全部排除。确认再分发授权、文件内容和元数据后，可在 `APPROVED_IMAGES` 中填写图像数据块名称。仅支持直接连入主 Principled BSDF 基础色、粗糙度和金属度的普通文件贴图。分块和序列路径需逐项核查。
5. 不保存清理结果，重新打开清理前的副本，使用相同配置并取消第 08 节最后一行的注释，运行后在副本旁得到 `Campus_体育区.glb`。重导入空场景复核后，仅分享审核过的 GLB。关键词无法识别已合并进同一网格的敏感部分，也无法判断版权归属。

## 参考与使用范围

校区布局、体育馆和花台参考[临港地区公示图纸](https://www.lingang.gov.cn/upload/1/cms/content/editor/1698306381394.pdf)、[校方航拍](https://www.shiep.edu.cn/f6/c6/c6407a259782/page.htm)和[校园照片](https://www.shiep.edu.cn/2b/dc/c4977a273372/page.htm)。连廊另参考现场夜景照片。图片仅作建模参考，仓库预览均为模型渲染。

门扇数量、局部尺寸、绿化分布和部分设施位置为估算。场景主要表现室外空间，不包含完整室内。请勿用作测绘、施工或实际通行依据。

## 许可与署名

四件 GLB 模型按 [CC BY-NC 4.0](models/LICENSE.md) 非商业共享。Python 工具采用 [MIT](tools/LICENSE)。本仓库的原创预览图与首页文字采用 [CC BY 4.0](LICENSE.md)。欢迎修改和再发布，请注明作者、项目链接、许可证及所做改动。导览视频供观看和交流，视频与配乐不在上述许可范围内。学校名称用于标明建模对象，项目未经校方官方认证。

地表与天空使用 Poly Haven 的 [CC0 素材](https://polyhaven.com/license)，包括 [Leafy Grass](https://polyhaven.com/a/leafy_grass)、[Clean Asphalt](https://polyhaven.com/a/clean_asphalt)、[Concrete Pavement 02](https://polyhaven.com/a/concrete_pavement_02)、[Industrial Sunset](https://polyhaven.com/a/industrial_sunset_puresky) 和 [Kloppenheim 06](https://polyhaven.com/a/kloppenheim_06_puresky)。

发现位置或外观偏差，欢迎在 [Issues](https://github.com/Monster0227/suep-lingang-3d/issues) 中注明建筑名称、观察方向和对应图片。
