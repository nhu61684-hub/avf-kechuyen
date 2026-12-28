#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 47: Lời của Ngọc Anh (HỒI 2, tmdv/DAN_Y_HOI_2.md, chủ duyệt 24/12).

Kiến thức qua hành động: NA tự kiểm tra 3 "lời tiên tri" trong thư (ghi sổ, đợi xem) – đúng 2 sai 1; Hổ tung đồng xu 100 lần (52/48; 6 lần ngửa liền là ngẫu nhiên);
điều dễ đoán (mưa chiều mùa này, Hổ vỡ bát) vs điều cần biết thật (thuyền muối) – kẻ "đoán điều dễ để trông như biết".
THẤT BẠI/GIỚI HẠN: Khải nhắn lại số lạ – không có sóng, pin 5% cạn sạch, tin không đi.
NA dùng sổ kiểm kê lương của Hổ làm mồi, cất sổ thật trong tráp; phòng Khải bị lục khi NA ở chùa. NA: "ta chọn tin ngươi… ta tin người biết sửa".
Mảnh giấy chữ in hoa (khác Phong): "năm 1084 – Vĩnh Bình". Có thật (≥2 nguồn, xem t44): đàm phán 1084 tại trại Vĩnh Bình của Tống. HƯ CẤU: thư, người viết, mọi lời thoại.
"""
import json, sys

EP = 47
JOB = 'tmdv-t47'
TITLE = 'Lời của Ngọc Anh'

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

PH = lambda **kw: dict(id='tu', name='PHONG', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và lần này, người phải chọn tin hay không tin tôi, không phải là Thái úy, mà là Ngọc Anh.",
     sh(NA(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', label='KINH THÀNH'), 'cang'),
    ("Tập trước, con đê làng được giữ lại, và số lạ nhắn cho chúng tôi: hẹn gặp ở bàn đàm phán năm 1084.",
     sh(K(x=330, pose='dung', expr='so'), PH(x=740, pose='cam', prop='dt', expr='so', flip=True), bg='3d:de_song', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – LÁ THƯ
    ("Ba hôm sau, Ngọc Anh mở cửa từ sớm, và thấy một phong thư kẹp ở then cửa, không tên người gửi.",
     sh(NA(x=540, pose='cam', prop='giay', expr='ngac', focus=True), bg='3d:pho_kinh', label='SÁNG SỚM'), 'cang'),
    ("Thư viết bằng chữ Hán, nét chữ đều, cẩn thận, như của một người học hành tử tế.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Giấy tốt, mực tốt, loại giấy mà chỉ nhà quan hay nhà buôn lớn mới dùng.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Người họ Khải không thuộc về nơi này, hắn sẽ rời đi như cách hắn đã đến, đột ngột và không một lời từ biệt.",
     sh(NA(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh', card=pap('“HẮN KHÔNG THUỘC VỀ NƠI NÀY”', '“HẮN SẼ RỜI ĐI”', '“KHÔNG MỘT LỜI TỪ BIỆT”', fs=32)), 'cang'),
    ("Nếu cô muốn giữ hắn lại, đêm rằm hãy mang cuốn sổ đo đạc của hắn đến sân chùa trên gò.",
     sh(NA(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Và để cô tin, thư viết thêm ba điều sẽ xảy ra trong ba ngày tới.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh', card=pap('1. MAI MƯA TỪ GIỜ NGỌ', '2. THUYỀN MUỐI PHƯƠNG NAM CẬP BẾN', '3. ÔNG HỔ LÀM VỠ MỘT CÁI BÁT', fs=30)), 'cang'),
    ("Một, mai trời mưa từ giờ Ngọ, hai, chiều ngày kia thuyền muối phương nam cập bến Đông, ba, ông Hổ sẽ làm vỡ một cái bát.",
     sh(NA(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Ngọc Anh không nói với tôi.",
     sh(NA(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Sau này cô kể, cô đã muốn tự mình kiểm tra trước, theo đúng cái cách tôi vẫn làm: ghi lại, rồi đợi xem.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    # CẢNH 2 – NA KIỂM TRA
    ("Cô bảo, nếu cả ba điều đều đúng, cô sẽ tin người viết thư, còn nếu không, cô sẽ tin người mình đã quen.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Hôm sau, cô ngồi ở hiên từ sáng, mắt nhìn trời, tay cầm sổ.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh', label='NGÀY THỨ NHẤT'), 'lang'),
    ("Giờ Ngọ trời vẫn nắng, cô thở phào, nhưng đến giờ Mùi, mây kéo đến, và một trận mưa rào trút xuống.",
     sh(NA(x=540, pose='ngoi', expr='so', focus=True), bg='3d:pho_kinh', rain=True), 'cang'),
    ("Lệch một canh giờ, nhưng vẫn là mưa.",
     sh(NA(x=540, pose='ngoi_giay', expr='so', focus=True), bg='3d:pho_kinh', rain=True, card=ban('ĐIỀU 1: MƯA – LỆCH 1 CANH GIỜ', 36)), 'cang'),
    ("Ngày thứ hai, cô theo dõi ông Hổ, từ bữa sáng đến bữa tối, không rời mắt.",
     sh(NA(x=380, pose='dung', expr='gian'), HO(x=740, pose='ngoi', expr='ngac', flip=True), bg='3d:pho_kinh', label='NGÀY THỨ HAI'), 'ket'),
    ("Ông Hổ thấy cô nhìn mình chằm chằm cả buổi thì sinh nghi, hỏi có phải mặt ông dính cơm không.",
     sh(HO(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Rồi ông lấy tay quệt mặt, quệt mạnh quá, gạt luôn cái bát trên mâm rơi xuống đất, vỡ làm đôi.",
     sh(HO(x=540, pose='ngoi', expr='ngac', focus=True), bg='3d:pho_kinh', card=ban('ĐIỀU 3: BÁT VỠ', 42)), 'ket'),
    ("Ông Hổ nhìn cái bát, nhìn Ngọc Anh, rồi chắp tay xin lỗi cái bát.",
     sh(HO(x=540, pose='chao', expr='buon', focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Ngọc Anh ghi vào sổ một nét gạch, mà lòng nặng hơn: hai trên ba.",
     sh(NA(x=540, pose='ngoi_giay', expr='so', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Chiều ngày thứ hai, cô ra bến Đông, đợi đến tối mịt, không có chiếc thuyền muối nào từ phương nam.",
     sh(NA(x=540, pose='dung', expr='gian', focus=True), bg='3d:ben_dem', card=ban('ĐIỀU 2: KHÔNG CÓ THUYỀN MUỐI', 36)), 'lang'),
    ("Cô hỏi người coi bến, ông ta bảo mùa này gió ngược, thuyền muối phương nam phải nửa tháng nữa mới về.",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), LINH(760, pose='dung', flip=True), bg='3d:ben_dem'), 'lang'),
    ("Ba điều, đúng hai, sai một.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=dict(type='table', cols=['ĐIỀU', 'KẾT QUẢ'], rows=[['MƯA GIỜ NGỌ', 'MƯA GIỜ MÙI'], ['THUYỀN MUỐI', 'KHÔNG CÓ'], ['HỔ VỠ BÁT', 'CÓ']], hl=1)), 'lang'),
    ("Đêm ấy, cô đặt lá thư lên bàn trước mặt tôi, và hỏi: người viết thư này có biết trước tương lai không?",
     sh(NA(x=380, pose='cam', prop='giay', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh_dem'), 'cang'),
    # CẢNH 3 – ĐỒNG XU
    ("Tôi đọc thư, lạnh cả sống lưng ở đoạn viết rằng tôi sẽ rời đi, nhưng tôi không trả lời câu hỏi của cô ngay.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Tôi lấy ra một đồng tiền đồng, đưa cho ông Hổ, nhờ ông tung một trăm lần.",
     sh(K(x=380, pose='cam', expr='gian', talk=True), HO(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Mặt có chữ là ngửa, mặt trơn là sấp, Ngọc Anh ghi.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Ông Hổ tung đến lần thứ mười thì được sáu lần ngửa liền, ông đứng phắt dậy tuyên bố trời thương ông, đồng tiền này biết ông là ai.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh_dem', card=ban('6 LẦN NGỬA LIỀN!', 44)), 'ket'),
    ("Tung tiếp đến lần thứ một trăm, Ngọc Anh đếm lại: năm mươi hai ngửa, bốn mươi tám sấp.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=pap('100 LẦN TUNG', 'NGỬA: 52', 'SẤP: 48', fs=40)), 'lang'),
    ("Sáu lần ngửa liền không phải trời thương, tung đủ nhiều lần thì kiểu gì cũng có lúc gặp một chuỗi như thế.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Ông Hổ nghe xong, cất đồng tiền vào túi, bảo dù sao ông vẫn giữ nó làm bùa.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Ngọc Anh bảo ông, nếu thế thì đồng tiền ấy cũng thương cả bốn mươi tám lần sấp, ông Hổ nghĩ một lúc rồi cất nó sâu hơn.",
     sh(NA(x=380, pose='dung', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Rồi tôi chỉ vào ba điều trong thư.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Mưa chiều vào mùa này thì mười ngày có đến bảy, tám ngày, đoán mưa thì gần như chắc trúng.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem', card=pap('MƯA CHIỀU MÙA NÀY', '~ 7–8 / 10 NGÀY', '→ ĐOÁN DỄ TRÚNG', fs=36)), 'lang'),
    ("Ông Hổ làm vỡ bát thì tháng nào chẳng có, ông ấy vỡ bát còn đều hơn trời mưa.",
     sh(K(x=380, pose='chi', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Chỉ có một điều là cần biết thật, là chiếc thuyền muối, và điều ấy thì sai.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Người viết thư không biết trước tương lai, người ấy chỉ đoán những thứ dễ đoán, để trông như biết.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=ban('ĐOÁN ĐIỀU DỄ – TRÔNG NHƯ BIẾT', 36)), 'cang'),
    ("Đoán đúng hai lần dễ, rồi đánh vào điều người ta sợ nhất, ấy là cách của những thầy bói giỏi ở mọi thời.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Ngọc Anh im lặng rất lâu, rồi nói: vậy là đoạn viết rằng ngươi sẽ rời đi, cũng chỉ là đoán.",
     sh(NA(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Tôi không dám nói là đúng hay sai, vì chính tôi cũng không biết cánh cửa đưa tôi đến đây có mở lại hay không.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    # CẢNH 4 – THẤT BẠI: ĐIỆN THOẠI
    ("Đêm ấy, tôi quyết định làm một việc liều: nhắn ngược lại cho cái số lạ kia.",
     sh(K(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Điện thoại còn năm phần trăm, từ đêm trên đê.",
     sh(K(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=ban('PIN: 5%', 46)), 'cang'),
    ("Tôi gõ chậm từng chữ, bàn phím trên màn hình đã lâu không dùng, ngón tay cứ gõ nhầm.",
     sh(K(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Anh là ai.",
     sh(K(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=ban('“ANH LÀ AI?”', 46)), 'cang'),
    ("Tôi bấm gửi, vòng tròn nhỏ cứ quay mãi, quay mãi, vì ở đây không có cột sóng nào để mà gửi đi.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Ba phần trăm, hai phần trăm, một phần trăm, rồi màn hình tối đen.",
     sh(K(x=540, pose='cam', prop='dt', expr='buon', focus=True), bg='3d:pho_kinh_dem', card=pap('3%', '2%', '1%', '…', fs=44)), 'buon'),
    ("Tin nhắn không đi, năm phần trăm pin đổi bằng một canh giờ ông Hổ quay tay, đã mất trắng.",
     sh(K(x=540, pose='ngoi', prop='dt', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Nghĩa là tin nhắn của người kia đến được với tôi bằng một cách nào đó mà tôi không hiểu, còn tôi thì không thể nhắn lại.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Như một người đứng sau tấm gương một chiều, người ấy nhìn thấy chúng tôi, còn chúng tôi chỉ thấy chính mình.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Ông Hổ nghe chuyện, an ủi rằng mai ông quay tiếp, lần này ông quay bằng cả hai tay.",
     sh(HO(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='ngoi', expr='buon', flip=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Nếu là Ngọc Anh, bạn có mang cuốn sổ của Khải đến chùa đêm rằm không?",
     sh(NA(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=dict(type='choice', a='MANG ĐẾN', b='KHÔNG MANG')), 'lang'),
    # CẢNH 5 – ĐÊM RẰM
    ("Đêm rằm, trăng sáng như ban ngày, Ngọc Anh mặc áo tối màu, ôm một cuốn sổ dày, đi một mình lên chùa trên gò.",
     sh(NA(x=540, pose='di', prop='so', expr='gian', focus=True), bg='3d:pho_kinh_dem', label='ĐÊM RẰM'), 'cang'),
    ("Cô không cho tôi đi theo, chỉ dặn: ngươi ở nhà, giữ cửa.",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Cô ngồi ở sân chùa đến hết canh ba, không ai đến.",
     sh(NA(x=540, pose='ngoi', prop='so', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Chỉ có tiếng mõ của sư cụ, và ông Hổ, người đã lén đi theo cô từ đầu, nấp sau gốc đa, ngáy khò khò.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Lúc cô về, cửa phòng tôi vẫn đóng, nhưng bên trong, rương bị mở, sổ sách bị lật tung, giấy bay khắp sàn.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh_dem', card=ban('PHÒNG BỊ LỤC TUNG', 42)), 'cang'),
    ("Lúc ấy là lúc tôi đang giữ cửa trước, còn kẻ lạ thì vào bằng cửa sau, nhẹ đến mức tôi không nghe thấy gì.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Kẻ ấy tìm cuốn sổ đo đạc của tôi, vì cuốn sổ ấy không có ở đó.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Ngọc Anh mở cuốn sổ cô ôm suốt đêm ra, đó không phải sổ của tôi, mà là sổ kiểm kê lương thực của ông Hổ.",
     sh(NA(x=540, pose='cam', prop='so', expr='cuoi', focus=True), bg='3d:pho_kinh_dem', card=ban('SỔ KIỂM KÊ LƯƠNG CỦA ÔNG HỔ', 36)), 'ket'),
    ("Cuốn sổ đo đạc thật của tôi, cô đã cất trong tráp của chính cô từ ba hôm trước.",
     sh(NA(x=540, pose='cam', prop='so', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Lá thư muốn cô mang sổ ra khỏi nhà, để có người vào nhà mà tìm.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Ông Hổ thì chỉ lo một điều: kẻ trộm mà đọc được sổ lương của ông thì biết hết ông ăn mấy bát mỗi ngày.",
     sh(HO(x=540, pose='dung', expr='so', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'ket'),
    # CẢNH 6 – LỜI CỦA NGỌC ANH
    ("Gần sáng, chúng tôi ngồi dọn lại đống giấy, Ngọc Anh bỗng dừng tay.",
     sh(NA(x=380, pose='ngoi', expr='gian'), K(x=740, pose='ngoi', expr='buon', flip=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Cô nói: ta chọn tin ngươi.",
     sh(NA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem', card=ban('“TA CHỌN TIN NGƯƠI.”', 44)), 'buon'),
    ("Không phải vì ngươi biết tương lai, mà vì từ ngày ở bờ sông, ngươi là người duy nhất dám nói chữ chưa biết.",
     sh(NA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Người viết thư kia chắc chắn về mọi thứ, còn ngươi thì sai, rồi sửa, rồi đo lại, ta tin người biết sửa.",
     sh(NA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Tôi không nói được gì, chỉ gật đầu, và lần đầu tiên từ khi rơi về nghìn năm trước, tôi thấy mình không còn là người lạ.",
     sh(K(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Rồi dưới đáy rương, giữa đống giấy bị lật, tôi thấy một mảnh giấy không phải của tôi.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Chữ quốc ngữ, nhưng không phải nét chữ nghiêng của Phong, mà là chữ in hoa, thẳng đứng, từng nét như kẻ bằng thước.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Chỉ có bốn chữ: năm 1084, Vĩnh Bình.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh_dem', card=ban('“NĂM 1084 – VĨNH BÌNH”', 42)), 'cang'),
    ("Vĩnh Bình, nơi sử chép rằng triều đình sẽ ngồi lại với nhà Tống để bàn chuyện biên giới.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Theo bạn, người viết chữ in hoa ấy muốn gì ở năm 1084, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'ket'),
]

PARA_STARTS = ('Ba hôm sau, Ngọc Anh mở cửa', 'Hôm sau, cô ngồi ở hiên', 'Tôi đọc thư, lạnh cả sống lưng', 'Đêm ấy, tôi quyết định làm', 'Đêm rằm, trăng sáng', 'Gần sáng, chúng tôi ngồi')
CHOICE_STARTS = ('Nếu là Ngọc Anh, bạn có mang',)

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
        end_next='TẬP 48: BẢY NĂM SAU', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
