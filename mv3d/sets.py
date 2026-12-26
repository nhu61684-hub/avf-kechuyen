"""Bối cảnh 3D. Mỗi bối cảnh dựng tại một gốc riêng (cách nhau 200 đơn vị) trong cùng một cảnh Blender.
Đơn vị: nhân vật cao ~2,5. Trục: x ngang, y sâu (máy quay nhìn về +y), z cao.
Mỗi hàm trả dict: o (gốc), bg (màu nền), night, cam (vị trí mặc định), look (điểm nhìn), anchors (điểm dùng cho cận cảnh)."""
import math
import random
import os
from PIL import Image, ImageDraw, ImageFont
from .core import box, cyl, sphere, torus, empty, img_plane, mat

TEX = os.environ.get('TEX_DIR', '/tmp/mv3d_tex')
os.makedirs(TEX, exist_ok=True)
FONT = os.environ.get('FONT_DIR', '/home/user/nhu61684-hub/avf-kechuyen/cck/editor/fonts')


def font(sz, w='Bold'):
    for n in (f'BeVietnamPro-{w}.ttf', f'Inter-{w}.ttf', 'BeVietnamPro-Bold.ttf'):
        p = os.path.join(FONT, n)
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def tex(name, size, draw):
    p = os.path.join(TEX, name + '.png')
    im = Image.new('RGB', size, (240, 236, 226))
    draw(im, ImageDraw.Draw(im))
    im.save(p)
    return p


WOOD = (0.38, 0.23, 0.12); WOOD2 = (0.3, 0.18, 0.1); WOODL = (0.52, 0.36, 0.2)
IRON = (0.1, 0.1, 0.11); RED = (0.66, 0.1, 0.07); BRASS = (0.78, 0.6, 0.25); BURLAP = (0.6, 0.47, 0.3)


def planks_wall(o, x0, x1, y, h, cols=(WOOD, WOOD2), w=0.5, axis='x'):
    n = int((x1 - x0) / w)
    for k in range(n):
        c = cols[k % 2]
        if axis == 'x':
            box((w * 0.97, 0.12, h), (o[0] + x0 + w * (k + 0.5), o[1] + y, h / 2), c, bevel=0.01)
        else:
            box((0.12, w * 0.97, h), (o[0] + y, o[1] + x0 + w * (k + 0.5), h / 2), c, bevel=0.01)


def floor(o, w, d, col, y0=-6):
    box((w, d, 0.2), (o[0], o[1] + y0 + d / 2, -0.1), col, bevel=0)


def lamp(o, x, y, z, shade=(1.0, 0.8, 0.45)):
    cyl(0.012, 6 - z, (o[0] + x, o[1] + y, (6 + z) / 2), IRON)
    cyl(0.32, 0.22, (o[0] + x, o[1] + y, z), shade)
    cyl(0.12, 0.1, (o[0] + x, o[1] + y, z - 0.13), (1, 0.95, 0.8))


def window(o, x, y, z, w, h, glass, axis='x'):
    if axis == 'x':
        box((w, 0.08, h), (o[0] + x, o[1] + y - 0.05, z), glass, bevel=0)
        box((w + 0.2, 0.16, 0.12), (o[0] + x, o[1] + y - 0.09, z - h / 2), WOOD2)
        box((w + 0.2, 0.16, 0.12), (o[0] + x, o[1] + y - 0.09, z + h / 2), WOOD2)
        box((0.1, 0.16, h), (o[0] + x, o[1] + y - 0.09, z), WOOD2)
        box((w, 0.16, 0.08), (o[0] + x, o[1] + y - 0.09, z), WOOD2)


def bag(o, x, y, s=1.0):
    b = cyl(0.42 * s, 0.85 * s, (o[0] + x, o[1] + y, 0.42 * s), BURLAP, verts=12)
    sphere(0.3 * s, (o[0] + x, o[1] + y, 0.9 * s), BURLAP, scale=(1, 1, 0.5))
    return b


