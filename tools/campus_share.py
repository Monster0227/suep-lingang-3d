"""Blender 5.3 | 校园模型分区分享。默认仅审计。务必在另存的副本中操作。"""
import bpy
import csv
import unicodedata
from pathlib import Path
from mathutils import Matrix

# 01 配置区。先审计，再从本地报告里复制【确切集合名】。仅选一个区域。
CLEAN = False
AREA = ""  # 例：体育区
COLLECTIONS = set()  # 例：{"外立面示例"}，包含其子集合
APPROVED_IMAGES = set()  # 审核授权后填图像数据块的精确名称，例 {"stone.png"}
BLOCK = ("Camera", "Light", "Ref", "内部", "机房", "安防", "监控", "门禁", "弱电", "配电", "保密")
AREAS = ("校门与主轴", "图文信息中心", "公共教学区", "院系与交流区", "学生活动中心",
         "体育区", "生活与服务区", "实训及配套区", "河道与桥梁", "道路与绿化")
MAX_MESHES = 250
MAX_FACES = 1500000
D = bpy.data


def norm(name):
    return unicodedata.normalize("NFKC", name).casefold()


def blocked(name):
    return any(norm(word) in norm(name) for word in BLOCK)


# 02 本地审计。包括未连接节点、嵌套节点组、打包图像、非材质引用。
def walk(tree, stack=(), route=""):
    if tree is None or tree.as_pointer() in stack:
        return
    stack = stack + (tree.as_pointer(),)
    for node in tree.nodes:
        name = route + node.name
        image = getattr(node, "image", None)
        if image is not None:
            yield name, image
        if node.type == "GROUP":
            yield from walk(node.node_tree, stack, name + " / ")


def safe_cell(s):
    s = str(s)
    return "'" + s if s.lstrip().startswith(("=", "+", "-", "@")) else s


