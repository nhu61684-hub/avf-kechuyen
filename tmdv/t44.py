#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 44: Hai người, một tương lai (HỒI 2, tmdv/DAN_Y_HOI_2.md, chủ duyệt 24/12).

Người thứ hai: PHONG (HƯ CẤU, kỹ sư điện 2026, rơi về năm 1073 khi khảo sát đê sông Hồng; buôn thuyền, bán tin cho vị quan bến Đông).
Kiến thức qua hành động: máy phát quay tay (chỉ là hình): quay nhanh → nam châm cắt cuộn dây nhiều hơn → điện mạnh hơn; tẩm sáp ong để dây cách nhau.
GIỚI HẠN: 1 canh giờ quay tay = 5% pin. THẤT BẠI: Khải không lấy lại được cuốn sách, không thắng trọn cuộc tranh luận (Phong: "ống nhòm của anh cũng đổi sử").
Hài: Hổ "đi một mình", "đom đóm ma sống nhờ ta quay".
CÓ THẬT (≥ 2 nguồn): năm 1084 triều Lý đàm phán với Tống về đất biên giới (en.wikipedia "Battle of Như Nguyệt River (1077)": đàm phán 6/7–8/8/1084 tại Vĩnh Bình,
Lê Văn Thịnh; vietnamlawmagazine "Diplomatic struggle for land restoration… under Ly dynasty": chiếu vua Tống tháng 10 âm lịch 1084). Phim chỉ nói chung, chưa nêu tên người.
"""
import json, sys

EP = 44
JOB = 'tmdv-t44'
TITLE = 'Hai người, một tương lai'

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

PH = lambda **kw: dict(id='quan', name='PHONG', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và đêm nay, trên con đê sông lớn, tôi sẽ gặp người duy nhất ở thế kỷ này hiểu tôi đang nói gì.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='3d:de_song_dem', label='ĐÊ SÔNG LỚN – ĐÊM NƯỚC LÊN'), 'cang'),
    ("Tập trước, trong cái ba lô năm 2026 của tôi, cuốn sách lịch sử đã biến mất, chỉ còn một mảnh giấy hẹn gặp trên đê.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:kho_go', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – LÊN ĐÊ
    ("Mùa này nước sông lên cao, đỏ đặc phù sa, cuồn cuộn ngay dưới chân đê.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Dân ven đê đã chất sẵn bao đất, cắm thêm cọc tre, đêm nào cũng có người thay nhau canh mực nước.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Thư dặn đi một mình, tôi đi một mình, chỉ là cách đó năm chục bước, sau một đống bao đất, có hai cái bóng đi theo.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Một cái bóng nhỏ, nhẹ như mèo, và một cái bóng rất to, cứ mười bước lại vấp một lần.",
     sh(NA(x=380, pose='di', expr='gian'), HO(x=740, pose='di', expr='so', flip=True), bg='3d:de_song_dem'), 'ket'),
    ("Ông Hổ thì thầm rất to: ta đi một mình đây, ngươi đừng quay lại.",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Ngọc Anh kéo ông ngồi xuống, ông ngồi đè lên đúng một bao đất bị thủng, cát chảy ra rào rào.",
     sh(NA(x=380, pose='ngoi', expr='gian'), HO(x=740, pose='ngoi', expr='so', flip=True), bg='3d:de_song_dem'), 'ket'),
    ("Ở giữa đoạn đê, cạnh mấy cây cọc tre, một người đội nón rộng vành đang ngồi quay một cái tay quay bằng sắt.",
     sh(PH(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Người ấy không ngẩng lên, chỉ nói: anh đến trễ bốn phút, thói quen ở năm 2026 vẫn chưa bỏ được nhỉ.",
     sh(PH(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Bốn phút, người thời này không đo thời gian bằng phút, họ đo bằng canh, bằng khắc, bằng lúc gà gáy.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Rồi người ấy bỏ nón ra.",
     sh(PH(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    # CẢNH 2 – PHONG
    ("Tôi đã tưởng tượng gương mặt này cả trăm lần, mỗi lần một khác.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Một người đàn ông chừng ba mươi tuổi, tóc buộc gọn như mọi người đàn ông ở kinh thành, nhưng đứng thẳng như cột cờ.",
     sh(PH(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem', card=ban('PHONG', 50)), 'cang'),
    ("Anh tên Phong, kỹ sư điện, năm 2026 đi khảo sát đê sông Hồng mùa lũ, trượt chân, và tỉnh dậy vào năm 1073.",
     sh(PH(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Đê ấy, anh bảo, chính là đoạn đê chúng tôi đang đứng, chỉ khác nhau gần một nghìn năm.",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Năm 1073, tức là trước tôi hai năm.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem', card=pap('PHONG: NĂM 1073', 'KHẢI: NĂM 1075', fs=40)), 'cang'),
    ("Ba tháng đầu, anh ngủ dưới gầm thuyền, ăn cơm thừa ở bến, bị đuổi khỏi chợ vì nói những thứ không ai hiểu.",
     sh(PH(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:de_song_dem'), 'buon'),
    ("Có lần anh sốt ba ngày, không ai cho vào nhà, vì người ta sợ cái người nói tiếng lạ mang bệnh lạ.",
     sh(PH(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:de_song_dem'), 'buon'),
    ("Tôi nhớ những ngày đầu của mình, nếu không có ông Hổ và một bát cơm nguội, có lẽ tôi cũng đã như thế.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song_dem'), 'buon'),
    ("Rồi anh học cách im lặng, học cách mặc cả, và bắt đầu buôn bán bằng những thứ người thời này chưa biết làm.",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Xà phòng, giấy trắng, cách ủ mắm không hỏng, cách tính lãi cho những chuyến thuyền.",
     sh(PH(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem', card=pap('XÀ PHÒNG', 'GIẤY TRẮNG', 'TÍNH LÃI THUYỀN', fs=38)), 'lang'),
    ("Thuyền của anh chở hàng cho các phủ quan dưới bến Đông, và vị quan bến Đông là người đầu tiên trả giá cao cho những gì anh biết.",
     sh(PH(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Chính anh đã kể với ông ta rằng có một người như anh vừa xuất hiện ở sông Cầu, và người ấy là tôi.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Tôi hỏi: anh có biết ông ta dùng tin ấy để làm gì không?",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Phong nhún vai: tôi bán tin, còn ai mua để làm gì thì là việc của họ.",
     sh(PH(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    # CẢNH 3 – MÁY PHÁT + HỔ
    ("Ngọc Anh không nói gì, nhưng tôi thấy tay cô nắm chặt lại.",
     sh(NA(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Anh chỉ vào cái máy đặt trên bao đất: một trục sắt, hai thanh nam châm, một cuộn dây đồng quấn lại lần thứ ba.",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem', card=ban('MÁY PHÁT QUAY TAY – LẦN THỨ 3', 34)), 'lang'),
    ("Hai lần trước hỏng vì dây chạm nhau, lần này anh tẩm sáp ong vào từng vòng dây để chúng cách nhau.",
     sh(PH(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem', card=pap('LẦN 1, 2: DÂY CHẠM NHAU', 'LẦN 3: TẨM SÁP ONG', '→ CÁCH ĐIỆN', fs=34)), 'lang'),
    ("Đầu dây nối vào một bóng đèn nhỏ xíu, thứ anh mang theo từ năm 2026 trong túi áo.",
     sh(PH(x=540, pose='cam', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Anh quay chậm, bóng đèn không sáng, anh quay nhanh hơn, nó lóe lên một chấm trắng, rồi tắt.",
     sh(PH(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Anh bảo anh quay một mình mỗi đêm, quay đến mỏi rã tay, mà vẫn chưa đủ để chiếc điện thoại của anh sáng lên được một lần.",
     sh(PH(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='3d:de_song_dem'), 'buon'),
    ("Quay càng nhanh, nam châm cắt qua cuộn dây càng nhiều lần, điện sinh ra càng mạnh, nhưng tay người thì có giới hạn.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Đúng lúc ấy, cái bóng to sau đống bao đất không nhịn được nữa.",
     sh(HO(x=540, pose='dung', expr='ngac', focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Ông Hổ nhảy ra, giành lấy tay quay: để ta, tay ta gánh lương ba mươi năm.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Ông quay như xay lúa, bóng đèn sáng rực một chấm, sáng đều, không tắt.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:de_song_dem', card=ban('ĐÈN SÁNG ĐỀU', 44)), 'ket'),
    ("Ông Hổ trố mắt nhìn chấm sáng, rồi hét: ta bắt được một con đom đóm ma, nó sống nhờ ta quay!",
     sh(HO(x=540, pose='dung', expr='ngac', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Ông còn dặn mọi người khẽ thôi, kẻo nó sợ bay mất.",
     sh(HO(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Phong, lần đầu tiên từ lúc gặp, bật cười thành tiếng.",
     sh(PH(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Ngọc Anh cũng bước ra, chẳng còn lý do gì để nấp nữa.",
     sh(NA(x=380, pose='di', expr='gian'), PH(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:de_song_dem'), 'lang'),
    # CẢNH 4 – TRANH LUẬN
    ("Tôi hỏi Phong về cuốn sách.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Anh không chối: anh đã đọc nó hai lần, và chép lại những trang anh cần.",
     sh(PH(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Năm 1084, triều đình sẽ cử người sang đàm phán với nhà Tống, và một phần đất biên giới sẽ được trả lại.",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem', card=ban('1084: ĐÀM PHÁN – ĐÒI LẠI ĐẤT BIÊN GIỚI', 32)), 'cang'),
    ("Anh định mua trước hàng hóa, thuyền bè, đất đai ở những vùng ấy, khi còn rẻ, vì anh biết chắc chúng sẽ đắt lên.",
     sh(PH(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Người khác gọi đó là may mắn, còn anh thì đã đọc trước đáp án.",
     sh(PH(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Tôi nói: anh đang dùng tương lai để trục lợi.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Phong đáp: tôi đâu có đổi sử, tôi chỉ đặt cược đúng theo sử, sử vẫn y nguyên, chỉ có túi tôi là nặng thêm.",
     sh(PH(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Anh còn bảo: nếu không phải tôi thì cũng sẽ có người khác giàu lên ở vùng ấy, sao không phải là người biết cách làm ăn?",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Tôi bảo: một người mua hết thuyền bè ở một vùng biên, chỉ riêng điều đó thôi cũng đủ làm mọi chuyện khác đi.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Giá cả thay đổi, người dân thay đổi, có khi cả những người ngồi bàn đàm phán cũng nghe được tin và thay đổi.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem', card=pap('MỘT NGƯỜI MUA HẾT', '→ GIÁ ĐỔI', '→ NGƯỜI ĐỔI', '→ SỬ CÓ THỂ ĐỔI', fs=34)), 'cang'),
    ("Phong nhìn tôi rất lâu, rồi hỏi lại một câu làm tôi không trả lời được ngay.",
     sh(PH(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Thế cái ống nhòm của anh, cái bảng đếm bếp, cái sổ đo sông, anh tưởng chúng không làm gì thay đổi sao?",
     sh(PH(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Tôi đứng im.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song_dem'), 'buon'),
    ("Anh ấy nói đúng một nửa, tôi cũng đã mang những thứ của năm 2026 vào thế kỷ này.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song_dem'), 'buon'),
    ("Chỉ khác ở nửa còn lại: tôi mang chúng vào để giúp những người đang giữ nước, chưa bao giờ để biết trước ai thắng mà đặt cược.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Ngọc Anh nói thêm một câu, nhỏ nhưng rõ: người giữ đê không bao giờ hỏi sách xem năm nay lũ có to không, họ cứ đắp.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Phong im một lúc lâu, rồi nói anh sẽ nghĩ, nhưng không hứa gì cả.",
     sh(PH(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Theo bạn, ai đúng hơn trong cuộc tranh luận này?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem', card=dict(type='choice', a='KHẢI', b='PHONG')), 'lang'),
    ("Tôi xin Phong trả lại cuốn sách, anh lắc đầu, và tôi biết, đêm nay tôi không lấy lại được nó.",
     sh(K(x=380, pose='dung', expr='buon', talk=True), PH(x=740, pose='dung', expr='gian', flip=True), bg='3d:de_song_dem'), 'buon'),
    # CẢNH 5 – SẠC
    ("Ông Hổ đề nghị lục túi anh ta, Ngọc Anh giữ tay ông lại: lấy bằng sức thì ta cũng thành người như vị quan bến Đông.",
     sh(NA(x=380, pose='cam', expr='gian', talk=True), HO(x=740, pose='dung', expr='gian', flip=True), bg='3d:de_song_dem'), 'lang'),
    ("Trước khi đi, Phong đưa tay ra: đưa tôi cái điện thoại.",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Anh nối nó vào máy phát bằng một sợi dây sạc cũ, thứ thứ hai trên đời này đến từ năm 2026 mà tôi được thấy lại.",
     sh(PH(x=540, pose='ngoi', prop='dt', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Ông Hổ quay, quay mãi, mồ hôi nhễ nhại, miệng vẫn cổ vũ con đom đóm ma đừng bỏ cuộc.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Sau gần một canh giờ, góc màn hình hiện lên: năm phần trăm.",
     sh(K(x=540, pose='cam', prop='dt', expr='ngac', focus=True), bg='3d:de_song_dem', card=ban('PIN: 5%', 48)), 'cang'),
    ("Một canh giờ cho năm phần trăm, tay người thì chỉ được đến thế.",
     sh(K(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Ông Hổ thì nằm vật ra đê, giơ hai cánh tay lên trời, tuyên bố từ nay con đom đóm ma phải gọi ông bằng cha.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Phong đội nón lên, bảo đó là quà gặp mặt, không phải quà mua chuộc.",
     sh(PH(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'lang'),
    # CẢNH 6 – TIN NHẮN
    ("Rồi chiếc điện thoại rung lên trong tay tôi, một tiếng rung mà đã hai năm tôi không nghe thấy.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Một tin nhắn, từ một số không lưu tên.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:de_song_dem', card=ban('1 TIN NHẮN – SỐ LẠ', 42)), 'cang'),
    ("Hai người đã gặp nhau, tốt.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:de_song_dem', card=ban('“HAI NGƯỜI ĐÃ GẶP NHAU. TỐT.”', 36)), 'cang'),
    ("Tôi quay sang Phong, mặt anh trắng bệch dưới ánh sao.",
     sh(K(x=380, pose='dung', expr='so'), PH(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Anh nói, giọng không còn chút gì của người buôn bán: cái đó không phải tôi gửi, điện thoại của tôi đang tắt.",
     sh(PH(x=540, pose='cam', prop='dt', expr='so', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Hai chúng tôi nhìn nhau, và cùng hiểu ra một điều đáng sợ hơn mọi cuộc tranh luận.",
     sh(K(x=380, pose='dung', expr='so'), PH(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Ở thế kỷ mười một này, không chỉ có hai người.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem', card=ban('KHÔNG CHỈ CÓ HAI NGƯỜI', 40)), 'cang'),
    ("Theo bạn, ai đã gửi tin nhắn ấy, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'ket'),
]

PARA_STARTS = ('Mùa này nước sông lên cao', 'Một người đàn ông chừng ba mươi', 'Anh chỉ vào cái máy đặt', 'Tôi hỏi Phong về cuốn sách', 'Trước khi đi, Phong đưa tay', 'Rồi chiếc điện thoại rung lên')
CHOICE_STARTS = ('Theo bạn, ai đúng hơn',)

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
        end_next='TẬP 45: CUỘC THI TRƯỚC TRIỀU', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
