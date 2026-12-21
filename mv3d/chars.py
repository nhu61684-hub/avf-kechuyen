"""Nhân vật khối tự thiết kế (đầu vuông, thân hộp, tay chân có khớp vai/khuỷu/hông).
Mỗi nhân vật = 1 cấu hình LOOKS; sửa hàm make_char là cả dàn đổi theo."""
import math
from .core import box, cyl, sphere, torus, empty, mat

SKIN = (0.96, 0.79, 0.64)
BLK = (0.03, 0.03, 0.035)

LOOKS = {
    'hung': dict(hair=(0.9, 0.9, 0.9), style='short', shirt=(0.5, 0.5, 0.55), apron=(0.46, 0.27, 0.13), pants=(0.14, 0.14, 0.16),
                 glasses=True, mustache=True, age=1),
    'khoa': dict(hair=(0.05, 0.04, 0.04), style='slick', shirt=(0.95, 0.95, 0.93), pants=(0.12, 0.14, 0.24), watch=True, collar=True),
    'van': dict(hair=(0.12, 0.07, 0.05), style='bun', shirt=(0.9, 0.84, 0.7), coat=True, pants=(0.2, 0.17, 0.15), scarf=(0.25, 0.38, 0.22),
                lips=True),
    'bao': dict(hair=(0.04, 0.04, 0.04), style='spiky', shirt=(0.95, 0.95, 0.95), apron=(0.18, 0.18, 0.2), pants=(0.2, 0.3, 0.5)),
    'hanh': dict(hair=(0.6, 0.6, 0.62), style='bun', shirt=(0.5, 0.33, 0.24), pants=(0.12, 0.12, 0.13), age=1),
    'an': dict(hair=(0.05, 0.04, 0.04), style='short', shirt=(0.45, 0.5, 0.3), pants=(0.2, 0.24, 0.16), cap=(0.38, 0.43, 0.25), badge=True),
    'phapy': dict(hair=(0.1, 0.08, 0.06), style='short', shirt=(0.96, 0.97, 0.98), coat=True, pants=(0.3, 0.32, 0.36), glasses=True),
    # --- Thiên Mệnh Đại Việt (1075–1077): giữ màu áo/mũ như bản 2D
    'khai': dict(hair=(0.05, 0.04, 0.04), style='short', shirt=(0.55, 0.36, 0.2), coat=True, pants=(0.18, 0.14, 0.1), watch=True),
    'ho': dict(hair=(0.05, 0.04, 0.04), style='short', shirt=(0.5, 0.33, 0.18), pants=(0.16, 0.13, 0.1), khan=(0.72, 0.12, 0.08),
               mustache=True),
    'ngocanh': dict(hair=(0.05, 0.04, 0.04), style='bun', shirt=(0.2, 0.32, 0.6), coat=True, pants=(0.12, 0.16, 0.3), lips=True),
    'ltk': dict(hair=(0.06, 0.05, 0.05), style='short', shirt=(0.15, 0.2, 0.45), coat=True, pants=(0.1, 0.1, 0.14), muquan=True,
                mustache=True, sash=(0.82, 0.62, 0.2)),
    'tuc': dict(hair=(0.06, 0.05, 0.05), style='short', shirt=(0.62, 0.12, 0.1), coat=True, pants=(0.2, 0.08, 0.06), muquan=True,
                sash=(0.85, 0.7, 0.3)),
    'canbo': dict(hair=(0.05, 0.04, 0.04), style='short', shirt=(0.45, 0.5, 0.3), pants=(0.2, 0.24, 0.16), cap=(0.38, 0.43, 0.25)),
}


class Rig:
    def __init__(self, name, parts):
        self.name = name
        self.__dict__.update(parts)


