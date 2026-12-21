"""Vật chứng trên bàn hồ sơ, xe cộ cho camera an ninh, ô cho Vân.
Mỗi vật dựng một lần, cất ở z=-60, beat nào cần thì đưa ra và cho chuyển động."""
import math
import random
import bpy
from .core import box, cyl, sphere, empty, img_plane, ease
from .sets import tex, font

INK = (30, 30, 30)
RED = (190, 36, 30)
HIDE = (0, 0, -60)

_IMG = {}


def set_img(plane, path):
    """đổi ảnh dán trên một mặt phẳng (cache ảnh theo đường dẫn)."""
    if path not in _IMG:
        _IMG[path] = bpy.data.images.load(path)
    for nd in plane.active_material.node_tree.nodes:
        if nd.type == 'TEX_IMAGE':
            nd.image = _IMG[path]


def own_mat(obj, rgb, name):
    m = bpy.data.materials.new(name)
    m.diffuse_color = tuple(rgb) + (1,)
    for o in [obj] + list(obj.children_recursive):
        if o.type == 'MESH':
            o.data.materials.clear(); o.data.materials.append(m)
    return m


# ------------------------------------------------------------ ảnh dán
def tex_pkn():
    def dr(im, d):
        d.rectangle([0, 0, 600, 800], fill=(240, 240, 234))
        d.text((300, 70), 'PHIẾU KIỂM NGHIỆM', font=font(46), fill=INK, anchor='mm')
        d.line([(40, 120), (560, 120)], fill=(120, 120, 120), width=3)
        d.text((50, 170), 'Mẫu: túi Sương Lam', font=font(34), fill=(50, 50, 50))
        d.text((50, 230), 'Nơi mua: Vân Phát, Q.3', font=font(34), fill=(50, 50, 50))
        d.text((50, 300), 'Ghi trên bao bì: 100% Arabica', font=font(28, 'Regular'), fill=(70, 70, 70))
        d.text((50, 390), 'Robusta:', font=font(46), fill=(50, 50, 50))
        d.text((420, 415), '38%', font=font(96), fill=RED, anchor='mm')
        for k in range(4):
            d.line([(50, 520 + k * 50), (540 - k * 60, 520 + k * 50)], fill=(180, 180, 176), width=5)
        d.ellipse([400, 600, 560, 760], outline=RED, width=7)
        d.text((480, 680), 'ĐÃ\nKIỂM', font=font(26), fill=RED, anchor='mm', align='center')
    return tex('ev_pkn', (600, 800), dr)


def tex_hd_half(side):
    rr = random.Random(7)
    zig = [(300 + rr.randint(-26, 26), y) for y in range(0, 801, 40)]

    def dr(im, d):
        d.rectangle([0, 0, 600, 800], fill=(236, 232, 218))
        d.text((300, 70), 'HỢP ĐỒNG', font=font(60), fill=INK, anchor='mm')
        d.text((300, 140), 'CHUYỂN NHƯỢNG ĐẤT', font=font(38), fill=(60, 60, 60), anchor='mm')
        for k in range(9):
            d.line([(50, 220 + k * 50), (550 - (k % 3) * 50, 220 + k * 50)], fill=(150, 150, 150), width=5)
        d.text((420, 700), 'Lâm Minh Khoa', font=font(30, 'Regular'), fill=(40, 40, 120), anchor='mm')
        d.line([(340, 730), (510, 715)], fill=(40, 40, 120), width=3)
        # mép xé: nửa trái giữ phần trái đường răng cưa, phần còn lại tô màu mặt bàn
        bgc = (40, 30, 24)
        if side == 0:
            d.polygon([(600, 0), (600, 800)] + list(reversed(zig)), fill=bgc)
        else:
            d.polygon([(0, 0), (0, 800)] + list(reversed(zig)), fill=bgc)
        d.line(zig, fill=(250, 250, 245), width=6)
    return tex('ev_hd%d' % side, (600, 800), dr)


def tex_taxi(hl):
    def dr(im, d):
        d.rectangle([0, 0, 360, 640], fill=(236, 240, 244))
        d.rectangle([0, 0, 360, 70], fill=(40, 160, 90))
        d.text((180, 35), 'CHUYẾN ĐI', font=font(32), fill=(255, 255, 255), anchor='mm')
        rows = [('Đặt xe', '21:14'), ('Đón', '21:21'), ('Trả khách', '21:40')]
        for k, (a, v) in enumerate(rows):
            y = 150 + k * 150
            if k == hl:
                d.rounded_rectangle([14, y - 56, 346, y + 66], 12, fill=(255, 236, 150), outline=RED, width=6)
            d.ellipse([28, y - 12, 52, y + 12], fill=(60, 170, 100) if k < 2 else RED)
            d.text((70, y - 30), a, font=font(28, 'Regular'), fill=(90, 90, 90))
            d.text((70, y + 2), v, font=font(52), fill=INK)
        d.text((180, 600), 'Khách: Trần Thu Vân', font=font(22, 'Regular'), fill=(90, 90, 90), anchor='mm')
    return tex('ev_taxi%d' % hl, (360, 640), dr)


