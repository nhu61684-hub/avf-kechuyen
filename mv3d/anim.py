"""Động tác: mỗi act trả về góc khớp theo thời gian u (giây trong động tác). Góc radian.
Khớp: sh (vai) x=đưa trước(-)/sau(+), y=dang ngang; el (khuỷu) x=gập(-); hp (hông) x; kn (gối) x; head x=gật, z=lắc; hips z=xoay, x=nghiêng."""
import math
import random

WALK_SP = {'walk': 2.2, 'run': 4.5, 'sneak': 1.2, 'flee': 5.0, 'enter': 2.2, 'exit': 2.2}


def base():
    return dict(shLx=0.05, shLy=0.08, shRx=0.05, shRy=-0.08, elL=-0.15, elR=-0.15, hpL=0, hpR=0, knL=0, knR=0,
                hx=0, hz=0, hipz=0, hipx=0, bob=0, mouth=0, phone=False, sit=False)


def _talk_mouth(u, ph):
    v = abs(math.sin(u * 9.0 + ph)) * (0.6 + 0.4 * math.sin(u * 2.3 + ph * 2))
    return max(0.0, v)


def pose(act, u, ph=0.0, talking=False):
    P = base()
    br = math.sin(u * 1.7 + ph)
    P['bob'] = 0.012 * br
    P['hz'] = 0.08 * math.sin(u * 0.6 + ph)
    P['hx'] = 0.03 * math.sin(u * 0.9 + ph)
    if act in WALK_SP:
        f = WALK_SP[act] * 2.6
        s = math.sin(u * f)
        amp = 0.75 if act in ('run', 'flee') else 0.55
        P.update(hpL=amp * s, hpR=-amp * s, knL=0.6 * max(0, -s) + 0.1, knR=0.6 * max(0, s) + 0.1,
                 shLx=-amp * 0.9 * s, shRx=amp * 0.9 * s, elL=-0.35, elR=-0.35, bob=0.07 * abs(math.cos(u * f)),
                 hipx=0.12 if act in ('run', 'flee') else 0.03, hipz=0.08 * s)
        if act == 'sneak':
            P.update(knL=P['knL'] + 0.4, knR=P['knR'] + 0.4, hipx=0.25, bob=P['bob'] - 0.15)
    elif act in ('talk', 'argue'):
        k = 1.6 if act == 'argue' else 1.0
        a = math.sin(u * 2.2 * k + ph); b = math.sin(u * 1.7 * k + ph + 1.3)
        P.update(shRx=-0.55 - 0.35 * k * (0.5 + 0.5 * a), shRy=-0.25 - 0.2 * b, elR=-1.1 - 0.4 * a,
                 shLx=-0.2 - 0.3 * k * (0.5 + 0.5 * b), shLy=0.2 + 0.15 * a, elL=-0.7 - 0.3 * b,
                 hx=0.06 * math.sin(u * 4.4 + ph), hz=0.15 * math.sin(u * 1.1 + ph), hipz=0.1 * a, hipx=0.06 * k)
        talking = True
    elif act == 'point':
        k = min(1, u / 0.35)
        P.update(shRx=-1.5 * k, shRy=-0.1, elR=-0.05, shLx=0.1, hx=-0.05, hipz=0.12 * k)
        P['shRx'] += 0.05 * math.sin(u * 6)
        talking = True
    elif act == 'nod':
        P['hx'] = 0.22 * max(0, math.sin(u * 5.5 + ph))
    elif act == 'shake_head':
        P['hz'] = 0.4 * math.sin(u * 7.0 + ph)
        P.update(shRx=-0.3, elR=-0.9, shRy=-0.4 * abs(math.sin(u * 3)))
        talking = True
    elif act == 'look':
        P['hz'] = 0.45 * math.sin(u * 0.9 + ph)
        P['hx'] = -0.05
    elif act == 'phone':
        k = min(1, u / 0.4)
        P.update(shRx=-0.45 * k, shRy=-0.35 * k, elR=-0.15 - 2.25 * k, phone=k > 0.5, hx=0.1, hz=0.25 * math.sin(u * 0.7))
        P['shLx'] = -0.1; P['shLy'] = 0.35; P['elL'] = -1.4  # tay kia ôm ngang
        talking = True
    elif act == 'give':
        k = min(1, u / 0.6)
        P.update(shRx=-1.25 * k, elR=-0.25, shLx=-1.0 * k, elL=-0.35, hipx=0.18 * k, hx=0.12)
        talking = True
    elif act == 'shock':
        k = math.exp(-u * 3)
        P.update(shLy=1.1 - 0.5 * (1 - k), shRy=-1.1 + 0.5 * (1 - k), elL=-1.3, elR=-1.3, shLx=-0.6, shRx=-0.6,
                 bob=0.25 * k * abs(math.sin(u * 9)), hx=-0.2, hipx=-0.12)
    elif act == 'sad':
        P.update(hx=0.35, shLx=0.1, shRx=0.1, elL=-0.05, elR=-0.05, hipx=0.12, bob=-0.03 + 0.01 * br)
    elif act == 'wipe':
        a = u * 6.0
        P.update(shRx=-1.0 + 0.2 * math.sin(a), shRy=-0.3 - 0.3 * math.cos(a), elR=-0.7, shLx=-0.7, elL=-0.9, hipx=0.25, hx=0.25,
                 hipz=0.08 * math.sin(a))
    elif act in ('roast', 'stir', 'reach'):
        a = u * (5.0 if act == 'stir' else 2.5)
        P.update(shRx=-1.2 + 0.15 * math.sin(a), shRy=-0.1, elR=-0.6 + 0.3 * math.cos(a), shLx=-0.5, elL=-0.8, hipx=0.2, hx=0.15,
                 hipz=0.1 * math.sin(a * 0.5))
    elif act in ('turn',):
        P['hz'] = 0.2
    elif act in ('tremble',):
        r = random.Random(int(u * 15))
        P.update(bob=0.02 * r.random(), hx=0.05 * r.random(), shLx=-0.4, shRx=-0.4, elL=-1.6, elR=-1.6)
    elif act in ('cough',):
        k = abs(math.sin(u * 6))
        P.update(hipx=0.35 * k, hx=0.3 * k, shRx=-1.2, elR=-1.9)
    elif act in ('read', 'write', 'search'):
        P.update(shRx=-0.9, elR=-1.2, shLx=-0.9, elL=-1.2, hx=0.4, hz=0.15 * math.sin(u * 1.5))
        if act == 'write':
            P['elR'] += 0.1 * math.sin(u * 12)
    elif act == 'crouch':
        P.update(hpL=-1.2, hpR=-1.2, knL=1.9, knR=1.9, bob=-0.55, hipx=0.4, shRx=-1.0, elR=-0.6, hx=0.3)
    elif act == 'knock':
        P.update(shRx=-1.3, elR=-1.2 + 0.4 * max(0, math.sin(u * 12)))
    elif act == 'umbrella':
        P.update(shRx=-0.6, shRy=-0.2, elR=-1.6)
    elif act == 'burn_hand':
        k = math.exp(-u * 2)
        P.update(shRx=-0.8, elR=-1.8, bob=0.1 * k, hz=0.3 * math.sin(u * 20) * k)
    if talking:
        P['mouth'] = _talk_mouth(u, ph)
    return P


def sit_pose(P):
    P.update(hpL=-1.45, hpR=-1.45, knL=1.45, knR=1.45, sit=True)
    P['bob'] += -0.42
    return P


def apply(rig, P, yaw, loc):
    rig.root.location = (loc[0], loc[1], loc[2] + P['bob'])
    rig.root.rotation_euler = (0, 0, yaw)
    rig.hips.rotation_euler = (P['hipx'], 0, P['hipz'])
    rig.shL.rotation_euler = (P['shLx'], P['shLy'], 0)
    rig.shR.rotation_euler = (P['shRx'], P['shRy'], 0)
    rig.elL.rotation_euler = (P['elL'], 0, 0)
    rig.elR.rotation_euler = (P['elR'], 0, 0)
    rig.hpL.rotation_euler = (P['hpL'], 0, 0)
    rig.hpR.rotation_euler = (P['hpR'], 0, 0)
    rig.knL.rotation_euler = (P['knL'], 0, 0)
    rig.knR.rotation_euler = (P['knR'], 0, 0)
    rig.head.rotation_euler = (P['hx'], 0, P['hz'])
    rig.mouth.scale = (1, 1, 1 + 3.5 * P['mouth'])
    rig.phone.hide_render = not P['phone']