def audit(root):
    root.mkdir(parents=True, exist_ok=True)
    seen = set()
    with (root / "textures-private.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["材质", "节点", "图像名", "来源", "已打包", "原路径", "解析路径", "状态"])

        def record(material, node, im):
            seen.add(im.as_pointer())
            raw = im.filepath
            absolute = bpy.path.abspath(raw, library=im.library) if raw else ""
            packed = bool(im.packed_file or len(im.packed_files))
            status = "内嵌" if packed else "无外部路径"
            if absolute and not packed:
                if im.source in {"TILED", "SEQUENCE"}:
                    status = "需逐片或逐帧核查"
                else:
                    status = "存在" if Path(absolute).is_file() else "缺失"
            writer.writerow(map(safe_cell, (material, node, im.name, im.source, packed, raw, absolute, status)))

        for mat in D.materials:
            for node, im in walk(mat.node_tree):
                record(mat.name, node, im)
        for im in D.images:
            if im.as_pointer() not in seen and (im.filepath or im.packed_file):
                record("其他引用或未使用", "", im)
    with (root / "collections-private.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["集合名称", "含子集合对象数", "自身隐藏或命中关键词"])
        for c in D.collections:
            writer.writerow([safe_cell(c.name), len(c.all_objects), bool(c.hide_viewport or c.hide_render or blocked(c.name))])
    print("本地检查报告，请勿上传", root)


# 03 排除优先。被隐藏、禁用或命中关键词的父集合会连同下级一起排除。
def parents(o):
    while o.parent is not None:
        o = o.parent
        yield o


def choose():
    ctx = bpy.context
    if AREA not in AREAS or not COLLECTIONS:
        raise ValueError("请填写 AREA 和 COLLECTIONS，禁止默认导出全场。")
    if D.libraries:
        raise ValueError("请先在副本中将外链库本地化。")
    if any(D.collections.get(name) is None for name in COLLECTIONS):
        raise ValueError("集合名称不存在，请核对报告。")
    denied = set()
    for c in D.collections:
        if c.hide_viewport or c.hide_render or blocked(c.name):
            denied.update(c.all_objects)

    def scan(layer):
        if layer.exclude or layer.hide_viewport:
            denied.update(layer.collection.all_objects)
        else:
            for child in layer.children:
                scan(child)
    scan(ctx.view_layer.layer_collection)
    candidates = {o for name in COLLECTIONS for o in D.collections[name].all_objects}
    result = []
    for o in candidates:
        if o.type != "MESH" or o in denied or o.hide_viewport or o.hide_render:
            continue
        if not o.visible_get(view_layer=ctx.view_layer) or blocked(o.name) or blocked(o.data.name):
            continue
        if any(blocked(p.name) or p.hide_render or p.hide_viewport for p in parents(o)):
            continue
        # 实例及引用其他物体的修改器可能把区域外几何带进来，默认跳过。
        if o.instance_type != "NONE" or any(m.type not in {"BEVEL", "TRIANGULATE", "WEIGHTED_NORMAL", "EDGE_SPLIT"} for m in o.modifiers):
            print("跳过需单独审核的实例或修改器", o.name)
            continue
        if o.data.polygons:
            result.append(o)
    if not result or len(result) > MAX_MESHES:
        raise ValueError("筛选后为空或超过数量上限，请选择更小的公开子集合。")
    return sorted(result, key=lambda x: x.name)


# 04 重新建立基础材质，防止原节点树、隐藏贴图和自定义属性被一起带出。
def basic_material(old, cache, pics):
    if old in cache:
        return cache[old]
    mat = D.materials.new("Share_Surface_%03d" % (len(cache) + 1))
    cache[old] = mat
    mat.use_nodes = True
    dst = mat.node_tree
    bs = next(n for n in dst.nodes if n.type == "BSDF_PRINCIPLED")
    if old is None:
        return mat
    bs.inputs["Base Color"].default_value = old.diffuse_color
    if not old.node_tree:
        return mat
    out = next((n for n in old.node_tree.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output), None)
    if not out or not out.inputs["Surface"].links:
        return mat
    src = out.inputs["Surface"].links[0].from_node
    if src.type != "BSDF_PRINCIPLED":
        return mat
    for key in ("Base Color", "Roughness", "Metallic"):
        socket = src.inputs[key]
        bs.inputs[key].default_value = socket.default_value
        if not socket.links:
            continue
        link = socket.links[0]
        tex = link.from_node
        if tex.type != "TEX_IMAGE" or not tex.image or link.from_socket.name != "Color":
            continue
        im = tex.image
        if im.name not in APPROVED_IMAGES or im.source != "FILE" or blocked(im.name):
            continue
        if im not in pics:
            copy = im.copy()
            copy.name = "Share_Map_%03d" % (len(pics) + 1)
            pics[im] = copy
        node = dst.nodes.new("ShaderNodeTexImage")
        node.image = pics[im]
        dst.links.new(node.outputs["Color"], bs.inputs[key])
    return mat


# 05 静态化。使用独立网格烘焙世界矩阵，兼容父级、共用网格与镜像缩放。
def clean(objects):
    ctx = bpy.context
    if ctx.mode != "OBJECT":
        raise ValueError("请切换到物体模式。")
    deps = ctx.evaluated_depsgraph_get()
    staged, mats, pics = [], {}, {}
    count = 0
    for o in objects:
        ev = o.evaluated_get(deps)
        me = D.meshes.new_from_object(ev, depsgraph=deps)
        count += len(me.polygons)
        if count > MAX_FACES:
            raise ValueError("面数超限，请缩小范围并重新打开副本。")
        world = ev.matrix_world.copy()
        if abs(world.to_3x3().determinant()) < 1e-12:
            raise ValueError("存在零缩放，请先处理异常物体。")
        me.transform(world)
        if world.to_3x3().determinant() < 0:
            me.flip_normals()
        for key in list(me.keys()):
            del me[key]
        for i, old in enumerate(list(me.materials)):
            src = ev.material_slots[i].material if i < len(ev.material_slots) else old
            me.materials[i] = basic_material(src, mats, pics)
        for i, uv in enumerate(me.uv_layers, 1):
            uv.name = "UV_%02d" % i
        me.update()
        staged.append(me)

    # 06 仅在工作副本内移除全部旧物体和集合。原工程永不自动保存。
    for o in list(D.objects):
        D.objects.remove(o, do_unlink=True)
    for c in list(D.collections):
        D.collections.remove(c, do_unlink=True)
    group = D.collections.new(AREA)
    ctx.scene.collection.children.link(group)
    keep = []
    for i, me in enumerate(staged, 1):
        name = "Campus_Building_%03d" % i
        ob = D.objects.new(name, me)
        me.name = name
        group.objects.link(ob)
        ob.matrix_world = Matrix.Identity(4)
        keep.append(ob)
    ctx.view_layer.update()
    for ob in keep:
        ob.select_set(True)
    ctx.view_layer.objects.active = keep[0]

    # 07 递归清理所有真正孤立的数据，保留仍有用户或 Fake User 的数据。
    removed = D.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    ctx.view_layer.update()
    if set(ctx.selected_objects) != set(keep):
        raise RuntimeError("选集不一致，请勿导出。")
    print("分享区域", AREA, "保留网格", len(keep), "清理孤立数据", removed)


def main():
    if not D.filepath:
        raise ValueError("请先另存本地副本，例如 campus.share-work.blend。")
    path = Path(D.filepath)
    audit(path.parent / (path.stem + ".private-audit"))
    if not CLEAN:
        return
    if not path.name.endswith(".share-work.blend") or len(D.scenes) != 1:
        raise ValueError("只接受以 .share-work.blend 结尾的单场景工作副本。")
    glb = path.with_name("Campus_" + AREA + ".glb")
    if glb.exists():
        raise FileExistsError("已有同名 GLB，请先改名或移走。")
    clean(choose())
    # 08 确认范围及贴图授权后，取消下一行注释，在干净的副本上重新运行。
    # bpy.ops.export_scene.gltf(filepath=str(glb), export_format='GLB', use_selection=True, export_materials='EXPORT', export_texcoords=True, export_normals=True, export_animations=False, export_extras=False, export_cameras=False, export_lights=False, export_attributes=False)


if __name__ == "__main__":
    main()

