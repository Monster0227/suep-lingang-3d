# 林荫下的校园｜上海电力大学临港校区三维模型

**SUEP Lingang Campus 3D** · Blender 5.3 · Cycles · 非官方校园可视化项目

从一号门走向图文信息中心，穿过教学楼前的树荫，再沿冬涟河走到亮灯的双层连廊。这个项目开放整座校区的室外三维场景，包含可编辑建筑、园路、植被、水面、日夜光照和 20 名带步行动画的行人。

![全校鸟瞰，左侧为田径场，中央为教学区和水系](images/campus.jpg)

**[下载可编辑 Blender 工程](https://github.com/Monster0227/suep-lingang-3d/releases/latest/download/SUEP-Lingang-Campus.blend)** · [版本说明](https://github.com/Monster0227/suep-lingang-3d/releases) · [SHA-256 校验值](SHA256SUMS)

仓库首页可直接看图。为减小克隆体积，完整工程独立放在 Releases，网页的 Download ZIP 只包含说明和预览。

## 沿途看点

| 教学楼庭院与林下步道 | 综合体育馆门前 |
| --- | --- |
| ![草坡、花境与弯曲园路](images/garden.jpg) | ![内退的门厅与同行的学生](images/gym.jpg) |
| **图文信息中心与前池** | **临水的学生活动中心** |
| ![湖面倒影](images/library.jpg) | ![活动中心的陶红色外墙和临水草坡](images/evening.jpg) |

![夜色中通往一食堂的双层连廊](images/bridge.jpg)

## 打开与漫游

建议使用 Blender 5.3.0。下载单个 `.blend` 文件，在 Blender 中选择“文件 → 打开”。工程已内嵌 11 张纹理和环境图，无需另行下载素材。

**内存提示**　完整场景在一台 16 GB 内存的电脑上曾出现无响应。内存有限时建议先看上面的预览。打开后保持实体视图，在大纲视图取消勾选“校景 03”草木分组可降低显示负担。需要渲染完整植被时再启用。

在时间轴输入帧号即可切换机位。空格播放，小键盘 0 切换相机视图，F12 渲染当前帧。工程时间轴共 1,320 帧，每秒 24 帧。

| 帧号 | 位置 |
| ---: | --- |
| 144 | 默认机位，体育馆主入口与步行人群 |
| 188 | 图文信息中心正门 |
| 273 | 校名花台 |
| 326 | 学生活动中心与河岸 |
| 676 | 公共教学楼庭院 |
| 817 | 全校俯瞰 |
| 904 | 田径场看台 |
| 1129 | 一食堂双层连廊 |
| 1249 | 两岸楼梯与桥面中轴俯视 |

在大纲视图搜索“校景 05”可单独隐藏行人。植物由几何节点实例化，编辑种植点可调整布局。修改前建议保留一份下载原件。

## 参考与使用范围

校区布局、体育馆和花台参考[临港地区公示图纸](https://www.lingang.gov.cn/upload/1/cms/content/editor/1698306381394.pdf)、[校方航拍](https://www.shiep.edu.cn/f6/c6/c6407a259782/page.htm)和[校园照片](https://www.shiep.edu.cn/2b/dc/c4977a273372/page.htm)。连廊另参考现场夜景照片。图片仅作建模参考，仓库预览均为模型渲染。

门扇数量、局部尺寸、绿化分布和部分设施位置为估算。场景主要表现室外空间，不包含完整室内。请勿用作测绘、施工或实际通行依据。

## 许可与署名

项目原创模型与预览图采用 [CC BY 4.0](LICENSE.md)。欢迎修改和再发布，请注明作者、项目链接、许可证及所做改动。学校名称用于标明建模对象，项目未经校方官方认证。

地表与天空使用 Poly Haven 的 [CC0 素材](https://polyhaven.com/license)，包括 [Leafy Grass](https://polyhaven.com/a/leafy_grass)、[Clean Asphalt](https://polyhaven.com/a/clean_asphalt)、[Concrete Pavement 02](https://polyhaven.com/a/concrete_pavement_02)、[Industrial Sunset](https://polyhaven.com/a/industrial_sunset_puresky) 和 [Kloppenheim 06](https://polyhaven.com/a/kloppenheim_06_puresky)。

发现位置或外观偏差，欢迎在 [Issues](https://github.com/Monster0227/suep-lingang-3d/issues) 中注明建筑名称、观察方向和对应帧号。