# ---------------------------------------------------------------- XƯỞNG RANG
def xuong_rang(o, day=False, panel_txt=('QUÁ NHIỆT', 'TỰ NGẮT 21:31')):
    floor(o, 18, 14, (0.33, 0.22, 0.14))
    planks_wall(o, -9, 9, 5.0, 5.2)
    planks_wall(o, -6, 5, -7.0, 5.2, axis='y')
    planks_wall(o, -6, 5, 7.0, 5.2, axis='y')
    box((18, 10, 0.2), (o[0], o[1], 5.3), WOOD2, bevel=0)  # trần
    for k in range(4):
        box((0.3, 10, 0.3), (o[0] - 6 + k * 4, o[1], 5.1), (0.22, 0.13, 0.07), bevel=0.02)  # xà
    glass = (0.95, 0.9, 0.7) if day else (0.12, 0.18, 0.32)
    window(o, 3.6, 4.95, 2.7, 2.6, 1.8, glass)
    # máy rang: thân đỏ nằm ngang, phễu, ống khói, bảng điều khiển
    mx, my = o[0] - 3.2, o[1] + 2.6
    box((2.0, 1.8, 1.0), (mx, my, 0.5), IRON)
    cyl(0.95, 1.4, (mx, my - 0.05, 1.75), RED, rot=(math.pi / 2, 0, 0), verts=32)
    cyl(0.98, 0.1, (mx, my - 0.78, 1.75), IRON, rot=(math.pi / 2, 0, 0), verts=32)
    cyl(0.55, 0.06, (mx, my - 0.84, 1.75), (0.22, 0.14, 0.08), rot=(math.pi / 2, 0, 0), verts=32)  # cửa kính trống (hạt)
    drum_glass = cyl(0.5, 0.03, (mx, my - 0.88, 1.75), (0.32, 0.2, 0.1), rot=(math.pi / 2, 0, 0), verts=32)
    cyl(0.12, 0.3, (mx + 0.8, my - 0.8, 1.2), IRON, rot=(math.pi / 2, 0, 0))  # cửa xả
    bpy_hopper = cyl(0.45, 0.7, (mx, my + 0.1, 3.0), IRON, verts=4, rot=(0, 0, math.pi / 4))
    cyl(0.18, 0.4, (mx, my + 0.1, 2.6), IRON)
    cyl(0.2, 3.0, (mx, my + 1.2, 3.9), IRON)
    p = tex('panel', (512, 300), lambda im, d: (d.rectangle([0, 0, 512, 300], fill=(18, 14, 14)),
                                                d.rectangle([24, 24, 488, 150], fill=(40, 6, 6), outline=(200, 40, 30), width=6),
                                                d.text((256, 70), panel_txt[0], font=font(64), fill=(255, 70, 50), anchor='mm'),
                                                d.text((256, 125), panel_txt[1], font=font(34), fill=(255, 120, 90), anchor='mm'),
                                                [d.ellipse([60 + k * 110, 190, 130 + k * 110, 260], fill=(70, 70, 74), outline=(150, 150, 150), width=4) for k in range(4)]))
    panel = img_plane(p, 1.1, 0.64, (mx + 1.35, my - 0.92, 1.45), rot=(math.radians(90), 0, 0))
    box((1.2, 0.1, 0.74), (mx + 1.35, my - 0.86, 1.45), IRON, bevel=0.01)
    alarm = sphere(0.1, (mx + 1.35, my - 0.95, 1.95), (1.0, 0.15, 0.1))
    # bậc gỗ cạnh máy
    box((1.6, 0.8, 0.3), (mx + 0.2, my - 1.6, 0.15), WOODL)
    # khay làm nguội + cánh khuấy quay
    tx, ty = o[0] - 0.6, o[1] + 2.2
    cyl(0.25, 0.9, (tx, ty, 0.45), IRON)
    cyl(1.1, 0.25, (tx, ty, 1.0), IRON, verts=32)
    beans = cyl(1.0, 0.12, (tx, ty, 1.12), (0.52, 0.3, 0.12), verts=32)
    for k in range(26):  # hạt cà phê nổi trên mặt khay
        a = k * 2.4; r = 0.15 + 0.75 * ((k * 37) % 26) / 26
        sphere(0.07, (tx + r * math.cos(a), ty + r * math.sin(a), 1.19), (0.4, 0.22, 0.08), parent=beans, scale=(1, 0.7, 0.5))
    stir = empty((tx, ty, 1.2))
    box((1.9, 0.08, 0.06), (tx, ty, 1.2), (0.6, 0.6, 0.62), stir, bevel=0)
    box((0.08, 1.9, 0.06), (tx, ty, 1.2), (0.6, 0.6, 0.62), stir, bevel=0)
    cyl(0.08, 0.6, (tx, ty, 1.45), IRON)
    # giá quả cân trên tường
    gx, gy = o[0] - 6.2, o[1] + 4.8
    box((2.6, 0.12, 0.2), (gx, gy, 3.0), WOOD2)
    weights = []
    for k, r in enumerate((0.11, 0.14, 0.18, 0.24)):
        cx = gx - 0.9 + k * 0.6
        box((0.04, 0.1, 0.2), (cx, gy - 0.1, 2.85), IRON, bevel=0)
        w = cyl(r, r * 1.2, (cx, gy - 0.12, 2.7 - r * 0.6), BRASS)
        weights.append(w)
    # bao cà phê, kệ hũ
    for k, (x, y, s) in enumerate([(5.4, 3.2, 1), (6.3, 3.0, 1), (5.8, 2.2, 0.95), (5.9, 3.0, 0.9)]):
        bag(o, x, y, s)
    box((3, 0.6, 0.1), (o[0] + 5.6, o[1] + 4.6, 2.2), WOOD2)
    box((3, 0.6, 0.1), (o[0] + 5.6, o[1] + 4.6, 3.1), WOOD2)
    for k in range(6):
        cyl(0.16, 0.42, (o[0] + 4.4 + k * 0.48, o[1] + 4.6, 2.48), (0.5, 0.35, 0.2) if k % 2 else (0.3, 0.42, 0.45))
    # bàn ghi phiếu
    box((2.0, 1.0, 0.1), (o[0] + 1.6, o[1] + 3.6, 1.2), WOODL)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.1, 0.1, 1.2), (o[0] + 1.6 + sx * 0.9, o[1] + 3.6 + sy * 0.4, 0.6), WOOD2)
    pp = tex('phieu', (420, 560), lambda im, d: (d.text((210, 50), 'NHẬT KÝ RANG', font=font(40), fill=(30, 30, 30), anchor='mm'),
                                                [d.line([(30, 100 + k * 50), (390, 100 + k * 50)], fill=(160, 160, 160), width=2) for k in range(9)],
                                                d.text((40, 130), '14:00  Typica  14:08  14:11', font=font(28, 'Regular'), fill=(40, 40, 120))))
    phieu = img_plane(pp, 0.6, 0.8, (o[0] + 1.4, o[1] + 3.5, 1.27), rot=(0, 0, 0.15))
    lamp(o, 0.3, 1.0, 3.9)
    lamp(o, -3.2, 0.6, 4.1)
    return dict(o=o, bg=(0.85, 0.88, 0.95) if day else (0.03, 0.035, 0.06), night=not day, cam=(o[0] + 1.0, o[1] - 10.5, 3.0),
                look=(o[0] - 0.6, o[1] + 1.5, 1.6), panel=panel, alarm=alarm, stir=stir, drum=(mx, my - 0.9, 1.75), tray=(tx, ty, 1.1),
                rack=(gx, gy - 0.1, 2.75), step=(mx + 0.2, my - 1.6, 0.3), desk=(o[0] + 1.4, o[1] + 3.5, 1.27), weights=weights,
                panel_pos=(mx + 1.35, my - 0.92, 1.45), beans=beans, phieu=phieu)


# ---------------------------------------------------------------- PHÒNG ĂN
def phong_an(o):
    floor(o, 18, 14, (0.36, 0.24, 0.15))
    planks_wall(o, -9, 9, 5.0, 5.2, cols=((0.42, 0.3, 0.2), (0.38, 0.27, 0.18)), w=0.8)
    for x in (-5.0, 0.0, 5.0):
        window(o, x, 4.95, 2.9, 2.0, 2.2, (0.1, 0.15, 0.28))
    # bàn dài + khăn trải + bát đĩa
    box((7.6, 2.2, 0.15), (o[0], o[1] + 0.9, 1.25), (0.42, 0.26, 0.14))
    box((7.7, 2.3, 0.04), (o[0], o[1] + 0.9, 1.34), (0.9, 0.88, 0.82), bevel=0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.16, 0.16, 1.25), (o[0] + sx * 3.5, o[1] + 0.9 + sy * 0.9, 0.62), (0.3, 0.18, 0.1))
    for k in range(5):
        x = o[0] - 3.0 + k * 1.5
        cyl(0.3, 0.04, (x, o[1] + 0.5, 1.38), (0.96, 0.96, 0.96))
        cyl(0.17, 0.16, (x + 0.4, o[1] + 0.6, 1.44), (0.9, 0.92, 0.95))
        box((0.04, 0.5, 0.03), (x - 0.42, o[1] + 0.5, 1.39), (0.3, 0.2, 0.12), bevel=0)  # đũa
    cyl(0.5, 0.06, (o[0], o[1] + 1.2, 1.39), (0.85, 0.85, 0.86))  # đĩa lớn giữa
    # ghế phía sau bàn
    for k in range(5):
        x = o[0] - 3.0 + k * 1.5
        box((0.8, 0.8, 0.1), (x, o[1] + 2.4, 0.9), (0.3, 0.18, 0.1))
        box((0.8, 0.1, 1.4), (x, o[1] + 2.8, 1.6), (0.3, 0.18, 0.1))
    # tủ, đồng hồ, tranh
    box((2.4, 0.8, 3.2), (o[0] + 7.6, o[1] + 4.4, 1.6), (0.28, 0.16, 0.09))
    for k in range(3):
        box((2.2, 0.05, 0.9), (o[0] + 7.6, o[1] + 3.98, 0.7 + k * 1.0), (0.36, 0.22, 0.12), bevel=0.01)
    cyl(0.4, 0.08, (o[0] - 7.4, o[1] + 4.9, 3.6), (0.95, 0.93, 0.85), rot=(math.pi / 2, 0, 0))
    box((2.2, 0.06, 1.4), (o[0] - 7.2, o[1] + 4.92, 2.2), (0.25, 0.4, 0.3), bevel=0.01)
    lamp(o, 0, 0.9, 3.8)
    lamp(o, -2.5, 0.9, 3.9)
    lamp(o, 2.5, 0.9, 3.9)
    return dict(o=o, bg=(0.03, 0.035, 0.06), night=True, cam=(o[0], o[1] - 10.0, 3.2), look=(o[0], o[1] + 1.4, 1.8),
                table=(o[0], o[1] + 0.9, 1.36), seat_y=o[1] + 2.4)


