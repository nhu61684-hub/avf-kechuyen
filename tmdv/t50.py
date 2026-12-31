#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 50: Chương năm 1084 (HỒI 3, tmdv/DAN_Y_HOI_3.md).

Kiến thức qua hành động: đọc dấu chân (bước ngắn lún gót = đi chậm mang nặng; bước dài lún mũi = chạy); giải mật thư thay chữ bằng TẦN SUẤT CHỮ CÁI
(tiếng Việt không dấu: N nhiều nhất do ng/nh; dịch lùi 3 chữ cái); soi VÂN GIẤY (dấu mành tre xưởng giấy) để truy nguồn.
THẤT BẠI: đoán Q = a (như tiếng Anh) → ra chữ vô nghĩa; Hổ theo nhầm dấu chân con trâu.
Lá thư giả (hư cấu) chỉ được nhắc dưới dạng bản nháp cháy dở; Khải không vào trại (chặn ở ngoài chợ để không đổi sử). Không có sự kiện lịch sử mới.
"""
import json, sys

EP = 50
JOB = 'tmdv-t50'
TITLE = 'Chương năm 1084'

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
LA = lambda **kw: dict(dict(id='tongdan', name='LAM'), **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, đã chín năm rồi, nhưng chưa bao giờ tôi sợ một cuốn sách như sáng nay.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song', label='CHỢ BIÊN – NĂM 1084'), 'cang'),
    ("Tập trước, Lam rạch mui thuyền của Phong, lấy đi cuốn sách lịch sử chép trước mọi chuyện sắp xảy ra ở trại Vĩnh Bình.",
     sh(PH(x=540, pose='cam', expr='so', focus=True), bg='3d:de_song', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – DẤU CHÂN
    ("Đêm qua có mưa nhỏ, bờ sông còn ướt, và trên lớp bùn mềm có một hàng dấu chân dẫn từ mạn thuyền lên bờ.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song', card=ban('DẤU CHÂN TRÊN BÙN', 42)), 'lang'),
    ("Tôi đo bằng gang tay: dấu chân nhỏ, mũi tròn, giày vải đế mỏng, đúng loại giày Lam đi hôm qua.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Người thời này phần lớn đi chân đất hoặc đi dép cỏ, dấu giày vải đế mỏng ở bến này không nhiều.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Mấy bước đầu cách nhau ngắn, lún sâu ở gót, người đi chậm, cẩn thận, vì đang mang một vật nặng.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:de_song', card=pap('BƯỚC NGẮN', 'LÚN SÂU Ở GÓT', '→ ĐI CHẬM, MANG NẶNG', fs=36)), 'lang'),
    ("Đến gốc tre thì các bước giãn ra gấp đôi, chỉ lún ở mũi chân, người ấy bắt đầu chạy.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:de_song', card=pap('BƯỚC DÀI GẤP ĐÔI', 'LÚN Ở MŨI CHÂN', '→ ĐANG CHẠY', fs=36)), 'lang'),
    ("Ngọc Anh ghi lại từng đoạn: chỗ nào đi, chỗ nào chạy, chỗ nào dừng lại, như vẽ một bản đồ bằng bước chân.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Ông Hổ cũng tìm được một hàng dấu chân khác, to gấp ba, sâu gấp năm, và ông hăm hở dẫn cả đoàn đi theo.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Đi được một quãng, hàng dấu chân dừng lại trước một con trâu đang nằm nhai cỏ.",
     sh(HO(x=540, pose='dung', expr='ngac', focus=True), bg='3d:de_song'), 'ket'),
    ("Ông Hổ nhìn con trâu rất lâu, rồi nói: ít nhất ta đã bắt được một đứa.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Con trâu ngẩng lên nhìn ông, rồi lại cúi xuống nhai, coi như đã khai xong.",
     sh(HO(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song'), 'ket'),
    ("Dấu chân thật thì dẫn thẳng về lều sau sạp giấy, nơi tối qua Lam mời chúng tôi vào.",
     sh(K(x=330, pose='di', expr='gian'), NA(x=740, pose='di', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    # CẢNH 2 – LỀU TRỐNG
    ("Lều trống, sạp giấy dọn sạch, chỉ còn bếp than nguội và một mẩu giấy cháy dở.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong', label='LỀU CỦA LAM'), 'cang'),
    ("Ngọc Anh nhặt mẩu giấy lên, nhẹ như nhặt một cánh bướm.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong'), 'lang'),
    ("Phần không cháy còn mấy dòng chữ Hán, nét chữ cẩn thận, như một lá thư gửi quan.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Phong đọc chữ Hán giỏi hơn tôi, bảy năm buôn bán dạy anh đọc cả giấy tờ quan lẫn khế ước.",
     sh(PH(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong'), 'lang'),
    ("Người An Nam đến bàn chỉ để kéo dài thời gian, quân đã sẵn ở phía sau.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:trai_tong', card=ban('“CHỈ ĐỂ KÉO DÀI THỜI GIAN…”', 38)), 'cang'),
    ("Một lá thư giả, viết như thể có người phe mình mật báo, để bên kia hết tin vào bên này.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Phong tái mặt: tôi từng thấy một chuyến buôn đổ bể chỉ vì một lời đồn, huống chi là chuyện của hai nước.",
     sh(PH(x=540, pose='dung', expr='so', talk=True, focus=True), bg='3d:trai_tong'), 'cang'),
    ("Một cuộc bàn bạc có thể không đổ vỡ vì gươm giáo, mà đổ vỡ vì một tờ giấy khiến hai bên nghi nhau.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Đây là bản nháp bị đốt, nghĩa là bản thật đã viết xong, và đang chờ được đưa đi.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Dưới tấm chiếu, Phong tìm thấy thứ thứ hai: một tờ giấy chỉ toàn chữ in hoa, nhưng đọc lên không ra một tiếng nào.",
     sh(PH(x=540, pose='cam', prop='giay', expr='ngac', focus=True), bg='3d:trai_tong', card=ban('IKRQ JLR QJDB PXQJ ED…', 40)), 'cang'),
    # CẢNH 3 – MẬT THƯ + THẤT BẠI
    ("Chữ cái La tinh, xếp thành từng cụm như chữ quốc ngữ không dấu, nhưng sai hết.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong'), 'lang'),
    ("Lam đã viết một câu bằng tiếng Việt không dấu, rồi thay mỗi chữ cái bằng một chữ cái khác, theo một quy luật chỉ Lam biết.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong'), 'lang'),
    ("Nhưng có một thứ quy luật nào cũng không giấu được: có những chữ cái người ta dùng nhiều hơn hẳn những chữ khác.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:trai_tong'), 'lang'),
    ("Ngọc Anh đếm, từng chữ một, mỗi chữ cái gạch một vạch, ông Hổ đếm theo bằng ngón tay, hết mười ngón thì mượn ngón tay của Phong.",
     sh(NA(x=380, pose='ngoi_giay', expr='gian'), HO(x=740, pose='ngoi', expr='so', flip=True), bg='3d:trai_tong'), 'ket'),
    ("Đếm đến nửa chừng thì ông Hổ quên mất mình đang đếm chữ gì, phải đếm lại từ đầu, ba lần.",
     sh(HO(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:trai_tong'), 'ket'),
    ("Chữ xuất hiện nhiều nhất trong mật thư là chữ Q, mười một lần, rồi đến chữ J, rồi chữ D.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:trai_tong', card=dict(type='table', cols=['CHỮ', 'SỐ LẦN'], rows=[['Q', '11'], ['J', '8'], ['D', '6']], hl=0)), 'lang'),
    ("Tôi đoán ngay: trong tiếng Việt, chữ a có mặt ở khắp nơi, vậy Q chắc là a.",
     sh(K(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong'), 'lang'),
    ("Thay thử, mật thư thành ra một tràng âm thanh không ai đọc nổi, ông Hổ đọc to lên, nghe như người hắt hơi.",
     sh(HO(x=540, pose='cam', prop='giay', expr='ngac', talk=True, focus=True), bg='3d:trai_tong'), 'ket'),
    ("Ngọc Anh bảo: chữ của ngươi là chữ của người nói tiếng nước khác, chữ của ta thì khác, sao không đếm chữ của ta?",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong'), 'lang'),
    ("Cô nói đúng, tôi đã đoán theo thói quen của những cuốn sách nước ngoài tôi từng đọc, chứ không theo tiếng mẹ đẻ của chính mình.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong'), 'buon'),
    ("Cô lấy một trang trong cuốn sổ tôi viết bằng chữ quốc ngữ, đếm thử, và chữ n đứng đầu, cách xa chữ thứ hai.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:trai_tong'), 'lang'),
    ("Tôi đoán sai.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong'), 'buon'),
    ("Tiếng Việt không dấu khác hẳn: chữ n mới là chữ có mặt khắp nơi, vì nó nằm trong ng, nh, trong, người, năm, nam.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:trai_tong', card=pap('NG – NH – NGƯỜI', 'NĂM – NAM – TRONG', '→ CHỮ N NHIỀU NHẤT', fs=36)), 'lang'),
    ("Vậy Q là n, mà Q đứng sau n ba chữ cái trong bảng chữ cái.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong', card=pap('N → Q', 'LÙI 3 CHỮ CÁI', fs=44)), 'lang'),
    ("Nếu mọi chữ đều bị đẩy lên ba chữ cái, thì chỉ việc lùi lại ba chữ cái là đọc được.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:trai_tong'), 'lang'),
    ("Ngọc Anh lùi từng chữ một, chậm rãi, và từng tiếng Việt hiện ra dưới ngòi bút của cô.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Giờ Ngọ, ngày mùng ba, đưa thư qua cổng sau trại.",
     sh(NA(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:trai_tong', card=ban('“GIỜ NGỌ – MÙNG BA – CỔNG SAU TRẠI”', 34)), 'cang'),
    ("Mùng ba, tức là ngày mai.",
     sh(K(x=330, pose='dung', expr='so'), PH(x=740, pose='dung', expr='so', flip=True), bg='3d:trai_tong'), 'cang'),
    ("Hai đường, một đêm, và bốn người, trong đó có một người chắc chắn sẽ đói trước giờ Ngọ.",
     sh(K(x=300, pose='dung', expr='gian'), PH(x=540, pose='dung', expr='gian'), HO(x=800, pose='dung', expr='cuoi', flip=True), bg='3d:trai_tong'), 'ket'),
    ("Nếu là bạn, bạn có đoán ra chữ nào xuất hiện nhiều nhất trong tiếng Việt không dấu?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong', card=dict(type='choice', a='CHỮ A', b='CHỮ N')), 'lang'),
    # CẢNH 4 – QUY TẮC
    ("Phong muốn chạy ngay vào trại báo tin, tôi giữ tay anh lại.",
     sh(PH(x=380, pose='di', expr='gian'), K(x=740, pose='chi', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tôi đã hứa với Thái úy, với chính mình: không bước vào trại, không đứng vào chỗ của những người sử đã chép.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Nếu tôi vào, thì tôi cũng như Lam, cũng chen tay vào một cuộc bàn bạc không phải của mình.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong_ngay'), 'buon'),
    ("Nhưng nếu tôi đứng yên, lá thư giả có thể lọt vào.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ngọc Anh nghĩ ra cách mà tôi không nghĩ ra: không vào trại, chỉ đứng ngoài chợ, chặn lá thư trước khi nó đến được cổng.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Lá thư giả thì đã không được có ở đây ngay từ đầu, chặn nó lại thì không đổi gì của sử, chỉ trả mọi chuyện về đúng chỗ của nó.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Ông Hổ xung phong đứng canh cổng sau, cải trang làm người bán gạo, vì ông bảo không ai nghi một người bán gạo.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Ngọc Anh hỏi: ông có chắc mình bán được gạo mà không ăn hết gạo không?",
     sh(NA(x=380, pose='dung', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Ông Hổ suy nghĩ rất lâu, rồi xin thêm một bao.",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    # CẢNH 5 – NGHI NGỜ
    ("Phong thì nhận đứng ở hàng nước đầu chợ, vì từ đó nhìn được cả cổng trước lẫn đường ra bến.",
     sh(PH(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Đêm ấy, tôi ngồi một mình với tờ mật thư, và càng nhìn, tôi càng thấy có điều gì đó không ổn.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:trai_tong', label='ĐÊM'), 'lang'),
    ("Lam đốt bản nháp lá thư giả, nhưng lại để quên tờ mật thư dưới chiếu.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Lam rạch mui thuyền không để lại một tiếng động, mà lại bỏ lại một hàng dấu chân rõ như in trên bùn.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Và một người sống bảy năm bên kia biên giới, đọc cả trăm cuốn sách chữ Hán, lại dùng một cách mã hóa mà học sinh lớp bảy năm 2026 cũng giải được.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong', card=ban('MÃ QUÁ DỄ GIẢI?', 44)), 'cang'),
    ("Lam đã giấu được cuốn sách khỏi bốn người canh cả đêm, Lam không phải người để quên đồ.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Ngọc Anh ngồi xuống cạnh tôi, nói đúng điều tôi đang nghĩ: nếu Lam muốn chúng ta đọc được thì sao?",
     sh(NA(x=380, pose='ngoi', expr='gian', talk=True), K(x=740, pose='ngoi', expr='so', flip=True), bg='3d:trai_tong'), 'cang'),
    ("Nếu cổng sau, giờ Ngọ, mùng ba, chỉ là để kéo cả bốn chúng tôi đứng một chỗ?",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong'), 'cang'),
    ("Thì lá thư thật đang đi bằng một con đường khác.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong'), 'cang'),
    # CẢNH 6 – VÂN GIẤY
    ("Ngọc Anh soi tờ mật thư lên ngọn đèn dầu, và trong lòng giấy hiện ra những vệt mờ như gân lá.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong', card=ban('VÂN GIẤY – NHƯ GÂN LÁ', 40)), 'cang'),
    ("Đó là vân giấy, dấu của tấm mành tre người thợ dùng để vớt bột giấy, mỗi xưởng một kiểu.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:trai_tong'), 'lang'),
    ("Ông Hổ cũng soi tờ giấy của mình lên đèn, nhìn mãi không thấy gân lá nào, chỉ thấy vết dầu mỡ từ bữa tối.",
     sh(HO(x=540, pose='cam', prop='giay', expr='ngac', focus=True), bg='3d:trai_tong'), 'ket'),
    ("Cô đã xem đủ các sạp giấy ở chợ này ba ngày qua, và vân giấy này không thuộc sạp nào của Lam.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong'), 'cang'),
    ("Nó thuộc về một sạp khác, sạp duy nhất ở chợ vừa bán giấy, vừa nhận chở hàng muối lên tận cổng trước của trại.",
     sh(NA(x=540, pose='chi', expr='so', talk=True, focus=True), bg='3d:trai_tong'), 'cang'),
    ("Cổng trước, không phải cổng sau.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong', card=ban('CỔNG TRƯỚC – KHÔNG PHẢI CỔNG SAU', 34)), 'cang'),
    ("Và đoàn xe muối ấy, theo lời bà bán nước ở đầu chợ, khởi hành vào lúc trời vừa sáng, ngày mai.",
     sh(K(x=330, pose='dung', expr='so'), NA(x=740, pose='dung', expr='so', flip=True), bg='3d:trai_tong'), 'cang'),
    ("Theo bạn, Khải nên canh cổng sau như mật thư, hay đuổi theo đoàn xe muối, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong'), 'ket'),
]

PARA_STARTS = ('Đêm qua có mưa nhỏ', 'Lều trống, sạp giấy', 'Chữ cái La tinh, xếp thành', 'Phong muốn chạy ngay vào trại', 'Đêm ấy, tôi ngồi một mình', 'Ngọc Anh soi tờ mật thư')
CHOICE_STARTS = ('Nếu là bạn, bạn có đoán ra',)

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
        end_next='TẬP 51: CHỢ BIÊN', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
