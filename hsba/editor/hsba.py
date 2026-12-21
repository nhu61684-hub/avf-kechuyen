#!/usr/bin/env python3
"""HỒ SƠ BÍ ẨN – plugin cho máy dựng noir (cck/editor/noir.py).

Nạp qua spec {"plugin": "hsba/editor/hsba.py", ...}. Chỉ THÊM vào máy noir, không đổi gì của CCK:
  - bối cảnh: xuong_rang, xuong_rang_ngay, phong_an, doi_cau_dat, kho_hang, bep, hien, hien_sang,
              cong_trai, phong_khach2, van_phong
  - nhân vật: hung, khoa, van, bao, hanh, an, phapy
  - vật chứng (type='insert', prop=...): may_rang_panel, trong_rang, khay_nguoi, phieu_rang, gia_qua_can,
              kinh_gong, phieu_kiem_nghiem, hop_dong_xe, app_taxi, cctv, video_call, tui_ca_phe, timeline
              (chữ riêng của từng vật lấy từ beat: txt, txt2, state)
  - động tác: roast, stir, umbrella, wipe, cough, burn_hand, reach
  - hiệu ứng theo beat: fx=['rain','smoke','alarm','police','cctv','blue','dots']
"""
import math
import random
import re

import __main__ as N
from PIL import Image, ImageDraw

W, H, GROUND = N.W, N.H, N.GROUND
SD, shade, ease, F, INK, RED, YEL = N.SD, N.shade, N.ease, N.F, N.INK, N.RED, N.YEL
PINE = (112, 86, 62)
PINE_D = (84, 64, 48)
PINE_L = (132, 102, 74)
COPPER = (168, 70, 48)
BRASS = (196, 160, 82)
CUR = {}


# ================================================================ bối cảnh
def planks(s, x0, y0, x1, y1, col=PINE, step=64):
    s.rect([x0, y0, x1, y1], col)
    for x in range(int(x0), int(x1), step):
        s.line([(x, y0), (x, y1)], shade(col, 0.78), 3)
        r = random.Random(x)
        for _ in range(2):
            yy = r.randint(int(y0) + 40, int(y1) - 40)
            s.ell([x + 18, yy, x + 34, yy + 10], shade(col, 0.85))


def wood_floor(s, y0, col=PINE_D):
    s.rect([0, y0, W, H], col)
    for i in range(0, 16):
        y = y0 + i * i * 8 + i * 14
        if y > H:
            break
        s.line([(0, y), (W, y)], shade(col, 0.8), 3)


def rain_window(s, b, night=True, day=False):
    col = (176, 204, 220) if day else (30, 44, 70)
    s.rect(b, PINE_D)
    s.rect([b[0] + 10, b[1] + 10, b[2] - 10, b[3] - 10], col)
    # đồi chè phía xa
    hill = (120, 150, 120) if day else (24, 38, 46)
    x0, x1, yb = b[0] + 10, b[2] - 10, b[3] - 10
    s.poly([(x0, yb - 90), (x0 + (x1 - x0) * 0.4, yb - 160), (x1, yb - 110), (x1, yb), (x0, yb)], hill)
    s.poly([(x0, yb - 40), (x1, yb - 70), (x1, yb), (x0, yb)], shade(hill, 0.8))
    mx = (b[0] + b[2]) / 2
    s.line([(mx, b[1]), (mx, b[3])], PINE_D, 10)
    my = (b[1] + b[3]) / 2
    s.line([(b[0], my), (b[2], my)], PINE_D, 10)


def roaster(s, x, y):
    """Máy rang trống 5 kg, đáy chân ở y."""
    s.rect([x - 40, y - 60, x + 40, y], (46, 48, 52))           # chân
    s.rect([x - 210, y - 330, x + 150, y - 60], (60, 62, 66), r=18)  # thân
    s.ell([x - 190, y - 310, x + 40, y - 80], COPPER)           # mặt trống
    s.ell([x - 165, y - 285, x + 15, y - 105], shade(COPPER, 1.18))
    s.circ(x - 75, y - 195, 48, (40, 30, 26))                    # cửa trống
    s.circ(x - 75, y - 195, 38, (64, 44, 34))
    s.rect([x - 40, y - 210, x + 10, y - 180], (190, 190, 190), r=6)  # tay cầm cửa
    s.poly([(x - 120, y - 330), (x + 20, y - 330), (x - 10, y - 420), (x - 90, y - 420)], (70, 72, 76))  # phễu
    s.rect([x - 130, y - 440, x + 30, y - 418], (86, 88, 92), r=6)
    s.rect([x + 90, y - 760, x + 130, y - 300], (74, 76, 80))   # ống khói
    s.rect([x + 70, y - 790, x + 150, y - 760], (60, 62, 66), r=6)
    s.rect([x + 60, y - 300, x + 150, y - 160], (34, 36, 40), r=8)   # bảng điều khiển
    s.rect([x + 72, y - 286, x + 138, y - 240], (120, 30, 26), r=4)
    s.circ(x + 88, y - 200, 9, (90, 200, 110)); s.circ(x + 120, y - 200, 9, (220, 60, 50))


def cooling_tray(s, x, y, full=False):
    s.rect([x - 12, y - 70, x + 12, y], (50, 52, 56))
    s.ell([x - 170, y - 130, x + 170, y - 50], (70, 72, 76))
    s.ell([x - 150, y - 122, x + 150, y - 62], (40, 42, 46) if not full else (110, 70, 40))
    s.line([(x, y - 92), (x + 120, y - 100)], (150, 150, 154), 6)
    s.line([(x, y - 92), (x - 110, y - 84)], (150, 150, 154), 6)


def scale_rack(s, x, y):
    """Cân đĩa đồng + giá treo 4 quả cân (đáy kệ ở y)."""
    s.rect([x - 150, y, x + 150, y + 18], PINE_L)
    s.rect([x - 8, y - 150, x + 8, y], BRASS)
    s.line([(x - 110, y - 150), (x + 110, y - 150)], BRASS, 8)
    for sg in (-1, 1):
        s.line([(x + sg * 110, y - 150), (x + sg * 80, y - 70)], BRASS, 3)
        s.line([(x + sg * 110, y - 150), (x + sg * 140, y - 70)], BRASS, 3)
        s.ell([x + sg * 110 - 50, y - 78, x + sg * 110 + 50, y - 58], BRASS)
    s.rect([x - 130, y - 270, x + 130, y - 254], PINE_D)
    for k, r in enumerate((10, 14, 18, 24)):
        hx = x - 96 + k * 64
        s.line([(hx, y - 254), (hx, y - 236)], (60, 60, 60), 3)
        s.circ(hx, y - 236 + r, r, BRASS)


def steps(s, x0, x1, y):
    for k in range(3):
        s.rect([x0 + k * 24, y - (3 - k) * 34, x1, y - (2 - k) * 34], shade(PINE_L, 1 - k * 0.06))
        s.line([(x0 + k * 24, y - (3 - k) * 34), (x1, y - (3 - k) * 34)], PINE_D, 3)