# ---------------------------------------------------------------- ĐỒI CẦU ĐẤT (ngoài trời)
def doi_cau_dat(o):
    rnd = random.Random(3)
    box((120, 120, 0.2), (o[0], o[1] + 40, -0.1), (0.16, 0.26, 0.14), bevel=0)
    for k in range(9):
        sphere(14 + rnd.random() * 10, (o[0] - 60 + k * 15, o[1] + 45 + rnd.random() * 20, -9), (0.13 + 0.03 * (k % 2), 0.24, 0.14),
               scale=(1.3, 1, 0.6))
    for row in range(9):
        for k in range(26):
            x = o[0] - 26 + k * 2.0 + (row % 2)
            y = o[1] + 2 + row * 2.6
            sphere(0.55, (x, y, 0.4), (0.08, 0.2 + 0.03 * (k % 3), 0.09), scale=(1, 1, 0.9))
    def house(x, y, w, d, h, wall, roof, lit=True):
        box((w, d, h), (o[0] + x, o[1] + y, h / 2), wall)
        box((w + 0.6, d * 0.62, 0.3), (o[0] + x, o[1] + y - d * 0.27, h + 0.55), roof, rot=(0.5, 0, 0))
        box((w + 0.6, d * 0.62, 0.3), (o[0] + x, o[1] + y + d * 0.27, h + 0.55), roof, rot=(-0.5, 0, 0))
        for k in range(int(w // 2)):
            box((0.8, 0.05, 0.8), (o[0] + x - w / 2 + 1.2 + k * 2, o[1] + y - d / 2 - 0.03, h * 0.55),
                (1.0, 0.82, 0.45) if lit else (0.1, 0.12, 0.18), bevel=0)
    house(-6, 22, 8, 5, 3.6, (0.8, 0.76, 0.66), (0.45, 0.18, 0.12))   # nhà chính
    house(5, 26, 10, 3.5, 2.8, (0.75, 0.72, 0.64), (0.35, 0.2, 0.14))  # dãy phòng khách
    house(9, 16, 5, 4, 3.2, (0.42, 0.27, 0.15), (0.2, 0.2, 0.22))    # xưởng rang
    cyl(0.25, 3, (o[0] + 10, o[1] + 17, 4.5), IRON)
    for k in range(14):  # thông Đà Lạt
        x = o[0] - 30 + k * 4.6 + rnd.random() * 2
        y = o[1] + 34 + rnd.random() * 8
        cyl(0.18, 3, (x, y, 1.5), (0.25, 0.16, 0.1))
        for j in range(3):
            bpy_c = cyl(1.6 - j * 0.4, 2.0, (x, y, 3.2 + j * 1.3), (0.07, 0.17, 0.12), verts=8)
            bpy_c.scale = (1, 1, 1)
    return dict(o=o, bg=(0.07, 0.09, 0.15), night=True, cam=(o[0] - 4, o[1] - 14, 6.5), look=(o[0] + 2, o[1] + 20, 2.0))


# ---------------------------------------------------------------- CỔNG TRẠI (đêm, đường đất, cột đèn)
def cong_trai(o):
    rnd = random.Random(5)
    box((60, 60, 0.2), (o[0], o[1] + 20, -0.1), (0.12, 0.2, 0.12), bevel=0)
    box((4, 60, 0.04), (o[0], o[1] + 20, 0.02), (0.36, 0.28, 0.2), bevel=0)  # đường đất
    for sx in (-1, 1):
        box((0.5, 0.5, 3.6), (o[0] + sx * 2.6, o[1] + 6, 1.8), (0.55, 0.52, 0.48))
    box((6.0, 0.4, 0.5), (o[0], o[1] + 6, 3.7), (0.3, 0.18, 0.1))
    g = tex('bien', (600, 120), lambda im, d: (d.rectangle([0, 0, 600, 120], fill=(60, 36, 20)),
                                                d.text((300, 60), 'SƯƠNG LAM', font=font(64), fill=(240, 220, 170), anchor='mm')))
    img_plane(g, 3.0, 0.6, (o[0], o[1] + 5.78, 3.7))
    for k in range(10):  # hàng rào
        for sx in (-1, 1):
            box((0.12, 0.12, 1.2), (o[0] + sx * (3.4 + k * 1.2), o[1] + 6, 0.6), WOOD2)
        box((12, 0.08, 0.1), (o[0] + 9.4, o[1] + 6, 0.9), WOOD2, bevel=0)
        box((12, 0.08, 0.1), (o[0] - 9.4, o[1] + 6, 0.9), WOOD2, bevel=0)
    cyl(0.08, 4.2, (o[0] + 3.6, o[1] + 3, 2.1), IRON)
    sphere(0.3, (o[0] + 3.6, o[1] + 3, 4.3), (1.0, 0.85, 0.5))
    for k in range(10):
        x = o[0] + (-1) ** k * (6 + rnd.random() * 12)
        y = o[1] + 10 + k * 3
        cyl(0.16, 3, (x, y, 1.5), (0.22, 0.14, 0.09))
        for j in range(3):
            cyl(1.4 - j * 0.35, 1.8, (x, y, 3.0 + j * 1.2), (0.06, 0.15, 0.1), verts=8)
    return dict(o=o, bg=(0.04, 0.05, 0.09), night=True, cam=(o[0] + 3, o[1] - 9, 3.0), look=(o[0], o[1] + 4, 1.4))


# ---------------------------------------------------------------- PHÒNG KHOA (nhà chính)
def phong_khach2(o):
    floor(o, 16, 12, (0.4, 0.28, 0.18))
    box((16, 0.2, 5), (o[0], o[1] + 5, 2.5), (0.62, 0.56, 0.48), bevel=0)
    box((0.2, 12, 5), (o[0] - 8, o[1], 2.5), (0.58, 0.52, 0.45), bevel=0)
    window(o, 2.5, 4.9, 2.8, 2.4, 2.0, (0.1, 0.14, 0.26))
    box((3.2, 2.2, 0.6), (o[0] - 5, o[1] + 3.6, 0.3), (0.3, 0.2, 0.14))  # giường
    box((3.2, 2.2, 0.25), (o[0] - 5, o[1] + 3.6, 0.72), (0.85, 0.85, 0.9))
    box((0.9, 0.6, 0.2), (o[0] - 5.9, o[1] + 4.2, 0.92), (0.95, 0.95, 0.95))
    box((2.2, 1.0, 0.1), (o[0] + 5, o[1] + 4, 1.3), WOODL)  # bàn
    for sx in (-1, 1):
        box((0.1, 0.9, 1.3), (o[0] + 5 + sx * 1.0, o[1] + 4, 0.65), WOOD2)
    box((0.9, 0.6, 0.06), (o[0] + 5.2, o[1] + 4, 1.38), (0.15, 0.15, 0.17))  # laptop
    box((0.9, 0.05, 0.55), (o[0] + 5.2, o[1] + 4.3, 1.65), (0.15, 0.15, 0.17), rot=(-0.2, 0, 0))
    box((1.6, 0.25, 2.2), (o[0] - 2.5, o[1] + 4.8, 1.1), (0.45, 0.4, 0.32))  # vali/tủ
    lamp(o, 0, 0.5, 3.8)
    return dict(o=o, bg=(0.03, 0.035, 0.06), night=True, cam=(o[0] + 1, o[1] - 9.5, 3.0), look=(o[0], o[1] + 1.5, 1.6))


# ---------------------------------------------------------------- DÃY PHÒNG KHÁCH (ngoài, ô cửa Vân)
def hien(o, day=False):
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.25, 0.38, 0.2) if day else (0.12, 0.18, 0.12), bevel=0)
    box((16, 3, 3.2), (o[0], o[1] + 4, 1.6), (0.72, 0.68, 0.6))
    box((17, 4.5, 0.25), (o[0], o[1] + 3.2, 3.4), (0.32, 0.2, 0.14))
    box((16, 1.6, 0.25), (o[0], o[1] + 1.6, 0.12), (0.5, 0.45, 0.4))
    wins = []
    for k in range(4):
        x = o[0] - 6 + k * 4
        box((1.4, 0.1, 1.6), (x, o[1] + 2.48, 1.8), (0.25, 0.18, 0.12), bevel=0)
        w = box((1.2, 0.1, 1.4), (x, o[1] + 2.44, 1.8), (0.1, 0.12, 0.18), bevel=0)
        wins.append(w)
        box((0.9, 0.1, 2.2), (x + 1.4, o[1] + 2.46, 1.1), (0.35, 0.22, 0.14), bevel=0)  # cửa
    for k in range(5):
        cyl(0.1, 3.2, (o[0] - 8 + k * 4, o[1] + 1.2, 1.6), WOOD2)
    if day:  # bàn trà + ghế ngoài hiên, nắng sớm
        box((2.0, 1.0, 0.08), (o[0] + 0.2, o[1] + 1.4, 1.1), WOODL)
        for sx in (-1, 1):
            box((0.08, 0.8, 1.1), (o[0] + 0.2 + sx * 0.9, o[1] + 1.4, 0.55), WOOD2)
        box((1.2, 0.6, 0.08), (o[0] - 2.4, o[1] + 1.8, 0.8), WOOD2)
        box((1.2, 0.08, 0.8), (o[0] - 2.4, o[1] + 2.1, 1.2), WOOD2)
        for k in range(8):
            sphere(0.5, (o[0] - 12 + k * 3.4, o[1] + 6.5, 0.4), (0.2, 0.4, 0.18))
    return dict(o=o, bg=(0.75, 0.85, 0.95) if day else (0.04, 0.05, 0.09), night=not day, cam=(o[0], o[1] - 8, 2.6),
                look=(o[0], o[1] + 2.4, 1.8), wins=wins, table=(o[0] + 0.2, o[1] + 1.4, 1.15))