def tex_call(txt):
    def dr(im, d):
        d.rectangle([0, 0, 360, 640], fill=(40, 52, 70))
        d.ellipse([90, 130, 270, 330], fill=(238, 212, 186))
        d.chord([86, 110, 274, 280], 180, 360, fill=(40, 30, 28))
        d.ellipse([140, 210, 160, 230], fill=(30, 30, 30)); d.ellipse([200, 210, 220, 230], fill=(30, 30, 30))
        d.arc([150, 250, 210, 290], 20, 160, fill=(120, 60, 60), width=4)
        d.rounded_rectangle([70, 340, 290, 560], 50, fill=(60, 90, 140))
        d.rectangle([0, 0, 360, 60], fill=(20, 26, 36))
        d.text((180, 30), 'Gọi video • Khoa', font=font(24), fill=(255, 255, 255), anchor='mm')
        d.rounded_rectangle([60, 470, 300, 530], 14, fill=(0, 0, 0))
        d.text((180, 500), txt, font=font(30 if len(txt) < 8 else 24), fill=(255, 255, 255), anchor='mm')
        d.ellipse([150, 560, 210, 620], fill=(220, 50, 40))
    return tex('ev_call_%s' % ''.join(ch for ch in txt if ch.isalnum()), (360, 640), dr)


def tex_timeline(boxed):
    def dr(im, d):
        d.rectangle([0, 0, 1100, 440], fill=(22, 24, 30))
        d.rounded_rectangle([60, 180, 1040, 260], 30, fill=(50, 54, 60))
        marks = [(0, '21:05'), (8 / 26, 'NỔ 21:13'), (11 / 26, 'XẢ 21:16'), (1.0, '21:31')]
        for k, (p, tt) in enumerate(marks):
            x = 60 + 980 * p
            d.line([(x, 150), (x, 290)], fill=(230, 230, 230), width=5)
            d.text((x, 110 if k % 2 else 340), tt, font=font(40), fill=(240, 220, 160), anchor='mm')
        if boxed:
            d.rounded_rectangle([40, 140, 60 + 980 * 8 / 26 + 14, 300], 14, outline=RED, width=9)
    return tex('ev_tl%d' % int(bool(boxed)), (1100, 440), dr)


def tex_label(name, txt, bg=(60, 64, 58), fg=(235, 225, 195), size=(300, 120), fs=46):
    return tex(name, size, lambda im, d: (d.rectangle([0, 0, size[0], size[1]], fill=bg),
                                          d.text((size[0] / 2, size[1] / 2), txt, font=font(fs), fill=fg, anchor='mm')))


def tex_phieu(rows, mark):
    def dr(im, d):
        d.rectangle([0, 0, 600, 800], fill=(240, 236, 224))
        d.text((300, 60), 'NHẬT KÝ RANG', font=font(52), fill=INK, anchor='mm')
        cols = [40, 150, 360, 480]
        heads = ['Giờ', 'Mẻ', 'Nổ 1', 'Xả']
        for x, h in zip(cols, heads):
            d.text((x, 130), h, font=font(30), fill=(90, 90, 90))
        for k in range(10):
            d.line([(30, 175 + k * 60), (570, 175 + k * 60)], fill=(170, 170, 170), width=2)
        for x in cols[1:]:
            d.line([(x - 12, 120), (x - 12, 775)], fill=(190, 190, 190), width=2)
        all_rows = [['14:00', 'Typica', '14:08', '14:11']] + [r for r in rows if r[0] != '14:00']
        for j, r in enumerate(all_rows):
            y = 190 + j * 60
            for x, v in zip(cols, r):
                if v:
                    d.text((x, y), v if len(v) < 12 else v[:11] + '…', font=font(28, 'Regular'), fill=(40, 40, 130))
            if mark and r[0] == '21:05':
                d.ellipse([340, y - 14, 470, y + 50], outline=RED, width=7)
                d.ellipse([462, y - 14, 590, y + 50], outline=RED, width=7)
    key = ''.join(''.join(r) for r in rows)
    return tex('ev_phieu_%d_%d' % (abs(hash(key)) % 10000, int(bool(mark))), (600, 800), dr)


