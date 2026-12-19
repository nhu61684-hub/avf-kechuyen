#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 33: Lũy đất và cọc tre (KỊCH BẢN CHỦ 16/12, KHỔ DÀI).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: lũy bị sụt; nén đất từng lớp; thoát nước; kiểm tra chất lượng; Hổ thử lũy (giáo mắc kẹt); đoạn lũy bị đào rỗng.

CÓ THẬT (≥ 2 nguồn):
- Lý Thường Kiệt cho xây phòng tuyến dọc sông Như Nguyệt (đoạn sông Cầu) để chặn quân Tống, 1076–1077.
  Nguồn: vi.wikiwand "Trận Như Nguyệt"; quanlynhanuoc.vn "Hệ thống di tích phòng tuyến sông Như Nguyệt…"; en.wikipedia "Lý–Song War".
- Phòng tuyến là hệ thống gắn với địa hình tự nhiên, bến vượt, đóng quân (khảo cổ).
  Nguồn: quanlynhanuoc.vn (2 bài, ?p=66234 và 13/10/2026).
  (Cách đắp lũy, cọc tre, rãnh thoát nước trong tập là HƯ CẤU minh họa, không nói là "sử chép".)
- KHOA HỌC: đất đắp từng lớp mỏng và đầm chặt thì ít rỗng, khó sụt; mặt lũy phải có dốc và rãnh cho nước mưa thoát; cỏ phủ giữ đất khỏi xói.
HƯ CẤU: mọi lời thoại, chày đầm bốn tay cầm, đoạn lũy bị đào rỗng, bảng gỗ nghiệm thu.
Không máu me: Hổ chỉ suýt đâm vào chân, giáo xuyên mũi giày cỏ.
"""
import json, sys

EP = 33
JOB = 'tmdv-t33'
TITLE = 'Lũy đất và cọc tre'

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

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay tôi phải dạy cả một đạo quân cách đắp đất, việc mà ai ở đây cũng nghĩ là mình đã biết từ thuở lọt lòng.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', label='BỜ NAM SÔNG NHƯ NGUYỆT'), 'cang'),
    ("Tập trước, tôi đo sâu, đo dòng chảy, vẽ bản đồ sông Như Nguyệt, ông Hổ rơi xuống sông, còn tôi nhận ra đây chính là sông Cầu, nơi tôi đã rơi xuống năm 2026.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True, label='TẬP TRƯỚC'), 'lang'),
    ("Sáng hôm sau, Ngọc Anh hỏi tôi, hôm qua ngươi nói rơi xuống ở đâu.",
     sh(NA(x=330, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='lang_song'), 'cang'),
    ("Tôi bảo, rơi xuống sông thôi, lần ông Hổ rơi ấy, rồi vội đi xem lũy, không dám nhìn vào mắt cô.",
     sh(K(x=540, pose='di', expr='buon', focus=True), bg='lang_song'), 'buon'),
    # CẢNH 1 – LŨY SỤT
    ("Dọc bờ nam, hàng nghìn người đang đắp lũy, đất đổ từ sọt xuống thành đống, dậm qua loa vài cái rồi đổ tiếp.",
     sh(PHU(330), PHU(560), PHU(790), bg='lang_song'), 'lang'),
    ("Lũy lên rất nhanh, nhanh đến mức các tướng ai cũng hài lòng.",
     sh(dict(id='quan', name='MỘT VỊ TƯỚNG', x=540, pose='chi', expr='cuoi', focus=True), bg='lang_song'), 'lang'),
    ("Rồi một trận mưa đêm đổ xuống.",
     sh(bg='lang_song', night=True, rain=True), 'cang'),
    ("Sáng ra, một đoạn lũy dài cả trăm bước sụt xuống như cái bánh đúc ngâm nước, đất bùn tràn ra tận mép sông.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', rain=True, card=ban('LŨY SỤT SAU 1 TRẬN MƯA', 40)), 'cang'),
    ("Lính lại xúc đất, chặt tre, đắp lại đúng như cũ.",
     sh(PHU(400), PHU(680), bg='lang_song', rain=True), 'lang'),
    ("Tôi cúi xuống nhìn chỗ đất sụt, đất tơi, rỗng, lớp trên tách khỏi lớp dưới như hai tấm chăn.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='lang_song', cam=[[1.15, 540, 1050]]), 'lang'),
    ("Nếu cứ đắp như thế này, ngày mai lại phải sửa.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Tôi xin vào gặp Thái úy, xin cho đắp lại theo cách khác.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True), bg='lang_song'), 'lang'),
    ("Thái úy nhìn tôi rất lâu, ngươi đo sông giỏi, nhưng ngươi đã từng xây thành bao giờ chưa.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Thợ đắp đê nhà ta làm việc này cả trăm năm nay.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Tôi không cãi, chỉ đưa tay chỉ đoạn lũy vừa sụt, rồi đoạn đang đắp lại.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Thưa Thái úy, ngài muốn tin lời tôi, hay muốn đắp lại lần thứ ba.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('TIN TÔI – HAY ĐẮP LẦN THỨ 3?', 38)), 'cang'),
    ("Thái úy im một lúc, rồi cho tôi một đoạn năm mươi bước, mười ngày, và một trăm người, làm không xong thì đắp theo cách cũ.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('50 BƯỚC', '10 NGÀY', '100 NGƯỜI', fs=38)), 'ket'),
    # CẢNH 2 – NÉN ĐẤT
    ("Việc đầu tiên tôi làm không phải là đắp, mà là bày hai cái sọt trước mặt mọi người.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Sọt thứ nhất, đất đổ vào để nguyên, sọt thứ hai, đất đổ từng lớp mỏng, mỗi lớp nện chặt bằng chày gỗ.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', card=pap('SỌT 1: ĐỔ NGUYÊN', 'SỌT 2: TỪNG LỚP + NỆN CHẶT', fs=36)), 'lang'),
    ("Rồi tôi dội lên mỗi sọt một gáo nước.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Sọt thứ nhất lún xuống một đốt tay, nước rỉ ra đục ngầu, sọt thứ hai vẫn nguyên, nước đọng trên mặt rồi chảy tràn đi.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Ngọc Anh nhìn hai cái sọt, vậy làm chậm hơn lại chắc hơn.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Đúng, làm nhanh mà phải làm lại ba lần thì còn chậm hơn.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song', card=ban('NHANH MÀ LÀM LẠI 3 LẦN = CHẬM HƠN', 32)), 'ket'),
    ("Mỗi lớp đất dày không quá một gang tay, tưới hơi ẩm, rồi nện cho đến khi gót chân dẫm lên không còn in dấu.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('MỖI LỚP ≤ 1 GANG TAY', 'TƯỚI HƠI ẨM', 'NỆN ĐẾN KHI GÓT KHÔNG IN DẤU', fs=32)), 'lang'),
    ("Nhưng nện bằng chày tay thì chậm như rùa, cả trăm người cả ngày chỉ được vài lớp.",
     sh(PHU(400), PHU(680), bg='lang_song'), 'buon'),
    ("Tôi nhờ thợ đẽo một khúc gỗ lim to, gắn bốn tay cầm, bốn người cùng nhấc lên, thả xuống theo nhịp hô.",
     sh(K(x=330, pose='chi', expr='gian', talk=True), dict(id='tu', name='THỢ ĐẮP ĐÊ', x=740, pose='cam', expr='gian', flip=True), bg='lang_song', card=pap('CHÀY ĐẦM 4 TAY CẦM', '4 NGƯỜI – 1 NHỊP HÔ', fs=36)), 'lang'),
    ("Lão thợ đắp đê già nhìn cái chày, gật gù, bảo làng ông cũng có cái giống thế này, chỉ là để đầm nền đình, chưa ai nghĩ đem ra đắp lũy.",
     sh(dict(id='tu', name='THỢ ĐẮP ĐÊ', x=540, pose='cam', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Thứ tôi mang đến không phải cái chày, mà là việc đếm lớp và đo xem đã chặt chưa.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song'), 'lang'),
    # CẢNH 3 – THOÁT NƯỚC
    ("Đến ngày thứ tư, lại mưa.",
     sh(bg='lang_song', rain=True, label='NGÀY THỨ TƯ'), 'cang'),
    ("Đoạn lũy mới không sụt, nhưng nước đọng thành vũng trên mặt lũy, rồi tìm đường rỉ xuống chân, khoét thành những rãnh nhỏ.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song', rain=True), 'buon'),
    ("Đất chặt rồi, nhưng nước vẫn còn đường đi, mà nước đi đến đâu, đất trôi đến đó.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', rain=True), 'lang'),
    ("Tôi cho làm mặt lũy dốc nhẹ ra phía sau, đào rãnh dọc chân lũy dẫn nước ra sông, cứ hai mươi bước lại có một ống tre chôn chéo để nước thoát.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('MẶT LŨY DỐC NHẸ', 'RÃNH DỌC CHÂN LŨY', 'ỐNG TRE THOÁT NƯỚC / 20 BƯỚC', fs=32)), 'lang'),
    ("Mặt ngoài thì đắp những tảng đất còn nguyên cỏ, rễ cỏ đan vào nhau, giữ đất không trôi.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Ông Hổ nghe xong, hỏi, vậy có cần đào mương quanh giường ngủ của ta không.",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Nếu ông cứ làm đổ nước thì cần.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Vì đêm nào ông Hổ cũng làm đổ bát nước đặt đầu giường, mà đêm nào ông cũng đổ cho con chuột.",
     sh(HO(x=540, pose='ngoi', prop='bat', expr='cuoi', focus=True), bg='lang_song', night=True), 'ket'),
    ("Có những việc tôi không làm được, như tìm đủ tre già cho cả trăm ống thoát nước, vì tre già đã phải dành để làm cọc.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song'), 'buon'),
    ("Đành dùng tre non, mỗi mùa mưa phải thay một lần, và tôi ghi điều đó vào sổ, để người giữ lũy sau này biết.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song'), 'lang'),
    # CẢNH 4 – KIỂM TRA
    ("Ngày thứ bảy, đoạn lũy của tôi xong một nửa.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', label='NGÀY THỨ BẢY'), 'lang'),
    ("Tôi chia cả đội thành từng nhóm mười người, mỗi nhóm giữ năm bước lũy, từ đắp, nện, đến làm rãnh.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Xong đoạn nào, nhóm bên cạnh sang kiểm, dẫm thử, xọc que thử, dội nước thử, đạt thì mới được bàn giao.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('DẪM THỬ', 'XỌC QUE THỬ', 'DỘI NƯỚC THỬ', '→ ĐẠT MỚI BÀN GIAO', fs=34)), 'lang'),
    ("Nhóm tự kiểm phần mình thì bao giờ cũng thấy mình làm tốt, phải để người khác kiểm mới ra lỗi.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song'), 'lang'),
    ("Ngọc Anh treo một tấm bảng gỗ ở đầu lũy, đoạn nào xong khoanh tròn, đoạn nào phải sửa gạch chéo, ghi tên nhóm.",
     sh(NA(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', card=dict(type='table', cols=['ĐOẠN', 'NHÓM', 'KIỂM'], rows=[['1–5', 'NHÓM 1', 'ĐẠT'], ['6–10', 'NHÓM 2', 'SỬA'], ['11–15', 'NHÓM 3', 'ĐẠT']], fs=32, y=560)), 'lang'),
    ("Chẳng nhóm nào muốn tên mình nằm cạnh dấu gạch chéo, nên họ tự sửa trước khi bị kiểm.",
     sh(PHU(400), PHU(680), bg='lang_song'), 'ket'),
    ("Nếu là bạn, bạn có cho các nhóm thi đua nhau xem ai đắp nhanh nhất không?",
     sh(K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', card=dict(type='choice', a='CÓ, THI NHANH', b='KHÔNG, THI CHẮC', fs=38, y=580)), 'cang'),
    ("Tôi cho thi, nhưng không thi nhanh, mà thi đoạn nào qua được ba trận mưa không sụt.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    # CẢNH 5 – HỔ THỬ LŨY
    ("Ngày thứ mười, tôi mời Thái úy ra nghiệm thu.",
     sh(LTK(x=330, pose='dung', expr='gian'), K(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', label='NGÀY THỨ MƯỜI'), 'cang'),
    ("Để thử lũy chắc đến đâu, ông Hổ xung phong cầm giáo đâm thử.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ông lấy đà, hét một tiếng, đâm thẳng vào thân lũy.",
     sh(HO(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'cang'),
    ("Mũi giáo cắm vào một gang tay, rồi dừng lại, ông Hổ quay sang, mặt rạng rỡ, lũy rất chắc.",
     sh(HO(x=540, pose='cam', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Rồi ông kéo giáo ra, kéo mãi, kéo mãi, cán giáo không nhúc nhích.",
     sh(HO(x=540, pose='cam', expr='so', focus=True), bg='lang_song'), 'lang'),
    ("Ông đang kiểm tra lũy hay đang phá lũy đấy.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ta đang kiểm tra rất nghiêm túc.",
     sh(HO(x=540, pose='cam', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Tôi bảo thử thêm một lần ở đoạn đắp kiểu cũ bên cạnh.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Lần này mũi giáo ngập đến tận cán, xuyên qua đất tơi như xuyên qua đống trấu, ông Hổ mất đà ngã chúi, mũi giáo cắm xuống đất, xuyên thủng mũi giày cỏ của ông, suýt nữa thì trúng chân.",
     sh(HO(x=540, pose='cui', expr='so', focus=True), bg='lang_song', card=ban('SUÝT TRÚNG CHÂN', 42)), 'cang'),
    ("Ông Hổ ngồi bệt xuống, nhìn mũi giày thủng, rồi tuyên bố đoạn cũ yếu hơn đoạn mới đúng bằng một cái chân.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Thái úy không cười, nhưng tôi thấy khóe miệng ông khẽ động.",
     sh(LTK(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song'), 'ket'),
    ("Ông cho truyền cách đắp ấy ra khắp phòng tuyến, kèm tấm bảng gỗ và lệnh nhóm này kiểm nhóm kia.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('TRUYỀN RA KHẮP PHÒNG TUYẾN', 38)), 'ket'),
    ("Rồi ông nói riêng với tôi, sông là bức tường trời cho, lũy là bức tường người đắp, còn bức tường cuối cùng là lòng người giữ lũy.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    # CẢNH 6 – ĐÀO RỖNG
    ("Đêm hôm ấy, trời không mưa.",
     sh(bg='lang_song', night=True), 'cang'),
    ("Một người lính tuần gõ cửa lều tôi, bảo chân lũy ở đoạn gần bến thứ tư sụt xuống một chỗ, lạ lắm.",
     sh(LINH(540, pose='dung', expr='so', talk=True, focus=True), bg='lang_song', night=True), 'cang'),
    ("Không mưa mà đất sụt.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True), 'cang'),
    ("Tôi cầm đèn ra, đúng đoạn lũy vừa được nhóm kiểm đánh dấu đạt hôm qua.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', night=True, lantern=(540, 960)), 'cang'),
    ("Tôi lấy một thanh gỗ dài, xọc vào chân lũy, chỗ khác xọc vào đều cứng, riêng chỗ này thanh gỗ thụt vào như xọc vào khoảng không.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='lang_song', night=True, lantern=(540, 960), cam=[[1.15, 540, 1050]]), 'cang'),
    ("Bên trong là một cái hang rỗng, đủ cho một người chui vào, đất bị móc ra từ phía sông, rồi lấp lại ở miệng cho khỏi lộ.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='lang_song', night=True, lantern=(540, 960), card=ban('LŨY BỊ ĐÀO RỖNG TỪ PHÍA SÔNG', 34)), 'cang'),
    ("Một lớp đất chặt mỏng bên ngoài, bên trong rỗng, chỉ cần nước lên hay một đám người dẫm lên là cả đoạn lũy sẽ đổ.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True), 'cang'),
    ("Có người đã động vào công trình này.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', night=True), 'cang'),
    ("Và kẻ ấy biết rất rõ đoạn nào đã được kiểm, đoạn nào sẽ không ai xọc que kiểm lại.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', night=True), 'cang'),
    ("Dưới chân lũy, trong bùn, tôi nhặt được một đoạn dây buộc sọt đất, đầu dây giắt ngược vào trong.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='lang_song', night=True, lantern=(540, 960), card=pap('NÚT VÒNG KÉP', 'ĐẦU DÂY GIẮT NGƯỢC', fs=38)), 'cang'),
    ("Kẻ phá hoại không ở bên kia sông, hắn đang ở ngay trong phòng tuyến.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True, card=ban('KẺ PHÁ HOẠI Ở TRONG PHÒNG TUYẾN', 34)), 'buon'),
    ("Còn bạn, bạn nghĩ kẻ đào lũy đã biết đoạn nào được kiểm nhờ ai, người trong nhóm kiểm, hay người đọc được tấm bảng gỗ?",
     sh(K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='so', flip=True), bg='lang_song', night=True, card=dict(type='choice', a='NGƯỜI NHÓM KIỂM', b='NGƯỜI ĐỌC BẢNG', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Dọc bờ nam, hàng nghìn', 'Việc đầu tiên tôi làm không phải', 'Đến ngày thứ tư, lại mưa', 'Ngày thứ bảy, đoạn lũy', 'Ngày thứ mười, tôi mời', 'Đêm hôm ấy, trời không mưa')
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
        end_next='TẬP 34: MÃ CỜ BỊ LỘ', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