# ---------------------------------------------------------------- PHÒNG HỒ SƠ (bảng nghi phạm, hồ sơ)
def phong_ho_so(o):
    floor(o, 14, 10, (0.2, 0.18, 0.17))
    box((14, 0.2, 5), (o[0], o[1] + 4, 2.5), (0.2, 0.22, 0.26), bevel=0)
    box((6.4, 0.1, 3.6), (o[0], o[1] + 3.88, 2.6), (0.55, 0.4, 0.26), bevel=0.02)  # bảng bần
    box((6.6, 0.12, 3.8), (o[0], o[1] + 3.92, 2.6), (0.25, 0.16, 0.1), bevel=0)
    box((5, 2.2, 0.12), (o[0], o[1] - 0.5, 1.3), (0.3, 0.2, 0.13))  # bàn
    for sx in (-1, 1):
        box((0.12, 2.0, 1.3), (o[0] + sx * 2.3, o[1] - 0.5, 0.65), (0.2, 0.13, 0.08))
    cyl(0.25, 0.04, (o[0] + 1.8, o[1] - 0.2, 1.38), IRON)
    cyl(0.03, 0.8, (o[0] + 1.8, o[1] - 0.2, 1.78), IRON)
    cyl(0.25, 0.3, (o[0] + 1.6, o[1] - 0.35, 2.15), (0.2, 0.35, 0.25), rot=(0.6, 0, 0))
    return dict(o=o, bg=(0.02, 0.02, 0.03), night=True, cam=(o[0], o[1] - 8, 2.8), look=(o[0], o[1] + 3.8, 2.6),
                board=(o[0], o[1] + 3.8, 2.6), desk=(o[0], o[1] - 0.5, 1.37))


# ---------------------------------------------------------------- VĂN PHÒNG ÔNG HƯNG (bàn làm việc, sọt rác, kệ sách)
def van_phong(o):
    floor(o, 16, 12, (0.32, 0.22, 0.15))
    planks_wall(o, -8, 8, 4.5, 5.0, cols=((0.4, 0.28, 0.18), (0.36, 0.25, 0.16)), w=0.8)
    window(o, -3.5, 4.45, 2.8, 2.2, 1.8, (0.1, 0.14, 0.26))
    box((3.6, 1.6, 0.12), (o[0], o[1] + 1.8, 1.3), (0.3, 0.18, 0.1))
    for sx in (-1, 1):
        box((0.9, 1.5, 1.3), (o[0] + sx * 1.3, o[1] + 1.8, 0.65), (0.26, 0.15, 0.08))
    cyl(0.25, 0.04, (o[0] + 1.3, o[1] + 2.2, 1.38), IRON)
    cyl(0.03, 0.8, (o[0] + 1.3, o[1] + 2.2, 1.78), IRON)
    cyl(0.25, 0.3, (o[0] + 1.15, o[1] + 2.0, 2.15), (0.2, 0.35, 0.25), rot=(0.6, 0, 0))
    for k in range(4):
        box((0.5, 0.7, 0.04), (o[0] - 1.2 + k * 0.25, o[1] + 2.0, 1.38 + k * 0.03), (0.93, 0.92, 0.86), bevel=0, rot=(0, 0, 0.1 * k))
    cyl(0.3, 0.7, (o[0] + 2.6, o[1] + 1.0, 0.35), (0.25, 0.25, 0.27), verts=12)  # sọt rác
    box((3.0, 0.6, 3.6), (o[0] + 5, o[1] + 4.1, 1.8), (0.28, 0.16, 0.09))
    for j in range(4):
        box((2.8, 0.5, 0.06), (o[0] + 5, o[1] + 4.0, 0.6 + j * 0.9), (0.22, 0.13, 0.07), bevel=0)
        for k in range(9):
            box((0.18, 0.4, 0.6 + 0.1 * (k % 3)), (o[0] + 3.85 + k * 0.28, o[1] + 4.0, 0.95 + j * 0.9),
                ((0.5, 0.2, 0.15), (0.2, 0.3, 0.45), (0.6, 0.55, 0.3))[k % 3], bevel=0.01)
    box((1.2, 1.2, 1.0), (o[0] - 0.2, o[1] + 3.2, 0.5), (0.2, 0.12, 0.08))  # ghế
    lamp(o, 0, 1.5, 3.8)
    return dict(o=o, bg=(0.03, 0.035, 0.06), night=True, cam=(o[0], o[1] - 8, 2.8), look=(o[0], o[1] + 1.8, 1.6),
                desk=(o[0], o[1] + 1.5, 1.37), bin=(o[0] + 2.6, o[1] + 1.0, 0.7))


