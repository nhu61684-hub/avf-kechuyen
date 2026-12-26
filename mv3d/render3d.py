"""Dựng khung 3D cho một spec (sents + beats, chuẩn kịch bản CCK/HSBA) theo mốc thời gian đã tính.
python3 -m mv3d.render3d SPEC.json TL.json OUTDIR [frame_from frame_to step]
Ra OUTDIR/f_00000.jpg … (mỗi khung = t*FPS). Chữ, phụ đề, mưa/khói, âm thanh do máy ghép (noir + plugin) làm sau."""
import json
import math
import os
import sys
import time
import bpy
from mathutils import Vector
from .core import reset, box, cyl, sphere, torus, empty, img_plane, mat, ease
from .sets import BUILDERS, tex, font
from .chars import make_char, LOOKS
from . import anim
from . import evid

RES = (int(os.environ.get('RW', 540)), int(os.environ.get('RH', 960)))
GAP = 300.0
INSERT_SET = {'may_rang_panel': 'xuong_rang', 'trong_rang': 'xuong_rang', 'kinh_gong': 'xuong_rang', 'ho_so': 'phong_ho_so',
              'tap_giay': 'phong_an', 'thia': 'phong_an', 'dt_gam_ban': 'phong_an', 'noi_canh': 'phong_an',
              'phieu_rang': 'xuong_rang_ngay', 'khay_nguoi': 'xuong_rang_ngay', 'gia_qua_can': 'xuong_rang_ngay',
              'cctv': 'cong_trai', 'cua_so_den': 'hien', 'phieu_kiem_nghiem': 'phong_ho_so', 'hop_dong_xe': 'phong_ho_so',
              'app_taxi': 'phong_ho_so', 'video_call': 'phong_ho_so', 'tui_ca_phe': 'phong_ho_so', 'timeline': 'phong_ho_so'}
DESK = ('phieu_kiem_nghiem', 'hop_dong_xe', 'app_taxi', 'video_call', 'tui_ca_phe')
STAGE_Y = {'kho_go': 0.6, 'de_song': 0.5, 'de_song_dem': 0.5, 'ben_dem': 0.5, 'pho_kinh': 0.5, 'pho_kinh_dem': 0.5, 'bo_song': 0.5, 'bo_song_ngay': 0.5, 'leu_chi_huy': 0.6, 'trai_tong': 0.3, 'trai_tong_ngay': 0.3, 'dien': 0.8, 'xuong_rang': 0.6, 'xuong_rang_ngay': 0.6, 'phong_an': 2.4, 'cong_trai': 3.0, 'phong_khach2': 1.2, 'doi_cau_dat': 8.0,
           'hien': 0.8, 'phong_ho_so': 1.5, 'hien_sang': 0.8, 'van_phong': 0.3, 'bep': -0.4, 'kho_hang': -0.3}
SEATED = {'phong_an'}


def X(x2d):
    return (float(x2d) - 540.0) / 105.0


def look_at(cam, pos, tgt):
    cam.location = pos
    cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()