def sacks(s, x, y, n=4):
    for k in range(n):
        xx = x + (k % 2) * 90 + (k // 2) * 40
        yy = y - (k // 2) * 70
        s.rect([xx - 70, yy - 90, xx + 70, yy], (170, 140, 96), r=26)
        s.line([(xx - 40, yy - 50), (xx + 40, yy - 50)], (120, 96, 64), 4)


def bg_xuong(s, day=False):
    planks(s, 0, 0, W, 1120, PINE_L if day else PINE)
    rain_window(s, [620, 380, 1000, 820], day=day)
    wood_floor(s, 1120, PINE_D)
    s.rect([0, 1040, 640, 1120], shade(PINE_D, 0.9))   # bục khu máy
    roaster(s, 260, 1050)
    steps(s, 600, 760, 1150)
    cooling_tray(s, 840, 1110)
    scale_rack(s, 180, 640)
    s.rect([800, 860, 1060, 884], PINE_L)              # bàn viết
    s.rect([820, 884, 840, 1000], PINE_D); s.rect([1020, 884, 1040, 1000], PINE_D)
    s.rect([860, 836, 940, 862], (230, 224, 206))
    sacks(s, 40, 1240, 3)
    if not day:
        N.hang_lamp(s, 420, 200)


def bg_xuong_dem(s):
    bg_xuong(s, day=False)


def bg_xuong_ngay(s):
    bg_xuong(s, day=True)


def bg_phong_an(s):
    planks(s, 0, 0, W, 1100, (120, 92, 66))
    for k in range(3):  # cửa kính nhìn ra đồi chè đêm
        rain_window(s, [70 + k * 320, 360, 330 + k * 320, 860])
    wood_floor(s, 1100, (92, 70, 52))
    s.rect([80, 1010, 1000, 1040], (140, 100, 70))
    s.rect([110, 1040, 140, 1200], (100, 72, 52)); s.rect([940, 1040, 970, 1200], (100, 72, 52))
    for k in range(5):
        x = 170 + k * 180
        s.ell([x - 50, 990, x + 50, 1014], (226, 222, 210))
    s.ell([480, 960, 600, 1012], (190, 150, 90))
    N.hang_lamp(s, 540, 230)


def bg_doi(s):
    s.rect([0, 0, W, H], (16, 24, 36))
    rr = random.Random(3)
    s.poly([(0, 700), (300, 560), (700, 640), (1080, 520), (1080, H), (0, H)], (24, 40, 44))
    for k in range(14):  # luống chè
        y = 760 + k * 70
        s.arc([-200, y - 60, 1280, y + 120], 190, 350, (34, 56, 52), 10)
    # đường đất đỏ + sân
    s.poly([(470, 1700), (610, 1700), (700, 1180), (640, 1180)], (110, 60, 44))
    s.rect([280, 1060, 860, 1190], (104, 58, 42), r=20)
    # nhà chính
    s.rect([300, 900, 560, 1060], (90, 76, 64)); s.poly([(280, 900), (430, 800), (580, 900)], (60, 48, 44))
    s.rect([340, 950, 400, 1000], (240, 210, 140)); s.rect([460, 950, 520, 1000], (60, 70, 90))
    # dãy phòng khách
    s.rect([620, 960, 900, 1050], (86, 76, 70)); s.poly([(610, 960), (760, 910), (910, 960)], (60, 50, 46))
    for k in range(3):
        s.rect([650 + k * 86, 985, 700 + k * 86, 1025], (60, 70, 90))
    # xưởng rang (cửa sổ sáng)
    s.rect([160, 1130, 340, 1250], (96, 74, 56)); s.poly([(150, 1130), (250, 1080), (350, 1130)], (64, 50, 42))
    s.rect([260, 1160, 320, 1210], (250, 200, 120)); s.rect([300, 1020, 316, 1090], (70, 70, 74))
    # cổng + camera
    s.rect([500, 1600, 520, 1720], (60, 62, 66)); s.rect([600, 1600, 620, 1720], (60, 62, 66))
    s.rect([508, 1580, 560, 1600], (40, 42, 46)); s.circ(552, 1590, 5, (220, 50, 50))
    # kho dưới chân đồi
    s.rect([860, 1560, 1020, 1660], (80, 80, 84))
    s.text((940, 1690), 'KHO 1,2 KM', 22, (210, 210, 200), 'Bold', 'mm')


def bg_kho(s):
    s.rect([0, 0, W, H], (70, 74, 78))
    for k in range(3):
        x = 60 + k * 340
        s.rect([x, 420, x + 300, 1080], (60, 60, 62))
        for j in range(5):
            s.rect([x, 520 + j * 120, x + 300, 534 + j * 120], (90, 90, 92))
            for m in range(4):
                s.rect([x + 14 + m * 70, 456 + j * 120, x + 70 + m * 70, 520 + j * 120], (176, 146, 100), r=10)
    s.rect([0, 1080, W, H], (64, 66, 70))
    N.floor_tiles(s, 1080, (64, 66, 70))
    s.rect([200, 1010, 880, 1040], (140, 140, 144))
    for m in range(6):
        s.rect([240 + m * 100, 950, 310 + m * 100, 1010], (176, 146, 100), r=10)
    s.rect([380, 200, 700, 220], (230, 240, 240))


def bg_bep(s):
    s.rect([0, 0, W, H], (92, 96, 90))
    s.rect([0, 1080, W, H], (80, 76, 70)); N.floor_tiles(s, 1080, (80, 76, 70))
    s.rect([60, 840, 640, 1080], (110, 90, 72)); s.rect([60, 820, 640, 846], (150, 140, 128))
    s.rect([160, 760, 300, 820], (70, 72, 76), r=12)   # nồi nước gừng
    s.rect([780, 420, 1000, 1080], (96, 76, 60))       # cửa
    s.poly([(830, 470), (940, 470), (960, 760), (810, 760)], (200, 210, 214))  # áo mưa ướt
    for k in range(5):
        s.line([(840 + k * 24, 760), (840 + k * 24, 790)], (150, 190, 220), 3)
    rain_window(s, [300, 380, 620, 700])
    N.hang_lamp(s, 420, 220)


def bg_hien(s, morning=False):
    sky = (150, 160, 166) if morning else (18, 26, 40)
    s.rect([0, 0, W, H], sky)
    # sân + xưởng rang ở xa (cửa sổ sáng)
    s.rect([0, 900, W, 1100], (84, 60, 46) if morning else (40, 32, 30))
    s.rect([620, 700, 900, 900], (96, 74, 56)); s.poly([(600, 700), (760, 620), (920, 700)], (64, 50, 42))
    s.rect([700, 760, 820, 840], (250, 206, 130) if not morning else (120, 130, 136))
    # hiên gỗ
    s.rect([0, 1100, W, H], PINE_D); wood_floor(s, 1100, PINE_D)
    s.rect([0, 260, W, 330], PINE)
    for x in (60, 1000):
        s.rect([x, 330, x + 40, 1100], PINE)
    s.rect([140, 980, 380, 1010], (170, 130, 80), r=10)   # ghế mây
    s.rect([150, 860, 370, 990], (190, 150, 96), r=30)
    s.rect([480, 1010, 640, 1030], (170, 130, 80))        # bàn mây
    if not morning:
        N.hang_lamp(s, 300, 330)


def bg_hien_dem(s):
    bg_hien(s, False)


def bg_hien_sang(s):
    bg_hien(s, True)


def bg_cong(s):
    s.rect([0, 0, W, H], (16, 22, 34))
    s.poly([(0, 900), (1080, 820), (1080, H), (0, H)], (30, 40, 44))
    s.poly([(360, H), (720, H), (600, 980), (480, 980)], (60, 58, 60))
    for x in (300, 760):
        s.rect([x, 640, x + 40, 1240], (70, 72, 76))
    s.rect([300, 620, 800, 660], (60, 62, 66))
    s.rect([700, 560, 800, 620], (40, 42, 46), r=8); s.circ(786, 590, 8, (230, 60, 50))
    s.rect([820, 400, 836, 1240], (60, 60, 64)); s.ell([780, 380, 880, 420], (240, 220, 160))


def bg_phong_khach2(s):
    s.rect([0, 0, W, H], (64, 72, 82))
    s.rect([0, 1060, W, H], (72, 66, 60)); N.floor_tiles(s, 1060, (72, 66, 60))
    s.rect([80, 880, 560, 1060], (96, 76, 70), r=20); s.rect([80, 820, 560, 900], (110, 88, 80), r=20)
    rain_window(s, [640, 400, 980, 820])
    N.clock(s, 360, 520, 46, 0.95, 0.25)
    s.rect([760, 1080, 1000, 1110], (140, 120, 96))  # đèn sàn đế
    s.line([(880, 1080), (880, 760)], (60, 60, 64), 6)
    s.poly([(820, 760), (940, 760), (910, 700), (850, 700)], (220, 200, 150))


def bg_van_phong(s):
    s.rect([0, 0, W, H], N.WALL)
    s.rect([0, 1060, W, H], N.FLOORC); N.floor_tiles(s, 1060)
    s.rect([770, 380, 1000, 1060], (74, 82, 90))
    for k in range(4):
        s.rect([786, 400 + k * 160, 984, 540 + k * 160], (86, 94, 102))
        s.rect([860, 460 + k * 160, 910, 474 + k * 160], (150, 150, 150))
    rain_window(s, [100, 380, 440, 760])
    N.desk(s, 240, 840, 1000); N.file_stack(s, 300, 1000, 5, 200)
    N.hang_lamp(s, 540, 170)


NEW = {
    'xuong_rang': (bg_xuong_dem, dict(lx=420, ly=240, spread=0.5, power=0.95, amb=0.5, floor=1240)),
    'xuong_rang_ngay': (bg_xuong_ngay, dict(lx=810, ly=600, spread=0.7, power=0.7, amb=0.72, floor=1240, kind='window', warm=(255, 236, 190))),
    'phong_an': (bg_phong_an, dict(lx=540, ly=270, spread=0.55, power=0.95, amb=0.5, floor=1200)),
    'doi_cau_dat': (bg_doi, dict(lx=540, ly=-300, spread=0.3, power=0.0, amb=0.95, floor=1200)),
    'kho_hang': (bg_kho, dict(lx=540, ly=220, spread=0.55, power=0.8, amb=0.6, floor=1200, warm=(230, 240, 240))),
    'bep': (bg_bep, dict(lx=420, ly=260, spread=0.5, power=0.9, amb=0.52, floor=1200)),
    'hien': (bg_hien_dem, dict(lx=300, ly=370, spread=0.5, power=0.95, amb=0.5, floor=1240)),
    'hien_sang': (bg_hien_sang, dict(lx=540, ly=-200, spread=0.4, power=0.0, amb=0.85, floor=1240)),
    'cong_trai': (bg_cong, dict(lx=830, ly=420, spread=0.45, power=0.9, amb=0.5, floor=1240)),
    'phong_khach2': (bg_phong_khach2, dict(lx=880, ly=740, spread=0.6, power=0.8, amb=0.5, floor=1200)),
    'van_phong': (bg_van_phong, dict(lx=540, ly=215, spread=0.42, power=0.95, amb=0.56, floor=1200)),
}
N.SCENES.update(NEW)

# ================================================================ nhân vật
N.LOOKS.update({
    'hung': dict(body=(110, 110, 108), hair=(214, 214, 210), glasses=True, apron=(110, 74, 46)),
    'khoa': dict(body=(232, 232, 228), hair=(28, 26, 28), slick=True, watch=True),
    'van': dict(body=(214, 196, 160), hair=(34, 26, 24), bun=True, scarf=(70, 104, 70)),
    'bao': dict(body=(36, 38, 42), hair=(24, 22, 24), buzz=True, apron=(170, 150, 110)),
    'hanh': dict(body=(120, 84, 60), hair=(150, 146, 140), bun=True),
    'an': dict(body=(96, 104, 64), hat='police', hair=(30, 28, 30), glasses=False),
    'phapy': dict(body=(220, 224, 226), hair=(40, 34, 30), glasses=True),
})


def _body(s, who, L, P, neck, tx0, sk_top):
    if L.get('apron'):
        c = L['apron'] + (255,)
        s.poly([(tx0 - 40, sk_top + 4), (tx0 + 40, sk_top + 4), (neck[0] + 30, neck[1] + 30), (neck[0] - 30, neck[1] + 30)], c)
        s.line([(neck[0] - 30, neck[1] + 30), (neck[0] - 24, neck[1] + 6)], c, 4)
        s.line([(neck[0] + 30, neck[1] + 30), (neck[0] + 24, neck[1] + 6)], c, 4)
    if L.get('scarf'):
        c = L['scarf'] + (255,)
        s.rect([neck[0] - 46, neck[1] - 2, neck[0] + 46, neck[1] + 22], c, r=10)
        s.poly([(neck[0] + 10, neck[1] + 18), (neck[0] + 34, neck[1] + 18), (neck[0] + 30, neck[1] + 70), (neck[0] + 14, neck[1] + 66)], c)


def _hands(s, who, L, P, hands, neck):
    hx, hy = hands['R']
    lx, ly = hands['L']
    pr = P.get('prop')
    if L.get('watch'):
        s.rect([lx - 12, ly - 22, lx + 12, ly - 10], (30, 30, 34, 255), r=3)
    if pr == 'umbrella':
        s.line([(hx, hy + 10), (hx, hy - 200)], (40, 40, 44, 255), 5)
        s.d.chord([(hx - 150) * N.SS, (hy - 290) * N.SS, (hx + 150) * N.SS, (hy - 120) * N.SS], 180, 360, fill=(30, 34, 40, 255))
    elif pr == 'cloth':
        s.rect([hx - 24, hy - 10, hx + 30, hy + 26], (70, 104, 70, 255), r=8)
    elif pr == 'beans':
        s.rect([hx - 30, hy - 40, hx + 30, hy + 10], (170, 140, 96, 255), r=10)
        for k in range(4):
            s.circ(hx - 14 + k * 9, hy - 46 - (k % 2) * 6, 5, (120, 150, 90, 255))
    elif pr == 'weight':
        s.circ(hx, hy - 18, 18, N.mix(BRASS, (255, 255, 255), 0.1) + (255,))
    elif pr == 'bandage':
        pass
    if P.get('bandage') or who == 'bao':
        s.circ(hx, hy, 15, (236, 232, 222, 255))


def _head(s, who, L, P, hx, hy, R):
    hair = L['hair'] + (255,)
    if L.get('bun'):
        s.circ(hx - R + 6, hy - R + 18, 22, hair)
    if L.get('slick'):
        s.poly([(hx - R, hy - 18), (hx + R + 4, hy - 34), (hx + R, hy - 10)], hair)
    if L.get('buzz'):
        s.d.chord([(hx - R) * N.SS, (hy - R - 2) * N.SS, (hx + R) * N.SS, (hy + R * 0.2) * N.SS], 180, 360, fill=hair)
    if P.get('cough'):
        for k in range(3):
            s.circ(hx + R + 14 + k * 16, hy + 16 - k * 10, 8 + k * 3, (200, 200, 204, 140))


N.CHAR_HOOKS.update({'body': _body, 'hands': _hands, 'head': _head})

# ================================================================ động tác
_pose0 = N.pose_for


def pose_for(act, u, dur, ph=0.0):
    if act == 'roast':
        P = _pose0('stand', u, dur, ph)
        k = (u % 2.4) / 2.4
        P['aR'] = 70 + 60 * math.sin(k * math.pi); P['prop'] = 'beans' if k < 0.6 else None; P['eyes'] = 'down'
        return P
    if act == 'stir':
        P = _pose0('stand', u, dur, ph)
        P['aR'] = 60 + 18 * math.sin(u * 4); P['bx'] = 6 * math.sin(u * 4); P['eyes'] = 'down'; P['hy'] = 5
        return P
    if act == 'umbrella':
        P = _pose0('walk', u, dur, ph)
        P['aR'] = 150; P['prop'] = 'umbrella'
        return P
    if act == 'wipe':
        P = _pose0('stand', u, dur, ph)
        P['aR'] = 55 + 14 * math.sin(u * 10); P['aL'] = 50; P['prop'] = 'cloth'; P['eyes'] = 'down'
        return P
    if act == 'cough':
        P = _pose0('stand', u, dur, ph)
        P['aL'] = 110 + 20 * math.sin(u * 8); P['hy'] = 6 + 4 * abs(math.sin(u * 7)); P['tilt'] = 8; P['cough'] = True; P['eyes'] = 'down'
        return P
    if act == 'burn_hand':
        P = _pose0('stand', u, dur, ph)
        k = min(1, u / 0.35)
        P['aR'] = 95 * ease(k) if u < 0.5 else 30; P['eyes'] = 'wide' if u > 0.4 else 'n'
        P['mouth'] = 0.8 if 0.4 < u < 1.2 else 0; P['bx'] = math.sin(u * 30) * 3 if u > 0.4 else 0
        return P
    if act == 'reach':
        P = _pose0('stand', u, dur, ph)
        P['aR'] = 150 * ease(min(1, u / 0.6)); P['prop'] = 'weight' if u > 0.7 else None
        return P
    return _pose0(act, u, dur, ph)


N.pose_for = pose_for

# ================================================================ vật chứng
_prop0 = N.prop_draw


def label(s, x, y, t, size=40, col=INK, bg=(240, 200, 40)):
    f = F(int(size * s.s), 'ExtraBold')
    tw = s.d.textlength(t, font=f) / s.s
    s.rect([x - tw / 2 - 20, y - size * 0.75, x + tw / 2 + 20, y + size * 0.75], bg, r=8)
    s.text((x, y), t, size, col, 'ExtraBold', 'mm')


def prop_draw(s, prop, u):
    b = CUR.get('beat') or {}
    cx, cy = 540, 800
    txt, txt2, st = b.get('txt', ''), b.get('txt2', ''), b.get('state', '')
    if prop == 'may_rang_panel':
        s.rect([cx - 330, cy - 260, cx + 330, cy + 260], (40, 42, 46), r=24)
        s.rect([cx - 290, cy - 210, cx + 290, cy + 10], (26, 8, 8), r=10)
        blink = (int(u * 2.5) % 2 == 0) or not b.get('blink', True)
        for k, line in enumerate([txt or 'BẮT ĐẦU 21:05', txt2]):
            if line and (k == 0 or blink):
                s.text((cx, cy - 150 + k * 100), line, 50, (255, 70, 60), 'Mono', 'mm')
        for k in range(4):
            s.circ(cx - 210 + k * 140, cy + 140, 42, (70, 72, 78)); s.circ(cx - 210 + k * 140, cy + 140, 30, (110, 112, 118))
    elif prop == 'trong_rang':
        s.circ(cx, cy, 330, (60, 62, 66)); s.circ(cx, cy, 290, (30, 24, 22))
        burnt = st == 'chay'
        rr = random.Random(5)
        k = 0.0 if st != 'chuyen' else min(1, u / 4)
        for i in range(170):
            a = rr.random() * 6.28 + u * (0.0 if burnt else 1.4)
            r = rr.random() ** 0.5 * 260
            x, y = cx + math.cos(a) * r, cy + math.sin(a) * r * 0.9
            col = (22, 18, 16) if burnt else N.mix((140, 160, 90), (120, 70, 36), k if st else 0.6)
            s.ell([x - 16, y - 11, x + 16, y + 11], col)
            s.line([(x - 10, y), (x + 10, y)], shade(col, 0.6), 2)
    elif prop == 'khay_nguoi':
        s.ell([cx - 380, cy - 230, cx + 380, cy + 230], (80, 82, 86))
        s.ell([cx - 340, cy - 200, cx + 340, cy + 200], (44, 46, 50))
        if st == 'day':
            rr = random.Random(9)
            for i in range(160):
                a = rr.random() * 6.28; r = rr.random() ** 0.5 * 310
                x, y = cx + math.cos(a) * r, cy + math.sin(a) * r * 0.55
                s.ell([x - 14, y - 9, x + 14, y + 9], (126, 76, 40))
        a = u * 1.6 if st == 'day' else 0.35
        for sg in (1, -1):
            s.line([(cx, cy), (cx + sg * math.cos(a) * 320, cy + sg * math.sin(a) * 180)], (170, 170, 174), 12)
        s.circ(cx, cy, 26, (120, 120, 124))
    elif prop == 'phieu_rang':
        s.rect([cx - 340, cy - 380, cx + 340, cy + 380], (232, 226, 208), r=6)
        s.text((cx, cy - 320), 'NHẬT KÝ RANG', 44, INK, 'ExtraBold', 'mm')
        heads = ['GIỜ', 'HẠT', 'NỔ LẦN 1', 'XẢ HẠT']
        xs = [cx - 300, cx - 160, cx + 20, cx + 190]
        for i, hd in enumerate(heads):
            s.text((xs[i], cy - 230), hd, 30, (80, 70, 60), 'Bold', 'la')
        for r in range(6):
            s.line([(cx - 310, cy - 190 + r * 90), (cx + 310, cy - 190 + r * 90)], (170, 160, 140), 3)
        rows = b.get('rows') or [['21:05', 'Typica', '', '']]
        for r, row in enumerate(rows):
            for i, v in enumerate(row):
                if v:
                    s.text((xs[i], cy - 150 + r * 90), v, 38, (40, 40, 60), 'Bold', 'la')
        if b.get('hl_blank'):
            s.rect([cx + 10, cy - 180, cx + 320, cy - 110], None, outline=RED, width=6, r=8)
    elif prop == 'gia_qua_can':
        s.rect([cx - 380, cy - 300, cx + 380, cy - 270], PINE_L)
        labs = ['500 g', '1 kg', '2 kg', '5 kg']
        sizes = [30, 44, 60, 80]
        order = [0, 2, 1, 3] if st != 'dung' else [0, 1, 2, 3]
        for k in range(4):
            x = cx - 285 + k * 190
            s.line([(x, cy - 270), (x, cy - 200)], (60, 60, 60), 6)
            s.text((x, cy - 330), labs[k], 30, (240, 230, 200), 'Bold', 'mm')
            r = sizes[order[k]]
            col = (236, 206, 120) if order[k] == 2 else BRASS
            s.circ(x, cy - 200 + r, r, col)
            s.rect([x - r * 0.5, cy - 200 + r * 2 - 6, x + r * 0.5, cy - 200 + r * 2 + 10], shade(col, 0.8))
        if order[2] != 2:
            s.text((cx, cy + 260), '2 kg  ↔  1 kg', 44, (255, 220, 120), 'ExtraBold', 'mm')
    elif prop == 'kinh_gong':
        for k in range(3):
            s.rect([cx - 420 + k * 60, cy - 60 + k * 120, cx + 420, cy + 60 + k * 120], shade(PINE_L, 1 - k * 0.07))
        x, y = cx + 30, cy + 40
        for sg in (-1, 1):
            s.circ(x + sg * 70, y, 56, None, (40, 40, 44), 9)
        s.line([(x - 14, y), (x + 14, y)], (40, 40, 44), 9)
        s.line([(x + 126, y - 10), (x + 230, y + 40)], (40, 40, 44), 8)
        s.line([(x - 40, y - 30), (x - 90, y + 20)], (230, 230, 240), 4)  # vết nứt
    elif prop == 'phieu_kiem_nghiem':
        s.rect([cx - 330, cy - 400, cx + 330, cy + 380], (238, 238, 232), r=6)
        s.text((cx, cy - 330), 'PHIẾU KIỂM NGHIỆM', 44, INK, 'ExtraBold', 'mm')
        s.text((cx - 280, cy - 230), 'Mẫu: túi Sương Lam', 34, (50, 50, 50), 'Bold', 'la')
        s.text((cx - 280, cy - 170), 'Nơi mua: Vân Phát, Q.3', 34, (50, 50, 50), 'Bold', 'la')
        s.text((cx - 280, cy - 60), 'Robusta:', 40, (50, 50, 50), 'ExtraBold', 'la')
        s.text((cx + 100, cy - 60), '38%', 80, RED, 'Black', 'mm')
        for k in range(4):
            s.line([(cx - 280, cy + 60 + k * 60), (cx + 260 - k * 50, cy + 60 + k * 60)], (180, 180, 176), 5)
    elif prop == 'hop_dong_xe':
        rr = random.Random(2)
        for k in range(6):
            x = cx - 240 + (k % 3) * 170 + rr.randint(-20, 20); y = cy - 220 + (k // 3) * 300 + rr.randint(-20, 20)
            s.poly([(x - 80, y - 120), (x + 90, y - 130 + rr.randint(-20, 20)), (x + 70, y + 130), (x - 90, y + 120)], (232, 228, 214))
            for j in range(4):
                s.line([(x - 60, y - 70 + j * 40), (x + 50, y - 70 + j * 40)], (160, 150, 140), 4)
        s.text((cx, cy - 400), 'HỢP ĐỒNG CHUYỂN NHƯỢNG ĐẤT', 34, (240, 230, 210), 'ExtraBold', 'mm')
    elif prop in ('app_taxi', 'video_call', 'cctv_phone'):
        s.rect([cx - 210, cy - 400, cx + 210, cy + 400], (24, 26, 30), r=40)
        s.rect([cx - 186, cy - 360, cx + 186, cy + 360], (236, 240, 244) if prop == 'app_taxi' else (40, 50, 64), r=20)
        if prop == 'app_taxi':
            s.text((cx, cy - 300), 'CHUYẾN ĐI', 36, INK, 'ExtraBold', 'mm')
            rows = b.get('rows') or [['Đặt xe', '21:14'], ['Đón', '21:21'], ['Trả khách', '21:40']]
            for k, (a, v) in enumerate(rows):
                y = cy - 180 + k * 150
                s.circ(cx - 140, y, 14, (60, 170, 100) if k < 2 else RED)
                s.text((cx - 110, y - 26), a, 30, (90, 90, 90), 'Bold', 'la')
                s.text((cx - 110, y + 18), v, 52, INK, 'Black', 'la')
                if k == int(b.get('hl', -1)):
                    s.rect([cx - 170, y - 56, cx + 170, y + 60], None, outline=RED, width=6, r=10)
        else:
            s.circ(cx, cy - 80, 90, (238, 212, 186)); s.d.chord([(cx - 92) * s.s, (cy - 180) * s.s, (cx + 92) * s.s, (cy - 30) * s.s], 180, 360, fill=(40, 30, 28))
            s.rect([cx - 130, cy + 20, cx + 130, cy + 300], (150, 90, 100), r=40)
            s.text((cx, cy + 330), txt or '21:19', 40, (255, 255, 255), 'Mono', 'mm')
    elif prop == 'tui_ca_phe':
        sp = ease(min(1, u / 1.2)) * 70
        for sg, col in ((-1, (120, 76, 40)), (1, (70, 50, 34))):
            x = cx + sg * (110 + sp)
            s.rect([x - 120, cy - 300, x + 120, cy + 260], (60, 64, 58), r=20)
            s.text((x, cy - 200), 'ARABICA' if sg < 0 else 'ROBUSTA', 30, (230, 220, 190), 'ExtraBold', 'mm')
            for k in range(14):
                s.ell([x - 80 + (k % 4) * 46, cy + 280 + (k // 4) * 28, x - 50 + (k % 4) * 46, cy + 300 + (k // 4) * 28], col)
    elif prop == 'timeline':
        t0, t1 = 0, 26  # phút từ 21:05
        s.rect([cx - 420, cy - 40, cx + 420, cy + 40], (50, 54, 60), r=20)
        prog = min(1.0, u / max(0.1, float(b.get('run', 6))))
        x = cx - 420 + 840 * prog
        s.rect([cx - 420, cy - 40, x, cy + 40], (90, 140, 90), r=20)
        if prog > 0.5:
            s.rect([cx - 420 + 840 * 0.5, cy - 40, x, cy + 40], (190, 50, 40), r=20)
        marks = [(0, '21:05'), (8 / 26, 'NỔ 21:13'), (11 / 26, 'XẢ 21:16'), (1.0, '21:31')]
        for k, (p, tt) in enumerate(marks):
            xx = cx - 420 + 840 * p
            s.line([(xx, cy - 70), (xx, cy + 70)], (230, 230, 230), 4)
            s.text((xx, cy + (110 if k % 2 == 0 else -110)), tt, 34, (240, 220, 160), 'Bold', 'mm')
        if b.get('box'):
            s.rect([cx - 430, cy - 160, cx - 420 + 840 * 8 / 26 + 10, cy + 160], None, outline=RED, width=8, r=12)
    elif prop == 'cctv':
        s.rect([cx - 400, cy - 300, cx + 400, cy + 300], (60, 64, 66))
        s.rect([cx - 380, cy - 280, cx + 380, cy + 280], (110, 114, 116))
        s.text((cx - 360, cy - 250), b.get('ts', '21:21:04'), 34, (250, 250, 250), 'Mono', 'la')
        s.text((cx + 300, cy - 250), 'CAM ' + (txt or '01'), 30, (250, 80, 70), 'Mono', 'mm')
        s.rect([cx - 300, cy + 40, cx + 300, cy + 160], (80, 84, 86))
        if txt2:
            s.text((cx, cy + 220), txt2, 34, (250, 250, 250), 'Bold', 'mm')
    elif prop == 'tap_giay':  # tập giấy trượt qua mặt bàn gỗ về phía tay người nhận
        planks(s, 90, 380, 990, 1220, PINE_D, 80)
        k = ease(min(1, u / 1.4))
        x = cx + 260 - 420 * k
        if b.get('dir') != 'gat':
            s.rect([x - 150, cy - 110, x + 150, cy + 110], (236, 232, 220), r=6)
            s.text((x, cy - 70), 'HỢP ĐỒNG', 30, INK, 'ExtraBold', 'mm')
            for j in range(4):
                s.line([(x - 110, cy - 20 + j * 34), (x + 110 - j * 20, cy - 20 + j * 34)], (150, 150, 150), 5)
        if b.get('dir') == 'gat':  # bị gạt sang một bên, xoay lệch đi
            x = cx - 160 + 520 * k
            s.rect([x - 150, cy - 110 + 120 * k, x + 150, cy + 110 + 120 * k], (236, 232, 220), r=6)
            s.text((x, cy - 70 + 120 * k), 'HỢP ĐỒNG', 30, INK, 'ExtraBold', 'mm')
            s.circ(x - 190, cy + 40 + 120 * k, 34, N.SKIN)
        else:
            s.circ(x + 170, cy + 40, 34, N.SKIN)  # bàn tay đẩy
            s.circ(cx - 330, cy + 60, 34, N.SKIN)  # bàn tay kia không đón
    elif prop == 'thia':  # chiếc thìa đập xuống bàn
        planks(s, 90, 380, 990, 1220, PINE_D, 80)
        s.ell([cx - 200, cy - 40, cx + 120, cy + 120], (230, 226, 216))
        s.ell([cx - 170, cy - 20, cx + 90, cy + 100], (170, 120, 70))
        k = min(1, u / 0.25)
        y = cy - 260 + 260 * k * k
        s.line([(cx + 140, y - 40), (cx + 360, y - 140)], (200, 204, 210), 18)
        s.ell([cx + 90, y - 70, cx + 180, y - 10], (200, 204, 210))
        if u > 0.25:
            for j in range(6):
                a = j * 1.05
                s.line([(cx + 135 + math.cos(a) * 60, y - 40 + math.sin(a) * 30), (cx + 135 + math.cos(a) * 100, y - 40 + math.sin(a) * 50)], (255, 240, 200), 5)
    elif prop == 'dt_gam_ban':  # điện thoại sáng dưới gầm bàn
        s.rect([90, 380, 990, 640], PINE)
        s.rect([90, 620, 990, 660], PINE_D)
        s.rect([90, 660, 990, 1220], (20, 22, 28))
        s.rect([cx - 170, cy + 40, cx + 70, cy + 120], (60, 50, 44), r=30)  # vạt áo kem
        s.rect([cx - 80, cy - 70, cx + 60, cy + 180], (24, 26, 30), r=18)
        glow = 0.6 + 0.4 * math.sin(u * 3)
        s.rect([cx - 68, cy - 56, cx + 48, cy + 166], (int(120 * glow) + 80, int(170 * glow) + 60, 240), r=10)
        for j in range(5):
            s.rect([cx - 56, cy - 40 + j * 40, cx + 30 - (j % 2) * 30, cy - 22 + j * 40], (240, 244, 250), r=4)
        s.circ(cx + 70, cy + 120, 30, N.SKIN)
    elif prop == 'noi_canh':  # nồi canh bốc hơi
        planks(s, 90, 380, 990, 1220, PINE_D, 80)
        s.ell([cx - 220, cy + 40, cx + 220, cy + 140], (60, 62, 66))
        s.rect([cx - 220, cy - 120, cx + 220, cy + 90], (90, 92, 98))
        s.ell([cx - 220, cy - 160, cx + 220, cy - 80], (130, 132, 140))
        s.ell([cx - 200, cy - 150, cx + 200, cy - 90], (200, 170, 100))
        for j in range(5):
            yy = cy - 200 - ((u * 80 + j * 60) % 300)
            s.circ(cx - 120 + j * 60 + math.sin(u * 2 + j) * 20, yy, 30, (230, 230, 236, 70))
    elif prop == 'den_pin':  # đèn pin rọi qua mưa trên lối đi
        s.rect([90, 380, 990, 1220], (18, 24, 36))
        x = cx - 200 + 300 * ease(min(1, u / 3))
        s.poly([(x, cy + 200), (x + 420, cy - 120), (x + 420, cy + 260)], (230, 220, 160, 60))
        s.rect([x - 60, cy + 180, x + 20, cy + 220], (40, 40, 44), r=8)
        s.circ(x - 70, cy + 200, 30, N.SKIN)
    elif prop == 'cua_so_den':  # ô cửa phòng khách sáng đèn một lúc rồi tắt
        s.rect([90, 380, 990, 1220], (26, 32, 44))
        planks(s, 90, 380, 990, 1220, (44, 40, 38), 70)
        on = u < float(b.get('off', 2.2))
        s.rect([cx - 230, cy - 260, cx + 230, cy + 200], (30, 26, 24))
        s.rect([cx - 205, cy - 235, cx + 205, cy + 175], (250, 214, 130) if on else (14, 18, 26))
        if on:
            s.rect([cx - 60, cy - 120, cx + 40, cy + 175], (90, 70, 50))  # bóng người sau rèm
            s.circ(cx - 10, cy - 160, 48, (90, 70, 50))
        s.line([(cx, cy - 235), (cx, cy + 175)], (30, 26, 24), 14)
        s.line([(cx - 205, cy - 30), (cx + 205, cy - 30)], (30, 26, 24), 14)
        s.text((cx, cy + 300), 'PHÒNG KHÁCH • VÂN', 36, (230, 220, 200), 'Bold', 'mm')
    else:
        _prop0(s, prop, u)


N.prop_draw = prop_draw
_ins0 = N.draw_insert


def draw_insert(beat, u):
    CUR['beat'] = beat
    img = _ins0(beat, u)
    return fx(img, beat, u)


N.draw_insert = draw_insert

# ================================================================ hiệu ứng
_stage0 = N.compose_stage


def fx(img, beat, t):
    fl = beat.get('fx') or []
    if not fl:
        return img.convert('RGB')
    img = img.convert('RGBA')
    W, H = img.size
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if 'rain' in fl:
        rr = random.Random(int(t * 30) % 3)
        for k in range(260):
            x = rr.randint(-100, W); y = rr.randint(0, H)
            d.line([(x, y), (x + 14, y + 52)], fill=(170, 190, 220, 70), width=2)
    if 'smoke' in fl:
        rr = random.Random(11)
        for k in range(18):
            bx = rr.randint(0, W); by = rr.randint(300, 1300)
            r = rr.randint(120, 260)
            x = bx + math.sin(t * 0.4 + k) * 60; y = by - (t * 30 + k * 40) % 400
            d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=(150, 152, 156, 26))
    if 'alarm' in fl:
        a = int(60 * (0.5 + 0.5 * math.sin(t * 7)))
        d.rectangle([0, 0, W, H], fill=(200, 20, 20, a))
    if 'police' in fl:
        a = 0.5 + 0.5 * math.sin(t * 5)
        d.rectangle([0, 0, W, H], fill=(int(200 * a), 30, int(200 * (1 - a)), 40))
    if 'fog' in fl:
        for k in range(7):
            y = 500 + k * 120 + math.sin(t * 0.5 + k) * 20
            x = (t * 40 + k * 230) % (W + 600) - 300
            d.ellipse([x - 420, y - 60, x + 420, y + 60], fill=(200, 210, 220, 34))
    if 'flash' in fl and t < 0.35:
        d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(150 * (1 - t / 0.35))))
    if 'blue' in fl:
        d.rectangle([0, 0, W, H], fill=(40, 70, 130, 70))
    img = Image.alpha_composite(img, lay)
    if 'cctv' in fl:
        g = img.convert('L').convert('RGBA')
        gd = ImageDraw.Draw(g)
        for y in range(0, H, 6):
            gd.line([(0, y), (W, y)], fill=(0, 0, 0, 60))
        gd.text((120, 520), beat.get('ts', '21:21:04'), font=F(40, 'Mono'), fill=(255, 255, 255, 255))
        gd.text((880, 520), '● REC', font=F(34, 'Mono'), fill=(255, 60, 60, 255))
        img = g
    return img.convert('RGB')


def compose_stage(beat, t_in, dur, part_n):
    img = _stage0(beat, t_in, dur, part_n)
    return fx(img, beat, t_in).convert('RGB')


N.compose_stage = compose_stage


# ================================================================ nhãn góc (bản dọc)
_ov_init0 = N.Overlay.__init__


def _ov_init(self, spec):
    _ov_init0(self, spec)
    if spec.get('pn'):
        self.pn = str(spec['pn'])


N.Overlay.__init__ = _ov_init


# ================================================================ giọng nhiều đoạn mỗi câu
# W87 tách câu theo dấu phẩy: spec "voice_parts" = mỗi câu một danh sách [url, nghỉ_sau]; các đoạn
# của một câu được nối với khoảng lặng của W87 (giới hạn 0.12–0.5 s), nghỉ giữa câu lấy từ đoạn cuối.
_tl0 = N.timeline
R2 = ('https://896eb8154c6160673682391ce63bc791.r2.cloudflarestorage.com/everai/audio/audio_file/{id}.mp3'
      '?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=80ba990a2028a10577f0a898bf6717ce%2F{d}%2Fauto%2Fs3%2Faws4_request'
      '&X-Amz-Date={ts}&X-Amz-Expires=259200&X-Amz-SignedHeaders=host&X-Amz-Signature={sig}')


def _vp_url(part):
    """[url, nghỉ] hoặc dạng gọn [id, X-Amz-Date, chữ ký, nghỉ] của link R2 EverAI (spec dispatch < 64 KB)."""
    if len(part) == 2:
        return part[0]
    return R2.format(id=part[0], d=part[1][:8], ts=part[1], sig=part[2])


PARTS = {}


def timeline(spec, dry):
    vp = spec.get('voice_parts')
    if dry or not vp:
        return _tl0(spec, dry)
    import os
    import numpy as np
    n = len(spec['sents'])
    assert len(vp) == n, f'voice_parts {len(vp)} khac so cau {n}'
    tempo = float(spec.get('tempo') or 0.9)
    voices, durs, pauses = [], [], []
    for i in range(n):
        segs = []
        offs, acc = [], 0
        for k, part in enumerate(vp[i]):
            url, pz = _vp_url(part), part[-1]
            pth = N.fetch(url, os.path.join(N.WORK, f'v{i:03d}_{k:02d}.mp3'))
            a = N.trim_sil(N.decode(pth, tempo=tempo))
            offs.append(acc / 44100); acc += len(a)
            segs.append(a)
            if k < len(vp[i]) - 1:
                z0 = np.zeros(int(44100 * min(max(float(pz), 0.12), 0.5)), np.float32)
                segs.append(z0); acc += len(z0)
        PARTS[i] = offs
        a = np.concatenate(segs).astype(np.float32)
        voices.append(a); durs.append(len(a) / 44100)
        pauses.append(float(vp[i][-1][-1]))
    starts, t = [], 0.7
    bt = spec.get('beats') or []
    for i in range(n):
        starts.append(t)
        p = min(max(pauses[i], 0.55), 1.1)
        if spec['sents'][i].rstrip().endswith('?'):
            p += 0.35
        if i + 1 < len(bt) and (bt[i + 1].get('bg') != bt[i].get('bg') or bt[i + 1].get('type') != bt[i].get('type')) and not bt[i + 1].get('cont'):
            p += 0.15
        t += durs[i] + p
    end_at = t + 0.2
    return starts, durs, voices, end_at, end_at + 2.6


N.timeline = timeline


# ================================================================ KHỔ NGANG 16:9 (spec "format": "h")
# Thế giới vẫn vẽ ở khổ dọc 1080x1920 như mọi tập CCK; bản ngang cắt dải 1080x1080 giữa khung
# (y 380–1460: chứa nhân vật, vật chứng, bảng), đặt giữa khung 1920x1080, hai bên là chính khung hình
# phóng to, làm mờ và tối. Chữ (tiêu đề, nhãn, thẻ, phụ đề, bìa, màn cuối) vẽ lại theo bố cục ngang.
HW, HH = 1920, 1080
CROP_Y = 380


class OverlayH:
    def __init__(self, spec):
        self.spec = spec
        self.series = str(spec.get('series') or '').upper()
        self.pn = str(spec.get('pn') or f"{spec.get('code', '')} • {spec.get('badge', '')}").strip(' •')
        self.keys = [k.lower() for k in (spec.get('keys') or [])]

    def title_big(self, d, a):
        if a <= 0:
            return
        d.rectangle([0, 0, HW, 150], fill=(8, 10, 14, int(150 * a)))
        d.text((HW / 2, 58), self.series, font=F(56, 'ExtraBold'), fill=(236, 230, 216, int(255 * a)), anchor='mm')
        d.text((HW / 2, 112), self.pn, font=F(30, 'Bold'), fill=(240, 196, 70, int(255 * a)), anchor='mm')
        d.line([(0, 150), (HW, 150)], fill=(200, 40, 40, int(220 * a)), width=3)

    def label_small(self, d, a):
        if a <= 0:
            return
        d.rectangle([56, 40, 61, 72], fill=(200, 40, 40, int(255 * a)))
        d.text((76, 56), self.pn, font=F(28, 'Bold'), fill=(214, 210, 200, int(230 * a)), anchor='lm')

    def typed_label(self, d, txt, k):
        if not txt:
            return
        n = int(len(txt) * min(1, k))
        d.text((76, 96), txt[:n].upper(), font=F(26, 'Mono'), fill=(220, 186, 90, 235), anchor='lm')

    def cards(self, d, cards, k):
        y = 40
        for i, c in enumerate(cards[:2]):
            if isinstance(c, str):
                c = {'t': c}
            t = str(c.get('t', '')).upper()
            red = bool(c.get('red'))
            f = F(40, 'ExtraBold')
            while d.textlength(t, font=f) > 900 and f.size > 26:
                f = F(f.size - 2, 'ExtraBold')
            tw = d.textlength(t, font=f)
            kk = ease((k - i * 0.25) / 0.3)
            if kk <= 0:
                continue
            a = int(255 * kk)
            x0 = HW / 2 - tw / 2 - 26; x1 = HW / 2 + tw / 2 + 26
            yy = y + (1 - kk) * 16
            d.rounded_rectangle([x0, yy, x1, yy + 64], radius=6, fill=(RED + (a,)) if red else (12, 14, 18, int(225 * kk)))
            d.text((HW / 2, yy + 32), t, font=f, fill=(255, 246, 236, a) if red else (YEL + (a,)), anchor='mm')
            y += 76

    def subtitle(self, d, sent, t_in, dur, wt):
        words = sent.split()
        if not words:
            return
        f = F(52, 'Bold')
        lines = N.wrap(words, f, 1500, d)
        chunks, i = [], 0
        while i < len(lines):
            chunks.append(lines[i:i + 2]); i += 2
        cur = sum(1 for x in wt if t_in >= x) - 1
        norm = [w.lower().strip('.,!?…:;"“”()') for w in words]
        hl = set()
        for kk in self.keys:
            kw = kk.split()
            for i0 in range(len(norm) - len(kw) + 1):
                if norm[i0:i0 + len(kw)] == kw:
                    hl.update(range(i0, i0 + len(kw)))
        idx, acc = 0, 0
        for ci, ch in enumerate(chunks):
            nn = sum(len(l) for l in ch)
            if cur < acc + nn:
                idx = ci; break
            acc += nn
            idx = ci
        acc = sum(sum(len(l) for l in ch) for ch in chunks[:idx])
        ch = chunks[idx]
        lh = 66
        y = 1036 - len(ch) * lh
        d.rectangle([0, y - 18, HW, HH], fill=(0, 0, 0, 90))
        wi = acc
        for ln in ch:
            tw = d.textlength(' '.join(ln), font=f)
            x = HW / 2 - tw / 2
            for w in ln:
                col = YEL if (wi == cur or wi in hl) else N.CREAM
                d.text((x + 3, y + 4), w, font=f, fill=(0, 0, 0, 200))
                d.text((x, y), w, font=f, fill=col + (255,), stroke_width=2, stroke_fill=(10, 10, 12, 255))
                x += d.textlength(w + ' ', font=f)
                wi += 1
            y += lh

    def end_card(self, im, k):
        d = ImageDraw.Draw(im)
        txt = str(self.spec.get('end_text') or 'CÒN TIẾP')
        a = int(255 * ease(k / 0.4))
        f = F(84, 'Black')
        d.text((HW / 2, 510), txt, font=f, fill=(246, 242, 236, a), anchor='mm')
        tw = d.textlength(txt, font=f)
        d.line([(HW / 2 - tw / 2 * ease(k / 0.6), 580), (HW / 2 + tw / 2 * ease(k / 0.6), 580)], fill=(200, 40, 40, a), width=6)

    def draw(self, im, ctx):
        d = ImageDraw.Draw(im, 'RGBA')
        t = ctx['t']
        tb = ctx['title_until']
        if t < tb:
            self.title_big(d, 1.0 if t < tb - 0.4 else (tb - t) / 0.4)
        else:
            self.label_small(d, min(1, (t - tb) / 0.4))
            self.typed_label(d, ctx.get('label'), ctx['t_in'] / 0.8)
        if ctx.get('cards'):
            self.cards(d, ctx['cards'], ctx['t_in'] / 1.0 if not ctx.get('cont_cards') else 9)
        if ctx.get('sent') is not None:
            self.subtitle(d, ctx['sent'], t, ctx['dur'], ctx['wt'])


def to_h(img):
    """khung dọc 1080x1920 → khung ngang 1920x1080."""
    from PIL import ImageFilter, ImageEnhance
    img = img.convert('RGB')
    small = img.resize((270, 480))
    bg = small.crop((0, int(CROP_Y / 4), 270, int(CROP_Y / 4) + 152)).resize((480, 270)).filter(ImageFilter.GaussianBlur(6))
    bg = ImageEnhance.Brightness(bg).enhance(0.45).resize((HW, HH), Image.BILINEAR)
    mid = img.crop((0, CROP_Y, 1080, CROP_Y + 1080))
    bg.paste(mid, (420, 0))
    d = ImageDraw.Draw(bg, 'RGBA')
    for k in range(40):  # mép mềm
        a = int(150 * (1 - k / 40))
        d.line([(420 + k, 0), (420 + k, HH)], fill=(0, 0, 0, a))
        d.line([(1499 - k, 0), (1499 - k, HH)], fill=(0, 0, 0, a))
    return bg


def cover_h(spec, base):
    im = Image.alpha_composite(base.convert('RGBA'), Image.new('RGBA', (HW, HH), (6, 8, 12, 170)))
    d = ImageDraw.Draw(im)
    lines = str(spec.get('hook') or spec.get('series') or '').split('|')
    lh = 120
    y0 = 560 - len(lines) * lh / 2
    badge = spec.get('badge') or ''
    fb = F(40, 'ExtraBold')
    bw = d.textlength(badge, font=fb)
    d.rounded_rectangle([HW / 2 - bw / 2 - 28, y0 - 110, HW / 2 + bw / 2 + 28, y0 - 46], radius=32, fill=RED)
    d.text((HW / 2, y0 - 78), badge, font=fb, fill=(255, 244, 232), anchor='mm')
    for i, l in enumerate(lines):
        ff = F(104, 'Black')
        while d.textlength(l, font=ff) > 1600 and ff.size > 50:
            ff = F(ff.size - 6, 'Black')
        N.text_outline(d, (HW / 2, y0 + i * lh + lh / 2), l, ff, YEL, sw=7)
    sub = spec.get('cover_sub') or ''
    if sub:
        N.text_outline(d, (HW / 2, y0 + len(lines) * lh + 50), sub, F(42, 'Bold'), (246, 242, 232), sw=4)
    return im.convert('RGB')


_FR = None


def _render_frame(f):
    return _FR(f / N.FPS).tobytes()


# Pool gửi hàm theo tên: gắn vào __main__ (noir.py) để tiến trình con tìm thấy
_render_frame.__module__ = '__main__'
N._render_frame = _render_frame


def main_h():
    return main_any(_spec_format())


def main_any(fmt):
    import os, json, subprocess, sys
    dry = os.environ.get('DRY') == '1'
    OUT, WORK, FPS = N.OUT, N.WORK, N.FPS
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    spec = N.load_spec()
    sents, beats = spec['sents'], spec['beats']
    n = len(sents)
    starts, durs, voices, end_at, total = N.timeline(spec, dry)
    HZ = fmt == 'h'
    FW, FH = (HW, HH) if HZ else (N.W, N.H)
    print(json.dumps({'sentences': n, 'duration': round(total, 2), 'format': '16:9' if HZ else '9:16'}, ensure_ascii=False), flush=True)
    wts = [N.word_times(s, starts[i], durs[i]) for i, s in enumerate(sents)]
    first_bg = beats[0].get('bg')
    title_until = 9.0
    for i in range(1, n):
        if beats[i].get('bg') != first_bg or beats[i].get('type', 'stage') != 'stage':
            title_until = min(9.0, starts[i]); break
    title_until = max(title_until, 3.0)
    vig = N.vignette_layer()
    ov = OverlayH(spec) if HZ else N.Overlay(spec)
    import numpy as np
    rng = np.random.default_rng(1)
    grain = [Image.fromarray(np.clip(rng.normal(0, 7, (FH // 2, FW // 2)) + 128, 0, 255).astype(np.uint8), 'L').resize((FW, FH)) for _ in range(4)]
    beat_start = [0.0] + [starts[i] - 0.12 for i in range(1, n)]
    if os.environ.get('TL_OUT'):  # chỉ xuất mốc thời gian cho máy vẽ 3D
        json.dump({'starts': starts, 'durs': durs, 'beat_start': beat_start, 'end_at': end_at, 'total': total, 'fps': FPS},
                  open(os.environ['TL_OUT'], 'w'))
        return
    CUTS.clear()
    for i in range(n if spec.get('cuts') else 0):  # Nhật chê cắt giật 20/12: tắt mặc định
        CUTS[i] = make_cuts(i, sents[i], starts[i] - beat_start[i], durs[i],
                            ((beat_start[i + 1] if i + 1 < n else end_at) - beat_start[i]))
    chain0 = []
    for i in range(n):
        chain0.append(chain0[-1] if (i and beats[i].get('_cont')) else i)
    cover_img = {}

    F3 = spec.get('frames3d')
    meta3 = json.load(open(os.path.join(F3, 'meta.json'))) if F3 and os.path.exists(os.path.join(F3, 'meta.json')) else None

    vigh = None
    if HZ and F3:
        yy, xx = np.mgrid[0:HH, 0:HW].astype(np.float32)
        v = ((xx - HW / 2) / (HW * 0.62)) ** 2 + ((yy - HH * 0.45) / (HH * 0.75)) ** 2
        a = np.maximum(np.clip((v - 0.4) * 190, 0, 220), np.clip((yy - HH * 0.78) / (HH * 0.22), 0, 1) * 170)
        lay = np.zeros((HH, HW, 4), np.uint8); lay[..., 0] = 6; lay[..., 1] = 8; lay[..., 2] = 12; lay[..., 3] = a.astype(np.uint8)
        vigh = Image.fromarray(lay, 'RGBA')

    def cctv_look(img, b):
        """camera an ninh: đen trắng, vạch quét, giờ, REC, tên camera, dòng ghi chú."""
        w_, h_ = img.size
        u = min(w_, h_) / 1080.0
        g = img.convert('L').convert('RGBA')
        gd = ImageDraw.Draw(g)
        for y in range(0, h_, 6):
            gd.line([(0, y), (w_, y)], fill=(0, 0, 0, 55))
        top = int(h_ * 0.195) if not HZ else int(h_ * 0.2)
        gd.text((int(60 * u) + 40, top), 'CAM ' + str(b.get('txt') or ''), font=F(int(40 * u), 'Mono'), fill=(255, 255, 255, 255))
        gd.text((w_ - int(60 * u) - 40, top), '● REC', font=F(int(36 * u), 'Mono'), fill=(255, 60, 60, 255), anchor='ra')
        gd.text((int(60 * u) + 40, top + int(56 * u)), str(b.get('ts') or ''), font=F(int(44 * u), 'Mono'), fill=(255, 255, 255, 255))
        if b.get('txt2'):
            ff = F(int(38 * u), 'Bold'); tw = gd.textlength(str(b['txt2']), font=ff)
            yb = int(h_ * 0.58) if not HZ else int(h_ * 0.74)
            gd.rectangle([w_ / 2 - tw / 2 - 20, yb - 34, w_ / 2 + tw / 2 + 20, yb + 34], fill=(0, 0, 0, 170))
            gd.text((w_ / 2, yb), str(b['txt2']), font=ff, fill=(255, 255, 255, 255), anchor='mm')
        for (cx_, cy_, sx, sy) in ((40, 40, 1, 1), (w_ - 40, 40, -1, 1), (40, h_ - 40, 1, -1), (w_ - 40, h_ - 40, -1, -1)):
            gd.line([(cx_, cy_), (cx_ + 70 * sx, cy_)], fill=(255, 255, 255, 200), width=4)
            gd.line([(cx_, cy_), (cx_, cy_ + 70 * sy)], fill=(255, 255, 255, 200), width=4)
        return g.convert('RGB')

    def scene3d(i, t):
        """khung 3D (Blender) + chỉnh màu + mưa/khói/sương + nhãn vật chứng; chữ màn hình làm sau như cũ.
        bản ngang đọc khung 3D ngang riêng (frames3d_h), không cắt từ khung dọc."""
        from PIL import ImageEnhance
        b = beats[i]
        f = int(round(t * FPS))
        pth = os.path.join(F3, f'f_{f:05d}.jpg')
        k = f
        while not os.path.exists(pth) and k > 0:
            k -= 1; pth = os.path.join(F3, f'f_{k:05d}.jpg')
        w_, h_ = (HW, HH) if HZ else (W, H)
        img = Image.open(pth).convert('RGB').resize((w_, h_), Image.BICUBIC)
        night = meta3['night'][i] if meta3 else True
        img = ImageEnhance.Contrast(img).enhance(1.18)
        img = ImageEnhance.Color(img).enhance(1.35)
        if night:
            img = ImageEnhance.Brightness(img).enhance(0.92)
            img = Image.blend(img, Image.new('RGB', (w_, h_), (20, 40, 80)), 0.1)
        else:
            img = ImageEnhance.Brightness(img).enhance(1.12)
            img = Image.blend(img, Image.new('RGB', (w_, h_), (255, 200, 120)), 0.07)
        t_in = t - beat_start[i]
        img = fx(img, b, t_in)
        if b.get('prop') == 'cctv':
            img = cctv_look(img, b)
        if b.get('shake') and t_in < 0.6:
            kk = 1 - t_in / 0.6
            if HZ:
                z = 1.04; cw, ch = w_ / z, h_ / z
                ox = (w_ - cw) / 2 + math.sin(t * 90) * 14 * kk; oy = (h_ - ch) / 2 + math.cos(t * 77) * 10 * kk
                img = img.crop((int(ox), int(oy), int(ox + cw), int(oy + ch))).resize((w_, h_))
            else:
                img = N.apply_cam(img, 1.04, 540, 960, (math.sin(t * 90) * 14 * kk, math.cos(t * 77) * 10 * kk))
        if b.get('type') == 'insert':
            d = ImageDraw.Draw(img)
            ly = 1250 if not HZ else 230
            for txt, (x, y), bg in ((b.get('ev'), (150 if not HZ else 80, ly), (240, 200, 40)), (b.get('tag1'), ((930 if not HZ else HW - 80), ly), (236, 232, 220))):
                if txt and t_in > 0.3:
                    f_ = F(34 if not HZ else 36, 'ExtraBold'); tw = d.textlength(txt, font=f_)
                    x0 = max(60, min(w_ - 60 - tw - 40, x - (0 if x < w_ / 2 else tw + 40)))
                    d.rounded_rectangle([x0, y - 30, x0 + tw + 40, y + 30], 8, fill=bg)
                    d.text((x0 + 20, y), txt, font=f_, fill=(20, 20, 20), anchor='lm')
            if b.get('stamp'):
                ts = beat_start[i] + 0.6
                if t >= ts:
                    st = N.stamp_layer(str(b['stamp']), t - ts)
                    cx_, cy_ = (640, 900) if not HZ else (HW / 2 + 300, HH / 2 - 40)
                    img.paste(st, (int(cx_ - st.width / 2), int(cy_ - st.height / 2)), st)
        if HZ:
            return Image.alpha_composite(img.convert('RGBA'), vigh).convert('RGB')
        return img

    def raw_scene(i, t):
        if F3:
            return scene3d(i, t)
        b = beats[i]
        if shot_at(i, t - beat_start[i])[0] > 0 and not b.get('nocut'):
            # góc cắt cận: bỏ bảng tên và nhãn vật chứng (đã hiện ở góc đầu), để khỏi đè tiêu đề/phụ đề
            b = {k: v for k, v in b.items() if k not in ('ev', 'tag1', 'tag2')}
            for key in ('cast', 'extras'):
                if b.get(key):
                    b[key] = [{k: v for k, v in c.items() if k != 'tag'} for c in b[key]]
        j = chain0[i]
        t_in = t - beat_start[j]
        dur = (beat_start[i + 1] if i + 1 < n else end_at) - beat_start[j]
        typ = b.get('type', 'stage')
        if typ == 'insert':
            img = N.draw_insert(b, t_in)
        elif typ == 'board':
            img = N.compose_board(b, t_in, dur)
        else:
            img = N.compose_stage(b, t_in, dur, spec.get('part', 1))
        z, cx, cy = N.cam_params(b, t_in, dur)
        if typ != 'stage':
            kk = ease(min(1.0, t_in / max(dur, 1.0)))
            z = 1.0 + 0.14 * kk; cx, cy = 540 + 30 * (kk - 0.5), 880
        rot = 0.0
        si, tc = shot_at(i, t - beat_start[i])
        CUR['cut_t'] = tc
        if si > 0 and not b.get('nocut'):
            z, cx, cy, rot = director(b, i, si, tc, z, cx, cy)
        elif tc < 0.3:
            z *= 1.0 + 0.07 * (1 - ease(tc / 0.3))
        sh = (0, 0)
        if b.get('shake') and t - beat_start[i] < 0.6:
            k = 1 - (t - beat_start[i]) / 0.6
            sh = (math.sin(t * 90) * 14 * k, math.cos(t * 77) * 10 * k)
            z = max(z, 1.04)
        img = cam_rot(img, z, cx, cy, sh, rot)
        if typ == 'insert' and b.get('stamp'):
            k0 = int(b.get('stamp_s', 0))
            ts = (starts[min(n - 1, i + k0)] + 0.5) if k0 else (beat_start[i] + 0.6)
            if b.get('_cont') and not k0:
                ts = beat_start[j] + 0.6
            if t >= ts:
                st = N.stamp_layer(str(b['stamp']), t - ts)
                img.paste(st, (int(640 - st.width / 2), int(960 - st.height / 2)), st)
        if HZ:
            return to_h(Image.alpha_composite(img.convert('RGBA'), vig))
        return img

    def frame(t):
        if t >= end_at:
            im = Image.new('RGB', (FW, FH), (8, 9, 12))
            ov.end_card(im, t - end_at)
            return im
        i = 0
        for k in range(n):
            if t >= beat_start[k]:
                i = k
        img = raw_scene(i, t)
        if i > 0 and t - beat_start[i] < 0.2 and not beats[i].get('_cont') and beats[i].get('bg') != beats[i - 1].get('bg'):
            img = Image.blend(raw_scene(i - 1, t), img, (t - beat_start[i]) / 0.2)
        img = img.convert('RGBA')
        if not HZ:
            img = Image.alpha_composite(img, vig)
        g = grain[int(t * FPS) % 4]
        img = Image.composite(img, Image.new('RGBA', (FW, FH), (255, 255, 255, 255)), g.point(lambda v: 255 if v < 150 else 248))
        b = beats[i]
        j = chain0[i]
        ctx = dict(t=t, t_in=t - beat_start[i], title_until=title_until,
                   label=b.get('label') if not b.get('_cont') or beats[i - 1].get('label') != b.get('label') else None,
                   cards=b.get('cards'), cont_cards=b.get('_cont') and beats[i - 1].get('cards') == b.get('cards'),
                   sent=sents[i] if t >= starts[i] - 0.1 else (sents[i - 1] if i else None), dur=durs[i],
                   wt=wts[i] if t >= starts[i] - 0.1 else (wts[i - 1] if i else []))
        if b.get('_cont') and beats[i - 1].get('label') == b.get('label'):
            ctx['label'] = b.get('label'); ctx['t_in'] = t - beat_start[j]
        ov.draw(img, ctx)
        im = img.convert('RGB')
        if t < 0.2:
            if 'c' not in cover_img:
                cover_img['c'] = cover_h(spec, raw_scene(0, 0.0)) if HZ else N.cover_card(spec, raw_scene(0, 0.0).convert('RGBA'))
            im = cover_img['c'] if t < 0.14 else Image.blend(cover_img['c'], im, (t - 0.14) / 0.06)
        return im

    at = os.environ.get('FRAMES_AT')
    if dry or at:
        pts = [float(x) for x in (at or '0.05,3,10').split(',') if x.strip()]
        for p in pts:
            frame(min(p, total - 0.05)).save(os.path.join(OUT, f'at_{p:g}.png'))
        json.dump({'total': total, 'starts': starts, 'durs': durs}, open(os.path.join(OUT, 'timeline.json'), 'w'))
        if dry:
            return
    wav = os.path.join(WORK, 'mix.wav')
    N.build_audio(spec, starts, durs, voices, end_at, total, wav, beats)
    nfr = int(total * FPS)
    dst = os.path.join(OUT, 'out.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{FW}x{FH}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'),
           '-crf', '20', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100',
           '-shortest', '-movflags', '+faststart', dst]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc_at = sorted(set([0] + [int(nfr * k / 11) for k in range(1, 12)]))
    qc = []
    global _FR
    _FR = frame
    import multiprocessing as mp
    nproc = max(1, min(8, (os.cpu_count() or 2)))
    qs = (480, 270) if HZ else (270, 480)
    with mp.get_context('fork').Pool(nproc) as pool:
        for f, buf in enumerate(pool.imap(_render_frame, range(nfr), chunksize=4)):
            p.stdin.write(buf)
            if f in qc_at:
                qc.append(Image.frombytes('RGB', (FW, FH), buf).resize(qs))
            if f % 300 == 0:
                print(f'frame {f}/{nfr} ({nproc} tien trinh)', flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit('ffmpeg loi')
    cols = 4 if HZ else 6
    sheet = Image.new('RGB', (qs[0] * cols, qs[1] * (12 // cols)))
    for k, q in enumerate(qc[:12]):
        sheet.paste(q, ((k % cols) * qs[0], (k // cols) * qs[1]))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print(f'ok {total:.1f} {nfr} frames', flush=True)


def _spec_format():
    import os, json
    s = os.environ.get('SPEC_JSON', '')
    try:
        raw = open(s, encoding='utf-8').read() if s and os.path.exists(s) else s
        sp = json.loads(raw)
        if isinstance(sp, str):
            sp = json.loads(sp)
        return str(sp.get('format') or 'v')
    except Exception:
        return 'v'


# mọi spec có plugin hsba: dựng song song nhiều tiến trình (bản ngang 7 phút vượt 50 phút nếu chạy 1 luồng)
N.main = main_h



# ================================================================ chuyển động mạnh hơn (Nhật chê nhân vật đứng yên, 20/12)
_pose_amp0 = N.pose_for


def pose_amp(act, u, dur, ph=0.0):
    P = _pose_amp0(act, u, dur, ph)
    if act in ('walk', 'run', 'sneak', 'flee', 'exit', 'enter'):
        return P
    P['by'] = P.get('by', 0) * 1.8 - 4 * abs(math.sin(u * 1.6 + ph))
    P['bx'] = P.get('bx', 0) + 7 * math.sin(u * 1.2 + ph)
    P['tilt'] = P.get('tilt', 0) * 1.5 + 3.5 * math.sin(u * 1.05 + ph)
    P['hx'] = P.get('hx', 0) * 1.5 + 3 * math.sin(u * 0.8 + ph)
    P['hy'] = P.get('hy', 0) * 1.4
    if act in ('talk', 'argue'):
        P['aR'] = P['aR'] * 1.3 + 15 * math.sin(u * 3.1 + ph)
        P['aL'] = P['aL'] + 30 * abs(math.sin(u * 2.3 + ph))
    elif act in ('look', 'wait', 'sad', 'stand', 'tremble'):
        P['aL'] = P['aL'] + 12 * math.sin(u * 1.4 + ph)
        P['aR'] = P['aR'] + 12 * math.sin(u * 1.4 + ph + 1)
    return P


N.pose_for = pose_amp
_cam0 = N.cam_params


def cam_params(beat, t_in, dur):
    """máy quay luôn chạy: đẩy mạnh hơn + lia ngang; thêm 'pan:x0>x1' và 'push:x,y' (đẩy từ toàn sang cận)."""
    cam = str(beat.get('cam') or 'wide')
    k = ease(min(1.0, t_in / max(dur, 1.0)))
    if cam.startswith('pan:'):
        a, b = cam[4:].split('>')
        return 1.3, float(a) + (float(b) - float(a)) * k, 1000
    if cam.startswith('push:'):
        x, y = [float(v) for v in cam[5:].split(',')]
        z = 1.0 + 0.7 * k
        return z, 540 + (x - 540) * k, 960 + (y - 960) * k
    z, cx, cy = _cam0(beat, t_in, dur)
    z0 = z / (1.0 + 0.035 * min(1.0, t_in / max(dur, 1.0)))
    sg = 1 if (len(str(beat.get('bg', ''))) + len(beat.get('cast') or [])) % 2 else -1
    return z0 * (1.0 + 0.12 * k), cx + sg * 50 * (k - 0.5), cy


N.cam_params = cam_params


# ================================================================ ĐẠO DIỄN CẮT CẢNH (Nhật gửi video mẫu 20/12: cắt mỗi 1–1,5 s,
# cận mặt rất to, góc nghiêng, nhân vật vung tay lớn). Mỗi câu tự chia 2–4 góc máy theo từng cụm lời (dấu phẩy),
# cụm dài > 2,4 s thì chia đôi. Góc 0 = cam của beat; góc sau: cận mặt người nói, phản ứng người kia, trung cảnh nghiêng.
CUTS = {}
SPEAK = ('talk', 'argue', 'point', 'shake_head', 'nod', 'phone', 'give', 'shock', 'roast', 'wipe', 'stir', 'cough', 'read')
HEAD_Y = 930


def make_cuts(i, sent, lead, dur, span):
    offs = PARTS.get(i)
    if not offs:  # chạy thử: ước theo số chữ mỗi cụm
        parts = [x for x in re.split(r'(?<=[,:;])\s+', sent) if x.strip()]
        tot = sum(len(x.split()) for x in parts) or 1
        offs, acc = [], 0
        for x in parts:
            offs.append(dur * acc / tot); acc += len(x.split())
    cuts = [lead + o for o in offs[1:]]
    pts = [0.0] + cuts + [span]
    out = []
    for a, b in zip(pts[:-1], pts[1:]):
        if a > 0:
            out.append(a)
        if b - a > 2.4:  # cụm dài: chia thêm
            k = int((b - a) / 1.6)
            for j in range(1, k + 1):
                c = a + (b - a) * j / (k + 1)
                if span - c > 0.8:
                    out.append(c)
    return sorted(c for c in out if 0.7 < c < span - 0.6)


def shot_at(i, ts):
    cs = CUTS.get(i) or []
    k = 0; last = 0.0
    for c in cs:
        if ts >= c:
            k += 1; last = c
    return k, ts - last


def _speaker(cast):
    for c in cast:
        a = str(c.get('act', '')).split('>')[-1]
        if a in SPEAK:
            return c
    return cast[0]


def director(b, i, si, tc, z, cx, cy):
    """góc máy thứ si của câu i; tc = thời gian từ lúc cắt."""
    typ = b.get('type', 'stage')
    pun = 1.0 + 0.06 * (1 - ease(min(1.0, tc / 0.25)))  # giật nhẹ khi cắt
    drift = min(tc, 3.0)
    sg = -1 if (i + si) % 2 else 1
    if typ == 'board':
        pos = (b.get('board') or {}).get('pos') or [[540, 700]]
        px, py = pos[(si - 1) % len(pos)]
        return 1.9 * pun + 0.03 * drift, px, py + 120, sg * 2.0
    if typ == 'insert':
        if si % 2 == 1:
            return 1.45 * pun + 0.04 * drift, 540 + sg * 50, 660, sg * 2.5
        return 1.3 * pun + 0.03 * drift, 540 - sg * 40, 640, -sg * 1.5
    cast = b.get('cast') or []
    if not cast:  # cảnh không người: lia sang các góc của bối cảnh
        xs = [300, 780, 540]
        return 1.45 * pun + 0.04 * drift, xs[si % 3] + sg * 20 * drift, 900 + (si % 2) * 120, sg * 2.5
    sp = _speaker(cast)
    others = [c for c in cast if c is not sp]
    mode = (si - 1) % 3
    if mode == 0 or not others and mode != 2:  # cận mặt người nói
        x = float(sp.get('x', 540))
        return 2.25 * pun + 0.04 * drift, x + sg * 30, 1080, sg * 3.5
    if mode == 1 and others:  # phản ứng của người còn lại
        o = others[si % len(others)]
        return 2.0 * pun + 0.04 * drift, float(o.get('x', 540)), 1090, -sg * 3.0
    # trung cảnh nghiêng, thấp (góc từ dưới lên)
    x = sum(float(c.get('x', 540)) for c in cast) / len(cast)
    return 1.55 * pun + 0.04 * drift, x + sg * 60, 1060, sg * 4.0


def cam_rot(img, z, cx, cy, shake=(0, 0), rot=0.0):
    if abs(rot) < 0.05:
        return N.apply_cam(img, z, cx, cy, shake)
    r = math.radians(rot)
    co, sn = math.cos(r), math.sin(r)
    need = co + (H / W) * abs(sn)  # phóng đủ để không lộ mép khi nghiêng
    z = max(z, need * 1.02)
    zf = z / need
    hw, hh = W / (2 * zf), H / (2 * zf)
    cx = min(max(cx, hw), W - hw) + shake[0]
    cy = min(max(cy, hh), H - hh) + shake[1]
    a, bb = co / z, sn / z
    d, e = -sn / z, co / z
    c0 = cx - a * W / 2 - bb * H / 2
    f0 = cy - d * W / 2 - e * H / 2
    return img.transform((W, H), Image.AFFINE, (a, bb, c0, d, e, f0), resample=Image.BILINEAR)


_pose_cut0 = N.pose_for


def pose_cut(act, u, dur, ph=0.0):
    """mỗi lần cắt: nhân vật nhún mạnh + vung tay (như video mẫu, người diễn bằng cả thân)."""
    P = _pose_cut0(act, u, dur, ph)
    if act in ('walk', 'run', 'sneak', 'flee', 'exit', 'enter'):
        return P
    tc = CUR.get('cut_t', 9.0)
    k = math.exp(-tc * 5.0)
    P['by'] = P.get('by', 0) - 26 * k * abs(math.sin(tc * 14))
    if act in SPEAK:
        P['aR'] = P['aR'] + 55 * k + 22 * math.sin(u * 4.2 + ph)
        P['aL'] = P['aL'] + 30 * k
        P['tilt'] = P.get('tilt', 0) + 6 * math.sin(u * 2.4 + ph)
    else:
        P['tilt'] = P.get('tilt', 0) + 8 * k
    return P


N.pose_for = pose_cut