# ---------------------------------------------------------------- GIAN BẾP
def bep(o):
    floor(o, 16, 12, (0.55, 0.52, 0.48))
    box((16, 0.2, 5), (o[0], o[1] + 4.5, 2.5), (0.78, 0.74, 0.66), bevel=0)
    for k in range(16):
        box((0.48, 0.05, 0.48), (o[0] - 7.75 + k * 0.5, o[1] + 4.38, 1.9), (0.85, 0.88, 0.86) if k % 2 else (0.7, 0.78, 0.8), bevel=0)
    box((10, 1.2, 1.3), (o[0], o[1] + 3.8, 0.65), (0.35, 0.25, 0.17))
    box((10.2, 1.3, 0.1), (o[0], o[1] + 3.8, 1.33), (0.75, 0.75, 0.72))
    box((1.6, 1.0, 0.1), (o[0] - 2, o[1] + 3.8, 1.4), (0.15, 0.15, 0.16))
    for k in range(2):
        cyl(0.3, 0.4, (o[0] - 2.4 + k * 0.8, o[1] + 3.8, 1.65), (0.5, 0.5, 0.54))
    box((1.4, 0.9, 0.3), (o[0] + 2.5, o[1] + 3.8, 1.25), (0.8, 0.82, 0.85))  # chậu rửa
    for k in range(6):
        box((0.06, 0.06, 0.5), (o[0] - 4 + k * 0.4, o[1] + 4.3, 3.0), IRON, bevel=0)
    box((3.0, 1.6, 0.12), (o[0] + 0.5, o[1] + 0.8, 1.25), WOODL)  # bàn bếp
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.12, 0.12, 1.25), (o[0] + 0.5 + sx * 1.35, o[1] + 0.8 + sy * 0.65, 0.62), WOOD2)
    lamp(o, 0.5, 0.8, 3.8, shade=(0.95, 0.95, 0.9))
    return dict(o=o, bg=(0.03, 0.035, 0.06), night=True, cam=(o[0], o[1] - 8, 2.8), look=(o[0], o[1] + 1.5, 1.6))


# ---------------------------------------------------------------- KHO HÀNG (đóng gói)
def kho_hang(o):
    floor(o, 18, 14, (0.42, 0.42, 0.4))
    box((18, 0.2, 5.5), (o[0], o[1] + 5, 2.75), (0.5, 0.52, 0.5), bevel=0)
    for r in range(3):
        x = o[0] - 6 + r * 6
        for j in range(3):
            box((4, 1.2, 0.1), (x, o[1] + 4.0, 0.5 + j * 1.4), (0.35, 0.3, 0.25))
            for k in range(5):
                bag(o, x - o[0] - 1.6 + k * 0.8, 4.0, 0.55) if j == 0 else box((0.7, 0.7, 0.9), (x - 1.6 + k * 0.8, o[1] + 4.0, 1.0 + j * 1.4), (0.62, 0.48, 0.32))
        for sx in (-1, 1):
            box((0.1, 1.2, 4.2), (x + sx * 2, o[1] + 4.0, 2.1), IRON)
    box((5.0, 1.8, 0.12), (o[0], o[1] + 1.2, 1.2), (0.55, 0.45, 0.3))
    for sx in (-1, 1):
        box((0.12, 1.6, 1.2), (o[0] + sx * 2.3, o[1] + 1.2, 0.6), IRON)
    for k in range(6):
        box((0.45, 0.25, 0.6), (o[0] - 1.8 + k * 0.6, o[1] + 1.4, 1.56), (0.6, 0.45, 0.3) if k % 2 else (0.45, 0.32, 0.2), bevel=0.02)
    lamp(o, -2, 1.2, 4.2, shade=(0.95, 0.95, 0.9)); lamp(o, 2, 1.2, 4.2, shade=(0.95, 0.95, 0.9))
    return dict(o=o, bg=(0.03, 0.035, 0.06), night=True, cam=(o[0], o[1] - 9, 3.2), look=(o[0], o[1] + 1.5, 1.4),
                table=(o[0], o[1] + 1.2, 1.26))


BUILDERS = dict(van_phong=van_phong, bep=bep, kho_hang=kho_hang, hien_sang=lambda o: hien(o, True), xuong_rang=lambda o: xuong_rang(o, False), xuong_rang_ngay=lambda o: xuong_rang(o, True), phong_an=phong_an,
                doi_cau_dat=doi_cau_dat, cong_trai=cong_trai, phong_khach2=phong_khach2, hien=hien, phong_ho_so=phong_ho_so)


# ---------------------------------------------------------------- THIÊN MỆNH ĐẠI VIỆT: bờ nam sông Như Nguyệt
def bo_song(o, night=True, fires=True):
    rnd = random.Random(11)
    box((90, 14, 0.2), (o[0], o[1] + 1, -0.1), (0.5, 0.42, 0.28) if not night else (0.3, 0.26, 0.2), bevel=0)  # bãi cát bờ nam
    box((140, 40, 0.1), (o[0], o[1] + 27, -0.25), (0.16, 0.3, 0.42) if not night else (0.06, 0.12, 0.2), bevel=0)  # mặt sông
    for k in range(40):  # gợn sóng
        box((1.2 + rnd.random() * 2, 0.08, 0.02), (o[0] - 40 + rnd.random() * 80, o[1] + 9 + rnd.random() * 34, -0.18),
            (0.5, 0.62, 0.72) if not night else (0.2, 0.3, 0.42), bevel=0)
    box((140, 30, 0.6), (o[0], o[1] + 60, 0.1), (0.24, 0.32, 0.2) if not night else (0.08, 0.12, 0.1), bevel=0)  # bờ bắc
    for k in range(8):  # núi hai bên
        sphere(10 + rnd.random() * 8, (o[0] - 70 + k * 20, o[1] + 75 + rnd.random() * 10, -4),
               (0.35, 0.42, 0.36) if not night else (0.08, 0.1, 0.14), scale=(1.4, 1, 0.8))
    if night and fires:
        for k in range(7):  # lửa trại quân Tống bờ bắc
            sphere(0.35, (o[0] - 24 + k * 8 + rnd.random() * 2, o[1] + 47, 0.7), (1.0, 0.6, 0.2))
    for k in range(16):  # rặng tre, lũy đất bờ nam
        x = o[0] - 30 + k * 4 + rnd.random() * 1.5
        for j in range(4):
            cyl(0.07, 6 + rnd.random() * 2, (x + j * 0.35, o[1] + 6.5 + (j % 2) * 0.4, 3.5), (0.35, 0.45, 0.2), rot=(0.05 * (j - 1.5), 0.08, 0))
        sphere(1.4, (x + 0.5, o[1] + 6.8, 7.0), (0.2, 0.36, 0.16) if not night else (0.07, 0.14, 0.08), scale=(1.3, 1, 0.8))
    box((60, 1.2, 1.0), (o[0], o[1] + 5.2, 0.5), (0.42, 0.33, 0.2) if not night else (0.22, 0.18, 0.13))  # lũy đất thấp
    for k in range(3):  # lều tranh
        x = o[0] - 9 + k * 9
        box((3.2, 2.6, 2.0), (x, o[1] + 10, 1.0), (0.55, 0.45, 0.28) if not night else (0.25, 0.2, 0.14))
        box((3.6, 1.8, 0.2), (x, o[1] + 9.3, 2.4), (0.6, 0.5, 0.25) if not night else (0.3, 0.24, 0.14), rot=(0.55, 0, 0))
        box((3.6, 1.8, 0.2), (x, o[1] + 10.7, 2.4), (0.6, 0.5, 0.25) if not night else (0.3, 0.24, 0.14), rot=(-0.55, 0, 0))
    # bát nước + đuốc
    cyl(0.22, 0.14, (o[0] + 1.6, o[1] + 0.2, 0.07), (0.85, 0.85, 0.82))
    for x in (-4.5, 4.8):
        cyl(0.05, 2.2, (o[0] + x, o[1] + 2.4, 1.1), WOOD2)
        sphere(0.2, (o[0] + x, o[1] + 2.4, 2.3), (1.0, 0.65, 0.25))
    return dict(o=o, bg=(0.04, 0.05, 0.09) if night else (0.62, 0.72, 0.82), night=night, cam=(o[0], o[1] - 9, 3.0),
                look=(o[0], o[1] + 3, 1.6))


