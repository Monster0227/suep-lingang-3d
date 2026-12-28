# 林荫下的校园｜上海电力大学临港校区三维模型

**SUEP Lingang Campus 3D** · Blender 5.3 · Cycles · 非官方校园可视化项目

**社区版 01 · 两件可拆看的建筑模型**　[红钢楼梯](#models) · [体育馆外观](#models) · [分区清理工具](tools/campus_share.py)

沿着冬涟河走到双层连廊，扶手上的两道暖光把三段台阶连成一条折线。转到体育馆，换个角度看，原本像一整块的银灰色外墙就分成了层层遮阳翼片。首期把这两处从校园里单独取出，保留可分别选中的构件。

**SUEP Lingang Campus 3D** is an unofficial architectural study of Shanghai University of Electric Power. Explore two lightweight, editable exterior studies in your browser or download the GLBs. No textures or plug-ins required.

<a id="models"></a>

## 两件模型，两个观察角度

| 01　双层连廊 · 西岸红钢楼梯 | 02　D2 综合体育馆 · 外观 |
| :--- | :--- |
| [![红钢梯梁、浅色起步段与双线灯带](images/stair-study.jpg)](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/stair.glb) | [![折线斜柱、横向百叶和内退门廊](images/gym-study.jpg)](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/gym.glb) |
| [**旋转查看 ↗**](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/stair.glb)　·　[下载 GLB ↓](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/stair.glb) | [**旋转查看 ↗**](https://github.khronos.org/glTF-Sample-Viewer-Release/?model=https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/gym.glb)　·　[下载 GLB ↓](https://raw.githubusercontent.com/Monster0227/suep-lingang-3d/main/models/gym.glb) |
| 580 KiB · 9 个网格 · 11,680 个三角面 | 5.24 MiB · 8 个网格 · 106,324 个三角面 |
| 转到侧面看两处休息平台。隐藏 `Rails` 和 `Posts`，就能看清踏步怎样落在两侧梯梁和中脊上。 | 从正面转向建筑转角。隐藏 `Fins`，比较横向通窗和遮阳翼片的间距，再放大门廊下方的拉手与门夹。 |

在线查看会打开 [Khronos glTF Viewer](https://github.com/KhronosGroup/glTF-Sample-Viewer)。如果页面加载较慢，可下载单个 GLB，在 Blender 选择「文件 → 导入 → glTF 2.0」。在大纲视图里点击眼睛图标可单独显隐构件。

上面两张图来自重新导入的公开文件。两件作品各自使用局部原点和重新搭配的纯色材质，楼梯只取西岸梯段，体育馆只展示建筑外观。下方校园场景图提供环境参照。完整工程、室内陈设、实景原片和宣传片不随模型提供。

[模型署名与非商业使用条件](models/LICENSE.md) · [反馈模型问题](https://github.com/Monster0227/suep-lingang-3d/issues/new)

![全校鸟瞰，左侧为田径场，中央为教学区和水系](images/campus.jpg)

## 沿途看点

| 教学楼庭院与林下步道 | 综合体育馆门前 |
| --- | --- |
| ![草坡、花境与弯曲园路](images/garden.jpg) | ![内退的门厅与同行的学生](images/gym.jpg) |
| **图文信息中心与前池** | **临水的学生活动中心** |
| ![湖面倒影](images/library.jpg) | ![活动中心的陶红色外墙和临水草坡](images/evening.jpg) |

![夜色中通往一食堂的双层连廊](images/bridge.jpg)

## 校园分区导读

| 区域 | 识别标记 | 适合交流的内容 |
| --- | --- | --- |
| 校门与主轴 | G1、图文前庭 | 校名墙、柱廊、广场铺装 |
| 图文信息中心 | A0 | 门厅、台阶、前池倒影 |
| 公共教学区 | A1–A3 | 教学楼外立面、空中连廊、林下步道 |
| 院系与交流区 | A6、A7、A9、B1–B3、B5 | 建筑体量、遮阳与材质 |
| 学生活动中心 | B4 | 红色折面、玻璃入口、临水草坡 |
| 体育区 | D2、D3、室外球场 | 体育馆入口、看台、跑道 |
| 生活与服务区 | A8、B6、C1–C13、Z1、EXP2 | 外观与街景，不提供室内细节 |
| 实训及配套区 | E1–E3 | 仅作区域标注 |
| 河道与桥梁 | 冬涟河、双层连廊 | 桥梁造型、灯光与水面 |
| 道路与绿化 | 校内路网、近岸绿地、外围林带 | 草坡、树群、路缘和步行体验 |

标记用于辨认本项目的模型分组。区域表不代表校方正式楼号，也不代表可公开导出的对象清单。

## 下载与试用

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

两件 GLB 模型按 [CC BY-NC 4.0](models/LICENSE.md) 非商业共享。Python 工具采用 [MIT](tools/LICENSE)。本仓库公开的原创预览图与首页文字采用 [CC BY 4.0](LICENSE.md)。欢迎修改和再发布，请注明作者、项目链接、许可证及所做改动。学校名称用于标明建模对象，项目未经校方官方认证。

地表与天空使用 Poly Haven 的 [CC0 素材](https://polyhaven.com/license)，包括 [Leafy Grass](https://polyhaven.com/a/leafy_grass)、[Clean Asphalt](https://polyhaven.com/a/clean_asphalt)、[Concrete Pavement 02](https://polyhaven.com/a/concrete_pavement_02)、[Industrial Sunset](https://polyhaven.com/a/industrial_sunset_puresky) 和 [Kloppenheim 06](https://polyhaven.com/a/kloppenheim_06_puresky)。

发现位置或外观偏差，欢迎在 [Issues](https://github.com/Monster0227/suep-lingang-3d/issues) 中注明建筑名称、观察方向和对应图片。
