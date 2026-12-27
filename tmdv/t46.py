#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 46: Giếng lọc ngược (HỒI 2, tmdv/DAN_Y_HOI_2.md "Cuộc thi trước triều" phần 2, chủ duyệt 24/12).

Kiến thức qua hành động (kỹ thuật hộ đê dân gian/hiện đại): xử lý mạch sủi bằng QUÂY GIẾNG bao đất (nước dâng đè ngược, giảm phun) + TẦNG LỌC NGƯỢC
(sát mạch là cát mịn, trên là sỏi, trên cùng đá to – cho nước ra, giữ cát lại); tháo bớt tường vôi để giảm tải thân đê yếu.
THẤT BẠI: Khải xếp lớp lọc NGƯỢC (đá to dưới) → cát vẫn trôi, phải làm lại nửa buổi. Phong nhận sai, tháo tường mình, hai đội làm chung.
Hài: Hổ chấm "điểm âm" vì đào đê ra; luật "ai ướt hơn thắng" – tự chấm mình (trượt xuống giếng); "Bẩm Thái úy, con đê thắng."
Không có sự kiện lịch sử mới; làng, cụ trùm, cuộc thi là HƯ CẤU. Đàm phán 1084 chỉ được nhắc (đã kiểm 2 nguồn ở t44).
"""
import json, sys

EP = 46
JOB = 'tmdv-t46'
TITLE = 'Giếng lọc ngược'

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
CU = lambda **kw: dict(id='ongdo', name='CỤ TRÙM LÀNG', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và sáng nay, con đê của một làng nhỏ chỉ còn đúng một ngày, còn tôi thì vừa thua một buổi.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song', label='NGÀY THỨ BA – NGÀY CUỐI'), 'cang'),
    ("Tập trước, tôi chặn nhầm chỗ, bức tường vôi của Phong nứt toác, còn mạch sủi dưới chân đê thì cứ to dần.",
     sh(K(x=330, pose='dung', expr='buon'), PH(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song_dem', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – NGHĨ LẠI
    ("Cả đêm tôi không ngủ, chỉ nghĩ đến câu của cụ trùm: các cụ không bịt mạch sủi, các cụ quây nó lại.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Bên kia đê, tiếng búa của đội Phong vẫn gõ suốt đêm, họ đang trát lại vết nứt trên bức tường vôi.",
     sh(PH(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Trát lại vết nứt cũng như dán băng lên một cái chân gãy xương, nhìn thì lành, mà bên trong vẫn gãy.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Bịt thì nước tìm đường khác, vậy thì đừng bắt nước dừng lại, chỉ cần bắt cát dừng lại.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:de_song_dem', card=pap('KHÔNG BỊT NƯỚC', 'CHỈ GIỮ CÁT LẠI', fs=40)), 'lang'),
    ("Nước chảy ra mà không mang cát theo, thì thân đê không rỗng thêm.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Nghe thì đơn giản, nhưng tôi đã mất cả một buổi sáng và hai chục người mới hiểu ra điều ấy.",
     sh(K(x=540, pose='ngoi_giay', expr='buon', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Tôi chợt nhớ cái bình lọc nước tôi làm cho quân y năm nào: cát, sỏi, than, nước đi qua được, còn bùn đất thì nằm lại.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song_dem'), 'lang'),
    ("Chỉ khác là ở đây, nước không chảy từ trên xuống, mà phun từ dưới đất lên.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem', card=ban('LỌC NGƯỢC: NƯỚC ĐI TỪ DƯỚI LÊN', 34)), 'lang'),
    ("Sáng ra, tôi kể với cụ trùm, cụ đập tay vào đùi: đúng rồi, các cụ đổ cát, rồi sỏi, rồi đá, rồi rơm lên trên.",
     sh(CU(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:de_song'), 'lang'),
    ("Những người giữ đê nghìn năm trước đã biết điều ấy bằng tay, còn tôi chỉ biết nó bằng sách.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song'), 'lang'),
    # CẢNH 2 – LÀM + THẤT BẠI
    ("Cụ còn nhớ thêm một điều: các cụ không dùng đất sét để lấp, vì đất sét gặp nước phun sẽ trôi tuột như bùn.",
     sh(CU(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Ông Hổ nghe đến chữ rơm thì hăng hái nhận ngay việc đi gom rơm, vì đó là việc duy nhất trong cuộc thi ông hiểu rõ.",
     sh(HO(x=540, pose='di', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Hai chục dân phu chia làm hai tốp: một tốp sàng cát, sỏi, đá theo cỡ, một tốp xếp bao đất quây quanh mạch sủi thành một cái giếng tròn.",
     sh(LINH(300, pose='cam'), K(x=560, pose='chi', expr='gian'), LINH(820, pose='cam', flip=True), bg='3d:de_song'), 'lang'),
    ("Quây giếng cao lên, nước trong giếng dâng theo, càng dâng thì càng đè ngược lại, nước dưới đất phun lên càng yếu.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:de_song', card=pap('QUÂY GIẾNG BAO ĐẤT', 'NƯỚC TRONG GIẾNG DÂNG', '→ ĐÈ NGƯỢC, PHUN YẾU', fs=34)), 'lang'),
    ("Nhưng không được quây quá cao, quây cao quá thì nước dồn sang chỗ khác mà phá, cái gì cũng phải vừa đủ.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Rồi tôi cho đổ lớp đầu tiên vào giếng, đá to dưới cùng cho chắc, sỏi ở giữa, cát mịn lên trên.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Nửa canh giờ sau, nước trong giếng vẫn đục ngầu, cát vẫn trôi lên, lọt qua kẽ đá như không có gì cản.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='3d:de_song', card=ban('NƯỚC VẪN ĐỤC – CÁT VẪN TRÔI', 38)), 'buon'),
    ("Dân phu nhìn nhau, có người bắt đầu thì thầm rằng ông thầy này chỉ giỏi nói.",
     sh(LINH(300, pose='dung'), LINH(560, pose='dung'), LINH(820, pose='dung', flip=True), bg='3d:de_song'), 'buon'),
    ("Tôi xếp ngược.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song'), 'buon'),
    ("Nước đi từ dưới lên, thì lớp nằm sát mạch phải là lớp mịn nhất, để giữ cát chân đê lại, rồi mới đến sỏi nhỏ, sỏi to, đá to đè lên trên cùng.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:de_song', card=pap('TRÊN: ĐÁ TO', 'GIỮA: SỎI', 'DƯỚI SÁT MẠCH: CÁT MỊN', fs=36)), 'lang'),
    ("Mịn dưới, thô trên, như cái sàng úp ngược, hạt nhỏ không lọt lên được vì có hạt to hơn chặn ngay phía trên.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Lại xúc ra, làm lại, mất thêm nửa buổi, và hai chục người không ai kêu một tiếng.",
     sh(LINH(300, pose='cam'), LINH(560, pose='cam'), LINH(820, pose='cam', flip=True), bg='3d:de_song'), 'lang'),
    ("Lần này, chỉ một lúc sau, nước trong giếng bắt đầu lắng, những hạt cát sủi lên rồi nằm im dưới lớp cát mịn.",
     sh(K(x=540, pose='cui', expr='cuoi', focus=True), bg='3d:de_song'), 'lang'),
    ("Tôi đánh dấu lên cọc ở giữa giếng, để xem đến chiều nước trong giếng có giữ được mức ấy không.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Ông Hổ đi chấm điểm, thấy chúng tôi xúc đất ra thay vì đổ vào, ghi luôn cho tôi một điểm âm.",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Ông bảo trọng tài chưa thấy ai đi giữ đê mà lại đào đê ra bao giờ.",
     sh(HO(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:de_song'), 'ket'),
    # CẢNH 3 – PHONG
    ("Đến trưa, Ngọc Anh mang sổ đến, chỉ vào cái que thứ hai mươi ba.",
     sh(NA(x=540, pose='cam', prop='so', expr='gian', focus=True), bg='3d:de_song'), 'cang'),
    ("Que ấy nằm ngay dưới đoạn đê của Phong, sáng hôm qua chỉ ướt, sáng nay đã sủi cát.",
     sh(NA(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song', card=ban('QUE SỐ 23: ĐÃ SỦI CÁT', 40)), 'cang'),
    ("Cô đã không ngủ, đi lại cả ba mươi mốt cái que trong đêm, để xem chỗ nào thay đổi.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Mạch sủi thứ hai, ngay dưới bức tường vôi đang nứt.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song'), 'cang'),
    ("Tôi đi sang chỗ Phong, anh đang đứng nhìn vết nứt, mặt xám như vữa.",
     sh(K(x=380, pose='di', expr='gian'), PH(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song'), 'cang'),
    ("Đội anh đã trát vết nứt ba lần, lần nào cũng nứt lại, mỗi lần dài thêm một gang tay.",
     sh(PH(x=540, pose='cui', expr='so', focus=True), bg='3d:de_song'), 'buon'),
    ("Tôi không nói anh sai, tôi chỉ đưa anh tờ giấy có ghi chỗ cái que số hai mươi ba.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Phong nhìn tờ giấy rất lâu, rồi nói một câu mà có lẽ anh đã không nói từ năm 1073: tôi sai rồi.",
     sh(PH(x=540, pose='cam', prop='giay', expr='buon', talk=True, focus=True), bg='3d:de_song'), 'buon'),
    ("Rồi anh làm việc đúng nhất của một kỹ sư: anh cho tháo bớt bức tường của chính mình.",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Dân phu bên anh ngạc nhiên, mới hôm qua họ còn tự hào về nó, nhưng anh chỉ nói: đê giữ được thì tường xây lại lúc nào chẳng được.",
     sh(PH(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Bớt nặng trên đầu, cái thân đê đang yếu đỡ phải gánh, còn gạch vôi thì đem xuống chân đê làm cái giếng thứ hai.",
     sh(PH(x=540, pose='cam', expr='gian', focus=True), bg='3d:de_song', card=pap('THÁO BỚT TƯỜNG: ĐỠ NẶNG', 'GẠCH → QUÂY GIẾNG 2', fs=36)), 'lang'),
    ("Bốn chục dân phu của hai bên, lần đầu tiên, làm chung một việc.",
     sh(LINH(260, pose='cam'), K(x=460, pose='chi', expr='gian'), PH(x=660, pose='chi', expr='gian'), LINH(860, pose='cam', flip=True), bg='3d:de_song'), 'lang'),
    # CẢNH 4 – HỔ
    ("Phong biết tính toán sức nặng, tôi biết đo và đánh dấu, cụ trùm biết cách các cụ làm, còn dân làng thì biết từng tấc đất của con đê này.",
     sh(K(x=330, pose='chi', expr='cuoi'), PH(x=560, pose='chi', expr='gian'), CU(x=800, pose='dung', expr='cuoi', flip=True), bg='3d:de_song'), 'lang'),
    ("Ông Hổ thấy hai đội nhập làm một thì cuống lên, chạy đi chạy lại, không biết chấm điểm cho ai.",
     sh(HO(x=540, pose='di', expr='so', focus=True), bg='3d:de_song'), 'ket'),
    ("Cuối cùng ông nghĩ ra một luật mới: ai ướt hơn thì người ấy làm nhiều hơn, người ấy thắng.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Ông đi một vòng, sờ áo từng người, rồi tuyên bố người ướt nhất là ông, vì ông vừa trượt chân xuống cái giếng của Phong.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Phong nhìn ông Hổ, rồi nói với tôi: ở năm 2026, tôi chưa gặp ai chấm điểm công bằng như ông ấy.",
     sh(PH(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:de_song'), 'ket'),
    ("Ngọc Anh ghi vào sổ: trọng tài tự chấm mình thắng, cả hai đội không ai phản đối, vì không ai còn sức mà cãi.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='3d:de_song'), 'ket'),
    ("Theo bạn, trong cuộc thi này ai xứng đáng thắng nhất?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song', card=dict(type='choice', a='KHẢI VÀ PHONG', b='DÂN LÀNG')), 'lang'),
    # CẢNH 5 – ĐÊM CUỐI
    ("Đêm thứ ba, nước sông lên đến vạch cao nhất, cao hơn đêm trước hai đốt tay.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg='3d:de_song_dem', label='ĐÊM THỨ BA'), 'cang'),
    ("Không ai trong làng ngủ, đuốc cắm dọc đê như một con rồng lửa.",
     sh(CU(x=380, pose='dung', expr='so'), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Đàn bà trong làng nấu cháo mang ra tận chân đê, ông Hổ ăn ba bát, bảo là để có sức chấm điểm lần cuối.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Cứ nửa canh giờ, người canh giếng lại chạy về báo.",
     sh(LINH(540, pose='di'), bg='3d:de_song_dem'), 'cang'),
    ("Canh hai, giếng thứ nhất: nước vẫn chảy, nhưng đã bớt đục.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song_dem', card=dict(type='table', cols=['GIỜ', 'GIẾNG 1', 'GIẾNG 2'], rows=[['CANH HAI', 'BỚT ĐỤC', 'ĐỤC'], ['CANH BA', 'TRONG', 'BỚT ĐỤC'], ['CANH TƯ', 'TRONG', 'TRONG']], hl=0)), 'cang'),
    ("Canh ba, giếng thứ nhất trong veo, giếng của Phong bớt đục.",
     sh(PH(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Canh tư, cả hai giếng đều chảy ra thứ nước trong như nước giếng làng, không còn một hạt cát.",
     sh(K(x=330, pose='cui', expr='cuoi'), PH(x=740, pose='cui', expr='cuoi', flip=True), bg='3d:de_song_dem', card=ban('NƯỚC TRONG – KHÔNG CÒN CÁT', 38)), 'ket'),
    ("Phong ngồi xuống bên cạnh tôi, hai người cùng nhìn dòng nước trong, không ai nói gì một lúc lâu.",
     sh(K(x=330, pose='ngoi', expr='cuoi'), PH(x=740, pose='ngoi', expr='cuoi', flip=True), bg='3d:de_song_dem'), 'lang'),
    ("Rồi anh bảo: ở năm 2026, tôi đã thiết kế cả trạm bơm, vậy mà ở đây tôi suýt làm vỡ một con đê làng.",
     sh(PH(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='3d:de_song_dem'), 'buon'),
    ("Nước vẫn chảy, nhưng đê không còn mất cát, thân đê không rỗng thêm.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Rạng sáng, cái cọc khắc vạch cho thấy nước bắt đầu rút, một vạch, rồi hai vạch.",
     sh(K(x=540, pose='cam', expr='cuoi', focus=True), bg='3d:de_song', label='RẠNG SÁNG'), 'ket'),
    ("Cụ trùm làng ngồi bệt xuống bờ đê, khóc như đứa trẻ.",
     sh(CU(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:de_song'), 'buon'),
    # CẢNH 6 – KẾT QUẢ + TIN NHẮN
    ("Cụ bảo, đê làng này đắp từ đời ông cụ, giữ được qua năm nay là nhờ có cả người của nghìn năm sau.",
     sh(CU(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Cụ không biết rằng câu ấy, cụ nói đúng theo nghĩa đen.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song'), 'lang'),
    ("Thái úy đến khi mặt trời vừa lên, đi dọc đê, nhìn hai cái giếng, nhìn bức tường vôi đã tháo một nửa.",
     sh(LTK(x=540, pose='di', expr='gian', focus=True), bg='3d:de_song'), 'cang'),
    ("Ông hỏi trọng tài: ai thắng?",
     sh(LTK(x=380, pose='dung', expr='gian', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song'), 'cang'),
    ("Ông Hổ, áo vẫn còn ướt, gãi đầu rất lâu, rồi nói một câu khiến cả bờ đê im lặng.",
     sh(HO(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song'), 'cang'),
    ("Bẩm Thái úy, con đê thắng.",
     sh(HO(x=540, pose='chao', expr='cuoi', talk=True, focus=True), bg='3d:de_song', card=ban('“CON ĐÊ THẮNG.”', 46)), 'ket'),
    ("Thái úy mỉm cười, lần đầu tiên tôi thấy ông cười rõ như thế, rồi quay đi, không nói thêm.",
     sh(LTK(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song'), 'ket'),
    ("Phong đứng cạnh tôi, rút chiếc điện thoại của anh ra, chiếc máy anh vừa sạc được nhờ cái máy phát quay tay.",
     sh(PH(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:de_song'), 'cang'),
    ("Màn hình sáng lên, và anh quay nó về phía tôi, tay hơi run.",
     sh(PH(x=380, pose='cam', prop='dt', expr='so'), K(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song'), 'cang'),
    ("Một tin nhắn mới, cùng số lạ hôm trước.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song', card=ban('TIN NHẮN – CÙNG SỐ LẠ', 40)), 'cang'),
    ("Đẹp lắm, hẹn gặp hai người ở bàn đàm phán năm 1084.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song', card=ban('“HẸN GẶP Ở BÀN ĐÀM PHÁN NĂM 1084.”', 32)), 'cang'),
    ("Người thứ ba không chỉ biết chúng tôi là ai, người ấy còn biết chúng tôi vừa làm gì, ngay sáng nay, trên con đê này.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song'), 'cang'),
    ("Theo bạn, người thứ ba đang đứng ở đâu khi gửi tin nhắn ấy, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song'), 'ket'),
]

PARA_STARTS = ('Cả đêm tôi không ngủ', 'Hai chục dân phu chia làm', 'Đến trưa, Ngọc Anh mang sổ', 'Ông Hổ thấy hai đội nhập', 'Đêm thứ ba, nước sông lên', 'Thái úy đến khi mặt trời')
CHOICE_STARTS = ('Theo bạn, trong cuộc thi này',)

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
        end_next='TẬP 47: LỜI CỦA NGỌC ANH', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