BUILDERS.update(bo_song=lambda o: bo_song(o, True), bo_song_ngay=lambda o: bo_song(o, False), ben_dem=lambda o: bo_song(o, True, False))


# ---------------------------------------------------------------- TMĐV: lều chỉ huy (họp quân), trong lều, đèn dầu
def leu_chi_huy(o):
    rnd = random.Random(5)
    box((30, 20, 0.2), (o[0], o[1] + 4, -0.1), (0.36, 0.28, 0.18), bevel=0)  # nền đất nện
    box((8, 5, 0.04), (o[0], o[1] + 1.5, 0.02), (0.55, 0.4, 0.22), bevel=0)  # chiếu cói
    for k in range(9):
        box((0.04, 5, 0.01), (o[0] - 3.6 + k * 0.9, o[1] + 1.5, 0.045), (0.45, 0.32, 0.18), bevel=0)
    box((22, 0.2, 7), (o[0], o[1] + 5.5, 3.5), (0.62, 0.52, 0.36), bevel=0)  # vách vải sau
    for sx in (-1, 1):
        box((0.2, 14, 7), (o[0] + sx * 11, o[1] + 0, 3.5), (0.58, 0.48, 0.33), bevel=0)
    for k in range(-3, 4):  # nếp vải
        box((0.06, 0.1, 6.6), (o[0] + k * 3, o[1] + 5.38, 3.4), (0.5, 0.41, 0.28), bevel=0)
    box((24, 12, 0.2), (o[0], o[1] + 0.5, 7.0), (0.5, 0.42, 0.3), bevel=0, rot=(0.0, 0, 0))  # mái
    for x in (-6, 6):
        cyl(0.14, 7, (o[0] + x, o[1] + 4.6, 3.5), WOOD2)
    box((3.6, 1.6, 0.12), (o[0], o[1] + 2.6, 0.75), WOODL)  # án thư thấp
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.1, 0.1, 0.7), (o[0] + sx * 1.6, o[1] + 2.6 + sy * 0.6, 0.35), WOOD2)
    box((2.8, 1.2, 0.02), (o[0], o[1] + 2.6, 0.82), (0.86, 0.8, 0.62), bevel=0)  # tấm bản đồ
    for k in range(6):
        box((0.9 + rnd.random(), 0.04, 0.01), (o[0] - 0.8 + rnd.random() * 1.6, o[1] + 2.2 + k * 0.15, 0.835), (0.3, 0.4, 0.6), bevel=0)
    box((1.6, 0.06, 2.0), (o[0] + 5.5, o[1] + 5.3, 3.2), (0.84, 0.78, 0.6), bevel=0.01)  # bản đồ treo vách
    box((1.2, 0.03, 0.05), (o[0] + 5.5, o[1] + 5.25, 3.0), (0.25, 0.4, 0.62), bevel=0)
    for x in (-2.6, 2.6):  # đèn dầu
        cyl(0.06, 1.6, (o[0] + x, o[1] + 3.4, 0.8), WOOD2)
        sphere(0.2, (o[0] + x, o[1] + 3.4, 1.7), (1.0, 0.72, 0.3))
    box((3.0, 0.06, 1.6), (o[0], o[1] + 5.35, 3.6), RED, bevel=0.01)  # băng đỏ trên vách
    box((2.6, 0.04, 1.2), (o[0], o[1] + 5.3, 3.6), (0.8, 0.62, 0.22), bevel=0)
    for k, x in enumerate((-3.4, 3.4)):  # cờ đỏ dựng góc
        cyl(0.04, 3.6, (o[0] + x, o[1] + 4.6, 1.8), WOOD2)
        box((0.9, 0.02, 0.6), (o[0] + x + 0.46, o[1] + 4.6, 3.3), RED, bevel=0)
    return dict(o=o, bg=(0.1, 0.08, 0.06), night=False, cam=(o[0], o[1] - 8, 2.6), look=(o[0], o[1] + 2.4, 1.6))


# ---------------------------------------------------------------- TMĐV: trại quân Tống (ngoài trời, lều, cờ, lửa)
def trai_tong(o, night=True):
    rnd = random.Random(21)
    g = (0.34, 0.3, 0.22) if not night else (0.16, 0.14, 0.12)
    box((120, 60, 0.2), (o[0], o[1] + 20, -0.1), g, bevel=0)
    for k in range(10):  # lều trắng hình nón
        x = o[0] - 22 + k * 5 + rnd.random() * 1.5
        y = o[1] + 7 + (k % 3) * 4 + rnd.random()
        c = (0.82, 0.78, 0.68) if not night else (0.36, 0.34, 0.32)
        cyl(1.6, 1.6, (x, y, 0.8), c, verts=8)
        cyl(0.05, 1.0, (x, y, 2.0), WOOD2)
        sphere(1.6, (x, y, 1.6), c, scale=(1, 1, 0.7))
    for k in range(6):  # cờ
        x = o[0] - 15 + k * 6
        cyl(0.06, 5, (x, o[1] + 5, 2.5), WOOD2)
        box((1.2, 0.03, 0.8), (x + 0.62, o[1] + 5, 4.5), (0.12, 0.2, 0.42) if k % 2 else (0.62, 0.52, 0.2), bevel=0)
    box((40, 0.8, 1.6), (o[0], o[1] + 18, 0.8), WOOD2)  # rào gỗ
    for k in range(40):
        cyl(0.1, 2.6, (o[0] - 20 + k, o[1] + 18.4, 1.3), WOOD)
    for (x, yy) in ((1.6, 3.5), (-2.4, 9.0), (4.0, 12.0)):  # lửa trại
        for a in range(6):
            cyl(0.06, 1.0, (o[0] + x + 0.4 * math.cos(a), o[1] + yy + 0.4 * math.sin(a), 0.2), WOOD2, rot=(0.3 * math.sin(a), 0.3 * math.cos(a), 0))
        sphere(0.45, (o[0] + x, o[1] + yy, 0.55), (1.0, 0.55, 0.15), scale=(1, 1, 1.5))
        sphere(0.25, (o[0] + x, o[1] + yy, 1.0), (1.0, 0.85, 0.4))
    for k in range(6):
        sphere(9 + rnd.random() * 6, (o[0] - 50 + k * 20, o[1] + 45, -3), (0.3, 0.36, 0.3) if not night else (0.07, 0.08, 0.12), scale=(1.5, 1, 0.8))
    return dict(o=o, bg=(0.04, 0.05, 0.09) if night else (0.66, 0.72, 0.8), night=night, cam=(o[0], o[1] - 9, 3.0), look=(o[0], o[1] + 3, 1.6))