def make_char(name, who=None):
    L = LOOKS[who or name]
    root = empty((0, 0, 0)); root.name = name
    hips = empty((0, 0, 0.9), root)
    torso_h = 0.8
    box((0.72, 0.42, torso_h), (0, 0, 0.9 + torso_h / 2), L['shirt'], hips)
    if L.get('coat'):  # áo măng tô dài
        box((0.78, 0.46, 0.55), (0, 0, 0.78), L['shirt'], hips, bevel=0.02)
        box((0.04, 0.02, 1.1), (0, -0.235, 1.15), tuple(c * 0.8 for c in L['shirt']), hips, bevel=0)
    if L.get('apron'):
        box((0.64, 0.05, 0.95), (0, -0.23, 1.15), L['apron'], hips, bevel=0.01)
        box((0.66, 0.05, 0.05), (0, -0.215, 1.55), L['apron'], hips, bevel=0)
    if L.get('collar'):
        for sx in (-1, 1):
            box((0.16, 0.04, 0.1), (sx * 0.1, -0.21, 1.66), (1, 1, 1), hips, bevel=0.01, rot=(0, 0, sx * 0.3))
    if L.get('badge'):
        box((0.1, 0.03, 0.12), (0.18, -0.22, 1.5), (0.85, 0.7, 0.2), hips, bevel=0.01)
        box((0.74, 0.44, 0.08), (0, 0, 1.02), (0.12, 0.1, 0.08), hips, bevel=0.01)  # thắt lưng
    if L.get('scarf'):
        box((0.6, 0.48, 0.14), (0, 0, 1.72), L['scarf'], hips, bevel=0.04)
        box((0.14, 0.05, 0.5), (0.16, -0.25, 1.45), L['scarf'], hips, bevel=0.02)
    if L.get('sash'):  # đai lưng quan
        box((0.8, 0.48, 0.1), (0, 0, 1.05), L['sash'], hips, bevel=0.02)
    neck = empty((0, 0, 1.72), hips)
    head = empty((0, 0, 1.72), neck)
    box((0.56, 0.52, 0.56), (0, 0, 2.02), SKIN, head, bevel=0.09)
    hc = L['hair']; st = L.get('style')
    if st == 'spiky':
        box((0.6, 0.56, 0.16), (0, 0.02, 2.34), hc, head, bevel=0.04)
        for k, (x, y) in enumerate([(-0.18, 0), (0, -0.05), (0.18, 0), (-0.09, 0.15), (0.09, 0.15)]):
            box((0.14, 0.14, 0.18), (x, y, 2.45), hc, head, bevel=0.02, rot=(0.3 * (k % 2 - 0.5), 0.4 * (x / 0.18 if x else 0), 0.4))
    elif st == 'slick':
        box((0.6, 0.56, 0.18), (0, 0.03, 2.34), hc, head, bevel=0.06)
        box((0.36, 0.2, 0.08), (0.08, -0.2, 2.42), hc, head, bevel=0.03, rot=(0, -0.25, 0))
    else:
        box((0.6, 0.56, 0.18), (0, 0.03, 2.34), hc, head, bevel=0.06)
    box((0.6, 0.12, 0.42), (0, 0.27, 2.12), hc, head, bevel=0.03)  # tóc sau
    for sx in (-1, 1):
        box((0.06, 0.5, 0.22), (sx * 0.29, 0.06, 2.22), hc, head, bevel=0.02)  # tóc mai
    if st == 'bun':
        sphere(0.17, (0, 0.3, 2.38), hc, head)
    if L.get('cap'):
        box((0.64, 0.6, 0.2), (0, 0.02, 2.4), L['cap'], head, bevel=0.05)
        box((0.5, 0.22, 0.04), (0, -0.36, 2.32), L['cap'], head, bevel=0.01)
        box((0.66, 0.62, 0.05), (0, 0.02, 2.33), (0.7, 0.1, 0.08), head, bevel=0.01)
        box((0.08, 0.03, 0.1), (0, -0.3, 2.44), (0.9, 0.75, 0.2), head, bevel=0.01)
    if L.get('khan'):  # khăn quấn đầu (ông Hổ)
        box((0.64, 0.6, 0.16), (0, 0.02, 2.3), L['khan'], head, bevel=0.05)
        box((0.2, 0.12, 0.2), (0.18, 0.3, 2.3), L['khan'], head, bevel=0.04, rot=(0.3, 0, 0.4))
    if L.get('muquan'):  # mũ quan đen có cánh chuồn
        box((0.6, 0.56, 0.34), (0, 0.04, 2.48), (0.05, 0.05, 0.06), head, bevel=0.05)
        box((0.4, 0.3, 0.22), (0, 0.12, 2.72), (0.05, 0.05, 0.06), head, bevel=0.05)
        for sx in (-1, 1):
            box((0.42, 0.03, 0.1), (sx * 0.5, 0.2, 2.62), (0.05, 0.05, 0.06), head, bevel=0.01, rot=(0, sx * 0.1, 0))
    eyes = []
    for sx in (-1, 1):
        e = box((0.06, 0.03, 0.09), (sx * 0.12, -0.265, 2.05), BLK, head, bevel=0)
        eyes.append(e)
        box((0.13, 0.03, 0.03), (sx * 0.12, -0.265, 2.16 + (0.01 if L.get('age') else 0)), tuple(c * 0.85 for c in hc), head, bevel=0,
            rot=(0, sx * (0.12 if L.get('age') else -0.08), 0))
        if L.get('glasses'):
            torus(0.085, 0.013, (sx * 0.12, -0.285, 2.05), BLK, rot=(math.pi / 2, 0, 0), parent=head)
        box((0.07, 0.03, 0.04), (sx * 0.2, -0.265, 1.94), (0.95, 0.62, 0.55), head, bevel=0)  # má hồng
    if L.get('glasses'):
        box((0.07, 0.02, 0.015), (0, -0.29, 2.07), BLK, head, bevel=0)
    if L.get('mustache'):
        box((0.22, 0.04, 0.05), (0, -0.27, 1.92), hc, head, bevel=0.01)
    mouth = box((0.12, 0.03, 0.03), (0, -0.265, 1.87), (0.55, 0.15, 0.15) if L.get('lips') else (0.3, 0.1, 0.1), head, bevel=0)

    def arm(sx):
        sh = empty((sx * 0.47, 0, 1.6), hips)
        box((0.2, 0.22, 0.36), (sx * 0.47, 0, 1.44), L['shirt'], sh, bevel=0.03)
        el = empty((sx * 0.47, 0, 1.26), sh)
        box((0.19, 0.21, 0.3), (sx * 0.47, 0, 1.12), L['shirt'], el, bevel=0.03)
        box((0.17, 0.19, 0.14), (sx * 0.47, 0, 0.92), SKIN, el, bevel=0.04)
        if L.get('watch') and sx < 0:
            box((0.21, 0.23, 0.05), (sx * 0.47, 0, 1.0), (0.85, 0.68, 0.2), el, bevel=0.01)
        hand = empty((sx * 0.47, -0.05, 0.9), el)
        return sh, el, hand

    def leg(sx):
        hp = empty((sx * 0.18, 0, 0.9), hips)
        box((0.3, 0.3, 0.46), (sx * 0.18, 0, 0.67), L['pants'], hp, bevel=0.02)
        kn = empty((sx * 0.18, 0, 0.44), hp)
        box((0.29, 0.29, 0.36), (sx * 0.18, 0, 0.26), L['pants'], kn, bevel=0.02)
        box((0.3, 0.4, 0.1), (sx * 0.18, -0.05, 0.05), BLK, kn, bevel=0.02)
        return hp, kn
    shL, elL, handL = arm(-1)
    shR, elR, handR = arm(1)
    hpL, knL = leg(-1)
    hpR, knR = leg(1)
    phone = box((0.08, 0.03, 0.16), (0.47, -0.12, 0.88), (0.05, 0.05, 0.07), elR, bevel=0.01)
    phone.hide_render = True; phone.hide_viewport = True
    return Rig(name, dict(root=root, hips=hips, neck=neck, head=head, eyes=eyes, mouth=mouth, shL=shL, elL=elL, shR=shR, elR=elR,
                          hpL=hpL, knL=knL, hpR=hpR, knR=knR, handL=handL, handR=handR, phone=phone))
