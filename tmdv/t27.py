#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 27: Bốn mươi ngày trước thành Ung (HƯỚNG MỚI 09/12).

Nối tập 26: thư chữ ẩn của Túc báo viện binh phương bắc sẽ đến Ung châu; Thái úy nhổ trại lên phía bắc.
Luật: mở đầu 2 câu, bìa "TẬP 27" to, ~2:55. KHÔNG cảnh giao chiến, không máu me, không cảnh chết; vũ khí chỉ là hình.

CÓ THẬT (≥ 2 nguồn):
- Sau Khâm, Liêm, Lý Thường Kiệt kéo quân lên phía bắc, chặn viện binh Tống, hội với Tông Đản vây Ung châu; Tô Giám giữ thành, thành rất kiên cố.
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; Đại Đoàn Kết "Tông Đản – danh tướng phạt Tống"; en.wikipedia "Lý–Song War".
- Thành Ung bị vây hơn 40 ngày (Wikipedia: 42 ngày).
  Nguồn: Đại Đoàn Kết (dẫn Khâm định Việt sử thông giám cương mục); en.wikipedia "Lý–Song War".
- Cương mục chép quân Đại Việt xếp bao đất sát chân thành làm bậc để lên thành.
  Nguồn: Đại Đoàn Kết (dẫn Cương mục quyển 3); tài liệu scribd "Asia" (quân Lý leo vào được thành sau nhiều ngày vây).
  (Trong truyện chỉ dừng ở việc ĐẮP dốc bao đất, chưa kể lúc hạ thành.)
