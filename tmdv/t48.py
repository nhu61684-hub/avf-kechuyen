#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 48: Bảy năm sau (KẾT HỒI 2, tmdv/DAN_Y_HOI_2.md "Lời của Ngọc Anh" phần 2 – mở sang 1084, chủ duyệt 24/12).

Nhảy thời gian 1077 → 1084 (hư cấu): điện thoại không sáng lại; Phong buôn phương nam; NA học chữ quốc ngữ; Hổ dạy lính đếm lương bằng que.
CÓ THẬT (≥ 2 nguồn): hè 1084 sứ thần Đại Việt sang trại Vĩnh Bình của Tống bàn việc biên giới – en.wikipedia "Battle of Như Nguyệt River (1077)" (6/7–8/8/1084, trại Vĩnh Bình)
+ Hồ Bạch Thảo (2018) "Cuộc đấu tranh đầu tiên đòi lại đất trong lịch sử bang giao Việt–Trung" (dskbd.org) + vietnamlawmagazine. KHÔNG nêu tên sứ thần, Khải KHÔNG đến gần trại, không đổi sử.
Kiến thức qua hành động: tìm sao Bắc Cực từ chòm "gáo nước" (Bắc Đẩu); độ cao sao Bắc Cực tăng khi đi lên bắc; thước ngắm 2 que + dây dọi.
THẤT BẠI: 5 đêm mây không thấy sao; đoán sai ngã ba sông, lạc 1,5 ngày. Hổ hỏi đường bà cụ bằng 1 bát gạo; tên sao theo món ăn ("sao nồi cơm").
Kết: người thứ ba (HƯ CẤU, mặc áo Tống, bán giấy bút ở chợ biên, chữ in hoa, huýt giai điệu 2026) – "Chào anh Khải, tôi chờ anh bảy năm rồi." HẾT HỒI 2.
"""
import json, sys

EP = 48
JOB = 'tmdv-t48'
TITLE = 'Bảy năm sau'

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
X3 = lambda **kw: dict(dict(id='tongdan', name='???'), **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và đến hôm nay, tôi đã sống ở thế kỷ mười một lâu hơn quãng tôi học đại học.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', label='BẢY NĂM SAU'), 'cang'),
    ("Tập trước, Ngọc Anh chọn tin tôi, và một mảnh giấy chữ in hoa để lại bốn chữ: năm 1084, Vĩnh Bình.",
     sh(NA(x=330, pose='dung', expr='gian'), K(x=740, pose='cam', prop='giay', expr='so', flip=True), bg='3d:pho_kinh_dem', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – BẢY NĂM
    ("Bảy năm trôi qua nhanh hơn tôi tưởng.",
     sh(K(x=540, pose='di', expr='buon', focus=True), bg='3d:pho_kinh'), 'buon'),
    ("Chiếc điện thoại không sáng lại lần nào nữa, tôi gói nó trong một mảnh vải dầu, cất dưới đáy rương.",
     sh(K(x=540, pose='cam', prop='dt', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Số lạ cũng im lặng suốt bảy năm, im lặng đến mức có những đêm tôi tự hỏi, có phải mình đã tưởng tượng ra nó.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Chiếc đồng hồ cơ trên tay tôi cũng đã đứng hẳn, tôi vẫn đeo nó, như đeo một vết sẹo của năm 2026.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Phong theo thuyền buôn vào phương nam từ năm thứ hai, thỉnh thoảng gửi về một lá thư viết bằng chữ quốc ngữ, kể chuyện giá muối, giá vải, và chưa bao giờ nhắc đến cuốn sách.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('THƯ CỦA PHONG – TỪ PHƯƠNG NAM', 36)), 'lang'),
    ("Ngọc Anh học chữ quốc ngữ với tôi mỗi tối, giờ cô viết nhanh hơn cả tôi, còn sửa lỗi chính tả cho tôi nữa.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Có lần cô viết cho tôi một mảnh giấy, chỉ ba chữ, rồi giấu đi trước khi tôi kịp đọc, đến giờ tôi vẫn chưa biết đó là ba chữ gì.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Cô bảo thứ chữ giun bò này hay ở chỗ, viết thư cho ai thì cả kinh thành không ai đọc trộm được.",
     sh(NA(x=380, pose='ngoi_giay', expr='cuoi', talk=True), K(x=740, pose='ngoi', expr='cuoi', flip=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Ông Hổ thì già đi, tóc bạc nửa đầu, nhưng vẫn là người ăn nhiều nhất trong mọi bữa cơm.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Ông được giao dạy lính trẻ đếm lương thực bằng que, và ông dạy theo đúng cách ông hiểu: mỗi que là một bát, ăn xong một bát thì bẻ một que.",
     sh(HO(x=380, pose='chi', expr='gian', talk=True), LINH(760, pose='dung', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Lính trẻ học rất nhanh, vì không ai muốn bẻ que nhiều hơn ông Hổ.",
     sh(LINH(300, pose='dung'), HO(x=560, pose='dung', expr='cuoi'), LINH(820, pose='dung', flip=True), bg='3d:pho_kinh'), 'ket'),
    # CẢNH 2 – 1084
    ("Thằng Cò giờ đã thành người lớn, vào đội quân y, cái túi thuốc của nó vẫn dán nhãn đủ cả, như tôi dạy năm nào.",
     sh(CO(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Mùa xuân năm 1084, kinh thành bắt đầu bàn tán về một chuyến đi.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', label='XUÂN NĂM 1084'), 'cang'),
    ("Sử chép rằng mùa hè năm ấy, sứ thần Đại Việt sang trại Vĩnh Bình của nhà Tống, ngồi lại bàn chuyện biên giới, những vùng đất mà từ sau năm 1077 vẫn còn phải đòi.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', label='SỬ CHÉP', card=ban('HÈ 1084: BÀN VIỆC BIÊN GIỚI Ở VĨNH BÌNH', 32)), 'cang'),
    ("Tôi biết điều ấy từ sách, nhưng tôi không có quyền chen vào, dù chỉ một chữ.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:pho_kinh'), 'buon'),
    ("Đó là luật tôi đặt ra cho mình từ ngày đầu: những việc sử đã chép, tôi không đổi.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('LUẬT CỦA KHẢI: KHÔNG ĐỔI SỬ', 38)), 'cang'),
    ("Nhưng có một người khác sẽ ở Vĩnh Bình năm ấy, một người đã hẹn tôi ở đó từ bảy năm trước.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Đúng lúc ấy, sau bảy năm, Phong quay về, đen sạm, gầy hơn, đứng trước cửa nhà tôi với một chiếc thuyền buôn đậu ở bến Đông.",
     sh(PH(x=540, pose='dung', expr='gian', focus=True), bg='3d:ben_dem', card=ban('PHONG TRỞ VỀ', 44)), 'cang'),
    ("Anh bảo anh cũng nhận được một mảnh giấy chữ in hoa, cùng bốn chữ.",
     sh(PH(x=380, pose='cam', prop='giay', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:ben_dem'), 'cang'),
    ("Thuyền của anh sẽ ngược lên chợ biên gần Vĩnh Bình, bán vải, mua thuốc, như mọi đoàn buôn khác, không ai để ý.",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:ben_dem'), 'lang'),
    ("Anh nói thêm, giọng không còn vẻ tự tin của bảy năm trước: tôi đã không mua gì ở vùng biên cả, anh Khải.",
     sh(PH(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:ben_dem'), 'buon'),
    ("Tôi đã nghĩ về con đê làng, và tôi đốt những trang chép từ cuốn sách rồi, chỉ còn cuốn sách là tôi chưa dám đốt.",
     sh(PH(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:ben_dem'), 'buon'),
    ("Tôi xin phép Thái úy, ông nghe xong chỉ dặn một câu: đi để tìm người, không phải để làm thay việc của triều đình.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Ngọc Anh không xin phép ai, cô xếp tráp sổ lên thuyền từ trước khi tôi kịp hỏi.",
     sh(NA(x=540, pose='cam', prop='so', expr='cuoi', focus=True), bg='3d:ben_dem'), 'ket'),
    ("Còn ông Hổ, ông vác lên thuyền ba bao gạo, bảo đường xa, ông không tin cơm ở chợ biên.",
     sh(HO(x=540, pose='cam', expr='cuoi', talk=True, focus=True), bg='3d:ben_dem', baskets=[[540, 160, 'GẠO CỦA ÔNG HỔ', 1]]), 'ket'),
    # CẢNH 3 – NGẮM SAO
    ("Đường ngược lên biên giới dài, sông chia nhiều nhánh, và người lái thuyền của Phong chỉ quen đường đến nửa chặng.",
     sh(PH(x=380, pose='dung', expr='gian'), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:de_song', label='NGƯỢC LÊN BIÊN GIỚI'), 'lang'),
    ("Tôi cần biết mình đang ở đâu, mà không có bản đồ, không có điện thoại.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Thứ duy nhất không đổi suốt nghìn năm, là bầu trời.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Tôi chỉ cho Ngọc Anh chòm sao hình cái gáo múc nước, nối hai ngôi sao ở mép gáo, kéo dài thêm chừng năm lần, sẽ gặp một ngôi sao đứng yên ở phương bắc.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem', card=pap('CHÒM GÁO NƯỚC', '2 SAO MÉP GÁO × 5', '→ SAO BẮC CỰC', fs=36)), 'lang'),
    ("Cả bầu trời quay quanh nó, còn nó gần như đứng yên, như cái trục của một bánh xe.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Đi càng lên phía bắc, ngôi sao ấy càng lên cao trên đường chân trời, đo được nó cao bao nhiêu thì biết mình đã đi lên bao xa.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Tôi làm một cái thước ngắm bằng hai que tre, một sợi chỉ buộc hòn sỏi làm dây dọi, ngắm qua que trên, đọc góc ở que dưới.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='3d:de_song_dem', card=pap('2 QUE TRE', 'DÂY DỌI: CHỈ + SỎI', 'NGẮM SAO → ĐỌC GÓC', fs=36)), 'lang'),
    ("Ông Hổ nhìn tôi nheo mắt ngắm trời cả đêm, kết luận rằng tôi đang nhìn trộm nhà trời.",
     sh(HO(x=540, pose='ngoi', expr='ngac', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Rồi ông tự đặt tên cho các ngôi sao theo các món ăn: sao bánh chưng, sao giò lụa, còn sao Bắc Cực thì ông gọi là sao nồi cơm, vì nó đứng yên một chỗ chờ người ta đến.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    # CẢNH 4 – THẤT BẠI
    ("Nhưng trời phương bắc mùa hè không chiều lòng người ngắm sao.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song_dem', rain=True), 'buon'),
    ("Năm đêm liền mây phủ kín, không thấy một ngôi sao nào, cái thước ngắm của tôi chỉ để treo áo.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:de_song_dem', rain=True, card=ban('5 ĐÊM MÂY PHỦ – KHÔNG THẤY SAO', 34)), 'buon'),
    ("Đến ngã ba sông thứ hai, người lái thuyền đoán đường, tôi cũng đoán, và cả hai đoán sai.",
     sh(K(x=330, pose='chi', expr='gian'), PH(x=740, pose='dung', expr='gian', flip=True), bg='3d:de_song'), 'buon'),
    ("Thuyền đi lạc mất một ngày rưỡi vào một nhánh sông cạn, phải chống sào quay ngược trở ra.",
     sh(LINH(300, pose='cam'), PH(x=560, pose='cam', expr='buon'), LINH(820, pose='cam', flip=True), bg='3d:de_song'), 'buon'),
    ("Phong cười chua chát: hai kỹ sư năm 2026, lạc đường trên một con sông năm 1084.",
     sh(PH(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'buon'),
    ("Người tìm ra đường lại là ông Hổ, ông hỏi đường một bà cụ đang giặt áo ven sông, đổi bằng một bát gạo.",
     sh(HO(x=380, pose='dung', expr='cuoi', talk=True), dict(id='ongdo', name='BÀ CỤ VEN SÔNG', x=760, pose='cui', expr='gian', flip=True), bg='3d:de_song'), 'ket'),
    ("Một bát gạo, ông Hổ nói, rẻ hơn năm đêm ngắm trời của ngươi nhiều.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Đêm thứ sáu trời quang, tôi đo được sao Bắc Cực cao hơn lúc ở kinh thành gần một ngón tay, đúng với chặng đường bà cụ chỉ.",
     sh(K(x=540, pose='cam', expr='cuoi', focus=True), bg='3d:de_song_dem', card=pap('KINH THÀNH: X', 'Ở ĐÂY: CAO HƠN ~1 NGÓN TAY', '→ ĐÃ LÊN BẮC', fs=34)), 'lang'),
    ("Ông Hổ ngước nhìn, bảo đêm nay sao nồi cơm sáng quá, chắc trên trời cũng vừa ăn tối xong.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Lần này sao và người cùng nói một điều, như cái mũi ông Hổ và bát nước năm nào.",
     sh(K(x=330, pose='dung', expr='cuoi'), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:de_song_dem'), 'ket'),
    ("Theo bạn, khi lạc đường, nên tin vào thước ngắm sao hay hỏi người dân bản địa?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem', card=dict(type='choice', a='NGẮM SAO', b='HỎI NGƯỜI')), 'lang'),
    # CẢNH 5 – CHỢ BIÊN
    ("Giữa mùa hè, thuyền đến chợ biên, cách trại Vĩnh Bình không xa.",
     sh(PH(x=380, pose='dung', expr='gian'), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay', label='CHỢ BIÊN – GẦN VĨNH BÌNH'), 'cang'),
    ("Chợ đông người hai bên biên giới, tiếng Việt lẫn tiếng Hán, người bán thuốc, người đổi muối, người dắt ngựa.",
     sh(LINH(260, pose='dung'), dict(id='tu', name='NGƯỜI BÁN THUỐC', x=540, pose='dung', expr='gian'), LINH(820, pose='dung', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Từ xa, có thể thấy cờ của trại Vĩnh Bình bay phần phật, nơi sứ thần hai nước sắp ngồi lại với nhau.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Những gì sẽ được nói trong trại ấy, sử đã chép, và tôi chỉ muốn nó được nói đúng như thế.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tôi không đến gần trại, tôi đã hứa với Thái úy và với chính mình.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ngọc Anh mở sổ, chia chợ làm bốn góc, mỗi người canh một góc, tìm một thứ duy nhất: ai đó làm điều mà người thời này không làm.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Uống nước không thổi, nhìn trời như xem giờ, đứng thẳng như cột cờ, những thứ cô đã học được từ hai người năm 2026 đứng cạnh cô.",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Ông Hổ được giao góc có hàng bánh, và đó là góc ông canh kỹ nhất.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    # CẢNH 6 – NGƯỜI THỨ BA
    ("Hai ngày đầu không có gì, chỉ có ông Hổ ăn thử bánh ở cả mười hai sạp, để chắc chắn không ai trong số họ là người năm 2026.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Chiều ngày thứ ba, Ngọc Anh chạy về, mặt tái đi, kéo tay tôi đến góc chợ phía tây.",
     sh(NA(x=380, pose='di', expr='so'), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:trai_tong_ngay', label='NGÀY THỨ BA'), 'cang'),
    ("Ở đó, một người mặc áo kiểu Tống, đội mũ vải, đang ngồi sau một sạp giấy bút.",
     sh(X3(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Người ấy viết nhãn giá cho từng xấp giấy, và chữ trên nhãn là chữ in hoa, thẳng đứng, từng nét như kẻ bằng thước.",
     sh(X3(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:trai_tong_ngay', card=ban('CHỮ IN HOA – THẲNG NHƯ KẺ THƯỚC', 34)), 'cang'),
    ("Và người ấy đang khe khẽ huýt một giai điệu, giai điệu tôi đã nghe ở bến Đông bảy năm trước, giai điệu của năm 2026.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Phong đứng sau lưng tôi, khẽ nói: không phải tôi huýt bài ấy ở bến Đông năm đó.",
     sh(PH(x=380, pose='dung', expr='so', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tôi bước đến trước sạp.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Người ấy không ngẩng lên, chỉ đặt bút xuống, và nói bằng tiếng Việt, cái thứ tiếng Việt của năm 2026, không lẫn một âm nào của thế kỷ mười một.",
     sh(X3(x=380, pose='ngoi', expr='gian'), K(x=740, pose='dung', expr='so', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Chào anh Khải, tôi chờ anh bảy năm rồi.",
     sh(X3(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay', card=ban('“CHÀO ANH KHẢI. TÔI CHỜ ANH BẢY NĂM RỒI.”', 30)), 'cang'),
    ("Hết hồi hai: người thứ hai xuyên không.",
     sh(bg='3d:trai_tong_ngay', card=ban('HẾT HỒI 2', 50)), 'cang'),
    ("Theo bạn, người thứ ba muốn gì ở bàn đàm phán năm 1084, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'ket'),
]

PARA_STARTS = ('Bảy năm trôi qua nhanh', 'Mùa xuân năm 1084', 'Đường ngược lên biên giới', 'Nhưng trời phương bắc', 'Giữa mùa hè, thuyền đến', 'Chiều ngày thứ ba, Ngọc Anh')
CHOICE_STARTS = ('Theo bạn, khi lạc đường',)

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
        end_next='HỒI 3: NGƯỜI THỨ BA', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
