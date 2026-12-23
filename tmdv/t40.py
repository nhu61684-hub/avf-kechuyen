#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 40: Phiên xét ở kinh thành (KẾT HỒI 1075–1077, KỊCH BẢN CHỦ 16/12, NỀN 3D).

7 cảnh theo tmdv/DAN_Y_HOI_1077.md: về kinh; phiên xét; năm mảnh ghép (nút vòng kép t28, lời khai lệch t28, hai bản sao t28, tin giả tờ B t30,
dấu con thuyền t37–38); Hổ lấy nhầm sổ kiểm kê ("có người ăn vụng" – chính là Hổ); vị quan bến Đông bị vạch trần (HƯ CẤU, không tên, không gán người thật),
Túc: "ngươi không thuộc về thời đại này"; Ngọc Anh hỏi thân phận; điện thoại sáng "10/11/2026 – DỮ LIỆU HỆ THỐNG ĐƯỢC KHÔI PHỤC" / "CÓ MỘT THIẾT BỊ KHÁC ĐANG KẾT NỐI".
Không có sự kiện lịch sử mới trong tập (chỉ bối cảnh: hòa bình sau 1077). Không hình phạt trên hình; vị quan "bị tước ấn, giao triều đình xét tiếp".
"""
import json, sys

EP = 40
JOB = 'tmdv-t40'
TITLE = 'Phiên xét ở kinh thành'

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
QX = lambda **kw: dict(id='quan', name='QUAN XÉT ÁN', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, ở kinh thành, có người sẽ nói to bí mật ấy trước mặt các quan.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='3d:pho_kinh', label='KINH THÀNH THĂNG LONG'), 'cang'),
    ("Tập trước, quân Tống rút về, và vị quan bến Đông hỏi tôi một câu: ngươi có biết vì sao ngươi xuất hiện ở đây không?",
     sh(VQ(x=330, pose='dung', expr='cuoi'), K(x=740, pose='dung', expr='so', flip=True), bg='3d:bo_song_ngay', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – VỀ KINH
    ("Chúng tôi về đến kinh thành vào một buổi sáng nắng nhạt.",
     sh(K(x=330, pose='di', expr='cuoi'), NA(x=560, pose='di', expr='cuoi'), HO(x=800, pose='di', expr='cuoi'), bg='3d:pho_kinh'), 'ket'),
    ("Phố xá khác hẳn những ngày chiến tranh: hàng quán mở cửa, người gánh rau gọi nhau, trẻ con chạy theo đoàn lính trở về.",
     sh(PHU(300), K(x=560, pose='dung', expr='cuoi'), PHU(820, flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Một bà cụ dúi vào tay người lính trẻ đi đầu một nắm xôi, không hỏi tên.",
     sh(LINH(540, pose='dung'), bg='3d:pho_kinh'), 'ket'),
    ("Tôi đứng nhìn rất lâu, và thấy mình đang cười mà không biết từ lúc nào.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Ông Hổ hít một hơi thật sâu mùi khói bếp của phố, nói: cuối cùng cũng được ăn ngon rồi.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Tôi hỏi, ông chỉ nghĩ đến ăn thôi à.",
     sh(K(x=380, pose='dung', expr='ngac', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Ông Hổ đáp rất thật thà: ta đã nghĩ đến bữa này từ lúc rời doanh trại, dọc đường nghĩ thêm ba lần nữa.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Ngọc Anh thì không cười, cô ôm chặt cái tráp đựng sổ, như thể cả kinh thành này đều có thể là kẻ trộm.",
     sh(NA(x=540, pose='cam', prop='so', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Cô bảo, ở doanh trại kẻ trộm còn phải lội sông, ở kinh thành thì kẻ trộm có khi mặc áo gấm, ngồi ngay trong công đường.",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'lang'),
    ("Chiều mai, phiên xét vụ mất hòm và rò rỉ tin tức sẽ mở ở công đường.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('CHIỀU MAI: PHIÊN XÉT', 40)), 'cang'),
    # CẢNH 2 – PHIÊN XÉT
    ("Công đường hôm ấy chật kín, các quan ngồi hai bên, sập giữa để trống.",
     sh(QX(x=300, pose='ngoi', expr='gian'), QX(x=780, pose='ngoi', expr='gian', flip=True), bg='3d:dien', label='CÔNG ĐƯỜNG'), 'cang'),
    ("Vị quan bến Đông cũng ngồi đó, áo gấm, tay lần chuỗi tràng hạt, như người đến xem chứ không phải người bị xét.",
     sh(VQ(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:dien'), 'cang'),
    ("Tôi xin một điều trước khi nói: mỗi chứng cứ phải được đưa ra, đặt cạnh nhau, ai cũng nhìn thấy, không ai chỉ nghe tôi kể.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Một vị quan xét án gật đầu: được, nhưng ngươi nói sai một điều, ta cho ngươi ra ngoài.",
     sh(QX(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Ngọc Anh mở tráp, bày từng tập ghi chép theo đúng ngày, mỗi tập một sợi dây màu khác nhau.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:dien'), 'lang'),
    ("Ông Hổ ôm cái hòm gỗ đựng vật chứng, nắp dán giấy niêm có dấu của Thái úy, mặt nghiêm như đang ôm con.",
     sh(HO(x=540, pose='cam', expr='gian', focus=True), bg='3d:dien', card=ban('VẬT CHỨNG ĐÃ NIÊM PHONG', 40)), 'ket'),
    # CẢNH 3 – NĂM MẢNH GHÉP
    ("Tôi dặn ông ba lần: chỉ đưa thứ tôi xin, không đưa thêm, không giải thích gì cả.",
     sh(K(x=380, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='gian', flip=True), bg='3d:dien'), 'ket'),
    ("Ông Hổ gật ba lần, mỗi lần một cái thật mạnh, và đó chính là điều làm tôi lo nhất.",
     sh(HO(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:dien'), 'ket'),
    ("Tôi nói: chuyện này không có một chứng cứ nào đủ một mình, nhưng có năm mảnh ghép.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien', card=pap('1. NÚT DÂY', '2. LỜI KHAI LỆCH', '3. HAI BẢN SAO', '4. TIN GIẢ', '5. DẤU CON THUYỀN', fs=32)), 'cang'),
    ("Mảnh thứ nhất: nút dây buộc chiếc hòm mất ở thành Ung là nút vòng kép, đầu dây giắt ngược.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:dien', card=ban('NÚT VÒNG KÉP – ĐỘI THUYỀN KINH THÀNH', 32)), 'cang'),
    ("Hoa tiêu già đã nhận ra đó là nút của đội thuyền kinh thành, đội chở đồ cho các phủ quan dưới bến Đông.",
     sh(K(x=380, pose='chi', expr='gian', talk=True), VQ(x=760, pose='ngoi', expr='gian', flip=True), bg='3d:dien'), 'cang'),
    ("Mảnh thứ hai: người lính áp giải hòm khai ba lần, ba cái lều khác nhau, vì người nói dối không nhớ mình đã nói dối gì.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Ngọc Anh đọc lại từng câu, đúng ngày, đúng giờ, không thêm một chữ.",
     sh(NA(x=380, pose='cam', prop='giay', expr='gian', talk=True), QX(x=760, pose='ngoi', expr='gian', flip=True), bg='3d:dien'), 'lang'),
    ("Mảnh thứ ba: Thái úy đã sai chép lời khai thành hai bản, một bản ông giữ trong áo.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:dien'), 'cang'),
    ("Bản để ở lều bị kẻ lạ lục, còn bản trong áo Thái úy thì không ai chạm được, đặt cạnh nhau, chỗ khác nhau chính là chỗ kẻ trộm muốn sửa.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:dien', card=pap('BẢN Ở LỀU: BỊ LỤC', 'BẢN TRONG ÁO: NGUYÊN VẸN', '→ SO CHỖ KHÁC', fs=34)), 'cang'),
    ("Mảnh thứ tư: ba tờ giấy, mỗi tờ một ngày khác nhau, đưa cho ba nơi khác nhau.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien', card=dict(type='table', cols=['TỜ', 'NGÀY', 'GỬI'], rows=[['A', 'MÙNG 5', 'KHO LƯƠNG'], ['B', 'MÙNG 8', 'BẾN ĐÔNG'], ['C', 'NGÀY 12', 'CHÉP SỔ']], hl=1)), 'cang'),
    ("Ngày lọt ra quán nước bến Đông là mùng tám, tức tờ B, tờ duy nhất đi qua phủ lo thuyền bè cho các phủ quan bến Đông.",
     sh(K(x=380, pose='chi', expr='gian', talk=True), VQ(x=760, pose='ngoi', expr='gian', flip=True), bg='3d:dien'), 'cang'),
    ("Một vị quan bên trái hỏi: ba tờ giấy thì chứng minh được gì, lỡ người lái thuyền nói bừa?",
     sh(QX(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Tôi đáp: một mảnh thì chưa chứng minh được gì, thế nên tôi mới cần đủ năm mảnh.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Vị quan bến Đông vẫn lần tràng hạt, nhưng ngón tay đã dừng lại ở một hạt.",
     sh(VQ(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:dien'), 'cang'),
    ("Mảnh thứ năm, tôi để cho Hổ.",
     sh(K(x=380, pose='dung', expr='gian', talk=True), HO(x=740, pose='dung', expr='ngac', flip=True), bg='3d:dien'), 'cang'),
    # CẢNH 4 – HỔ LÀM LOẠN
    ("Ông Hổ bước lên, mở hòm vật chứng, lấy ra một cuốn sổ dày, hai tay dâng lên quan xét án.",
     sh(HO(x=540, pose='cam', prop='so', expr='gian', focus=True), bg='3d:dien'), 'ket'),
    ("Quan xét án lật mấy trang, nhíu mày: đây là chứng cứ gì?",
     sh(QX(x=540, pose='cam', prop='so', expr='ngac', talk=True, focus=True), bg='3d:dien'), 'ket'),
    ("Đó là sổ kiểm kê lương thực của doanh trại, ông Hổ lấy nhầm.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:dien', card=ban('SỔ KIỂM KÊ LƯƠNG THỰC', 40)), 'ket'),
    ("Ông Hổ không chớp mắt, dõng dạc: bằng chứng cho thấy có người ăn vụng trong doanh trại!",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:dien'), 'ket'),
    ("Tôi nhắm mắt lại, Ngọc Anh quay mặt đi để không bật cười trước công đường.",
     sh(K(x=330, pose='dung', expr='buon'), NA(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:dien'), 'ket'),
    ("Quan xét án lật thêm trang nữa, đọc to: ngày hai mươi, thiếu ba bao gạo, người phát hiện, Đinh Văn Hổ.",
     sh(QX(x=540, pose='cam', prop='so', expr='gian', talk=True, focus=True), bg='3d:dien'), 'ket'),
    ("Rồi ông đọc tiếp dòng dưới: người ăn cơm cạnh kho lúc ấy, cũng là Đinh Văn Hổ.",
     sh(QX(x=380, pose='cam', prop='so', expr='cuoi', talk=True), HO(x=760, pose='dung', expr='so', flip=True), bg='3d:dien'), 'ket'),
    ("Cả công đường rộ lên tiếng cười, lần đầu tiên từ sáng.",
     sh(QX(x=280, pose='ngoi', expr='cuoi'), HO(x=540, pose='dung', expr='so'), QX(x=800, pose='ngoi', expr='cuoi', flip=True), bg='3d:dien'), 'ket'),
    ("Ông Hổ đổi sang đúng hòm, lần này lấy ra một cái bọc vải nhỏ, giơ cao, không nói thêm câu nào.",
     sh(HO(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:dien'), 'cang'),
    # CẢNH 5 – VỊ QUAN ĐỨNG SAU
    ("Trong bọc là con dấu triện gỗ hình con thuyền, thứ ông Hổ mang về từ doanh trại bờ bắc.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:dien', card=ban('DẤU TRIỆN HÌNH CON THUYỀN', 40)), 'cang'),
    ("Tôi đặt nó cạnh những lá lệnh thư lại Phùng từng nhận: nét khắc mẻ một góc ở mũi thuyền, lá nào cũng có.",
     sh(K(x=380, pose='chi', expr='gian', talk=True), NA(x=740, pose='cam', prop='giay', expr='gian', flip=True), bg='3d:dien'), 'cang'),
    ("Rồi tôi xin quan xét án cho mở túi gấm thêu con thuyền ở thắt lưng vị quan bến Đông.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Trong túi có một chiếc hộp nhỏ đựng mực son, lòng hộp in hằn đúng hình con thuyền, cũng mẻ một góc ở mũi.",
     sh(QX(x=540, pose='cam', prop='giay', expr='ngac', focus=True), bg='3d:dien', card=ban('HỘP SON IN HẰN DẤU CON THUYỀN', 36)), 'cang'),
    ("Năm mảnh ghép, lần đầu tiên, khớp vào nhau, và đều chỉ về một người.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:dien', card=pap('NÚT DÂY → ĐỘI THUYỀN', 'TỜ B → PHỦ BẾN ĐÔNG', 'DẤU → TÚI GẤM', fs=34)), 'cang'),
    ("Vị quan bến Đông bị tước ấn, giao cho triều đình xét tiếp, ông ta không cãi một lời.",
     sh(VQ(x=540, pose='dung', expr='gian', focus=True), bg='3d:dien'), 'cang'),
    ("Rồi Túc được dẫn vào đối chất, tay bị trói, chuỗi hạt vẫn trên cổ.",
     sh(LINH(260, pose='di'), TC(x=540, pose='di', expr='cuoi', focus=True), LINH(820, pose='di', flip=True), bg='3d:dien'), 'cang'),
    ("Hắn không nhìn các quan, cũng không nhìn vị quan bến Đông, hắn chỉ nhìn tôi.",
     sh(TC(x=380, pose='dung', expr='cuoi'), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:dien'), 'cang'),
    ("Và hắn nói thật to, để cả công đường cùng nghe: ngươi không thuộc về thời đại này.",
     sh(TC(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Cả căn phòng im bặt.",
     sh(QX(x=280, pose='ngoi', expr='ngac'), K(x=540, pose='dung', expr='so'), QX(x=800, pose='ngoi', expr='ngac', flip=True), bg='3d:dien'), 'cang'),
    ("Quan xét án cho đó là lời của kẻ có tội muốn làm rối phiên xét, và khép phiên.",
     sh(QX(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien'), 'lang'),
    ("Nhưng Ngọc Anh quay sang tôi, giọng rất nhỏ: hắn nói vậy là có ý gì?",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:dien'), 'cang'),
    ("Theo bạn, Khải có nên nói thật với Ngọc Anh không?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:dien', card=dict(type='choice', a='NÓI THẬT', b='GIỮ BÍ MẬT')), 'lang'),
    # CẢNH 6 – THÂN PHẬN
    ("Chiều muộn, Ngọc Anh tìm tôi ở đầu phố, chỗ quán nước đã dọn hàng.",
     sh(NA(x=380, pose='di', expr='gian'), K(x=740, pose='dung', expr='buon', flip=True), bg='3d:pho_kinh', label='CHIỀU MUỘN'), 'buon'),
    ("Cô nói: ta muốn nghe sự thật.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'buon'),
    ("Tôi hỏi lại: sự thật nào?",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:pho_kinh'), 'buon'),
    ("Ngươi từ đâu đến, ngươi rơi xuống sông ở chỗ nào, và vì sao ngươi biết những thứ không ai dạy ngươi.",
     sh(NA(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='buon', flip=True), bg='3d:pho_kinh'), 'buon'),
    ("Tôi im lặng rất lâu, lâu đến mức ông Hổ ở xa tưởng hai người đang giận nhau, lặng lẽ bê bát chè đi chỗ khác.",
     sh(K(x=330, pose='dung', expr='buon'), NA(x=560, pose='dung', expr='gian'), HO(x=860, pose='di', expr='so', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Rồi tôi nói: nếu ta nói ta đến từ một thời đại cách đây gần một nghìn năm, ngươi có tin không?",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:pho_kinh'), 'buon'),
    ("Ngọc Anh không trả lời.",
     sh(NA(x=540, pose='dung', expr='ngac', focus=True), bg='3d:pho_kinh'), 'buon'),
    ("Gió chiều thổi qua dãy hàng đã đóng cửa, đâu đó có tiếng ai đang gọi con về ăn cơm.",
     sh(K(x=330, pose='dung', expr='buon'), NA(x=740, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'buon'),
    ("Cô chỉ nhìn chiếc đồng hồ trên cổ tay tôi, thứ mà cô đã thấy làm phép ở bờ sông, rồi quay đi, không vội, cũng không chào.",
     sh(NA(x=540, pose='di', expr='buon', focus=True), bg='3d:pho_kinh'), 'buon'),
    # CẢNH 7 – ĐIỆN THOẠI
    ("Đêm xuống, phố tắt dần đèn lồng.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:pho_kinh_dem', label='ĐÊM'), 'buon'),
    ("Tôi ngồi một mình, lấy ra chiếc điện thoại cũ, thứ đã tắt ngóm từ ngày tôi rơi xuống sông Cầu.",
     sh(K(x=540, pose='cam', prop='dt', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Tôi vẫn giữ nó, như người ta giữ một lá thư không bao giờ gửi được.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Rồi màn hình, vốn đã chết từ lâu, bất ngờ sáng lên.",
     sh(K(x=540, pose='cam', prop='dt', expr='ngac', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Một tiếng thông báo vang lên, nhỏ thôi, nhưng giữa đêm nghìn năm trước, nó to như tiếng trống.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Trên màn hình hiện một dòng chữ.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:pho_kinh_dem', card=ban('10/11/2026 – DỮ LIỆU HỆ THỐNG ĐƯỢC KHÔI PHỤC', 30)), 'cang'),
    ("Tôi đứng bật dậy, nhìn chằm chằm vào nó, và chỉ nói được ba chữ: không thể nào.",
     sh(K(x=540, pose='dung', prop='dt', expr='so', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Pin không còn, sóng càng không có, cả thế giới này chưa có một cột điện nào.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Rồi một dòng chữ mới hiện lên, chậm rãi, từng chữ một.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Có một thiết bị khác đang kết nối.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:pho_kinh_dem', card=ban('CÓ MỘT THIẾT BỊ KHÁC ĐANG KẾT NỐI', 34)), 'cang'),
    ("Một thiết bị khác, nghĩa là ở đâu đó trong thế kỷ mười một này, còn một người nữa giống như tôi.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Và tôi chợt nhớ câu của Túc trong doanh trại: người ấy đang giữ thứ ngươi đánh rơi bên sông.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Hết hồi một nghìn không trăm bảy mươi lăm đến một nghìn không trăm bảy mươi bảy.",
     sh(bg='3d:pho_kinh_dem', card=ban('HẾT HỒI 1075 – 1077', 44)), 'cang'),
    ("Hồi mới bắt đầu: người thứ hai xuyên không, và bạn nghĩ người đó là ai, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=ban('HỒI MỚI: NGƯỜI THỨ HAI XUYÊN KHÔNG', 34)), 'cang'),
]

PARA_STARTS = ('Chúng tôi về đến kinh thành', 'Công đường hôm ấy', 'Tôi nói: chuyện này', 'Ông Hổ bước lên, mở hòm', 'Trong bọc là con dấu', 'Chiều muộn, Ngọc Anh', 'Đêm xuống, phố tắt')
CHOICE_STARTS = ('Theo bạn, Khải có nên',)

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
        end_next='HỒI MỚI: NGƯỜI THỨ HAI XUYÊN KHÔNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