class Director:
    def __init__(self, spec, tl):
        self.spec, self.tl = spec, tl
        self.sents = spec['sents']
        # beat 'cont' kế thừa beat trước, thời gian tính từ đầu chuỗi (giống noir.load_spec)
        self.beats, self.chain = [], []
        for i, b in enumerate(spec['beats']):
            if b.get('cont') and self.beats:
                nb = dict(self.beats[-1]); nb.update({k: v for k, v in b.items() if k != 'cont'}); nb['_cont'] = True
                self.beats.append(nb); self.chain.append(self.chain[-1])
            else:
                self.beats.append(b); self.chain.append(i)
        self.n = len(self.sents)
        self.fps = tl.get('fps', 30)
        self.bs = tl['beat_start']
        self.end_at = tl['end_at']
        # bối cảnh mỗi câu (insert dùng bối cảnh của vật; insert máy rang theo ngày/đêm của cảnh trước)
        self.setname = []
        last = 'xuong_rang'
        for b in self.beats:
            typ = b.get('type', 'stage')
            if typ == 'stage':
                nm = b.get('bg') or last
                last = nm
            elif typ == 'board':
                nm = 'phong_ho_so'
            else:
                nm = INSERT_SET.get(b.get('prop'), 'phong_ho_so')
                if b.get('prop') == 'cctv' and str(b.get('txt')) == 'KHO':
                    nm = 'kho_hang'
                if nm.startswith('xuong_rang') and last.startswith('xuong_rang'):
                    nm = last
            self.setname.append(nm)
        reset()
        sc = bpy.context.scene
        self.sc = sc
        self.S = {}
        self.coll = {}
        vl = bpy.context.view_layer
        for k, nm in enumerate(sorted(set(self.setname))):
            if nm in BUILDERS:
                col = bpy.data.collections.new('set_' + nm)
                sc.collection.children.link(col)
                vl.active_layer_collection = vl.layer_collection.children[col.name]
                self.S[nm] = BUILDERS[nm]((k * GAP, 0.0, 0.0))
                self.S[nm]['name'] = nm
                self.coll[nm] = col
        vl.active_layer_collection = vl.layer_collection
        self.cur_set = None
        whos = set()
        for b in self.beats:
            for c in (b.get('cast') or []) + (b.get('extras') or []):
                whos.add(c.get('who'))
        if not spec.get('cast_only'):
            whos.add('hung'); whos.add('van'); whos.add('khoa'); whos.add('hanh'); whos.add('bao')
        self.R = {w: make_char(w) for w in sorted(whos) if w in LOOKS}
        self._props()
        bpy.ops.object.camera_add(); self.cam = bpy.context.object; sc.camera = self.cam
        self.cam.data.lens = 26; self.cam.data.clip_end = 400
        r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.resolution_x, r.resolution_y = RES
        r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 92
        sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'; sh.show_shadows = True; sh.show_cavity = True
        sh.cavity_type = 'BOTH'; sh.shadow_intensity = 0.6; sh.show_specular_highlight = False; sh.background_type = 'VIEWPORT'
        sc.display.light_direction = (0.35, -0.55, 0.75); sc.view_settings.view_transform = 'Standard'
        self.sh = sh

    # ------------------------------------------------------------ đạo cụ
    def _props(self):
        P = {}
        s = self.S.get('xuong_rang')
        if s:  # kính gọng tròn văng trên bậc gỗ (chỉ cảnh đêm)
            sx, sy, sz = s['step']
            g = empty((sx, sy - 0.1, sz + 0.05))
            for k in (-1, 1):
                torus(0.13, 0.022, (sx + k * 0.16, sy - 0.1, sz + 0.06), (0.05, 0.05, 0.05), rot=(0.2, 0, 0.3), parent=g)
                cyl(0.12, 0.01, (sx + k * 0.16, sy - 0.1, sz + 0.06), (0.75, 0.82, 0.88), rot=(0.2, 0, 0.3), parent=g)
            box((0.06, 0.02, 0.02), (sx, sy - 0.1, sz + 0.08), (0.05, 0.05, 0.05), g, bevel=0)
            box((0.3, 0.01, 0.012), (sx + 0.09, sy - 0.12, sz + 0.075), (0.95, 0.95, 0.95), g, bevel=0, rot=(0, 0, 0.7))  # vết nứt
            P['glasses'] = g
        s = self.S.get('phong_an')
        if s:
            tx, ty, tz = s['table']
            pth = tex('hopdong', (420, 560), lambda im, d: (d.text((210, 60), 'HỢP ĐỒNG', font=font(46), fill=(30, 30, 30), anchor='mm'),
                                                             d.text((210, 110), 'CHUYỂN NHƯỢNG ĐẤT', font=font(26), fill=(60, 60, 60), anchor='mm'),
                                                             [d.line([(40, 170 + k * 40), (380 - (k % 3) * 40, 170 + k * 40)], fill=(150, 150, 150), width=4) for k in range(8)],
                                                             d.text((300, 520), 'Ký tên: ......', font=font(22), fill=(80, 80, 80), anchor='mm')))
            P['paper'] = img_plane(pth, 0.55, 0.72, (tx, ty, tz + 0.02), rot=(0, 0, 0))
            sp = empty((tx, ty, tz + 0.05))
            box((0.06, 0.6, 0.03), (tx, ty + 0.3, tz + 0.05), (0.75, 0.76, 0.8), sp, bevel=0.01)
            sphere(0.09, (tx, ty - 0.03, tz + 0.05), (0.75, 0.76, 0.8), sp, scale=(1, 1.4, 0.35))
            P['spoon'] = sp
            bowl = empty((tx, ty, tz))
            cyl(0.28, 0.14, (tx, ty, tz + 0.07), (0.92, 0.92, 0.94), parent=bowl)
            cyl(0.24, 0.02, (tx, ty, tz + 0.14), (0.75, 0.55, 0.3), parent=bowl)
            P['bowl'] = bowl
            pot = empty((0, 0, 0))
            cyl(0.32, 0.36, (0, 0, 0.18), (0.4, 0.4, 0.44), parent=pot)
            cyl(0.3, 0.02, (0, 0, 0.36), (0.8, 0.6, 0.3), parent=pot)
            for k in (-1, 1):
                box((0.12, 0.06, 0.05), (k * 0.38, 0, 0.3), (0.2, 0.2, 0.22), pot, bevel=0)
            P['pot'] = pot
            glow = tex('dt', (200, 360), lambda im, d: (d.rectangle([0, 0, 200, 360], fill=(150, 200, 255)),
                                                        [d.rounded_rectangle([20, 30 + k * 60, 180 - (k % 2) * 50, 70 + k * 60], 8, fill=(245, 248, 255)) for k in range(5)]))
            P['phonescr'] = img_plane(glow, 0.2, 0.36, (0, 0, -50), rot=(math.radians(70), 0, 0))
        s = self.S.get('phong_ho_so')
        if s:
            dx, dy, dz = s['desk']
            pth = tex('hoso', (600, 440), lambda im, d: (d.rectangle([0, 0, 600, 440], fill=(214, 176, 112)),
                                                         d.rectangle([60, 60, 540, 150], fill=(236, 232, 220)),
                                                         d.text((300, 105), 'HỒ SƠ VỤ ÁN', font=font(52), fill=(30, 30, 30), anchor='mm'),
                                                         d.text((300, 230), 'HSBA-001', font=font(60), fill=(120, 30, 30), anchor='mm'),
                                                         d.text((300, 320), 'MẺ RANG CUỐI CÙNG', font=font(40), fill=(50, 40, 30), anchor='mm')))
            P['folder'] = img_plane(pth, 1.5, 1.1, (dx - 0.4, dy - 0.2, dz + 0.02), rot=(0, 0, 0.08))
        # bảng nghi phạm: mỗi beat board có bộ thẻ riêng, thẻ bật ra lần lượt theo 'at'
        self.cards = {}
        s = self.S.get('phong_ho_so')
        if s:
            bx, by, bz = s['board']
            for i, bt in enumerate(self.beats):
                if bt.get('type') != 'board':
                    continue
                bd = bt.get('board') or {}
                cs = bd.get('cards') or []
                pos = bd.get('pos') or [[290 + 500 * (k % 2), 520 + 340 * (k // 2)] for k in range(len(cs))]
                objs = []
                pys = [p_[1] for p_ in pos[:len(cs)]] or [690]
                span = max(pys) - min(pys)
                zsc = 0.005 if span * 0.005 <= 2.5 else 2.5 / span
                zc = (max(pys) + min(pys)) / 2 if span * 0.005 > 2.5 or max(pys) > 1000 else 690
                def fit(d, txt, sz, w='Bold', mx=480):
                    f_ = font(sz, w)
                    while d.textlength(txt, font=f_) > mx and sz > 24:
                        sz -= 4; f_ = font(sz, w)
                    return f_
                for k, c in enumerate(cs):
                    t = c['t'] if isinstance(c, dict) else str(c)
                    red = (isinstance(c, dict) and c.get('red')) or t.startswith('!')
                    lines = t.lstrip('!').split('|')
                    if len(lines) == 1 and len(lines[0]) > 14:  # câu dài: tách 2 dòng chữ đậm
                        ws_ = lines[0].split(); h_ = (len(ws_) + 1) // 2
                        lines = [' '.join(ws_[:h_]), ' '.join(ws_[h_:])]
                        lines = [lines[0], '\x00' + lines[1]]
                    pth = tex(f'card_{i}_{k}', (520, 340), lambda im, d, lines=lines, red=red: (
                        d.rectangle([0, 0, 520, 340], fill=(250, 246, 236) if not red else (200, 40, 36)),
                        d.text((260, 120 if len(lines) > 1 else 170), lines[0], font=fit(d, lines[0], 78), fill=(30, 30, 30) if not red else (255, 255, 255), anchor='mm'),
                        d.text((260, 240), (lines[1] if len(lines) > 1 else '').lstrip('\x00'), font=fit(d, (lines[1] if len(lines) > 1 else '').lstrip('\x00'), 78 if (len(lines) > 1 and lines[1][:1] == '\x00') else 48, 'Bold' if (len(lines) > 1 and lines[1][:1] == '\x00') else 'Regular'), fill=(80, 70, 60) if not red else (255, 230, 220), anchor='mm')))
                    px, py = pos[k] if k < len(pos) else (540, 690)
                    cx = bx + (px - 540) / 250.0 * 1.55
                    cz = bz - (py - zc) * zsc
                    rot = (math.pi / 2, 0, 0.06 * ((k % 3) - 1))
                    pl = img_plane(pth, 1.35, 0.88, (cx, by - 0.08, cz), rot=rot)
                    pin = sphere(0.06, (cx, by - 0.12, cz + 0.34), (0.85, 0.1, 0.1), parent=pl)
                    objs.append((pl, (cx, by - 0.08, cz)))
                    pl.location = (0, 0, -60)
                at = bd.get('at') or [0.0] * len(objs)
                self.cards[i] = (objs, at)
        s = self.S.get('hien')
        if s:
            w = s['wins'][1]
            m = bpy.data.materials.new('win_van'); m.diffuse_color = (1.0, 0.8, 0.45, 1)
            w.data.materials.clear(); w.data.materials.append(m)
            self.win_mat = m
            sil = empty((w.location[0], w.location[1] - 0.02, 1.8))
            box((0.32, 0.02, 0.7), (w.location[0] - 0.1, w.location[1] - 0.03, 1.55), (0.35, 0.22, 0.12), sil, bevel=0)
            box((0.24, 0.02, 0.26), (w.location[0] - 0.1, w.location[1] - 0.03, 2.05), (0.35, 0.22, 0.12), sil, bevel=0)
            self.sil = sil; self.sil_loc = tuple(sil.location)
        self.panel_cache = {}
        self.E = evid.build_desk_items(self.S['phong_ho_so']['desk']) if 'phong_ho_so' in self.S else {}
        self.V = evid.build_vehicles()
        self.phieu_tex = {}
        self.wgt = {}
        for nm in ('xuong_rang', 'xuong_rang_ngay'):
            s = self.S.get(nm)
            if not s:
                continue
            ws = s['weights']
            orig = [tuple(w.location) for w in ws]
            bright = bpy.data.materials.new('w_bright_' + nm); bright.diffuse_color = (1.0, 0.86, 0.45, 1)
            normal = ws[2].data.materials[0]
            gx, gy, gz = s['rack']
            for k, lb in enumerate(('500g', '1kg', '2kg', '5kg')):
                img_plane(evid.tex_label('hook_' + lb, lb, bg=(235, 228, 205), fg=(30, 30, 30), size=(160, 80), fs=40),
                          0.34, 0.17, (orig[k][0], gy - 0.12, 3.2), rot=(math.pi / 2, 0, 0))
            self.wgt[nm] = (ws, orig, normal, bright)
            dx, dy, dz = s['drum']
            pad = empty((dx, dy - 0.02, dz))
            for a in (0, math.pi / 2):
                box((0.85, 0.03, 0.07), (dx, dy - 0.02, dz), (0.12, 0.1, 0.08), pad, bevel=0, rot=(0, a, 0))
            s['paddle'] = pad
        self.P = P

    # ------------------------------------------------------------ nhân vật
    def actors(self, i, t_in, dur):
        b = self.beats[i]
        nm = self.setname[i]
        s = self.S.get(nm)
        used = set()
        if b.get('type', 'stage') == 'stage' and s:
            o = s['o']
            cast = [(c, False) for c in (b.get('cast') or [])] + [(c, True) for c in (b.get('extras') or [])]
            xs = [X(c.get('x', 540)) for c, _ in cast]
            for k, (c, ex) in enumerate(cast):
                rig = self.R.get(c.get('who'))
                if rig is None or rig.name in used:
                    continue
                used.add(rig.name)
                x1 = X(c.get('x', 540))
                y = o[1] + STAGE_Y.get(nm, 0.8) + (1.6 if ex else 0)
                acts = str(c.get('act', 'stand')).split('>')
                x0 = X(c['from']) if 'from' in c else x1
                walk_t = abs(x1 - x0) / anim.WALK_SP['walk'] if acts[0] in ('walk', 'run', 'sneak', 'enter') or 'from' in c else 0
                if 'from' in c and acts[0] not in anim.WALK_SP:
                    acts = ['walk'] + acts
                ph = k * 1.9
                umb = 'umbrella' in acts
                if acts[0] == 'exit' and 'to_x' in c:  # đứng một nhịp rồi bước ra khỏi khung
                    xe = X(c['to_x'])
                    st = 0.5
                    wt = abs(xe - x1) / anim.WALK_SP['walk']
                    if t_in > st + wt:
                        continue
                    if t_in < st:
                        P = anim.pose('turn', t_in, ph); x = x1; yaw = (-math.pi / 2 if xe > x1 else math.pi / 2) * 0.75 * ease(t_in / st)
                    else:
                        x = x1 + (xe - x1) * (t_in - st) / wt
                        P = anim.pose('walk', t_in, ph); yaw = (-math.pi / 2 if xe > x1 else math.pi / 2) * 0.75
                    anim.apply(rig, P, yaw, (o[0] + x, y, o[2]))
                    used_umb = None
                    continue
                if walk_t and t_in < walk_t:
                    kk = t_in / walk_t
                    x = x0 + (x1 - x0) * kk
                    P = anim.pose(acts[0] if acts[0] in anim.WALK_SP else 'walk', t_in, ph)
                    yaw = -math.pi / 2 if x1 > x0 else math.pi / 2
                    yaw *= 0.75
                else:
                    x = x1
                    rest = [a for a in acts if a not in anim.WALK_SP] or ['stand']
                    u = t_in - walk_t
                    seg = max(0.8, (dur - walk_t) / len(rest))
                    a = rest[min(len(rest) - 1, int(u / seg))]
                    ua = u - seg * min(len(rest) - 1, int(u / seg))
                    P = anim.pose(a, ua, ph)
                    # quay về phía người cùng cảnh (nói chuyện với nhau), không quay lưng máy
                    others = [xx for j, xx in enumerate(xs) if j != k]
                    yaw = 0.0
                    if others and a not in ('turn',):
                        tgt = min(others, key=lambda v: abs(v - x1))
                        yaw = 0.55 if tgt > x1 else -0.55
                        if len(others) > 1:
                            yaw *= 0.6
                    if a == 'turn':
                        yaw = math.pi * (1 - ease(ua / 0.7))
                    if nm in SEATED:
                        anim.sit_pose(P); P['bob'] += 0.52
                if umb:
                    P.update(shRx=-0.6, shRy=-0.2, elR=-1.6)
                anim.apply(rig, P, yaw, (o[0] + x, y, o[2]))
                if umb:
                    self.umb_at = (o[0] + x + 0.1, y - 0.15, o[2] + P['bob'] + 3.05)
        # bà Hạnh bưng nồi canh (insert noi_canh -> cảnh thật trong phòng ăn)
        if b.get('prop') == 'noi_canh' and s:
            rig = self.R['hanh']; used.add('hanh')
            o = s['o']
            k = min(1.0, t_in / 3.0)
            x = 5.5 - 4.5 * ease(k)
            P = anim.pose('walk' if k < 1 else 'stand', t_in, 0)
            P.update(shLx=-1.1, shRx=-1.1, elL=-0.6, elR=-0.6, shLy=0.25, shRy=-0.25)
            anim.apply(rig, P, (math.pi / 2 * 0.8) if k < 1 else 0, (o[0] + x, o[1] + 0.2, 0))
            pot = self.P['pot']; pot.location = (o[0] + x, o[1] + 0.2 - 0.75, 1.12 + P['bob'])
        elif 'pot' in getattr(self, 'P', {}):
            self.P['pot'].location = (0, 0, -60)
        # dt_gam_ban: Vân ngồi, điện thoại dưới gầm bàn
        if b.get('prop') == 'dt_gam_ban' and s:
            rig = self.R['van']; used.add('van')
            o = s['o']
            P = anim.pose('stand', t_in, 0); anim.sit_pose(P); P['bob'] += 0.52
            P.update(shLx=-0.7, shRx=-0.7, elL=-0.9, elR=-0.9, hx=0.35, hz=0.1 * math.sin(t_in))
            anim.apply(rig, P, 0, (o[0] + 0.4, s['seat_y'], 0))
            self.P['phonescr'].location = (o[0] + 0.4, s['seat_y'] - 0.75, 1.12)
        elif 'phonescr' in getattr(self, 'P', {}):
            self.P['phonescr'].location = (0, 0, -60)
        if b.get('prop') in ('tap_giay', 'thia') and s:  # hai cha con ngồi hai đầu bàn
            o = s['o']
            for w, xx, yw in (('hung', -1.2, 0.5), ('khoa', 1.2, -0.5)):
                rig = self.R[w]; used.add(w)
                P = anim.pose('talk' if (w == 'khoa') == (b.get('prop') == 'tap_giay') else 'look', t_in, 1)
                anim.sit_pose(P); P['bob'] += 0.52
                if w == 'khoa' and b.get('prop') == 'tap_giay':
                    k = min(1, t_in / 1.4); P.update(shRx=-1.3 * ease(k), elR=-0.2)
                if w == 'hung' and b.get('dir') == 'gat':
                    k = min(1, t_in / 1.2); P.update(shLx=-1.2 * ease(k), shLy=0.4 * ease(k), elL=-0.3, hz=0.5)
                if w == 'khoa' and b.get('prop') == 'thia':
                    k = min(1, t_in / 0.25); P.update(shRx=-1.4 + 0.9 * k, elR=-0.5, hx=0.15)
                anim.apply(rig, P, yw, (o[0] + xx, s['seat_y'] - 0.6, 0))
        if b.get('prop') == 'cctv' and s:
            self.cctv_actors(b, s, t_in, dur, used)
        self.V['umb'].location = getattr(self, 'umb_at', None) or (0, 0, -60)
        self.umb_at = None
        for w, rig in self.R.items():
            if w not in used:
                rig.root.location = (0, 0, -100)

    def cctv_actors(self, b, s, t_in, dur, used):
        o = s['o']
        txt2 = str(b.get('txt2') or '')
        V = self.V
        if str(b.get('txt')) == 'KHO':  # Bảo + bà Hạnh đóng gói liên tục bên bàn
            ty = s['table'][1]
            for k, (w, xx) in enumerate((('bao', -1.0), ('hanh', 1.1))):
                rig = self.R[w]; used.add(w)
                P = anim.pose('reach' if (int(t_in / 1.3) + k) % 2 == 0 else 'stir', t_in, k * 2.1)
                anim.apply(rig, P, math.pi + 0.15 * math.sin(t_in * 0.8 + k), (o[0] + xx, ty - 1.15, 0))
            return
        if txt2.startswith('Xe máy'):  # xe máy chở hai người qua cổng
            both = '/' in txt2
            u = t_in / max(1.0, dur)
            if both:
                out = u < 0.5; k = (u * 2) if out else (u - 0.5) * 2
            else:
                out = True; k = u
            yy = (1 + 13 * k) if out else (14 - 13 * k)
            m = V['moto']; m.location = (o[0] + 0.6, o[1] + yy, 0); m.rotation_euler = (0, 0, math.pi if out else 0)
            for j, w in enumerate(('bao', 'hanh')):
                rig = self.R[w]; used.add(w)
                P = anim.pose('stand', t_in, 0); anim.sit_pose(P); P['bob'] += 0.5
                P.update(shRx=-1.1, shLx=-1.1, elR=-0.3, elL=-0.3) if j == 0 else P.update(shRx=-0.5, shLx=-0.5)
                dy = (0.05 + 0.45 * j) * (1 if out else -1)
                anim.apply(rig, P, math.pi if out else 0, (o[0] + 0.6, o[1] + yy + dy, 0.1))
            V['taxi'].location = (0, 0, -60)
            return
        V['moto'].location = (0, 0, -60)
        if 'Taxi' in txt2:  # taxi đỗ ngoài cổng, một người nữ che ô bước ra xe
            V['taxi'].location = (o[0] + 1.2, o[1] + 9.5, 0); V['taxi'].rotation_euler = (0, 0, math.pi / 2)
            rig = self.R['van']; used.add('van')
            k = min(1.0, t_in / max(1.0, dur * 0.8))
            if k < 1:
                P = anim.pose('walk', t_in, 0); P.update(shRx=-0.6, shRy=-0.2, elR=-1.6)
                yy = 1.5 + 6.8 * k
                anim.apply(rig, P, math.pi, (o[0] + 0.4, o[1] + yy, 0))
                self.umb_at = (o[0] + 0.5, o[1] + yy + 0.15, 3.05 + P['bob'])
            return
        V['taxi'].location = (0, 0, -60)

    # ------------------------------------------------------------ đạo cụ chuyển động
    def props(self, i, t_in):
        b = self.beats[i]
        pr = b.get('prop')
        s = self.S.get(self.setname[i])
        cur = self.setname[i]
        st = b.get('state')
        if pr != 'cctv':
            self.V['moto'].location = (0, 0, -60); self.V['taxi'].location = (0, 0, -60)
        for nm in ('xuong_rang', 'xuong_rang_ngay'):
            ss = self.S.get(nm)
            if ss:
                # khay: có hạt + cánh khuấy quay khi xưởng đang làm (ban ngày / giả định); đêm án mạng: khay trống, cánh đứng yên
                full = (st == 'day') if pr == 'khay_nguoi' else (nm == 'xuong_rang_ngay')
                for ob in [ss['beans']] + list(ss['beans'].children):
                    ob.hide_render = not full
                ss['stir'].rotation_euler = (0, 0, (t_in * 2.4) if full else 0.35)
                ss['alarm'].scale = (1, 1, 1) if (nm == 'xuong_rang' and int(t_in * 3) % 2 == 0) else (0.4, 0.4, 0.4)
                ss['paddle'].rotation_euler = (0, t_in * 3.0, 0)
                # giá quả cân: ban ngày đúng móc; sau án mạng 1kg và 2kg đổi chỗ, quả 2kg sạch bóng
                ws, orig, normal, bright = self.wgt[nm]
                wrong = (st != 'dung') if pr == 'gia_qua_can' else (nm == 'xuong_rang')
                for k, w in enumerate(ws):
                    j = {1: 2, 2: 1}.get(k, k) if wrong else k
                    w.location = (orig[j][0], orig[k][1], orig[k][2])
                ws[2].data.materials[0] = bright if wrong else normal
                # phiếu rang: ban ngày một dòng, đêm thêm dòng 21:05 bỏ trống
                rows = b.get('rows') if pr == 'phieu_rang' else ([['21:05', 'Typica Cầu Đất', '', '']] if nm == 'xuong_rang' else [])
                mark = pr == 'phieu_rang' and b.get('hl_blank') and t_in > 0.8
                key = (str(rows), bool(mark))
                if key not in self.phieu_tex:
                    self.phieu_tex[key] = evid.tex_phieu(rows or [], mark)
                evid.set_img(ss['phieu'], self.phieu_tex[key])
        self.desk_items(b, pr, t_in)
        if 'paper' in self.P:
            tx, ty, tz = self.S['phong_an']['table']
            if pr == 'tap_giay':
                k = ease(min(1, t_in / 1.4)) if b.get('dir') != 'gat' else 1.0
                x = tx + 0.9 - 1.5 * k
                yy = ty - 0.2
                rz = 0.0
                if b.get('dir') == 'gat':
                    g = ease(min(1, t_in / 1.0))
                    x = tx - 0.6 + 0.9 * g; yy = ty - 0.2 - 0.5 * g; rz = 0.9 * g
                self.P['paper'].location = (x, yy, tz + 0.02)
                self.P['paper'].rotation_euler = (0, 0, rz)
            else:
                self.P['paper'].location = (0, 0, -60)
            if pr == 'thia':
                k = min(1, t_in / 0.25)
                self.P['spoon'].location = (self.S['phong_an']['table'][0] + 0.3, self.S['phong_an']['table'][1] - 0.4, self.S['phong_an']['table'][2] + 0.05 + 0.8 * (1 - k * k))
                self.P['spoon'].rotation_euler = (0.5 * (1 - k), 0, 0.4)
            else:
                self.P['spoon'].location = (0, 0, -60)
        for j, (objs, at) in self.cards.items():
            for k, (pl, loc) in enumerate(objs):
                if j == self.chain[i] and t_in >= (at[k] if k < len(at) else 0):
                    u = t_in - (at[k] if k < len(at) else 0)
                    sc = 1.0 + 0.35 * math.exp(-u * 8) * math.cos(u * 18) if u < 0.6 else 1.0
                    pl.location = loc; pl.scale = (sc, sc, sc)
                else:
                    pl.location = (0, 0, -60)
        if hasattr(self, 'win_mat'):
            on = not (pr == 'cua_so_den' and t_in >= float(b.get('off', 2.2)))
            self.win_mat.diffuse_color = (1.0, 0.8, 0.45, 1) if on else (0.06, 0.07, 0.1, 1)
            self.sil.location = self.sil_loc if on else (0, 0, -60)
        if pr == 'may_rang_panel' and s and 'panel' in s:
            key = (b.get('txt') or 'BẮT ĐẦU 21:05', b.get('txt2') or '')
            if key not in self.panel_cache:
                self.panel_cache[key] = bpy.data.images.load(tex('panel_%d' % len(self.panel_cache), (512, 300), lambda im, d: (
                    d.rectangle([0, 0, 512, 300], fill=(18, 14, 14)),
                    d.rectangle([24, 24, 488, 150], fill=(40, 6, 6), outline=(200, 40, 30), width=6),
                    d.text((256, 70), key[0], font=font(56 if len(key[0]) < 12 else 42), fill=(255, 70, 50), anchor='mm'),
                    d.text((256, 125), key[1], font=font(34), fill=(255, 120, 90), anchor='mm'),
                    [d.ellipse([60 + k * 110, 190, 130 + k * 110, 260], fill=(70, 70, 74), outline=(150, 150, 150), width=4) for k in range(4)])))
            nt = s['panel'].active_material.node_tree
            for nd in nt.nodes:
                if nd.type == 'TEX_IMAGE':
                    nd.image = self.panel_cache[key]
        if 'glasses' in self.P:
            self.P['glasses'].hide_render = False

    def desk_items(self, b, pr, t_in):
        E = self.E
        if not E:
            return
        for kk in ('pkn', 'hd0', 'hd1', 'phone', 'tl', 'bar'):
            E[kk].location = (0, 0, -60)
        for g in E['bags']:
            g.location = (0, 0, -60)
        if 'folder' in self.P:
            self.P['folder'].hide_render = pr in DESK
        s = self.S['phong_ho_so']
        dx, dy, dz = s['desk']
        ix, iy = dx - 0.2, dy - 0.3
        if pr == 'phieu_kiem_nghiem':
            k = ease(min(1.0, t_in / 0.8))
            E['pkn'].location = (ix + 1.6 * (1 - k), iy, dz + 0.012); E['pkn'].rotation_euler = (0, 0, -0.08 + 0.3 * (1 - k))
        elif pr == 'hop_dong_xe':
            g = 0.03 + 0.32 * ease(min(1.0, t_in / 1.6))
            E['hd0'].location = (ix - g, iy, dz + 0.012); E['hd0'].rotation_euler = (0, 0, 0.12 * g)
            E['hd1'].location = (ix + g, iy + 0.05, dz + 0.014); E['hd1'].rotation_euler = (0, 0, -0.15 * g)
        elif pr in ('app_taxi', 'video_call'):
            if pr == 'app_taxi':
                hl = int(b.get('hl', -1)) if t_in > 0.6 else -1
                path = evid.tex_taxi(hl) if ('taxi', hl) not in self.phieu_tex else self.phieu_tex[('taxi', hl)]
                self.phieu_tex[('taxi', hl)] = path
            else:
                txt = str(b.get('txt') or '21:19')
                path = self.phieu_tex.get(('call', txt)) or evid.tex_call(txt)
                self.phieu_tex[('call', txt)] = path
            evid.set_img(E['phone_scr'], path)
            E["phone"].location = (ix, iy, dz + 0.04)
            E['phone'].rotation_euler = (0, 0, 0.06)
        elif pr == 'timeline':
            bx, by, bz = s['board']
            boxed = bool(b.get('box'))
            key = ('tl', boxed)
            if key not in self.phieu_tex:
                self.phieu_tex[key] = evid.tex_timeline(boxed)
            evid.set_img(E['tl'], self.phieu_tex[key])
            E['tl'].location = (bx, by - 0.1, bz)
            prog = min(1.0, t_in / max(0.1, float(b.get('run', 6))))
            L0 = 2.75 * 980 / 1100
            left = bx - 2.75 / 2 + 2.75 * 60 / 1100
            ln = max(0.02, L0 * prog)
            E['bar'].scale = (ln, 1, 1)
            E['bar'].location = (left + ln / 2, by - 0.14, bz)
            E['bar_mat'].diffuse_color = (0.75, 0.16, 0.12, 1) if prog > 0.5 else (0.36, 0.56, 0.36, 1)
        elif pr == 'tui_ca_phe':
            sp = 0.55 + 0.5 * ease(min(1.0, t_in / 1.2))
            for k, g in enumerate(E['bags']):
                g.location = (ix + (-sp if k == 0 else sp), iy + 0.2, dz)

    # ------------------------------------------------------------ máy quay
    def camera(self, i, t_in, dur):
        b = self.beats[i]
        nm = self.setname[i]
        s = self.S.get(nm)
        o = s['o']
        typ = b.get('type', 'stage')
        k = ease(min(1.0, t_in / max(dur, 1.0)))
        lin = min(1.0, t_in / max(dur, 1.0))
        sw = math.sin(t_in * 0.35) * 0.25  # máy cầm tay nhẹ
        if typ == 'board':
            bx, by, bz = s['board']
            objs, at = self.cards.get(self.chain[i], ([], []))
            pts = [(bx, bz)] + [(loc[0], loc[2]) for (pl, loc), a in zip(objs, at)]
            ts = [0.0] + [a for a in at[:len(objs)]]
            # máy lướt từ thẻ này sang thẻ kia đúng lúc thẻ bật ra, cuối câu lùi ra thấy cả bảng
            j = max([q for q in range(len(ts)) if t_in >= ts[q]] or [0])
            a0 = pts[max(0, j - 1)]; a1 = pts[j]
            kk = ease(min(1.0, (t_in - ts[j]) / 0.5)) if j else 1.0
            fx_, fz = a0[0] + (a1[0] - a0[0]) * kk, a0[1] + (a1[1] - a0[1]) * kk
            back = ease(max(0.0, (t_in - dur + 1.6) / 1.2))
            d = 3.2 + 4.2 * back
            fx_ = fx_ + (bx - fx_) * back; fz = fz + (bz - fz) * back
            look_at(self.cam, (fx_ + 0.3 * sw, by - d, fz + 0.15), (fx_, by, fz))
            return
        if typ == 'insert':
            pr = b.get('prop')
            if pr == 'may_rang_panel':
                px, py, pz = s['panel_pos']
                look_at(self.cam, (px + 0.9 - 0.6 * k, py - 3.2 + 1.2 * k, pz + 0.3), (px, py, pz)); return
            if pr == 'trong_rang':
                dx, dy, dz = s['drum']
                look_at(self.cam, (dx - 1.2 + 1.6 * k, dy - 3.4 + 0.8 * k, dz + 0.4), (dx, dy, dz)); return
            if pr == 'kinh_gong':
                sx, sy, sz = s['step']
                look_at(self.cam, (sx + 1.3 - 1.0 * k, sy - 2.2 + 0.6 * k, sz + 1.2 - 0.4 * k), (sx, sy - 0.1, sz)); return
            if pr == 'ho_so':
                dx, dy, dz = s['desk']
                look_at(self.cam, (dx - 0.4 + 0.3 * sw, dy - 2.4 + 0.6 * k, dz + 2.4 - 0.5 * k), (dx - 0.4, dy - 0.2, dz)); return
            if pr in ('tap_giay', 'thia'):
                tx, ty, tz = s['table']
                look_at(self.cam, (tx + 0.4 * sw, ty - 3.0 + 0.5 * k, tz + 1.9), (tx, ty, tz + 0.3)); return
            if pr == 'dt_gam_ban':
                look_at(self.cam, (o[0] + 0.4 + 0.3 * sw, s['seat_y'] - 2.6 + 0.6 * k, 0.95), (o[0] + 0.4, s['seat_y'] - 0.75, 1.1)); return
            if pr == 'noi_canh':
                x = 5.5 - 4.5 * ease(min(1.0, t_in / 3.0))
                look_at(self.cam, (o[0] + x - 1.0, o[1] - 4.5, 2.6), (o[0] + x, o[1] + 0.2, 1.5)); return
            if pr == 'phieu_rang':
                dx, dy, dz = s['desk']
                look_at(self.cam, (dx + 0.2 * sw, dy - 1.6 + 0.3 * k, dz + 1.3), (dx, dy, dz)); return
            if pr == 'khay_nguoi':
                tx, ty, tz = s['tray']
                look_at(self.cam, (tx + 2.0 * math.cos(-1.2 + 0.6 * lin), ty + 2.0 * math.sin(-1.2 + 0.6 * lin) - 0.5, tz + 1.8), (tx, ty, tz)); return
            if pr == 'gia_qua_can':
                gx, gy, gz = s['rack']
                look_at(self.cam, (gx - 0.2 + 0.4 * lin, gy - 3.0 + 0.3 * k, gz + 0.15), (gx - 0.2 + 0.1 * lin, gy, gz - 0.05)); return
            if pr == 'cctv':
                if nm == 'kho_hang':
                    look_at(self.cam, (o[0] + 4.5, o[1] - 4.5, 5.2), (o[0], o[1] + 0.6, 0.9)); return
                look_at(self.cam, (o[0] + 4.5, o[1] - 3.5, 6.8), (o[0] + 0.5, o[1] + 6.5, 0.3)); return
            if pr in DESK:
                dx, dy, dz = s['desk']
                ix, iy = dx - 0.2, dy - 0.3
                if pr == 'phieu_kiem_nghiem':  # nhìn cả tờ rồi đẩy sát vào con số 38%
                    kk = ease(max(0.0, min(1.0, (t_in - 0.9) / max(1.0, dur - 1.2))))
                    tx_, ty_ = ix + 0.24 * kk, iy - 0.03 * kk
                    look_at(self.cam, (tx_ + 0.2 * sw, ty_ - 1.5 + 0.7 * kk, dz + 2.6 - 1.4 * kk), (tx_, ty_, dz)); return
                if pr == 'tui_ca_phe':
                    look_at(self.cam, (ix + 0.6 * sw, iy - 3.4 + 0.6 * k, dz + 1.5), (ix, iy + 0.2, dz + 0.55)); return
                if pr in ('app_taxi', 'video_call'):
                    look_at(self.cam, (ix + 0.25 * sw, iy - 1.0 + 0.3 * k, dz + 2.1 - 0.5 * k), (ix, iy - 0.05, dz)); return
                look_at(self.cam, (ix + 0.3 * sw, iy - 1.6 + 0.4 * k, dz + 2.5 - 0.5 * k), (ix, iy, dz)); return
            if pr == 'timeline':
                bx, by, bz = s['board']
                look_at(self.cam, (bx + 0.4 * sw - 0.3 + 0.6 * lin, by - 3.6 + 0.5 * k, bz + 0.2), (bx, by, bz)); return
            if pr == 'cua_so_den':
                w = s['wins'][1]
                look_at(self.cam, (w.location[0] + 0.5 * sw, w.location[1] - 5.5 + 1.5 * k, 1.9), (w.location[0], w.location[1], 1.8)); return
            look_at(self.cam, s['cam'], s['look']); return
        cam = str(b.get('cam') or 'wide')
        cast = b.get('cast') or []
        ys = o[1] + STAGE_Y.get(nm, 0.8)
        hz = 2.0 if nm not in SEATED else 1.75
        cx = sum(X(c.get('x', 540)) for c in cast) / len(cast) if cast else 0.0
        if nm == 'doi_cau_dat' and cam.startswith('push'):
            look_at(self.cam, (o[0] + 4 + 3 * k, o[1] - 8 + 14 * k, 5.0 - 2.0 * k), (o[0] + 9, o[1] + 16, 2.2)); return
        if nm == 'doi_cau_dat':
            look_at(self.cam, (o[0] - 6 + 8 * lin, o[1] - 14 + 3 * k, 6.5 - 1.5 * k), (o[0] + 2 + 2 * lin, o[1] + 20, 2.0)); return
        if not cast and nm in ('xuong_rang', 'xuong_rang_ngay', 'hien', 'cong_trai'):
            if cam.startswith('pan:'):
                a, bb = [X(v) for v in cam[4:].split('>')]
                xx = a + (bb - a) * k
                look_at(self.cam, (o[0] + xx, o[1] - 7.5, 3.0), (o[0] + xx * 0.8, o[1] + 2.5, 1.8)); return
            if cam.startswith('push:'):
                xx = X(cam[5:].split(',')[0])
                look_at(self.cam, (o[0] + xx + 1.5 - 1.0 * k, o[1] - 10 + 5 * k, 3.2 - 0.8 * k), (o[0] + xx, o[1] + 2.5, 1.7)); return
            look_at(self.cam, (o[0] + 2 - 3 * lin, o[1] - 9 + 2 * k, 3.2), (o[0] - 0.5, o[1] + 2.0, 1.6)); return
        if cam.startswith('pan:'):
            a, bb = [X(v) for v in cam[4:].split('>')]
            xx = a + (bb - a) * k
            look_at(self.cam, (o[0] + xx, ys - 5.2, 2.6), (o[0] + xx, ys, hz - 0.1)); return
        if cam.startswith('push:'):
            v = cam[5:].split(',')
            xx = X(v[0])
            d = 8.0 - 4.6 * k
            look_at(self.cam, (o[0] + xx + 0.12 * d, ys - d, hz + 0.12 * d), (o[0] + xx, ys, hz)); return
        if cam.startswith('close'):
            v = cam.split(':')[1].split(',') if ':' in cam else ['540']
            xx = X(v[0])
            look_at(self.cam, (o[0] + xx + 0.6 + 0.3 * sw, ys - 3.6 + 0.4 * k, hz + 0.25), (o[0] + xx, ys, hz + 0.1)); return
        if cam.startswith('mid'):
            xx = X(cam.split(':')[1]) if ':' in cam else cx
            ang = -0.25 + 0.4 * lin  # quay vòng chậm quanh người
            d = 4.4 - 0.6 * k
            look_at(self.cam, (o[0] + xx + d * math.sin(ang), ys - d * math.cos(ang), hz + 0.35), (o[0] + xx, ys, hz - 0.15)); return
        if cam == 'two':
            ang = 0.3 - 0.45 * lin
            d = 5.6 - 0.7 * k
            look_at(self.cam, (o[0] + cx + d * math.sin(ang), ys - d * math.cos(ang), hz + 0.5), (o[0] + cx, ys, hz - 0.25)); return
        ang = -0.3 + 0.5 * lin
        spread = (max(X(c.get('x', 540)) for c in cast) - min(X(c.get('x', 540)) for c in cast)) if cast else 4
        d = max(5.0, 1.55 * spread + 3.2) - 1.0 * k
        look_at(self.cam, (o[0] + cx + d * math.sin(ang), ys - d * math.cos(ang), hz + 0.9), (o[0] + cx, ys, hz - 0.35))

    # ------------------------------------------------------------ dựng
    def beat_at(self, t):
        i = 0
        for k in range(self.n):
            if t >= self.bs[k]:
                i = k
        return i

    def render(self, out, f0, f1, step=1):
        os.makedirs(out, exist_ok=True)
        t0 = time.time()
        for f in range(f0, f1, step):
            t = f / self.fps
            p = os.path.join(out, f'f_{f:05d}.jpg')
            if os.path.exists(p):
                continue
            i = self.beat_at(min(t, self.end_at - 0.01))
            j = self.chain[i]  # chuỗi 'cont': vật chứng chạy tiếp, không lặp lại
            dur = (self.bs[i + 1] if i + 1 < self.n else self.end_at) - self.bs[j]
            t_in = t - self.bs[j]
            s = self.S[self.setname[i]]
            if self.cur_set != self.setname[i]:
                for nm, col in self.coll.items():
                    col.hide_render = nm != self.setname[i]
                self.cur_set = self.setname[i]
            self.sh.background_color = s['bg']
            self.actors(i, t_in, dur)
            self.props(i, t_in)
            self.camera(i, t_in, dur)
            self.sc.render.filepath = p
            bpy.ops.render.render(write_still=True)
        print('XONG', f0, f1, round(time.time() - t0, 1), flush=True)


def main():
    spec = json.load(open(sys.argv[1])); tl = json.load(open(sys.argv[2])); out = sys.argv[3]
    D = Director(spec, tl)
    os.makedirs(sys.argv[3], exist_ok=True)
    json.dump({'set': D.setname, 'night': [bool(D.S[n].get('night')) for n in D.setname]}, open(os.path.join(sys.argv[3], 'meta.json'), 'w'))
    fps = tl.get('fps', 30)
    nfr = int(tl['end_at'] * fps)
    f0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    f1 = int(sys.argv[5]) if len(sys.argv) > 5 else nfr
    st = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    D.render(out, f0, min(f1, nfr), st)


if __name__ == '__main__':
    main()
