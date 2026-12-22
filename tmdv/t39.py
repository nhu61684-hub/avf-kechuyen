#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 39: Giảng hòa (KỊCH BẢN CHỦ 16/12, KHỔ DÀI, NỀN 3D).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: chiến tranh đi đến hồi kết (kho vơi, lính mệt); bảng chi phí – THẤT BẠI (bảng 1 cột, vị quan: "khuyên chịu thua?");
bảng 2 cột (cái giá của cả hai bên, ghi rõ ước đoán); Hổ "ai trả tiền – tất cả – ta ủng hộ giảng hòa"; giảng hòa 1077; vị quan bến Đông (hư cấu).

CÓ THẬT (≥ 2 nguồn): năm 1077 Lý Thường Kiệt chủ động đề nghị giảng hòa, Quách Quỳ (Guo Kui) đồng ý rút quân; Tống còn giữ một số châu biên giới
(Quảng Nguyên, Tư Lang, Môn, Tô Mậu, Quảng Lăng) – en.wikipedia "Battle of Như Nguyệt River (1077)" + vi.wikiwand "Trận Như Nguyệt" (LTK chủ động giảng hòa, quân Tống rút).
Không nêu số thương vong. Việc đòi đất về sau chỉ nói chung "nhiều năm sau".
HƯ CẤU: vị quan bến Đông (không tên, không gán nhân vật có thật), túi gấm, sứ giả, thằng Cò kể chuyện dân chài, mọi lời thoại, bảng số liệu (ước đoán minh họa).
"""
import json, sys

EP = 39
JOB = 'tmdv-t39'
TITLE = 'Giảng hòa'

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

VQ = lambda **kw: dict(id='quan', name='VỊ QUAN BẾN ĐÔNG', **kw)
SG = lambda **kw: dict(id='quan', name='SỨ GIẢ', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, giờ đã sang năm 1077, và lần này, thứ tôi phải đếm không phải bao gạo, mà là cái giá của việc đánh tiếp.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay', label='PHÒNG TUYẾN NHƯ NGUYỆT'), 'cang'),
    ("Tập trước, đêm sương trên sông Như Nguyệt, Túc bị bắt trong doanh trại bờ bắc, và hắn nói người đứng sau biết tôi không thuộc về nơi này.",
     sh(TC(x=330, pose='dung', expr='cuoi'), K(x=740, pose='dung', expr='so', flip=True), bg='3d:trai_tong_ngay', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1
    ("Mấy ngày sau trận ấy, bờ sông lặng hẳn, chỉ còn tiếng xe lương kẽo kẹt.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='3d:bo_song_ngay', label='MẤY NGÀY SAU'), 'lang'),
    ("Tôi đi dọc phòng tuyến, qua những kho lương đã vơi quá nửa.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='3d:bo_song_ngay', baskets=[[200, 170, 'KHO 1', .3], [880, 170, 'KHO 2', .4]]), 'lang'),
    ("Lính ngồi tựa vào lũy đất mà ngủ, áo chưa kịp khô, tay còn ôm cán giáo.",
     sh(LINH(260, pose='ngoi'), LINH(520, pose='ngoi'), LINH(780, pose='ngoi', flip=True), bg='3d:bo_song_ngay'), 'buon'),
    ("Những đoàn phu gánh lương từ kinh lên, đi ba ngày mới tới, vai sưng tấy.",
     sh(PHU(300), PHU(560), PHU(820), bg='3d:bo_song_ngay'), 'buon'),
    ("Ông Hổ ngồi trên một bao gạo, nhìn bao gạo dưới mông mình như nhìn người thân.",
     sh(HO(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:bo_song_ngay', baskets=[[540, 170, 'BAO GẠO', 1]]), 'ket'),
    ("Ông bảo bao này ông canh từ ngày đầu trận, giờ thân như anh em ruột, ai đụng vào là ông cắn.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:bo_song_ngay'), 'ket'),
    ("Tôi hiểu ra một điều mà sách vở thời tôi chỉ ghi bằng một dòng: chiến tranh không chỉ là chuyện thắng thua ở bờ sông.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:bo_song_ngay'), 'buon'),
    ("Nó là chuyện mỗi ngày có bao nhiêu bát cơm phải đi qua bao nhiêu đôi vai.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay', card=ban('MỖI NGÀY: BAO NHIÊU BÁT CƠM?', 40)), 'buon'),
    ("Chiều hôm ấy, tin truyền về lều chỉ huy: bên kia sông, quân Tống đã có người qua lại, dò ý hai bên.",
     sh(LTK(x=380, pose='dung', expr='gian'), QH(x=760, pose='chao', expr='gian', flip=True), bg='3d:leu_chi_huy', label='LỀU CHỈ HUY'), 'cang'),
    ("Thái úy bảo tôi một câu: ngày mai các quan bàn việc đánh tiếp hay thôi, ngươi mang con số đến.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'cang'),
    # CẢNH 2 – BẢNG CHI PHÍ + THẤT BẠI
    ("Cả đêm, tôi ngồi với cuốn sổ kho từ ngày đầu dựng phòng tuyến.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:leu_chi_huy', night=True, lantern=(540, 960)), 'lang'),
    ("Mỗi người lính một ngày ăn chừng một thăng gạo, cộng với phu gánh, người chèo thuyền, người canh kho.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:leu_chi_huy', card=pap('1 NGƯỜI / 1 NGÀY ≈ 1 THĂNG', '+ PHU GÁNH', '+ THUYỀN, KHO', fs=36)), 'lang'),
    ("Đường lương từ kinh lên mất ba ngày, nghĩa là mỗi bao gạo đến tay lính, người gánh đã ăn mất một phần trên đường.",
     sh(K(x=380, pose='chi', expr='gian'), NA(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Nếu giữ phòng tuyến thêm một tháng, phải có thêm chừng ấy gạo nữa, và gần gấp đôi số phu, vì đường lương mỗi ngày một dài.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:leu_chi_huy', card=pap('THÊM 1 THÁNG:', '+ GẠO NHƯ CŨ', '+ PHU GẦN GẤP ĐÔI', fs=36)), 'lang'),
    ("Ngọc Anh hỏi số ấy lấy ở đâu ra, tôi chỉ ra những cánh đồng ven sông chưa ai kịp cấy vì đàn ông đều đã ra lũy.",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='chi', expr='buon', flip=True), bg='3d:bo_song_ngay'), 'buon'),
    ("Đó là phép tính tôi học được từ tập đầu tiên với Thái úy: quân đi càng xa, lương càng hao.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Ngọc Anh chép lại thành một bảng thật gọn: còn bao nhiêu gạo, còn bao nhiêu ngày, cần thêm bao nhiêu phu.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:leu_chi_huy', card=dict(type='table', cols=['KHO', 'CÒN', 'ĐỦ ĂN'], rows=[['GẠO', 'NỬA KHO', '~20 NGÀY'], ['PHU', 'MỆT', 'CẦN THÊM'], ['THUYỀN', 'HỎNG 1/5', 'CẦN SỬA']], hl=0)), 'lang'),
    ("Sáng hôm sau, tôi trải bảng ra trước các quan.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy', label='SÁNG HÔM SAU'), 'cang'),
    ("Một vị quan cầm lên, đọc rất lâu, rồi hỏi: ngươi đang tính điều gì?",
     sh(TUONG(x=540, pose='cam', prop='giay', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'cang'),
    ("Tôi đáp: cái giá của việc tiếp tục chiến tranh.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'cang'),
    ("Ông ta đặt tờ giấy xuống, giọng lạnh đi: vậy là ngươi khuyên Đại Việt nên chịu thua, vì nhà mình hết gạo?",
     sh(TUONG(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:leu_chi_huy'), 'cang'),
    ("Cả lều im phăng phắc.",
     sh(LTK(x=280, pose='dung', expr='gian'), TUONG(x=540, pose='dung', expr='gian'), K(x=800, pose='dung', expr='so', flip=True), bg='3d:leu_chi_huy'), 'cang'),
    ("Tôi nhìn lại bảng của mình, và thấy ông ta nói đúng một nửa.",
     sh(K(x=540, pose='cam', prop='giay', expr='buon', focus=True), bg='3d:leu_chi_huy'), 'buon'),
    ("Bảng chỉ có một cột, là cái giá của mình, mà một bảng như thế chỉ dạy người ta sợ.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:leu_chi_huy', card=ban('THIẾU MỘT CỘT: CÁI GIÁ CỦA BÊN KIA', 34)), 'buon'),
    ("Thái úy không trách, ông chỉ nói: làm lại, đêm nay.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'lang'),
    # CẢNH 3 – BẢNG HAI CỘT
    ("Đêm ấy, tôi kẻ thêm một cột: cái giá của quân Tống.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:leu_chi_huy', night=True, lantern=(540, 960)), 'lang'),
    ("Họ ở xa nhà hơn chúng tôi gấp nhiều lần, lương phải chở qua đèo, qua biên giới, mỗi bao đến nơi đã hao đi rất nhiều.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:leu_chi_huy', card=pap('ĐƯỜNG LƯƠNG TỐNG: QUA NÚI', 'XA GẤP NHIỀU LẦN', 'HAO DỌC ĐƯỜNG', fs=36)), 'lang'),
    ("Họ không vượt được dòng sông, mà doanh trại bờ bắc vừa bị phá.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song', night=True), 'lang'),
    ("Thằng Cò, theo đoàn quân y, kể rằng dân chài thấy bên kia sông người ốm nằm la liệt, khói bếp thưa dần mỗi ngày.",
     sh(CO(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:bo_song'), 'lang'),
    ("Đếm bếp thì tôi đã từng đếm sai, nên lần này tôi ghi rõ: đây là ước đoán, không phải con số chắc.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:leu_chi_huy', card=ban('ƯỚC ĐOÁN – KHÔNG PHẢI SỐ CHẮC', 38)), 'lang'),
    ("Ngọc Anh đọc bảng mới, rồi hỏi: vậy ngươi muốn dùng số liệu để kết thúc chiến tranh?",
     sh(NA(x=380, pose='cam', prop='giay', expr='gian', talk=True), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Tôi đáp: ta muốn dùng lý trí, để mọi người không phải tiếp tục trả giá.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Đàm phán không phải là ai nói to hơn, mà là cho bên kia thấy rõ họ sẽ mất gì nếu ở lại, và giữ được gì nếu ra về.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:leu_chi_huy', card=dict(type='table', cols=['', 'ĐẠI VIỆT', 'TỐNG'], rows=[['LƯƠNG', '3 NGÀY', 'RẤT XA'], ['SÔNG', 'GIỮ', 'CHƯA QUA'], ['ỐM', 'CÓ QUÂN Y', 'NHIỀU?']], hl=2)), 'lang'),
    ("Một con vật bị dồn vào góc sẽ cắn liều, nên phải chừa cho người ta một con đường về.",
     sh(K(x=380, pose='dung', expr='gian', talk=True), NA(x=740, pose='dung', expr='gian', flip=True), bg='3d:leu_chi_huy'), 'lang'),
    # CẢNH 4 – HỔ
    ("Ông Hổ ghé đầu vào xem, chỉ vào cột chi phí, hỏi rất nghiêm: nếu đánh tiếp thì ai phải trả tiền?",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Tôi đáp: tất cả mọi người.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Ông Hổ nghĩ một lúc, đếm ngón tay, rồi hỏi tiếp: kể cả ta?",
     sh(HO(x=540, pose='dung', expr='ngac', talk=True, focus=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Kể cả ông, ba tháng lương ông cho thợ rèn mượn còn chưa đòi được kia.",
     sh(K(x=380, pose='chi', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Ông Hổ đập tay xuống án: vậy ta ủng hộ giảng hòa!",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Rồi ông xin tôi ghi tên ông vào bảng, ở cột những người ủng hộ, viết to vào.",
     sh(HO(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='ngoi_giay', expr='cuoi', flip=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Ông còn đề nghị, giảng hòa xong thì nên mời quân Tống một bữa cho có tình, tôi phải nhắc rằng gạo đang thiếu, chính vì thế mới giảng hòa.",
     sh(HO(x=380, pose='chi', expr='cuoi', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:leu_chi_huy'), 'ket'),
    ("Bảng của tôi không có cột ấy, nên Ngọc Anh kẻ riêng cho ông một ô nhỏ ở góc giấy.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='3d:leu_chi_huy', card=pap('ĐINH VĂN HỔ: ỦNG HỘ', fs=40)), 'ket'),
    ("Theo bạn, nên đánh tiếp cho đến cùng, hay chừa cho đối phương một con đường về?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:leu_chi_huy', card=dict(type='choice', a='ĐÁNH ĐẾN CÙNG', b='CHỪA ĐƯỜNG VỀ')), 'lang'),
    ("Sáng hôm sau, tôi trải bảng hai cột ra trước các quan.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'cang'),
    ("Vị quan hôm qua đọc xong, không nói gì, chỉ gật đầu một cái rất nhẹ.",
     sh(TUONG(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:leu_chi_huy'), 'lang'),
    ("Thái úy nghe hết các ý, rồi mới nói, và quyết định là của ông, không phải của cái bảng.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:leu_chi_huy'), 'cang'),
    # CẢNH 5 – GIẢNG HÒA (SỬ)
    ("Sử chép, năm 1077, Lý Thường Kiệt chủ động đề nghị giảng hòa, và tướng Tống là Quách Quỳ đồng ý rút quân về nước.",
     sh(LTK(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay', label='SỬ CHÉP', card=ban('1077: GIẢNG HÒA – QUÂN TỐNG RÚT VỀ', 36)), 'cang'),
    ("Một chiếc thuyền nhỏ cắm cờ trắng qua sông, sứ giả hai bên gặp nhau trên bãi cát.",
     sh(SG(x=330, pose='chao', expr='gian'), SG(x=740, pose='chao', expr='gian', flip=True), bg='3d:bo_song_ngay'), 'lang'),
    ("Không có tiếng trống, chỉ có tiếng người nói chậm rãi, và tiếng nước chảy.",
     sh(bg='3d:bo_song_ngay', card=ban('KHÔNG TIẾNG TRỐNG', 40)), 'lang'),
    ("Mấy hôm sau, bên kia sông, những dãy lều trắng lần lượt được hạ xuống.",
     sh(bg='3d:trai_tong_ngay'), 'lang'),
    ("Những đoàn người thu dọn, kéo xe, quay lưng về phía bắc.",
     sh(LINH(260, pose='di', flip=True), LINH(520, pose='di', flip=True), LINH(780, pose='di', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Tôi đứng trên lũy nhìn qua ống nhòm, thấy một người lính Tống dừng lại giữa đoàn, ngoái nhìn dòng sông rất lâu.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:bo_song_ngay'), 'buon'),
    ("Có lẽ ở quê anh ta cũng có một cánh đồng chưa ai kịp cấy.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:bo_song_ngay'), 'buon'),
    ("Sử cũng chép rằng quân Tống còn giữ lại một số châu vùng biên giới, và chuyện đất ấy, Đại Việt còn phải đòi trong nhiều năm sau.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay', card=ban('MỘT SỐ CHÂU BIÊN GIỚI: CÒN PHẢI ĐÒI', 34)), 'lang'),
    ("Hòa bình nào cũng có cái giá của nó, chỉ là cái giá ấy không trả bằng mạng người nữa.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:bo_song_ngay'), 'buon'),
    ("Bên này sông, lính Đại Việt lần đầu được ngủ một giấc trọn đêm.",
     sh(LINH(300, pose='ngoi'), HO(x=560, pose='ngoi', expr='cuoi'), LINH(820, pose='ngoi', flip=True), bg='3d:bo_song', night=True), 'ket'),
    ("Ông Hổ ngáy to đến mức lính gác tưởng quân Tống quay lại.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:bo_song', night=True), 'ket'),
    ("Những đoàn phu bắt đầu gánh lương ngược về kinh, lần này vai nhẹ hơn, và có người hát.",
     sh(PHU(300), PHU(560), PHU(820), bg='3d:bo_song_ngay'), 'ket'),
    ("Thằng Cò chạy theo đoàn, khoe với mọi người cái túi quân y giờ đã có nhãn dán đủ cả.",
     sh(CO(x=540, pose='di', expr='cuoi', focus=True), bg='3d:bo_song_ngay'), 'ket'),
    # CẢNH 6 – VỊ QUAN BẾN ĐÔNG
    ("Trước ngày giải Túc về kinh, một đoàn thuyền của triều đình ngược sông lên, để lo việc đưa người và lương về.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay', label='BẾN SÔNG', baskets=[[300, 240, 'THUYỀN TRIỀU ĐÌNH', .5]]), 'cang'),
    ("Người coi đoàn thuyền là một vị quan trung niên, áo gấm, nói năng nhỏ nhẹ, quản việc thuyền bè cho các phủ quan dưới bến Đông.",
     sh(VQ(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:bo_song_ngay'), 'cang'),
    ("Ông ta lên tận lều giam, xin xem mặt Túc, rồi quay sang nhìn tôi.",
     sh(VQ(x=330, pose='dung', expr='gian'), TC(x=560, pose='ngoi', expr='buon'), K(x=800, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ở thắt lưng ông ta có một túi gấm nhỏ, thêu một con thuyền rất mảnh.",
     sh(VQ(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay', card=ban('TÚI GẤM THÊU HÌNH CON THUYỀN', 38)), 'cang'),
    ("Tôi nhớ lại những gì đã thu được: nút dây vòng kép của đội thuyền kinh thành, thầy thư lại của một phủ lo thuyền bè, con dấu hình con thuyền.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay', card=pap('NÚT VÒNG KÉP – ĐỘI THUYỀN', 'THƯ LẠI – PHỦ LO THUYỀN BÈ', 'DẤU TRIỆN CON THUYỀN', fs=34)), 'cang'),
    ("Từng mảnh một, chúng chỉ về cùng một phía, về chính người đang đứng trước mặt tôi.",
     sh(K(x=380, pose='dung', expr='so'), VQ(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Nhưng nghi ngờ chưa phải là chứng cứ, và tôi đã tự dặn mình điều ấy từ cái hòm biến mất ở thành Ung.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Vị quan nhìn tôi rất bình tĩnh, như nhìn một con số mà ông ta đã tính từ lâu.",
     sh(VQ(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông ta nói: ngươi đã thay đổi quá nhiều thứ.",
     sh(VQ(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Nhưng ngươi có biết, vì sao ngươi lại xuất hiện ở đây không?",
     sh(VQ(x=420, pose='dung', expr='gian', talk=True), K(x=700, pose='dung', expr='so', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tôi im lặng.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông ta mỉm cười, chắp tay chào Thái úy rất đúng phép, rồi xuống thuyền, như chưa từng nói câu gì.",
     sh(VQ(x=540, pose='chao', expr='cuoi', focus=True), bg='3d:bo_song_ngay'), 'cang'),
    ("Chiếc đồng hồ cơ trên tay tôi, đã đứng kim từ hôm đo dòng sông, bỗng giật nhẹ một nhịp.",
     sh(K(x=540, pose='dung', expr='ngac', focus=True), bg='3d:bo_song_ngay', card=ban('KIM ĐỒNG HỒ GIẬT MỘT NHỊP', 38)), 'cang'),
    ("Tôi biết, phiên xét ở kinh thành sẽ không chỉ xét Túc, mà còn xét cả câu hỏi: tôi là ai.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay'), 'cang'),
    ("Theo bạn, vị quan bến Đông biết gì về nguồn gốc của Khải, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:bo_song_ngay'), 'ket'),
]

PARA_STARTS = ('Mấy ngày sau trận ấy', 'Cả đêm, tôi ngồi', 'Đêm ấy, tôi kẻ thêm', 'Ông Hổ ghé đầu vào', 'Sử chép, năm 1077', 'Trước ngày giải Túc')
CHOICE_STARTS = ('Theo bạn, nên đánh tiếp',)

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
        end_next='TẬP 40: PHIÊN XÉT Ở KINH THÀNH', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
