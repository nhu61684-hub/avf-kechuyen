#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 38: Đêm vượt sông (KỊCH BẢN CHỦ 16/12, KHỔ DÀI, NỀN 3D TỪ TẬP NÀY).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: họp quân; bát nước lạnh đọng giọt (điểm sương); quan sát gió/mây/hơi thở, THẤT BẠI đêm 1 (gió bắc, không sương);
Hổ "ngửi thấy sương" – "ngươi vừa ăn hành"; vượt sông (góc rộng, không thương vong); Túc bị bắt trong doanh trại Tống.

CÓ THẬT (≥ 2 nguồn): cuối mùa xuân 1077 (en.wiki: chuẩn bị phản công cuối tháng 2/1077) Lý Thường Kiệt bất ngờ cho quân vượt sông Như Nguyệt
đánh vào doanh trại quân Tống ở bờ bắc (vi.wikiwand "Trận Như Nguyệt": đánh doanh trại Triệu Tiết; sách "Lý Thường Kiệt" (pubhtml5) tr.312: trại Triệu Tiết bị tấn công
bất ngờ). Nguồn KHÔNG ghi là ban đêm → phim nói rõ "sử không chép giờ nào, trong câu chuyện của tôi…". Không nêu thương vong, không cảnh đánh.
KHOA HỌC: hơi nước đọng trên vật lạnh (điểm sương), gió khuấy lớp khí sát mặt nước làm khó tạo sương, trời quang mất nhiệt nhanh về đêm; dự báo là khả năng.
HƯ CẤU: Túc, dấu triện con thuyền, việc Khải đo thời tiết, mọi lời thoại.
"""
import json, sys

EP = 38
JOB = 'tmdv-t38'
TITLE = 'Đêm vượt sông'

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
def sh(*cast, bg='3d:bo_song', **kw):
    return dict(bg=bg, cast=list(cast), **kw)
def ban(t, fs=40): return dict(type='banner', text=t, fs=fs, y=566)
def pap(*lines, fs=36): return dict(type='paper', lines=list(lines), fs=fs, y=560)

CO = lambda **kw: dict(id='tu', name='THẰNG CÒ', s=.62, **kw)
QY = lambda **kw: dict(id='ongdo', name='THẦY THUỐC QUÂN', **kw)
TUONG = lambda **kw: dict(id='quan', name='MỘT VỊ TƯỚNG', **kw)

PHUNG = lambda **kw: dict(id='quan', name='THƯ LẠI PHÙNG', **kw)
TU = lambda **kw: dict(id='ongdo', name='ÔNG TỪ GIỮ ĐỀN', **kw)
LD = lambda **kw: dict(id='tu', name='NGƯỜI LÁI ĐÒ', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và đêm nay cả phòng tuyến Như Nguyệt chờ tôi trả lời một câu tưởng như rất dễ: sương có xuống hay không.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song', label='BỜ NAM SÔNG NHƯ NGUYỆT'), 'cang'),
    ("Tập trước, nhờ tiếng thì thầm dội qua bức tường cong của ngôi đền, chúng tôi bắt được thư lại Phùng, và biết Túc đang ở trong doanh trại quân Tống.",
     sh(K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:bo_song', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – HỌP QUÂN
    ("Chiều hôm ấy, Thái úy Lý Thường Kiệt gọi các tướng vào lều chỉ huy.",
     sh(LTK(x=540, pose='dung', expr='gian', focus=True), bg='3d:leu_chi_huy', label='LỀU CHỈ HUY'), 'cang'),
    ("Trên án thư là tấm bản đồ khúc sông, có vòng đỏ khoanh bến thứ tư và hai khúc quanh mà dân chài vẫn kéo thuyền qua bãi cát.",
     sh(LTK(x=380, pose='chi', expr='gian'), K(x=760, pose='dung', expr='gian', flip=True), bg='3d:leu_chi_huy', card=pap('BẾN THỨ TƯ: 2 NÚT', 'HAI KHÚC QUANH', 'BÃI CÁT LÚC CẠN', fs=36)), 'cang'),
    ("Thái úy không nói sẽ làm gì, ông chỉ hỏi những câu rất ngắn.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'cang'),
    ("Thuyền đủ chưa, lương đủ chưa, người đã quen đường chưa.",
     sh(LTK(x=300, pose='chi', expr='gian', talk=True), TUONG(x=720, pose='chao', expr='gian', flip=True), bg='3d:leu_chi_huy'), 'cang'),
    ("Rồi ông quay sang tôi: trời mấy đêm tới thế nào.",
     sh(LTK(x=330, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:leu_chi_huy'), 'cang'),
    ("Một vị tướng bật cười, hỏi từ bao giờ trong quân lại cần thầy bói.",
     sh(TUONG(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Tôi đáp, tôi không bói, tôi chỉ ghi lại những gì trời đã làm, rồi đoán xem trời sắp làm gì.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Thái úy giao cho tôi ba ngày, một cuốn sổ, và ông Hổ.",
     sh(LTK(x=280, pose='dung', expr='gian'), K(x=560, pose='cam', prop='so', expr='gian'), HO(x=820, pose='dung', expr='cuoi', flip=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Ông Hổ nghe đến chữ ông Hổ thì ưỡn ngực, như vừa được phong tướng.",
     sh(HO(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Rồi ông ghé tai hỏi nhỏ, coi trời thì có được thêm phần cơm không.",
     sh(HO(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Tôi bảo, đoán đúng thì ông thêm một bát, đoán sai thì cả hai nhịn bữa tối.",
     sh(K(x=380, pose='chi', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Cuốn sổ của tôi có bốn cột: giờ, gió, mây, và mặt bát nước.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:bo_song_ngay', label='SỔ GHI TRỜI', card=dict(type='table', cols=['GIỜ', 'GIÓ', 'MÂY', 'BÁT NƯỚC'], rows=[['CHIỀU', 'BẮC NHẸ', 'MỎNG', 'KHÔ'], ['TỐI', 'LẶNG', 'KHÔNG', '?']], hl=1)), 'lang'),
    ("Gió thì tôi buộc một dải vải lên ngọn sào, xem nó bay về phía nào, phất mạnh hay rũ xuống.",
     sh(K(x=420, pose='chi', expr='gian'), HO(x=780, pose='dung', expr='ngac', flip=True), bg='3d:bo_song_ngay'), 'lang'),
    ("Ông Hổ buộc thêm một dải nữa ở sào bên cạnh, để hai dải đấu với nhau cho vui.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:bo_song_ngay'), 'ket'),
    # CẢNH 2 – BÁT NƯỚC
    ("Chập tối, tôi múc một bát nước giếng thật lạnh, đặt giữa bãi cát.",
     sh(K(x=540, pose='cam', prop='bat', expr='gian', focus=True), bg='3d:bo_song', label='CHẬP TỐI'), 'lang'),
    ("Chẳng bao lâu, mặt ngoài cái bát lấm tấm những giọt nước li ti, dù chẳng ai làm đổ.",
     sh(K(x=380, pose='cui', expr='gian'), NA(x=740, pose='cui', expr='ngac', flip=True), bg='3d:bo_song', card=ban('MẶT NGOÀI BÁT: ĐỌNG GIỌT LI TI', 38)), 'lang'),
    ("Ngọc Anh chạm ngón tay vào, nước lạnh và trong, không phải nước rỉ ra từ trong bát.",
     sh(NA(x=540, pose='chi', expr='ngac', focus=True), bg='3d:bo_song'), 'lang'),
    ("Cô hỏi, vậy sương mù cũng giống như những giọt nước này?",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:bo_song'), 'lang'),
    ("Tôi gật đầu, về bản chất, sương là vô số giọt nước rất nhỏ lơ lửng trong không khí.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:bo_song'), 'lang'),
    ("Không khí lúc nào cũng ngậm hơi nước, chỉ là ta không nhìn thấy.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song'), 'lang'),
    ("Gặp chỗ lạnh, như thành bát này, hay mặt sông khi đêm xuống, hơi nước đọng lại thành giọt.",
     sh(K(x=380, pose='chi', expr='gian'), NA(x=740, pose='dung', expr='gian', flip=True), bg='3d:bo_song', card=pap('KHÍ CÓ HƠI NƯỚC', '+ GẶP CHỖ LẠNH', '= ĐỌNG THÀNH GIỌT', fs=36)), 'lang'),
    ("Bát đọng giọt càng sớm, nghĩa là không khí càng nặng nước, đêm nay càng dễ có sương.",
     sh(K(x=540, pose='cam', prop='bat', expr='gian', focus=True), bg='3d:bo_song'), 'lang'),
    ("Ông Hổ nhìn cái bát rất lâu, rồi nghiêm giọng hỏi: vậy là trời đang đổ mồ hôi?",
     sh(HO(x=540, pose='cui', expr='ngac', talk=True, focus=True), bg='3d:bo_song'), 'ket'),
    ("Ngọc Anh nhịn cười không nổi, còn tôi thì phải thừa nhận, nói thế cũng không sai lắm.",
     sh(NA(x=330, pose='dung', expr='cuoi'), K(x=560, pose='dung', expr='cuoi'), HO(x=820, pose='dung', expr='gian', flip=True), bg='3d:bo_song'), 'ket'),
    # CẢNH 3 – QUAN SÁT & THẤT BẠI
    ("Đêm đầu tiên, mọi dấu hiệu đều đẹp: bát đọng giọt, trời quang, gió gần như lặng.",
     sh(K(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='3d:bo_song', label='ĐÊM THỨ NHẤT'), 'lang'),
    ("Tôi ghi vào sổ: khả năng có sương cao, rồi cho người báo lên lều chỉ huy.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:bo_song', card=pap('ĐÊM 1: KHẢ NĂNG CÓ SƯƠNG CAO', fs=34)), 'lang'),
    ("Quá nửa đêm, một cơn gió bắc thổi về, hai dải vải trên ngọn sào phất phần phật.",
     sh(K(x=330, pose='dung', expr='so'), HO(x=740, pose='dung', expr='ngac', flip=True), bg='3d:bo_song'), 'cang'),
    ("Gió khuấy tung lớp không khí sát mặt nước, hơi nước không kịp đọng, và sáng hôm sau mặt sông trong vắt.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:bo_song_ngay', label='SÁNG HÔM SAU'), 'buon'),
    ("Không có một sợi sương nào.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:bo_song_ngay'), 'buon'),
    ("Đúng như giao kèo, tối hôm ấy tôi nhịn, còn ông Hổ an ủi tôi bằng cách ăn luôn phần của tôi.",
     sh(HO(x=380, pose='ngoi', expr='cuoi'), K(x=740, pose='ngoi', expr='buon', flip=True), bg='3d:bo_song_ngay'), 'ket'),
    ("Vị tướng hôm trước đi ngang, chẳng nói gì, chỉ ngước nhìn trời rồi nhìn tôi.",
     sh(TUONG(x=380, pose='di', expr='gian'), K(x=760, pose='dung', expr='buon', flip=True), bg='3d:bo_song_ngay'), 'buon'),
    ("Tôi lên lều nhận lỗi, nói thẳng rằng mình đã đoán sai vì quá tin một dấu hiệu.",
     sh(K(x=330, pose='chao', expr='buon', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True), bg='3d:leu_chi_huy'), 'buon'),
    ("Thái úy hỏi, vậy lần sau ngươi sẽ nhìn mấy dấu hiệu.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Tôi đáp: ít nhất bốn, và nếu bốn dấu hiệu không cùng nói một điều, tôi sẽ nói là chưa biết.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy', card=pap('BÁT NƯỚC', 'GIÓ', 'MÂY', 'NHIỆT: TAY / HƠI THỞ', fs=34)), 'lang'),
    ("Thời tiết không phải một con số đúng sai, mà là một khả năng, và người đoán thời tiết phải dám nói chữ có thể.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Thái úy gật đầu, bảo: một người dám nói chưa biết, ta tin hơn một người lúc nào cũng chắc chắn.",
     sh(LTK(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Thêm một thứ để nhìn: hơi thở.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song'), 'lang'),
    ("Đêm thứ hai, tôi thở ra mà hơi phả thành khói trắng, tức là không khí đã lạnh lắm rồi.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song', label='ĐÊM THỨ HAI'), 'lang'),
    ("Bát nước đọng giọt chỉ sau một lúc, nhanh hơn đêm trước.",
     sh(K(x=380, pose='cui', expr='gian'), NA(x=740, pose='cui', expr='gian', flip=True), bg='3d:bo_song'), 'lang'),
    ("Mây không có, sao rõ, nghĩa là mặt đất sẽ mất nhiệt rất nhanh về đêm.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:bo_song'), 'lang'),
    ("Còn hai dải vải thì rũ xuống, không nhúc nhích.",
     sh(HO(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song'), 'lang'),
    ("Bốn dấu hiệu, lần này cùng nói một điều.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:bo_song', card=dict(type='table', cols=['DẤU HIỆU', 'ĐÊM 1', 'ĐÊM 2'], rows=[['BÁT NƯỚC', 'ĐỌNG', 'ĐỌNG NHANH'], ['GIÓ', 'NỔI GIÓ BẮC', 'LẶNG'], ['MÂY', 'KHÔNG', 'KHÔNG'], ['HƠI THỞ', '–', 'KHÓI TRẮNG']], hl=3)), 'lang'),
    # CẢNH 4 – HỔ DỰ BÁO
    ("Đúng lúc ấy, ông Hổ bước ra giữa bãi, ngẩng mặt lên trời, nhắm mắt, hít một hơi thật sâu.",
     sh(HO(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song'), 'lang'),
    ("Ông tuyên bố: đêm nay chắc chắn có sương.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:bo_song'), 'ket'),
    ("Tôi hỏi, dựa vào đâu.",
     sh(K(x=330, pose='dung', expr='ngac', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:bo_song'), 'ket'),
    ("Ông Hổ chạm ngón tay lên mũi: ta ngửi thấy mùi.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:bo_song'), 'ket'),
    ("Ngọc Anh khoanh tay, nói rất bình thản: ngươi vừa ăn hành.",
     sh(NA(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='dung', expr='ngac', flip=True), bg='3d:bo_song'), 'ket'),
    ("Ông Hổ lặng lẽ quay đi, vừa đi vừa lẩm bẩm, hành cũng là một loại sương.",
     sh(HO(x=700, pose='di', expr='buon', talk=True, focus=True), NA(x=300, pose='dung', expr='cuoi'), bg='3d:bo_song'), 'ket'),
    ("Nhưng nói cho công bằng, mũi người già ở ven sông không phải vô dụng.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:bo_song'), 'lang'),
    ("Đêm ẩm, mùi bùn, mùi lá mục bốc lên rõ hơn, những người cả đời ở bến sông ngửi quen thành nghề.",
     sh(K(x=380, pose='chi', expr='gian'), HO(x=760, pose='dung', expr='cuoi', flip=True), bg='3d:bo_song'), 'lang'),
    ("Lần này, cái mũi của ông Hổ và bát nước của tôi nói cùng một điều, chỉ có điều ông Hổ không chịu thừa nhận là nhờ hành.",
     sh(K(x=300, pose='dung', expr='cuoi', talk=True), HO(x=560, pose='dung', expr='cuoi'), NA(x=820, pose='dung', expr='cuoi', flip=True), bg='3d:bo_song'), 'ket'),
    ("Nếu là bạn, bạn tin bát nước của tôi hay cái mũi của ông Hổ?",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:bo_song', card=dict(type='choice', a='BÁT NƯỚC', b='MŨI ÔNG HỔ')), 'lang'),
    ("Tôi viết vào sổ bốn chữ: khả năng rất cao, rồi tự tay mang lên lều chỉ huy.",
     sh(K(x=540, pose='di', prop='so', expr='gian', focus=True), bg='3d:bo_song'), 'cang'),
    ("Thái úy đọc, im lặng một lúc, rồi khẽ nói: đêm nay.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy', night=True), 'cang'),
    ("Quyết định ấy là của Thái úy, không phải của cái bát nước.",
     sh(LTK(x=380, pose='dung', expr='gian'), K(x=760, pose='dung', expr='gian', flip=True), bg='3d:leu_chi_huy'), 'cang'),
    # CẢNH 5 – ĐÊM VƯỢT SÔNG
    ("Sử chép, Lý Thường Kiệt đã bất ngờ cho quân vượt sông, đánh thẳng vào doanh trại quân Tống ở bờ bắc.",
     sh(bg='3d:bo_song', label='SỬ CHÉP', card=ban('BẤT NGỜ VƯỢT SÔNG ĐÁNH VÀO DOANH TRẠI TỐNG', 34)), 'cang'),
    ("Sử không chép giờ nào, còn trong câu chuyện của tôi, đó là đêm sương mà ông Hổ đã ngửi thấy.",
     sh(bg='3d:bo_song'), 'cang'),
    ("Từ bờ nam, tôi chỉ thấy sương dâng lên khỏi mặt nước, mỗi lúc một dày.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song'), 'cang'),
    ("Những bóng người lặng lẽ xuống thuyền, không ai hô, không ai đánh trống.",
     sh(LINH(260, pose='di'), LINH(460, pose='di'), LINH(660, pose='di'), LINH(860, pose='di'), bg='3d:bo_song'), 'cang'),
    ("Mái chèo quấn vải, chỉ còn tiếng nước vỗ rất khẽ vào mạn thuyền.",
     sh(bg='3d:bo_song', card=ban('MÁI CHÈO QUẤN VẢI', 40)), 'cang'),
    ("Những người lái thuyền nhớ con số chúng tôi đo: giữa dòng nước chảy nhanh, phải chèo chếch lên thượng nguồn mới cập đúng bến.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:bo_song', card=pap('GIỮA DÒNG: 30 GIÂY', 'SÁT BỜ: ~100 GIÂY', '→ CHÈO CHẾCH LÊN', fs=34)), 'cang'),
    ("Bên kia sông, lửa trại quân Tống mờ dần trong sương, như những đốm than sắp tắt.",
     sh(bg='3d:bo_song'), 'cang'),
    ("Tôi không được sang, Thái úy bắt tôi ở lại với sổ và bản đồ, còn ông Hổ thì theo đoàn thuyền.",
     sh(K(x=330, pose='dung', expr='so'), HO(x=740, pose='di', expr='gian', flip=True), bg='3d:bo_song'), 'cang'),
    ("Trước khi xuống thuyền, ông Hổ dúi vào tay tôi nắm xôi cuối cùng, bảo giữ hộ, ông về ăn.",
     sh(HO(x=380, pose='cam', expr='cuoi', talk=True), K(x=740, pose='dung', expr='buon', flip=True), bg='3d:bo_song'), 'buon'),
    ("Đêm ấy dài nhất từ khi tôi rơi về nghìn năm trước.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:bo_song'), 'buon'),
    ("Ngọc Anh ngồi cạnh tôi, mỗi lần tiếng trống vọng lại, cô vạch một nét vào sổ, như thể đếm được thì sẽ bớt sợ.",
     sh(NA(x=380, pose='ngoi_giay', expr='so'), K(x=740, pose='ngoi', expr='buon', flip=True), bg='3d:bo_song'), 'buon'),
    ("Tôi chỉ nghe tiếng trống rất xa, rồi tiếng người, rồi khói, tất cả đều bị sương nuốt mất.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:bo_song'), 'cang'),
    ("Đến lúc trời hửng, sương tan, và tin báo về: doanh trại bờ bắc đã bị phá.",
     sh(K(x=540, pose='dung', expr='ngac', focus=True), bg='3d:bo_song_ngay', label='RẠNG SÁNG'), 'cang'),
    # CẢNH 6 – TÚC BỊ BẮT
    ("Ông Hổ trở về, áo ướt sũng, tay vẫn giữ chặt một cái bọc vải.",
     sh(HO(x=540, pose='di', expr='gian', focus=True), bg='3d:bo_song_ngay'), 'lang'),
    ("Theo sau ông là hai người lính, dẫn một người béo trắng, tay bị trói, chuỗi hạt vẫn đeo trên cổ.",
     sh(LINH(260, pose='di'), TC(x=540, pose='di', expr='buon', focus=True), LINH(820, pose='di', flip=True), bg='3d:trai_tong_ngay', label='DOANH TRẠI BỜ BẮC'), 'cang'),
    ("Đỗ Minh Túc.",
     sh(TC(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông Hổ kể, Túc không chạy, hắn ngồi trong một chiếc lều kho, như thể đang chờ ai đến đón.",
     sh(HO(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Không ai phải rút vũ khí, hắn tự đưa hai tay ra cho trói.",
     sh(TC(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Trong cái bọc vải là con dấu triện gỗ của Túc, mặt khắc hình con thuyền, dấu y hệt trên những lá lệnh mà thư lại Phùng từng nhận.",
     sh(K(x=540, pose='cam', prop='giay', expr='ngac', focus=True), bg='3d:trai_tong_ngay', card=ban('DẤU TRIỆN HÌNH CON THUYỀN', 40)), 'cang'),
    ("Túc nhìn tôi, vẫn cái cười hiền như ở bến muối năm nào.",
     sh(TC(x=380, pose='dung', expr='cuoi'), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Hắn hỏi: ngươi tưởng mọi chuyện đã kết thúc sao?",
     sh(TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tôi đáp: không, ta nghĩ mọi chuyện mới bắt đầu.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Túc ghé sát lại, hạ giọng, để chỉ mình tôi nghe thấy.",
     sh(TC(x=420, pose='dung', expr='gian', talk=True), K(x=660, pose='dung', expr='so', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Người đóng con dấu này biết ngươi không thuộc về nơi đây, và người ấy đang giữ thứ ngươi đánh rơi bên sông, vào cái mùa xuân ngươi xuất hiện.",
     sh(TC(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tay tôi lạnh hơn cả thành bát nước đêm qua.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'buon'),
    ("Thứ tôi đánh rơi khi trượt xuống sông Cầu năm 2026 là gì, và tại sao người ấy lại có nó?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay', card=ban('THỨ GÌ ĐÃ RƠI XUỐNG SÔNG?', 40)), 'cang'),
    ("Bạn nghĩ người đứng sau rèm đang giữ thứ gì của Khải, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay'), 'ket'),
]

PARA_STARTS = ('Chiều hôm ấy, Thái úy', 'Chập tối, tôi múc', 'Đêm đầu tiên, mọi dấu hiệu', 'Đúng lúc ấy, ông Hổ', 'Sử chép, Lý Thường Kiệt', 'Ông Hổ trở về')
CHOICE_STARTS = ('Nếu là bạn, bạn tin',)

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
        end_next='TẬP 39: GIẢNG HÒA', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