- KHOA HỌC: ròng rọc động giảm một nửa lực kéo; xe một bánh (cút kít) dồn sức nặng lên bánh xe nên một người đẩy được gấp mấy lần sức gánh; doanh trại lâu ngày phải đặt hố xí cuối dòng, nước uống đầu dòng.
HƯ CẤU: mọi lời thoại, chiếc xe cút kít đầu tiên, giàn ròng rọc của thợ trong quân, tin đoàn áp giải Túc bị chặn.
"""
import json, sys

EP = 27
JOB = 'tmdv-t27'
TITLE = 'Ăn ngủ cùng thành Ung'

K = lambda **kw: dict(id='khai', name='KHẢI', **kw)
TH = lambda **kw: dict(id='thinh', name='LÊ VĂN THỊNH', **kw)
TC = lambda **kw: dict(id='tuc', name='ĐỖ MINH TÚC', **kw)
Q = lambda **kw: dict(id='quan', name='QUAN COI NGỤC', **kw)
LTK = lambda **kw: dict(id='ltk', name='THÁI ÚY LÝ THƯỜNG KIỆT', **kw)
QH = lambda **kw: dict(id='linh', name='QUÂN HẦU', **kw)
QK = lambda **kw: dict(id='quan', name='QUAN GIỮ KHO', **kw)
TT = lambda **kw: dict(id='thiet', name='PHẠM VĂN THIẾT', **kw)
TL = lambda **kw: dict(id='quan', name='THẦY LANG', **kw)
CO = lambda **kw: dict(id='tu', name='THẰNG CÒ', s=.62, **kw)
ME = lambda **kw: dict(id='tu', name='MẸ THẰNG CÒ', **kw)
LB = lambda **kw: dict(id='tu', name='LÁI BUÔN', **kw)
TD = lambda **kw: dict(id='tongdan', name='TÔNG ĐẢN', **kw)
TP = lambda **kw: dict(id='tu', name='THUYỀN PHU', **kw)
THUYEN = lambda x, w=240, lab='THUYỀN LƯƠNG', f=.9: [x, w, lab, f]
GAO = lambda x, w=170, lab='BAO GẠO', f=1: [x, w, lab, f]
HO = lambda **kw: dict(id='linh', name='ĐINH VĂN HỔ', **kw)
NA = lambda **kw: dict(id='ngocanh', name='NGỌC ANH', **kw)
TK = lambda **kw: dict(id='tu', name='THỦ KHO', **kw)
PHU = lambda x, **kw: dict(id='tu', x=x, s=.78, pose='di', ganh=True, **kw)


CG = lambda **kw: dict(id='tu', name='CỤ GIÀ KHÂM CHÂU', **kw)




S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và giữa vòng vây thành Ung, thứ làm tôi đau đầu nhất không phải quân giặc, mà là ba bao gạo biến mất.",
     dict(bg='kho', label='DOANH TRẠI TRƯỚC THÀNH UNG', cast=[K(x=540, pose='dung', expr='so', focus=True)]), 'cang'),
    ("Tập trước, tôi bắt được Đỗ Minh Túc, giải hắn về kinh, rồi theo Thái úy kéo quân lên vây thành Ung.",
     dict(bg='lang_song', label='TẬP TRƯỚC', cast=[LTK(x=540, pose='chi', expr='gian', focus=True)]), 'lang'),
    # CẢNH 1
    ("Sáng hôm ấy, doanh trại như một cái chợ vỡ.",
     dict(bg='kho', cast=[PHU(360), PHU(720)]), 'cang'),
    ("Một người vác gạo đi ngược chiều, hai chiếc xe đâm sầm vào nhau, bao gạo lăn lông lốc.",
     dict(bg='kho', cast=[dict(id='linh', x=360, s=.85, pose='dung', expr='so'), dict(id='linh', x=720, s=.85, pose='dung', expr='ngac', flip=True)], baskets=[GAO(540, 150)]), 'cang'),
    ("Còn ông Hổ thì đang ngồi ăn cơm ngay cạnh kho lương.",
     dict(bg='kho', cast=[HO(x=540, pose='ngoi', prop='bat', expr='cuoi', focus=True)]), 'lang'),
    ("Thấy tôi, ông Hổ hét lên, Khải, có chuyện lớn rồi, gạo trong kho thiếu mất ba bao.",
     dict(bg='kho', cast=[HO(x=540, pose='ngoi', prop='bat', expr='so', talk=True, focus=True)],
          card=dict(type='banner', text='THIẾU 3 BAO GẠO', fs=42, y=566)), 'cang'),
    ("Tôi hỏi, ai quản kho.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='ngoi', prop='bat', expr='so', flip=True)]), 'lang'),
    ("Ông Hổ đáp, ta.",
     dict(bg='kho', cast=[HO(x=540, pose='ngoi', prop='bat', expr='thuong', talk=True, focus=True)], cam=[[1.15, 540, 1000]]), 'lang'),
    ("Thế ba bao gạo đâu, ông bảo ta đang điều tra.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='ngoi', prop='bat', expr='gian', talk=True, flip=True)]), 'lang'),
    ("Tôi nhìn cái bát cơm to như cái chậu trên tay ông, điều tra bằng cách ăn thử à.",
     dict(bg='kho', cast=[HO(x=540, pose='ngoi', prop='bat', expr='ngac', focus=True)], cam=[[1.2, 540, 1050]]), 'ket'),
    ("Ông Hổ lặng lẽ đặt bát xuống.",
     dict(bg='kho', cast=[HO(x=540, pose='ngoi', expr='buon', focus=True)]), 'ket'),
    # CẢNH 2
    ("Tôi đi một vòng quanh doanh trại.",
     dict(bg='kho', cast=[K(x=540, pose='di', expr='gian', focus=True)]), 'lang'),
    ("Gạo để sát chỗ ngủ, dụng cụ chất lẫn với lương, xe đi đường nào cũng được, người nhận hàng không ghi một chữ.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='paper', lines=['GẠO SÁT CHỖ NGỦ', 'DỤNG CỤ LẪN VỚI LƯƠNG', 'XE KHÔNG CÓ ĐƯỜNG RIÊNG', 'NHẬN HÀNG KHÔNG GHI'], fs=32, y=560)), 'lang'),
    ("Mọi người làm rất chăm, nhưng không ai biết mình đang làm gì.",
     dict(bg='kho', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Một người lính cãi, chúng tôi vẫn làm thế từ trước đến nay.",
     dict(bg='kho', cast=[dict(id='linh', x=540, s=.9, pose='dung', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Tôi đáp, vì thế nên mới mất ba bao gạo mà không ai hay.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='gian', talk=True), dict(id='linh', x=740, s=.9, pose='dung', expr='so', flip=True)]), 'ket'),
    ("Ngọc Anh vừa theo đoàn tiếp tế từ kinh lên, khoanh tay hỏi, ngươi định bắt cả doanh trại ngồi học viết chữ sao.",
     dict(bg='kho', cast=[NA(x=540, pose='dung', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Không, chỉ cần người giữ kho biết đếm.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='cuoi', talk=True), NA(x=740, pose='dung', expr='gian', flip=True)]), 'lang'),
    ("Ông Hổ giơ tay, ta biết đếm.",
     dict(bg='kho', cast=[HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Thế thì đếm xem ông đã ăn bao nhiêu bát, ông Hổ gãi đầu, việc này cần thời gian.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='so', talk=True, flip=True)]), 'ket'),
    # CẢNH 3
    ("Tôi dựng biển gỗ chia doanh trại thành từng khu, kho lương tách hẳn khỏi chỗ ăn ngủ.",
     dict(bg='kho', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['KHU BẾP', 'KHU NGỦ', 'KHU KHO LƯƠNG', 'KHU THƯƠNG BINH'], fs=36, y=560)), 'lang'),
    ("Mỗi bao gạo đánh một dấu, có người nhận, có người chở, có người ghi.",
     dict(bg='kho', cast=[K(x=540, pose='cam', prop='so', expr='gian', focus=True)], baskets=[GAO(300), GAO(780)]), 'lang'),
    ("Tôi làm mẫu trên tấm bảng gỗ, nhập mười bao, xuất ba bao, còn bảy bao.",
     dict(bg='kho', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='table', cols=['NHẬP', 'XUẤT', 'CÒN'], rows=[['10', '3', '7']], fs=40, y=560)), 'lang'),
    ("Ông Hổ hỏi, nếu ta ăn một bao thì ghi thế nào.",
     dict(bg='kho', cast=[HO(x=540, pose='dung', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Ghi tên ông vào sổ.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Không còn cách nào khác à, Ngọc Anh bật cười thành tiếng.",
     dict(bg='kho', cast=[HO(x=330, pose='dung', expr='buon', talk=True), NA(x=740, pose='dung', expr='cuoi', flip=True)]), 'ket'),
    ("Nếu là bạn, bạn có để ông Hổ giữ kho tiếp không?",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='choice', a='GIỮ HỔ', b='ĐỔI NGƯỜI', fs=40, y=580)), 'cang'),
    # CẢNH 4
    ("Tôi cho chạy thử một chuyến, một nhóm đẩy xe một bánh, một nhóm kéo ròng rọc, mỗi nhóm một đường riêng.",
     dict(bg='kho', cast=[dict(id='linh', x=330, s=.85, pose='cam', expr='gian'), dict(id='linh', x=760, s=.85, pose='cam', expr='gian', flip=True)]), 'lang'),
    ("Ông Hổ giành lấy chiếc xe chở nặng nhất, để mọi người thấy sức mình.",
     dict(bg='kho', cast=[HO(x=540, pose='di', expr='cuoi', focus=True)]), 'lang'),
    ("Đi được một đoạn, bánh xe lún xuống bùn, không nhúc nhích.",
     dict(bg='lang_song', rain=True, cast=[HO(x=540, pose='cam', expr='so', focus=True)],
          card=dict(type='banner', text='XE SA LẦY', fs=44, y=566)), 'cang'),
    ("Ông Hổ đỏ mặt đẩy, gân cổ đẩy, xe vẫn đứng yên.",
     dict(bg='lang_song', rain=True, cast=[HO(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.15, 540, 1000]]), 'cang'),
    ("Tôi hét, dừng lại, đừng dùng sức vô ích.",
     dict(bg='lang_song', rain=True, cast=[K(x=330, pose='chi', expr='gian', talk=True), HO(x=740, pose='cam', expr='so', flip=True)]), 'cang'),
    ("Tôi bảo dỡ bớt hai bao lên phía trước cho dồn sức nặng lên bánh, rồi kê một tấm ván dưới bánh xe.",
     dict(bg='lang_song', rain=True, cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['DỒN TẢI LÊN BÁNH', 'KÊ VÁN DƯỚI BÁNH'], fs=38, y=570)), 'lang'),
    ("Chỉ một cái đẩy nhẹ, chiếc xe trườn ra khỏi vũng bùn.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)]), 'ket'),
    ("Ông Hổ phủi tay, ta biết ngay mà, ta chỉ đang thử sức bền của chiếc xe.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True)]), 'ket'),
    ("Nhưng sang chuyến thứ ba, trục gỗ của chiếc xe vẫn gãy đôi, vì trong quân không còn sắt để làm trục.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='buon', focus=True)],
          card=dict(type='banner', text='GÃY TRỤC – THIẾU SẮT', fs=40, y=566)), 'buon'),
    ("Thợ đành đẽo trục bằng gỗ lim, xe chạy chậm hơn, nhưng ngày nào cũng chạy.",
     dict(bg='kho', cast=[dict(id='tu', name='THỢ TRONG QUÂN', x=540, pose='cam', expr='gian', focus=True)]), 'lang'),
    # CẢNH 5
    ("Chiều hôm ấy, một người lính liên lạc phi ngựa vào trại.",
     dict(bg='kho', cast=[dict(id='linh', x=540, s=.9, pose='di', expr='so', focus=True)]), 'cang'),
    ("Bẩm tướng quân, đoàn giải Túc bị chặn giữa đường.",
     dict(bg='kho', cast=[dict(id='linh', x=540, s=.9, pose='dung', expr='so', talk=True, focus=True)],
          card=dict(type='banner', text='ĐOÀN GIẢI TÚC BỊ CHẶN', fs=40, y=566)), 'cang'),
    ("Tôi quay phắt lại, tài liệu đâu.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='so', talk=True, focus=True)], cam=[[1.15, 540, 1000]]), 'cang'),
    ("Chiếc hòm đã biến mất.",
     dict(bg='kho', cast=[dict(id='linh', x=540, s=.9, pose='dung', expr='buon', talk=True, focus=True)]), 'cang'),
    ("Ngọc Anh hỏi, bên trong có gì, người lính chỉ biết đáp, những tài liệu quan trọng.",
     dict(bg='kho', cast=[NA(x=330, pose='dung', expr='so', talk=True), dict(id='linh', x=740, s=.9, pose='dung', expr='buon', flip=True)]), 'cang'),
    ("Chiếc xe áp giải được kéo về sau, trống trơn, chỉ còn một đoạn dây buộc.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'buon'),
    ("Tôi giơ tay chặn ông Hổ đang định cầm đoạn dây lên, không ai được động vào thứ gì trên chiếc xe này.",
     dict(bg='kho', cast=[K(x=330, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='ngac', flip=True)]), 'cang'),
    # CẢNH 6
    ("Tôi cúi xuống nhìn kỹ cái nút thắt.",
     dict(bg='kho', cast=[K(x=540, pose='cui', expr='gian', focus=True)], cam=[[1.2, 540, 1050]]), 'cang'),
    ("Rồi tôi nhìn Ngọc Anh, người buộc đoạn dây này không phải người làm việc trong doanh trại.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='gian', talk=True), NA(x=740, pose='dung', expr='so', flip=True)]), 'cang'),
    ("Sao ngươi biết, vì lính ở đây ai cũng buộc nút chéo, còn nút này thắt vòng kép, kiểu của người quen buộc dây thuyền.",
     dict(bg='kho', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['LÍNH TRẠI: NÚT CHÉO', 'NÚT NÀY: VÒNG KÉP', '= NGƯỜI QUEN BUỘC THUYỀN'], fs=34, y=560)), 'cang'),
    ("Một vụ mất cắp lớn hơn ba bao gạo đang nấp ngay sau cuộc vây thành.",
     dict(bg='kho', night=True, cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'buon'),
    ("Còn bạn, bạn nghĩ ai đã buộc nút dây ấy?",
     dict(bg='kho', night=True, cast=[K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='NGƯỜI CỦA TÚC', b='NGƯỜI TRONG TRIỀU', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Sáng hôm ấy, doanh trại', 'Tôi đi một vòng', 'Tôi dựng biển gỗ', 'Tôi cho chạy thử', 'Chiều hôm ấy, một người', 'Tôi cúi xuống nhìn')
CHOICE_STARTS = ('Nếu là bạn',)

PARA_BREAK_BEFORE = {i for i, (s, _, _) in enumerate(S) if s.startswith(PARA_STARTS)}
CHOICE = {i for i, (s, _, _) in enumerate(S) if s.startswith(CHOICE_STARTS)}


def tts_text():
    out = []
    for i, (s, _, _) in enumerate(S):
        if i in PARA_BREAK_BEFORE:
            out.append('\n')
        out.append(s + (' [nghỉ 1.2]' if i in CHOICE else '') + ' ')
    return ''.join(out).replace(' \n', '\n').strip()


def spec(voice=None):
    sp = dict(
        series='THIÊN MỆNH ĐẠI VIỆT', ep_label=f'TẬP {EP} · {TITLE.upper()}',
        tag_label='TRUYỆN HƯ CẤU – BỐI CẢNH CÓ THẬT', hook_box='XUYÊN KHÔNG VỀ NĂM 1075',
        end_next='TẬP 28: CÁI HÒM BIẾN MẤT', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t27.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