# ---------------------------------------------------------------- TMĐV: điện ở kinh thành Thăng Long (phiên xét)
def dien(o):
    box((40, 30, 0.2), (o[0], o[1] + 6, -0.1), (0.42, 0.3, 0.2), bevel=0)  # sàn gỗ
    for k in range(-8, 9):
        box((0.03, 30, 0.01), (o[0] + k * 1.2, o[1] + 6, 0.005), (0.34, 0.24, 0.15), bevel=0)
    box((3.2, 18, 0.03), (o[0], o[1] + 6, 0.02), (0.6, 0.12, 0.08), bevel=0)  # thảm đỏ giữa
    box((30, 0.3, 9), (o[0], o[1] + 9, 4.5), (0.56, 0.2, 0.12), bevel=0)  # vách sau sơn đỏ
    for k in range(-4, 5):  # ô cửa bức bàn
        box((2.4, 0.05, 4.0), (o[0] + k * 3.2, o[1] + 8.82, 3.0), (0.45, 0.16, 0.1), bevel=0.02)
        box((2.0, 0.04, 3.4), (o[0] + k * 3.2, o[1] + 8.78, 3.0), (0.36, 0.13, 0.08), bevel=0)
    for sx in (-1, 1):
        for k in range(4):  # cột đỏ
            cyl(0.28, 9, (o[0] + sx * (2.6 + k * 2.4), o[1] + 4.0 + k * 1.4, 4.5), (0.66, 0.16, 0.1))
            cyl(0.38, 0.4, (o[0] + sx * (2.6 + k * 2.4), o[1] + 4.0 + k * 1.4, 0.2), (0.5, 0.46, 0.4))
    box((8, 3.4, 0.8), (o[0], o[1] + 7.2, 0.4), (0.5, 0.36, 0.2))  # bệ ngai
    box((3, 1.6, 0.1), (o[0], o[1] + 7.2, 1.9), (0.82, 0.62, 0.2))  # sập vàng (để trống, không có vua trên hình)
    box((3.2, 0.3, 2.0), (o[0], o[1] + 7.9, 2.6), (0.82, 0.62, 0.2))
    box((5, 0.1, 1.2), (o[0], o[1] + 8.7, 6.4), (0.2, 0.16, 0.12), bevel=0.02)  # hoành phi
    box((4.6, 0.06, 0.9), (o[0], o[1] + 8.66, 6.4), (0.82, 0.62, 0.2), bevel=0)
    for sx in (-1, 1):  # lọng + đèn
        cyl(0.05, 3.4, (o[0] + sx * 3.2, o[1] + 6.6, 1.7), WOOD2)
        cyl(0.9, 0.3, (o[0] + sx * 3.2, o[1] + 6.6, 3.4), (0.86, 0.66, 0.2), verts=12)
        sphere(0.22, (o[0] + sx * 1.9, o[1] + 5, 2.4), (1.0, 0.78, 0.36))
        cyl(0.04, 2.2, (o[0] + sx * 1.9, o[1] + 5, 1.2), (0.82, 0.62, 0.2))
    box((40, 18, 0.3), (o[0], o[1] + 2, 9.2), (0.32, 0.12, 0.08), bevel=0)  # trần
    return dict(o=o, bg=(0.5, 0.36, 0.24), night=False, cam=(o[0], o[1] - 8, 2.8), look=(o[0], o[1] + 3, 1.8))


BUILDERS.update(leu_chi_huy=leu_chi_huy, trai_tong=lambda o: trai_tong(o, True), trai_tong_ngay=lambda o: trai_tong(o, False),
                dien=dien)


# ---------------------------------------------------------------- TMĐV: phố ở kinh thành Thăng Long (ngày / đêm), không người 3D
def pho_kinh(o, night=False):
    rnd = random.Random(31)
    d = 0.45 if night else 1.0
    def c(r, g, b):
        return (r * d, g * d, b * d * (1.15 if night else 1.0))
    box((80, 40, 0.2), (o[0], o[1] + 10, -0.1), c(0.5, 0.42, 0.3), bevel=0)  # đường đất
    box((80, 3, 0.04), (o[0], o[1] + 0.5, 0.02), c(0.56, 0.48, 0.34), bevel=0)
    for k in range(-5, 6):  # dãy nhà mái ngói hai tầng thấp phía sau
        x = o[0] + k * 4.2
        h = 2.6 + rnd.random() * 0.8
        box((4.0, 3.2, h), (x, o[1] + 6.5, h / 2), c(0.72, 0.62, 0.46))
        box((4.4, 2.0, 0.16), (x, o[1] + 5.4, h + 0.4), c(0.5, 0.2, 0.14), bevel=0, rot=(0.6, 0, 0))
        box((4.4, 2.0, 0.16), (x, o[1] + 7.6, h + 0.4), c(0.5, 0.2, 0.14), bevel=0, rot=(-0.6, 0, 0))
        box((1.2, 0.06, 1.8), (x, o[1] + 4.88, 0.9), c(0.32, 0.2, 0.12), bevel=0)  # cửa
        if k % 2 == 0:  # mái hiên + quầy hàng
            box((3.0, 1.4, 0.06), (x, o[1] + 4.1, 2.0), c(0.82, 0.7, 0.4), bevel=0, rot=(0.2, 0, 0))
            for sx in (-1, 1):
                cyl(0.04, 2.0, (x + sx * 1.4, o[1] + 3.5, 1.0), WOOD2)
            box((2.4, 0.8, 0.7), (x, o[1] + 3.9, 0.35), WOODL)
            for j in range(3):
                sphere(0.18, (x - 0.6 + j * 0.6, o[1] + 3.9, 0.85), c(0.9, 0.55, 0.2) if j != 1 else c(0.4, 0.62, 0.25))
        else:
            cyl(0.35, 0.6, (x - 1.2, o[1] + 4.3, 0.3), c(0.45, 0.32, 0.22), verts=10)  # chum
    for k in range(-3, 4):  # đèn lồng đỏ
        x = o[0] + k * 6 + 2
        sphere(0.22, (x, o[1] + 4.0, 2.6), (1.0, 0.75, 0.3) if night else (0.85, 0.2, 0.15), scale=(1, 1, 1.3))
    for k in range(5):  # cây đa, cây xanh xa
        sphere(3 + rnd.random() * 2, (o[0] - 24 + k * 12, o[1] + 14, 4.5), c(0.22, 0.4, 0.2), scale=(1.3, 1, 0.9))
    box((90, 1.2, 4.2), (o[0], o[1] + 22, 2.1), c(0.55, 0.42, 0.34))  # tường thành xa
    for k in range(-6, 7):
        box((1.0, 1.3, 0.8), (o[0] + k * 6, o[1] + 22, 4.6), c(0.55, 0.42, 0.34))
    return dict(o=o, bg=(0.05, 0.06, 0.12) if night else (0.66, 0.76, 0.86), night=night, cam=(o[0], o[1] - 8, 2.6), look=(o[0], o[1] + 3, 1.6))