# ------------------------------------------------------------ dựng
def build_desk_items(desk):
    """đồ trên bàn phòng hồ sơ. desk = (x, y, z mặt bàn)."""
    dx, dy, dz = desk
    E = {}
    E['pkn'] = img_plane(tex_pkn(), 1.2, 1.6, HIDE, rot=(0, 0, 0))
    E['hd0'] = img_plane(tex_hd_half(0), 1.2, 1.6, HIDE, rot=(0, 0, 0))
    E['hd1'] = img_plane(tex_hd_half(1), 1.2, 1.6, HIDE, rot=(0, 0, 0))
    ph = empty(HIDE)
    box((0.78, 1.42, 0.07), (0, 0, -60), (0.06, 0.06, 0.07), ph, bevel=0.03)
    E['phone_scr'] = img_plane(tex_taxi(1), 0.7, 1.25, (0, 0, -59.96), rot=(0, 0, 0), parent=ph)
    E['phone'] = ph
    E['tl'] = img_plane(tex_timeline(False), 2.75, 1.1, HIDE, rot=(math.pi / 2, 0, 0))
    bar = box((1, 0.06, 0.2), HIDE, (0.36, 0.56, 0.36), bevel=0)
    E['bar_mat'] = own_mat(bar, (0.36, 0.56, 0.36), 'tl_bar')
    E['bar'] = bar
    bags = []
    for k, (txt, col) in enumerate((('ARABICA', (0.45, 0.3, 0.16)), ('ROBUSTA', (0.28, 0.2, 0.13)))):
        g = empty(HIDE)
        cyl(0.46, 0.94, (0, 0, -60 + 0.47), (0.6, 0.47, 0.3), parent=g, verts=12)
        sphere(0.33, (0, 0, -60 + 1.0), (0.6, 0.47, 0.3), parent=g, scale=(1, 1, 0.5))
        img_plane(tex_label('ev_bag%d' % k, txt), 0.75, 0.3, (0, -0.47, -60 + 0.55), rot=(math.pi / 2, 0, 0), parent=g)
        for j in range(10):  # hạt rơi trước túi
            sphere(0.06, ((j % 5) * 0.14 - 0.28, -0.75 - (j // 5) * 0.14, -60 + 0.05), col, parent=g, scale=(1, 0.7, 0.5))
        bags.append(g)
    E['bags'] = bags
    return E


def build_vehicles():
    V = {}
    m = empty(HIDE)  # xe máy (dọc theo trục y)
    for yy in (-0.75, 0.75):
        cyl(0.34, 0.12, (0, yy, -60 + 0.34), (0.05, 0.05, 0.05), rot=(0, math.pi / 2, 0), parent=m)
    box((0.3, 1.3, 0.35), (0, 0, -60 + 0.7), (0.55, 0.1, 0.1), m, bevel=0.06)
    box((0.32, 0.9, 0.12), (0, 0.15, -60 + 0.95), (0.08, 0.08, 0.08), m, bevel=0.04)
    cyl(0.03, 0.8, (0, -0.75, -60 + 1.25), (0.6, 0.6, 0.62), rot=(0, math.pi / 2, 0), parent=m)
    sphere(0.1, (0, -0.95, -60 + 0.95), (1.0, 0.95, 0.7), parent=m)
    V['moto'] = m
    c = empty(HIDE)  # xe taxi
    box((1.9, 4.2, 0.8), (0, 0, -60 + 0.75), (0.92, 0.92, 0.9), c, bevel=0.15)
    box((1.7, 2.2, 0.7), (0, 0.2, -60 + 1.45), (0.2, 0.26, 0.32), c, bevel=0.12)
    box((0.7, 0.3, 0.2), (0, 0.2, -60 + 1.9), (0.95, 0.75, 0.1), c, bevel=0.04)
    for sx in (-1, 1):
        for sy in (-1.3, 1.3):
            cyl(0.38, 0.3, (sx * 0.95, sy, -60 + 0.38), (0.05, 0.05, 0.05), rot=(0, math.pi / 2, 0), parent=c)
        sphere(0.13, (sx * 0.6, -2.1, -60 + 0.85), (1.0, 0.95, 0.75), parent=c)
    V['taxi'] = c
    u = empty(HIDE)  # ô đen
    sphere(0.95, (0, 0, -60), (0.08, 0.08, 0.1), parent=u, scale=(1, 1, 0.38))
    cyl(0.025, 1.4, (0, 0, -60 - 0.65), (0.2, 0.2, 0.2), parent=u)
    V['umb'] = u
    return V
