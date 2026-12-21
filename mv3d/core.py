"""Máy vẽ 3D bằng code (Blender bpy, engine Workbench). Hàm dựng chung: vật liệu, khối, gắn cha giữ vị trí."""
import math
import bpy

_MATS = {}


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _MATS.clear()


def mat(rgb, rough=0.6):
    key = tuple(round(c, 3) for c in rgb)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new('m%d' % len(_MATS))
    m.diffuse_color = (*rgb, 1)
    m.roughness = rough
    _MATS[key] = m
    return m


def keep_parent(o, p):
    bpy.context.view_layer.update()
    if p.parent is None and (p.matrix_world.translation - p.location).length > 1e-6:
        bpy.context.view_layer.update()  # nhóm vừa tạo: ma trận chưa cập nhật
    o.parent = p
    o.matrix_parent_inverse = p.matrix_world.inverted()


def box(size, loc, rgb, parent=None, bevel=0.03, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 2
    o.data.materials.append(mat(rgb))
    if parent:
        keep_parent(o, parent)
    return o


def cyl(r, d, loc, rgb, rot=(0, 0, 0), parent=None, verts=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object
    o.data.materials.append(mat(rgb))
    if parent:
        keep_parent(o, parent)
    return o


def sphere(r, loc, rgb, parent=None, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=16, ring_count=8)
    o = bpy.context.object
    o.scale = scale
    o.data.materials.append(mat(rgb))
    bpy.ops.object.shade_smooth()
    if parent:
        keep_parent(o, parent)
    return o


def torus(R, r, loc, rgb, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=20, minor_segments=6)
    o = bpy.context.object
    o.data.materials.append(mat(rgb))
    if parent:
        keep_parent(o, parent)
    return o


def empty(loc, parent=None):
    bpy.ops.object.empty_add(location=loc)
    o = bpy.context.object
    if parent:
        keep_parent(o, parent)
    return o


def ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def img_plane(path, w, h, loc, rot=(math.pi / 2, 0, 0), parent=None, name=None):
    """mặt phẳng dán ảnh (giấy tờ, màn hình, bảng): ảnh vẽ bằng PIL rồi dán vào cảnh 3D."""
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = (w, h, 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    m = bpy.data.materials.new(name or ('img_' + str(len(bpy.data.materials))))
    m.use_nodes = True
    nt = m.node_tree
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(path, check_existing=True)
    nt.links.new(tex.outputs['Color'], nt.nodes['Principled BSDF'].inputs['Base Color'])
    o.data.materials.append(m)
    if parent:
        keep_parent(o, parent)
    return o