BUILDERS.update(pho_kinh=lambda o: pho_kinh(o, False), pho_kinh_dem=lambda o: pho_kinh(o, True))


# ---------------------------------------------------------------- TMĐV: kho gỗ niêm phong (trong kho, kệ, hòm, cửa dán giấy niêm)
def kho_go(o):
    rnd = random.Random(41)
    box((30, 20, 0.2), (o[0], o[1] + 4, -0.1), (0.38, 0.3, 0.2), bevel=0)  # nền
    for k in range(-6, 7):
        box((0.04, 20, 0.01), (o[0] + k * 1.0, o[1] + 4, 0.005), (0.3, 0.23, 0.15), bevel=0)
    box((24, 0.3, 6), (o[0], o[1] + 6.0, 3), (0.48, 0.34, 0.2), bevel=0)  # vách gỗ sau
    for k in range(-11, 12):
        box((0.06, 0.05, 5.8), (o[0] + k * 1.0, o[1] + 5.83, 3), (0.36, 0.25, 0.14), bevel=0)
    for sx in (-1, 1):
        box((0.3, 14, 6), (o[0] + sx * 9, o[1] + 0, 3), (0.45, 0.32, 0.19), bevel=0)
    for sx in (-1, 1):  # kệ hai bên
        for lv in range(3):
            box((2.6, 0.9, 0.08), (o[0] + sx * 3.6, o[1] + 5.2, 0.7 + lv * 1.2), WOOD2)
            for j in range(3):
                c = [(0.6, 0.45, 0.28), (0.5, 0.36, 0.22), (0.7, 0.6, 0.42)][(j + lv) % 3]
                box((0.6, 0.6, 0.6 + rnd.random() * 0.3), (o[0] + sx * 3.6 - 0.9 + j * 0.9, o[1] + 5.2, 1.05 + lv * 1.2), c)
        for x in (sx * 2.3, sx * 4.9):
            cyl(0.06, 3.6, (o[0] + x, o[1] + 5.2, 1.8), WOOD2)
    for j, x in enumerate((-1.6, 0.0, 1.6)):  # hòm gỗ giữa kho, dán giấy niêm
        box((1.2, 0.8, 0.7), (o[0] + x, o[1] + 3.2 + (j % 2) * 0.4, 0.35), (0.42, 0.26, 0.14))
        box((0.1, 0.82, 0.5), (o[0] + x, o[1] + 3.2 + (j % 2) * 0.4, 0.5), (0.92, 0.88, 0.76), bevel=0)
        box((0.14, 0.02, 0.14), (o[0] + x, o[1] + 2.78 + (j % 2) * 0.4, 0.55), (0.75, 0.12, 0.1), bevel=0)
    box((2.0, 0.1, 3.4), (o[0], o[1] + 5.8, 1.7), (0.32, 0.2, 0.12))  # cửa sau + giấy niêm chéo
    box((0.2, 0.04, 2.2), (o[0], o[1] + 5.72, 1.8), (0.92, 0.88, 0.76), bevel=0, rot=(0, 0.5, 0))
    box((0.2, 0.04, 2.2), (o[0], o[1] + 5.72, 1.8), (0.92, 0.88, 0.76), bevel=0, rot=(0, -0.5, 0))
    for x in (-2.4, 2.4):  # đèn dầu
        cyl(0.05, 1.4, (o[0] + x, o[1] + 4.2, 0.7), WOOD2)
        sphere(0.18, (o[0] + x, o[1] + 4.2, 1.5), (1.0, 0.72, 0.3))
    box((24, 12, 0.2), (o[0], o[1] + 0.5, 6.0), (0.36, 0.26, 0.16), bevel=0)
    return dict(o=o, bg=(0.1, 0.08, 0.06), night=False, cam=(o[0], o[1] - 8, 2.6), look=(o[0], o[1] + 2.4, 1.6))


# ---------------------------------------------------------------- TMĐV: đê sông (mùa nước lên), không doanh trại
def de_song(o, night=False):
    rnd = random.Random(51)
    d = 0.45 if night else 1.0
    def c(r, g, b):
        return (r * d, g * d, b * d * (1.15 if night else 1.0))
    box((90, 8, 0.2), (o[0], o[1] + 1, -0.1), c(0.44, 0.5, 0.3), bevel=0)  # mặt đê cỏ
    box((90, 1.6, 0.06), (o[0], o[1] + 0.6, 0.03), c(0.55, 0.46, 0.32), bevel=0)  # lối đi trên đê
    box((90, 3, 0.2), (o[0], o[1] + 6.0, -0.35), c(0.4, 0.44, 0.26), bevel=0, rot=(0.2, 0, 0))  # mái đê dốc xuống sông
    box((160, 60, 0.1), (o[0], o[1] + 37, -0.62), c(0.78, 0.58, 0.4), bevel=0)  # nước sông Hồng đỏ phù sa
    for k in range(50):
        box((1.4 + rnd.random() * 2.5, 0.1, 0.02), (o[0] - 50 + rnd.random() * 100, o[1] + 10 + rnd.random() * 40, -0.56), c(0.9, 0.74, 0.56), bevel=0)
    for k in range(12):  # cọc tre gia cố mái đê
        cyl(0.07, 1.2, (o[0] - 11 + k * 2, o[1] + 4.6, -0.2), WOOD2, rot=(0.3, 0, 0))
    for k in range(6):  # bao đất
        box((1.0, 0.6, 0.4), (o[0] - 6 + k * 2.3, o[1] + 3.2, 0.2), c(0.62, 0.55, 0.4))
    for k in range(8):  # rặng tre, cây xa bờ bên kia
        sphere(2.5 + rnd.random() * 2, (o[0] - 50 + k * 14, o[1] + 66, 0.4), c(0.22, 0.36, 0.2), scale=(1.4, 1, 0.8))
    box((3.2, 0.9, 0.3), (o[0] + 4, o[1] + 16, -0.45), WOOD)  # thuyền nhỏ
    return dict(o=o, bg=(0.05, 0.06, 0.12) if night else (0.62, 0.7, 0.8), night=night, cam=(o[0], o[1] - 8, 2.6), look=(o[0], o[1] + 3, 1.2))


BUILDERS.update(kho_go=kho_go, de_song=lambda o: de_song(o, False), de_song_dem=lambda o: de_song(o, True))
