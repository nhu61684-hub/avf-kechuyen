#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 45: Cuộc thi trước triều (HỒI 2, tmdv/DAN_Y_HOI_2.md, chủ duyệt 24/12).

LTK giao cho Khải và Phong mỗi người 20 dân phu, 3 ngày cứu đoạn đê một làng ven sông (HƯ CẤU, không tên làng) đang rỉ nước; Hổ trọng tài hiểu luật là "ai đắp nhiều đất".
Kiến thức qua hành động: cọc khắc vạch đo mực nước; dò dọc chân đê phía đồng tìm chỗ ướt; MẠCH SỦI (nước chui dưới đê mang cát ra → đê rỗng → sụt).
THẤT BẠI: Khải chặn bao đất ở mái phía sông – mạch sủi không giảm; Phong xây tường vôi trên mặt đê – nứt, mặt đê lún (tường nặng đè thân đê rỗng).
Không có sự kiện lịch sử mới; "thi trước triều" là hư cấu, LTK chỉ giao việc và chờ kết quả. Vữa vôi + mật mía xây thành: chỉ nhắc chung, không công thức.
"""
import json, sys

EP = 45
JOB = 'tmdv-t45'
TITLE = 'Cuộc thi trước triều'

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
    ("Tôi từ năm 2026 rơi về năm 1075, và lần này, tôi phải thi với chính một người cũng đến từ năm 2026, trước mặt Thái úy.",
     sh(K(x=330, pose='dung', expr='gian'), PH(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:dien', label='PHỦ THÁI ÚY'), 'cang'),
    ("Tập trước, trên đê sông lớn, người thứ hai xuyên không là Phong lộ mặt, và một tin nhắn từ số lạ báo rằng ở thế kỷ này không chỉ có hai người.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:de_song_dem', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – ĐỀ THI
    ("Ba ngày sau đêm ấy, Phong làm một việc tôi không ngờ: anh xin vào phủ Thái úy, tự giới thiệu là thương nhân biết cách giữ đê.",
     sh(PH(x=380, pose='chao', expr='cuoi', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True), bg='3d:dien'), 'cang'),
    ("Anh nói, giọng rất tự tin, rằng anh có cách làm đê vững hơn mọi cách người thời này từng biết.",
     sh(PH(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Thái úy nghe xong, cho gọi cả tôi đến.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Tôi đứng cạnh Phong trước sân phủ, hai người cùng một thời, mà như hai người lạ.",
     sh(K(x=330, pose='dung', expr='gian'), PH(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:dien'), 'cang'),
    ("Anh khẽ nói, đủ để chỉ tôi nghe: lần này để xem ai đúng, anh hay tôi.",
     sh(PH(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Ông không hỏi ai giỏi hơn, ông chỉ chỉ ra cửa, về phía một làng ven sông mà đêm qua có người chạy về báo tin.",
     sh(LTK(x=540, pose='chi', expr='gian', focus=True), bg='3d:dien'), 'cang'),
    ("Đoạn đê làng ấy đang rỉ nước, chân đê phía đồng đã ướt sũng, mà nước sông vẫn đang lên.",
     sh(LTK(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:dien', card=ban('ĐÊ RỈ NƯỚC – NƯỚC VẪN LÊN', 38)), 'cang'),
    ("Mỗi người hai chục dân phu, ba ngày, đoạn đê nào giữ được thì người ấy nói đúng.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien', card=pap('MỖI NGƯỜI: 20 DÂN PHU', 'THỜI GIAN: 3 NGÀY', 'ĐÊ GIỮ ĐƯỢC = THẮNG', fs=36)), 'cang'),
    ("Và ông giao cho ông Hổ một việc khiến cả phủ phải quay lại nhìn: làm trọng tài.",
     sh(LTK(x=380, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='ngac', flip=True), bg='3d:dien'), 'ket'),
    ("Ông Hổ ưỡn ngực, hỏi luật là gì.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:dien'), 'ket'),
    ("Thái úy bảo: ai giữ được đê thì thắng, Hổ gật gù, rồi tự hiểu theo cách của mình: ai đắp được nhiều đất hơn thì thắng.",
     sh(HO(x=540, pose='dung', expr='gian', focus=True), bg='3d:dien'), 'ket'),
    # CẢNH 2 – ĐÊ LÀNG
    ("Ông còn xin Thái úy cho mượn một cây gậy cho ra dáng trọng tài, và một cái nón to hơn nón của Phong.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:dien'), 'ket'),
    ("Làng nằm sát chân đê, mái tranh thấp, ruộng lúa vừa cấy, nếu đê vỡ thì tất cả chỉ còn là một mặt nước đỏ.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song', label='ĐÊ LÀNG VEN SÔNG'), 'buon'),
    ("Cụ trùm làng dẫn chúng tôi đi dọc chân đê, chỗ nào cũng thấy đất ướt, cỏ rạp xuống như vừa có người giẫm.",
     sh(CU(x=380, pose='di', expr='buon', talk=True), K(x=740, pose='di', expr='gian', flip=True), bg='3d:de_song'), 'lang'),
    ("Cụ bảo: đê này đắp từ đời ông cụ, chưa vỡ lần nào, nhưng năm nay nó khóc.",
     sh(CU(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:de_song'), 'buon'),
    ("Đàn ông trong làng đã thay nhau canh đê ba đêm, đàn bà và trẻ con chuyển thóc lên gác, sẵn sàng bỏ nhà mà chạy.",
     sh(CU(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song'), 'buon'),
    ("Tôi nhìn những gương mặt ấy, và hiểu cuộc thi này không phải chuyện thắng thua giữa tôi với Phong.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song'), 'buon'),
    ("Phong nhìn qua một lượt, rồi tuyên bố ngay: đê thấp và yếu, phải xây thêm một bức tường cứng trên mặt đê.",
     sh(PH(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'cang'),
    ("Anh cho người nung vôi, trộn với cát và mật mía, thứ vữa mà người xưa vẫn dùng xây thành, chỉ là anh trộn theo tỉ lệ anh nhớ từ năm 2026.",
     sh(PH(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:de_song', card=ban('TƯỜNG VÔI TRÊN MẶT ĐÊ', 40)), 'lang'),
    ("Chỉ nửa ngày, đoạn đê của Phong đã có một hàng gạch vôi trắng, thẳng tắp, nhìn rất oai.",
     sh(PH(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song'), 'lang'),
    ("Dân phu bên ấy ai cũng phấn khởi, vì đây là lần đầu họ thấy một con đê có tường.",
     sh(LINH(300, pose='dung'), PH(x=560, pose='dung', expr='cuoi'), LINH(820, pose='dung', flip=True), bg='3d:de_song'), 'lang'),
    # CẢNH 3 – KHẢI ĐO
    ("Phong đi qua chỗ tôi, nhìn hai bàn tay còn sạch đất của tôi, cười: anh định giữ đê bằng sổ sách à?",
     sh(PH(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:de_song'), 'lang'),
    ("Còn tôi, nửa ngày đầu, chưa đắp một nắm đất nào.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Tôi cắm một cây cọc tre ở mép nước, khắc vạch đều nhau, cứ mỗi canh giờ lại ghi nước lên đến vạch nào.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song', card=pap('CỌC KHẮC VẠCH', 'MỖI CANH GIỜ', 'GHI MỰC NƯỚC', fs=36)), 'lang'),
    ("Không đo thì không biết nước lên nhanh hay chậm, mà không biết thì không biết mình còn bao nhiêu thời gian.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Rồi tôi đi dọc chân đê phía đồng, cắm một cái que nhỏ ở mỗi chỗ đất ướt.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Ngọc Anh đi sau, ghi lại từng chỗ: cách gốc đa bao nhiêu bước, ướt hay có nước chảy.",
     sh(NA(x=540, pose='di', prop='so', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Ông Hổ đi theo được mười chỗ thì kêu mỏi chân, hỏi tôi đi tìm đất ướt làm gì, cả làng này chỗ nào chẳng ướt.",
     sh(HO(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Tôi bảo: ướt thì nhiều, nhưng chỉ có một hai chỗ là nước đang chảy, tìm được chỗ ấy là tìm được vết thương của con đê.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Đến chỗ thứ mười bảy, tôi thấy một vũng nước nhỏ, giữa vũng có những bọt cát sủi lên, đều đều như nồi cháo đang sôi.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='3d:de_song', card=ban('MẠCH SỦI – CÁT SỦI LÊN', 40)), 'cang'),
    ("Cụ trùm làng đứng sau tôi, khẽ nói: mạch sủi, đê nào có cái này thì đêm không ai dám ngủ.",
     sh(CU(x=380, pose='dung', expr='so', talk=True), K(x=740, pose='cui', expr='gian', flip=True), bg='3d:de_song'), 'cang'),
    ("Nước sông đang tìm đường chui qua dưới thân đê, và nó mang theo cả cát của chân đê ra ngoài.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:de_song'), 'cang'),
    ("Cát mất dần, bên trong đê rỗng dần, đến một lúc nào đó, cả mảng đê sẽ sụt xuống.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song', card=pap('NƯỚC CHUI DƯỚI ĐÊ', 'MANG CÁT RA NGOÀI', '→ ĐÊ RỖNG → SỤT', fs=36)), 'cang'),
    ("Thứ đáng sợ không ở trên mặt đê, nơi Phong đang xây tường, mà ở dưới chân đê, nơi chẳng ai nhìn.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song'), 'cang'),
    # CẢNH 4 – HỔ TRỌNG TÀI
    ("Tôi bảo cụ trùm làng cho người canh riêng cái mạch sủi, cứ nửa canh giờ báo một lần xem nó to hay nhỏ.",
     sh(K(x=380, pose='chi', expr='gian', talk=True), CU(x=740, pose='dung', expr='gian', flip=True), bg='3d:de_song'), 'lang'),
    ("Chiều hôm ấy, ông Hổ đi chấm điểm lần thứ nhất, tay cầm một cây gậy, đếm từng sọt đất.",
     sh(HO(x=540, pose='di', expr='gian', focus=True), bg='3d:de_song', label='CHẤM ĐIỂM LẦN 1'), 'ket'),
    ("Bên Phong: một bức tường vôi, ba trăm sọt đất, hai mươi người mồ hôi nhễ nhại.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:de_song', card=dict(type='table', cols=['', 'PHONG', 'KHẢI'], rows=[['SỌT ĐẤT', '300', '0'], ['TƯỜNG', 'CÓ', 'KHÔNG'], ['QUE CẮM', '0', '31']], hl=0)), 'ket'),
    ("Bên tôi: không sọt nào, chỉ có ba mươi mốt cái que và một cây cọc khắc vạch.",
     sh(HO(x=380, pose='dung', expr='ngac', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:de_song'), 'ket'),
    ("Ông Hổ nhìn tôi rất buồn, như nhìn một người anh em thua bạc, rồi ghi: Phong một, Khải không.",
     sh(HO(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Tôi bảo ông: luật là giữ được đê, không phải đắp được nhiều đất.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Ông đáp: thì ai đắp nhiều đất hơn, đê người ấy chắc hơn, trọng tài đã chấm, không cãi.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Ngọc Anh đứng bên cạnh, ghi vào sổ của cô một dòng riêng: trọng tài chấm sai, nhưng trọng tài thì không ai dám cãi.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='3d:de_song'), 'ket'),
    ("Phong cười, nhưng tôi để ý thấy anh cũng đi xuống chân đê, đứng rất lâu trước một trong những cái que của tôi.",
     sh(PH(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    # CẢNH 5 – THẤT BẠI CỦA KHẢI
    ("Sáng ngày thứ hai, tôi bắt đầu làm, và tôi đã làm sai.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song', label='NGÀY THỨ HAI'), 'buon'),
    ("Tôi nghĩ, nước chui vào từ phía sông, vậy thì chặn ở phía sông.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Hai chục người xếp bao đất dọc mái đê phía sông, cả buổi sáng, mồ hôi đổ như tắm.",
     sh(LINH(300, pose='cam'), K(x=560, pose='chi', expr='gian'), LINH(820, pose='cam', flip=True), bg='3d:de_song'), 'lang'),
    ("Ông Hổ đi qua, hớn hở ghi thêm cho tôi một điểm vì cuối cùng tôi cũng chịu đắp đất.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:de_song'), 'ket'),
    ("Đến trưa, tôi ra xem cái mạch sủi: cát vẫn sủi, đều đều, không chậm đi một chút nào.",
     sh(K(x=540, pose='cui', expr='buon', focus=True), bg='3d:de_song'), 'buon'),
    ("Nước sông lên thêm hai vạch, mạch sủi to thêm bằng một bàn tay.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg='3d:de_song', card=pap('MỰC NƯỚC: +2 VẠCH', 'MẠCH SỦI: TO THÊM', fs=40)), 'buon'),
    ("Ông Hổ đến chấm điểm lần hai, thấy tôi ngồi thừ, bèn an ủi bằng cách trừ lại cái điểm ông vừa cho.",
     sh(HO(x=380, pose='dung', expr='buon', talk=True), K(x=740, pose='ngoi', expr='buon', flip=True), bg='3d:de_song'), 'ket'),
    ("Bức tường bao đất của tôi chặn được mặt nước, nhưng nước thì không đi trên mặt, nó đi dưới đất, dưới cả chân đê.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song'), 'buon'),
    ("Một buổi sáng công sức, hai chục người, và tôi đã chặn nhầm chỗ.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:de_song'), 'buon'),
    ("Cụ trùm làng ngồi xuống cạnh tôi, không chê, chỉ nói: hồi ông cụ tôi còn sống, gặp mạch sủi, các cụ không bịt nó.",
     sh(CU(x=380, pose='ngoi', expr='gian', talk=True), K(x=740, pose='ngoi', expr='buon', flip=True), bg='3d:de_song'), 'lang'),
    ("Cụ bảo, bịt chỗ này thì nước lại tìm chỗ khác mà phun ra, có khi còn to hơn.",
     sh(CU(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Tôi ngẩng lên: không bịt, thì làm gì?",
     sh(K(x=540, pose='ngoi', expr='ngac', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Cụ nhíu mày, nhớ mãi không ra, chỉ nhớ các cụ quây nó lại, rồi đổ thứ gì đó vào.",
     sh(CU(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='3d:de_song'), 'lang'),
    ("Tôi ngồi im, và lần đầu tiên trong cuộc thi này, tôi lôi cuốn sổ ra không phải để ghi, mà để nghĩ.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:de_song'), 'lang'),
    ("Nếu là bạn, gặp một mạch nước sủi cát ở chân đê, bạn sẽ bịt kín nó hay quây nó lại?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song', card=dict(type='choice', a='BỊT KÍN', b='QUÂY LẠI')), 'lang'),
    # CẢNH 6 – ĐÊM
    ("Đêm ấy, nước sông lên đến vạch cao nhất tôi từng ghi.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg='3d:de_song_dem', label='ĐÊM THỨ HAI'), 'cang'),
    ("Trên mặt đê, bức tường vôi của Phong vẫn trắng toát dưới ánh đuốc, đẹp như một con đê trong tranh.",
     sh(PH(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Rồi một tiếng rắc rất khẽ vang lên.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Một vết nứt mảnh như sợi chỉ chạy dọc chân bức tường, nơi mặt đê đang lún xuống một đốt ngón tay.",
     sh(PH(x=540, pose='cui', expr='so', focus=True), bg='3d:de_song_dem', card=ban('TƯỜNG VÔI NỨT – MẶT ĐÊ LÚN', 38)), 'cang'),
    ("Phong đứng sững, lần đầu tiên tôi thấy anh không biết phải nói gì.",
     sh(PH(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Dân phu bên anh lùi cả lại, không ai dám đứng trên mặt đê nữa.",
     sh(LINH(300, pose='dung'), LINH(560, pose='dung'), LINH(820, pose='dung', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Bức tường càng nặng, càng đè xuống một thân đê đang rỗng dần từ bên dưới.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Hai đoạn đê của hai chúng tôi nằm sát nhau, nếu một đoạn vỡ, đoạn kia cũng chẳng giữ được.",
     sh(K(x=330, pose='dung', expr='so'), PH(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Còn một ngày, nước vẫn lên, và cả hai chúng tôi đều đang thua, thua chính con sông.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Theo bạn, các cụ ngày xưa đã đổ thứ gì vào mạch sủi, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'ket'),
]

PARA_STARTS = ('Ba ngày sau đêm ấy, Phong', 'Làng nằm sát chân đê', 'Còn tôi, nửa ngày đầu', 'Chiều hôm ấy, ông Hổ đi chấm', 'Sáng ngày thứ hai, tôi bắt đầu', 'Đêm ấy, nước sông lên')
CHOICE_STARTS = ('Nếu là bạn, gặp một mạch nước',)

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
        end_next='TẬP 46: CÁI ĐÊ KHÔNG CẦN NGƯỜI THẮNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
