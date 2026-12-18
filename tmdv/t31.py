#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 31: Bếp lửa bên kia biên giới (KỊCH BẢN CHỦ 16/12, KHỔ DÀI).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: tin quân Tống; đếm bếp lửa; Hổ đếm đom đóm; thương nhân pha lê; đối chiếu dữ liệu; dòng sông.

CÓ THẬT (≥ 2 nguồn):
- Năm 1076 nhà Tống chuẩn bị phản công Đại Việt, do Quách Quỳ, Triệu Tiết cầm quân.
  Nguồn: vi.wikiwand "Trận Như Nguyệt"; en.wikipedia "Battle of Như Nguyệt River (1077)"; en.wikipedia "Lý–Song War".
- Lý Thường Kiệt chọn thế phòng thủ, dựa vào sông Như Nguyệt (một đoạn sông Cầu) để lập phòng tuyến.
  Nguồn: vi.wikiwand "Trận Như Nguyệt"; quanlynhanuoc.vn (bài về phòng tuyến Như Nguyệt gắn với sông Cầu).
  (Tập này chỉ đến lúc Khải chỉ vào dòng sông trên bản đồ; khảo sát để tập 32.)
- PHƯƠNG PHÁP: ước lượng quân số qua dấu hiệu gián tiếp (bếp, củi, ngựa, vết xe), đối chiếu nhiều nguồn, đưa ra khoảng chứ không một con số.
HƯ CẤU: trại quân bên kia biên giới và mọi con số ước lượng của trại ấy (không phải tổng quân Tống theo sử), đom đóm, bếp lửa giả, thương nhân pha lê, "người không bao giờ để lộ mặt", mọi lời thoại.
"""
import json, sys

EP = 31
JOB = 'tmdv-t31'
TITLE = 'Bếp lửa biên giới'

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




LAG = lambda **kw: dict(id='linh', name='LÍNH ÁP GIẢI', s=.9, **kw)
PX = lambda **kw: dict(id='tu', name='PHU XE', **kw)
LINH = lambda x, **kw: dict(id='linh', x=x, s=.85, **kw)
def sh(*cast, bg='kho', **kw):
    return dict(bg=bg, cast=list(cast), **kw)
def ban(t, fs=40): return dict(type='banner', text=t, fs=fs, y=566)
def pap(*lines, fs=36): return dict(type='paper', lines=list(lines), fs=fs, y=560)

LB2 = lambda **kw: dict(id='tu', name='THƯƠNG NHÂN PHA LÊ', **kw)
LBAO = lambda **kw: dict(id='linh', name='LÍNH TRẠM BIÊN', s=.9, **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, tôi phải đoán một đạo quân đông bao nhiêu, mà không được đặt chân vào trại của họ.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', label='ĐÀI TÍN HIỆU BIÊN GIỚI'), 'cang'),
    ("Tập trước, tôi dùng ba lá thư giả để lần ra ba người trong triều có thể đã làm lộ tin, và một cái bóng sau rèm bắt đầu hỏi xem tôi thực sự là ai.",
     sh(dict(id='quan', name='???', x=540, pose='ngoi', expr='gian', focus=True), bg='cung', night=True, label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – TIN BÁO
    ("Sáng hôm ấy, một người đưa tin phi ngựa thẳng vào sân phủ Thái úy, áo ướt đẫm.",
     sh(LBAO(x=540, pose='di', expr='so', focus=True), bg='cung'), 'cang'),
    ("Bẩm, quân Tống đang chuẩn bị phản công.",
     sh(LBAO(x=540, pose='dung', expr='so', talk=True, focus=True), bg='cung', card=ban('QUÂN TỐNG CHUẨN BỊ PHẢN CÔNG', 36)), 'cang'),
    ("Đài tín hiệu biên giới kéo năm cờ liền ba ngày, bên kia núi khói bếp mỗi ngày một dày.",
     sh(HO(x=540, pose='chi', expr='so', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Các tướng lập tức họp, người nói Tống kéo sang mười vạn, người nói ba mươi vạn, người bảo chỉ là dọa.",
     sh(dict(id='quan', name='MỘT VỊ TƯỚNG', x=330, pose='chi', expr='gian', talk=True), dict(id='quan', name='VỊ TƯỚNG KHÁC', x=760, pose='chi', expr='so', talk=True, flip=True), bg='cung'), 'cang'),
    ("Mỗi người một con số, và chẳng ai nói được con số ấy từ đâu ra.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Ông Hổ đứng sau tôi, thì thầm, sao không ai hỏi ta, ta đoán cũng giỏi lắm.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'ket'),
    ("Tôi nhìn tấm bản đồ treo trên vách, nhưng không vội nói gì.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', cam=[[1.1, 540, 1000]]), 'lang'),
    ("Thái úy nghe hết rồi quay sang tôi, ngươi nghĩ sao.",
     sh(LTK(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Tôi nghĩ chưa ai đếm cả, thưa Thái úy, chúng ta chỉ đang đoán theo nỗi sợ của mình.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='ngoi', expr='gian', flip=True), bg='cung'), 'ket'),
    ("Thái úy gật đầu, giao cho tôi lên đài biên giới, mang về một con số có lý do.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=ban('MỘT CON SỐ CÓ LÝ DO', 40)), 'ket'),
    # CẢNH 2 – ĐẾM BẾP
    ("Ba ngày sau, tôi, ông Hổ và Ngọc Anh nằm trên đỉnh đồi, nhìn sang trại quân bên kia biên giới.",
     sh(K(x=300, pose='ngoi', expr='gian'), HO(x=540, pose='ngoi', expr='gian'), NA(x=780, pose='ngoi', expr='gian', flip=True), bg='lang_song', label='BA NGÀY SAU'), 'lang'),
    ("Không vào được trại, thì phải đọc những thứ trại để lộ ra ngoài.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Một đạo quân phải ăn, phải nấu, phải cho ngựa uống nước, phải chở lương bằng xe, mà những thứ ấy không giấu được.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Tôi bảo Ngọc Anh kẻ bốn cột trong sổ, bếp lửa, củi, ngựa, vết xe.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song', card=dict(type='table', cols=['BẾP', 'CỦI', 'NGỰA', 'VẾT XE'], rows=[['?', '?', '?', '?']], fs=34, y=560)), 'lang'),
    ("Lính Tống nấu theo đội, mỗi đội một bếp, đếm bếp nhân với người mỗi đội, là ra một con số.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('SỐ BẾP × NGƯỜI MỖI BẾP', '= ƯỚC LƯỢNG 1', fs=36)), 'lang'),
    ("Củi chặt mỗi ngày từ rừng bên kia đồi, đếm số người gánh củi, là ra con số thứ hai.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Một người lính một ngày đốt chừng một bó củi cho bữa ăn, trại càng đông thì rừng càng trụi nhanh.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ngựa phải xuống suối uống nước mỗi sáng, đếm ngựa, là ra con số thứ ba.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Ngọc Anh không chép ngay, cô hỏi, nhưng những dấu hiệu ấy có thể bị đánh lừa.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Đúng, vì thế không được chỉ dựa vào một dấu hiệu.",
     sh(K(x=540, pose='dung', expr='thuong', talk=True, focus=True), bg='lang_song', card=ban('KHÔNG TIN 1 DẤU HIỆU', 40)), 'ket'),
    ("Một kẻ khôn có thể đốt thêm bếp, nhưng khó mà nuôi thêm ngựa, và càng khó làm cho xe rỗng in vết sâu như xe chở gạo.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    # CẢNH 3 – ĐOM ĐÓM
    ("Đêm đầu tiên, tôi giao cho ông Hổ đếm lửa, còn tôi xuống suối xem vết chân ngựa.",
     sh(K(x=330, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='lang_song', night=True), 'lang'),
    ("Ông Hổ nằm trên đồi, mắt mở to, miệng lẩm nhẩm đếm.",
     sh(HO(x=540, pose='ngoi', expr='gian', focus=True), bg='lang_song', night=True), 'lang'),
    ("Lúc tôi quay lại, ông bật dậy, mặt tái mét.",
     sh(HO(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True), 'cang'),
    ("Ta đã đếm được mười nghìn.",
     sh(HO(x=540, pose='chi', expr='so', talk=True, focus=True), bg='lang_song', night=True, card=ban('"MƯỜI NGHÌN!"', 44)), 'cang'),
    ("Ông đếm kiểu gì.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', night=True), 'lang'),
    ("Một đốm là một người.",
     sh(HO(x=540, pose='chi', expr='so', talk=True, focus=True), bg='lang_song', night=True), 'lang'),
    ("Tôi nhìn theo tay ông, ngay dưới chân đồi, cả bãi cỏ đang nhấp nháy những đốm sáng nhỏ, bay lượn lờ.",
     sh(K(x=540, pose='dung', expr='ngac', focus=True), bg='lang_song', night=True, cam=[[1.1, 540, 1050]]), 'lang'),
    ("Đấy là đom đóm.",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='lang_song', night=True, card=ban('ĐẤY LÀ ĐOM ĐÓM', 44)), 'ket'),
    ("Ông Hổ ngẫm một lúc, rồi hạ giọng, vậy quân Tống có nuôi đom đóm để đánh lừa chúng ta không.",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', night=True), 'ket'),
    ("Ngọc Anh phải úp mặt vào cuốn sổ cho khỏi bật cười thành tiếng giữa đêm.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='lang_song', night=True), 'ket'),
    ("Nhưng câu hỏi ngốc nghếch ấy lại không ngốc chút nào.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', night=True), 'lang'),
    ("Đêm thứ hai, số bếp lửa bên kia bỗng tăng gần gấp đôi, chỉ trong một đêm.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg='lang_song', night=True, fire=[[300, 1000, .3], [540, 1000, .3], [780, 1000, .3]], label='ĐÊM THỨ HAI'), 'cang'),
    ("Nếu tin vào bếp, tôi phải báo về kinh rằng quân Tống vừa đến thêm cả một đạo.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg='lang_song', night=True), 'cang'),
    ("Sáng ra, tôi soi ống nhòm, những bếp mới không có nồi, không có người ngồi quanh, khói mỏng như khói đốt rơm.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', card=ban('BẾP KHÔNG NỒI – KHÔNG NGƯỜI', 38)), 'lang'),
    ("Họ cố tình đốt thêm lửa cho ta tưởng họ đông.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'cang'),
    ("Ông Hổ đứng thẳng lên, đắc ý, ta đã bảo mà, họ đánh lừa bằng ánh sáng.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Cách đếm bếp của tôi, đúng một đêm thì hỏng ngay đêm sau.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song'), 'buon'),
    ("Nếu là bạn, bạn tin con số nào, con số đêm đầu, hay con số đêm sau?",
     sh(K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', card=dict(type='choice', a='ĐÊM ĐẦU', b='ĐÊM SAU', fs=40, y=580)), 'cang'),
    ("Tôi không tin con số nào cả, tôi quay sang những thứ khó làm giả hơn.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    # CẢNH 4 – THƯƠNG NHÂN
    ("Trưa hôm ấy, ở chợ biên giới dưới chân đồi, tôi gặp lại một gương mặt quen.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='lang_song', label='CHỢ BIÊN GIỚI'), 'lang'),
    ("Tay thương nhân đã bán cho tôi miếng pha lê làm ống nhòm, người từng bị giữ ở Liêm châu rồi được thả vì không đủ chứng cứ.",
     sh(LB2(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song'), 'cang'),
    ("Ông ta vẫn gánh hàng, vẫn cười, như chưa từng gặp tôi bao giờ.",
     sh(LB2(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song'), 'lang'),
    ("Tôi mua một bát nước, ngồi xuống cạnh gánh hàng.",
     sh(K(x=330, pose='ngoi', expr='thuong'), LB2(x=740, pose='ngoi', expr='cuoi', flip=True), bg='lang_song'), 'lang'),
    ("Ông ta nói nhiều, giá muối bên kia, đường đi bên kia, cả số xe chở gạo qua cửa ải tuần trước.",
     sh(LB2(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ông Hổ đứng sau, mua liền ba cái bánh rán, rồi thì thầm với tôi rằng người này bán bánh ngon, chắc không phải người xấu.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Một người buôn pha lê, không cần biết số xe gạo qua cửa ải.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'cang'),
    ("Tôi hỏi thẳng, ông gặp Túc ở đâu.",
     sh(K(x=330, pose='ngoi', expr='gian', talk=True), LB2(x=740, pose='ngoi', expr='so', flip=True), bg='lang_song'), 'cang'),
    ("Ông ta ngừng cười, phương Bắc.",
     sh(LB2(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Hắn đi cùng ai.",
     sh(K(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Một người không bao giờ để lộ mặt.",
     sh(LB2(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('"KHÔNG BAO GIỜ LỘ MẶT"', 40)), 'cang'),
    ("Lúc nói chuyện, chỉ đứng sau rèm, sai người khác đọc lời mình.",
     sh(LB2(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Rồi ông ta đứng dậy, gánh hàng đi thẳng, không lấy tiền bát nước.",
     sh(LB2(x=540, pose='di', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Ngọc Anh nói nhỏ, kẻ bán hàng mà không lấy tiền, là kẻ vừa bán một thứ khác đắt hơn.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Thứ ông ta vừa bán, là tin, và tôi không biết ông ta bán cho tôi, hay bán tôi cho ai khác.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'buon'),
    ("Một mạng lưới buôn bán qua lại biên giới, vừa chở hàng, vừa chở tin, giống như những chiếc thuyền ở bến Đông.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', card=pap('THƯƠNG NHÂN PHA LÊ', 'ĐỘI THUYỀN BẾN ĐÔNG', 'TÚC Ở PHƯƠNG BẮC', '= MỘT MẠNG LƯỚI?', fs=32)), 'cang'),
    # CẢNH 5 – ĐỐI CHIẾU
    ("Ba ngày tiếp theo, tôi không đếm lửa nữa.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Mỗi sáng, ông Hổ nằm cạnh suối đếm ngựa xuống uống nước, lần này ông đếm từng con một, không đếm đom đóm.",
     sh(HO(x=540, pose='ngoi', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Ngày đầu ông đếm được ba trăm hai mươi con, ngày thứ hai ba trăm mười tám, ông khăng khăng hai con kia trốn đi uống nước suối khác.",
     sh(HO(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Ngọc Anh đếm người gánh củi về trại, và đếm cả số gánh.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Còn tôi xuống con đường đất bên kia suối, đo vết bánh xe lún sâu bao nhiêu đốt ngón tay.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Xe rỗng in vết nông, xe chở gạo in vết sâu, mà vết sâu mỗi ngày một nhiều.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='lang_song', card=pap('XE RỖNG: VẾT NÔNG', 'XE GẠO: VẾT SÂU', 'VẾT SÂU TĂNG MỖI NGÀY', fs=34)), 'lang'),
    ("Họ không chỉ đóng quân, họ đang chất lương để đi xa.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Tối thứ năm, tôi trải sổ ra, bốn cột, bốn con số, chẳng con số nào giống con số nào.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song', night=True, lantern=(540, 960)), 'lang'),
    ("Bếp nói nhiều nhất, vì bị đốt thêm, ngựa nói ít nhất, vì không phải ai cũng có ngựa.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song', night=True, lantern=(540, 960), card=dict(type='table', cols=['DẤU HIỆU', 'NÓI GÌ'], rows=[['BẾP', 'NHIỀU NHẤT (GIẢ)'], ['CỦI', 'VỪA'], ['NGỰA', 'ÍT NHẤT'], ['VẾT XE', 'ĐANG CHẤT LƯƠNG']], fs=30, y=560)), 'lang'),
    ("Tôi bỏ đi con số cao nhất vì biết nó bị làm giả, giữ lại những con số khó làm giả, rồi viết ra một khoảng, không phải một con số.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song', night=True, lantern=(540, 960)), 'lang'),
    ("Riêng trại này, chừng ba đến năm vạn người, và lương đủ cho một chuyến đi xa, chứ không phải chỉ để dọa.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song', night=True, card=ban('TRẠI NÀY: KHOẢNG 3–5 VẠN', 40)), 'ket'),
    ("Ông Hổ hỏi, sao không nói hẳn một con cho gọn.",
     sh(HO(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='lang_song', night=True), 'lang'),
    ("Vì nói một con số chắc nịch mà sai, còn nguy hơn nói một khoảng mà đúng.",
     sh(K(x=540, pose='ngoi_giay', expr='thuong', talk=True, focus=True), bg='lang_song', night=True), 'ket'),
    ("Về kinh, tôi trình lên Thái úy cả bốn cột, cả đêm bếp lửa giả, cả cái khoảng từ ba đến năm vạn.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='ngoi', expr='gian', flip=True), bg='cung'), 'lang'),
    ("Một vị tướng hừ một tiếng, ngươi đi năm ngày mà chỉ mang về một cái khoảng.",
     sh(dict(id='quan', name='MỘT VỊ TƯỚNG', x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'cang'),
    ("Thái úy giơ tay, cái khoảng này có lý do, những con số của các ông thì không.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=ban('CÁI KHOẢNG NÀY CÓ LÝ DO', 38)), 'ket'),
    ("Rồi ông hỏi thêm, nếu họ đông như thế, thì ta đánh ở đâu.",
     sh(LTK(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung'), 'cang'),
    # CẢNH 6 – DÒNG SÔNG
    ("Tôi nhìn lại tấm bản đồ có tỉ lệ mà tôi vẽ từ hồi đầu, từ biên giới về kinh thành.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', cam=[[1.1, 540, 1000]]), 'lang'),
    ("Núi, đèo, rừng, rồi tay tôi dừng lại ở một dòng sông lớn chắn ngang con đường về Thăng Long.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='cung'), 'cang'),
    ("Nếu muốn ngăn một đội quân tiến sâu, đôi khi không cần xây một bức tường.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'cang'),
    ("Ngọc Anh hỏi, vậy cần gì.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Một dòng sông.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=ban('MỘT DÒNG SÔNG', 44)), 'ket'),
    ("Thái úy nhìn rất lâu vào chỗ tay tôi chỉ, chỗ người ta gọi là sông Như Nguyệt.",
     sh(LTK(x=540, pose='dung', expr='gian', focus=True), bg='cung'), 'cang'),
    ("Ông không khen, cũng không chê, chỉ bảo sáng mai ta cùng đi xem con sông ấy.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'ket'),
    ("Quyết định chọn nơi nào làm phòng tuyến là của Thái úy, việc của tôi chỉ là đo cho ông biết con sông ấy sâu bao nhiêu, chảy nhanh bao nhiêu.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='cung'), 'lang'),
    ("Đêm ấy tôi không ngủ được, cái tên Như Nguyệt nghe quen đến lạ, mà tôi không nhớ mình đã nghe ở đâu.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='lang_song', night=True), 'buon'),
    ("Ông Hổ nằm cạnh, ngáy đều, thỉnh thoảng lại lẩm bẩm trong mơ, chín nghìn chín trăm chín mươi chín, mười nghìn.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='lang_song', night=True), 'ket'),
    ("Còn bạn, bạn có tin một dòng sông chặn được một đạo quân đông gấp mấy lần mình không?",
     sh(K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', card=dict(type='choice', a='CHẶN ĐƯỢC', b='KHÔNG CHẶN NỔI', fs=38, y=580)), 'cang'),
]

PARA_STARTS = ('Sáng hôm ấy, một người đưa tin', 'Ba ngày sau, tôi, ông Hổ', 'Đêm đầu tiên, tôi giao', 'Trưa hôm ấy, ở chợ', 'Ba ngày tiếp theo', 'Tôi nhìn lại tấm bản đồ')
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
        end_next='TẬP 32: CON SÔNG LÀM TƯỜNG THÀNH', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
