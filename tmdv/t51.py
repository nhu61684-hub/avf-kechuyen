#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 51: Chợ biên (HỒI 3, tmdv/DAN_Y_HOI_3.md).

Kiến thức qua hành động: đối chiếu tờ kê hàng với số bao thực (20 vs 21 → bao thừa); nhìn đường khâu (chỉ đay mũi to vs chỉ gai mũi khít) thay vì cân.
THẤT BẠI: Khải nhấc từng bao mong bao thừa nhẹ hơn – đau lưng, bao nào cũng nặng như nhau. Hổ bán gạo ở cổng sau bị lính đuổi vì nấu cơm cho trẻ con.
Ống thư ở cổng sau là GIẤY TRẮNG (mồi). Khải không mở bao, không vào trại: chủ sạp tự cắt chỉ trước VIÊN QUAN COI CHỢ phía ta (HƯ CẤU), ống thư giả bị giữ lại; đoàn xe 20 bao vào trại đúng giờ.
Không có sự kiện lịch sử mới.
"""
import json, sys

EP = 51
JOB = 'tmdv-t51'
TITLE = 'Chợ biên'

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
CM = lambda **kw: dict(dict(id='tongdan', name='CHỦ SẠP MUỐI'), **kw)
QC = lambda **kw: dict(dict(id='quan', name='VIÊN QUAN COI CHỢ'), **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và sáng nay ở chợ biên năm 1084, tôi phải tìm một lá thư giả giữa hai mươi bao muối.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay', label='CHỢ BIÊN – RẠNG SÁNG'), 'cang'),
    ("Tập trước, chúng tôi giải được mật thư của Lam, nhưng vân giấy cho thấy lá thư thật sẽ đi theo đoàn xe muối vào cổng trước của trại.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – CHIA NGƯỜI
    ("Chúng tôi chia làm ba ngả, vì không ai dám chắc mật thư là mồi hay là thật.",
     sh(K(x=300, pose='dung', expr='gian'), NA(x=540, pose='dung', expr='gian'), PH(x=800, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông Hổ ở cổng sau, giả làm người bán gạo, với hai bao gạo và một quyết tâm không ăn quá nửa bao.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:trai_tong_ngay', baskets=[[540, 160, 'GẠO', 1]]), 'ket'),
    ("Trước khi đi, Ngọc Anh dặn ông: thấy ai cầm ống tre thì đừng đuổi, chỉ cần nhớ mặt.",
     sh(NA(x=380, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Ông Hổ gật đầu, nhắc lại: thấy ống tre, nhớ mặt, không ăn gạo, rồi tự thêm: trừ khi đói.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Phong ngồi hàng nước đầu chợ, nhìn được cả cổng trước lẫn đường ra bến.",
     sh(PH(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Còn tôi và Ngọc Anh đến sạp muối, nơi đoàn xe đang chất hàng từ lúc gà gáy.",
     sh(K(x=330, pose='di', expr='gian'), NA(x=740, pose='di', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    # CẢNH 2 – ĐẾM BAO
    ("Chủ sạp muối là một người đàn ông béo, tay to như mái chèo, giọng to hơn cả tiếng trâu.",
     sh(CM(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Tôi giới thiệu mình là người chép sổ, đi theo đoàn buôn, muốn hỏi mua muối cho chuyến về.",
     sh(K(x=380, pose='chao', expr='cuoi', talk=True), CM(x=740, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Hai mươi bao muối giống hệt nhau, cùng một loại vải, cùng một cỡ, xếp chồng trên ba chiếc xe trâu.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay', baskets=[[260, 170, 'MUỐI', .6], [540, 170, 'MUỐI', .6], [820, 170, 'MUỐI', .6]]), 'cang'),
    ("Mở từng bao thì không được, chúng tôi không có quyền, và chủ sạp cũng không đời nào cho.",
     sh(CM(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tôi xin xem tờ giấy kê hàng, thứ mà người buôn nào cũng phải có để giao nhận ở cổng trại.",
     sh(K(x=380, pose='chao', expr='gian', talk=True), CM(x=740, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Tờ kê ghi rõ: hai mươi bao muối trắng, mỗi bao một đấu, giao cổng trước.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong_ngay', card=ban('TỜ KÊ: 20 BAO MUỐI', 42)), 'lang'),
    ("Ngọc Anh đếm bao trên xe, đếm một lần, đếm lại lần nữa, rồi đếm theo cách của ông Hổ, mỗi bao một que.",
     sh(NA(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Hai mươi mốt que.",
     sh(NA(x=540, pose='cam', expr='so', focus=True), bg='3d:trai_tong_ngay', card=pap('TỜ KÊ: 20 BAO', 'TRÊN XE: 21 BAO', '→ THỪA 1 BAO', fs=40)), 'cang'),
    ("Một bao thừa, không có trên tờ kê.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ai muốn giấu thứ gì trong một đoàn hàng, cách dễ nhất là thêm vào chứ không phải thay ra, vì không ai đếm lại hàng mình đã đếm.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Người kê hàng đếm một lần lúc viết, người gác cổng thì chỉ đọc con số trên giấy, không ai trèo lên xe đếm lại.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:trai_tong_ngay', card=pap('KÊ: ĐẾM 1 LẦN', 'GÁC CỔNG: ĐỌC SỐ', '→ BAO THỪA LỌT', fs=36)), 'lang'),
    ("Nhưng hai mươi mốt bao nhìn y hệt nhau, bao nào là bao thừa?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    # CẢNH 3 – THẤT BẠI + ĐƯỜNG KHÂU
    ("Tôi thử nhấc từng bao, mong bao thừa sẽ nhẹ hơn vì bên trong có thư thay cho muối.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Nhấc đến bao thứ mười hai thì lưng tôi kêu một tiếng, còn bao nào cũng nặng như nhau.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'buon'),
    ("Một lá thư nặng chẳng bằng một nắm muối, người giấu đã đổ đủ muối vào cho bằng cân.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong_ngay'), 'buon'),
    ("Ở năm 2026, có cân điện tử, có máy soi hành lý, còn ở đây tôi chỉ có hai cánh tay và cái lưng đang đau.",
     sh(K(x=540, pose='cui', expr='buon', focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Chủ sạp bắt đầu sốt ruột, giờ xe khởi hành đã đến, trâu đã thắng ách.",
     sh(CM(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ngọc Anh không nhấc bao nào, cô chỉ cúi xuống nhìn miệng bao.",
     sh(NA(x=540, pose='cui', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Hai mươi bao khâu miệng bằng chỉ đay, mũi khâu to, đều, kiểu khâu của thợ sạp muối làm cả đời.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Một bao khâu bằng chỉ gai mảnh hơn, mũi khâu nhỏ và khít, như khâu của người quen cầm kim chứ không quen khâu bao.",
     sh(NA(x=540, pose='chi', expr='so', talk=True, focus=True), bg='3d:trai_tong_ngay', card=pap('20 BAO: CHỈ ĐAY, MŨI TO', '1 BAO: CHỈ GAI, MŨI KHÍT', fs=36)), 'cang'),
    ("Cô bảo: người khâu bao này không phải thợ muối, người này quen khâu sách, khâu túi giấy.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Lam bán giấy, và giấy bán ở chợ biên thường được gói trong túi vải khâu tay.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Người buôn nhìn hàng bằng sức nặng, còn Ngọc Anh nhìn hàng bằng bàn tay của người làm ra nó.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    # CẢNH 4 – CHỦ SẠP + VIÊN QUAN
    ("Tôi không tự mở bao, tôi cũng không có quyền làm thế.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tôi chỉ cho chủ sạp xem tờ kê của chính ông và cái bao khâu lạ, rồi hỏi: bao này của ai?",
     sh(K(x=380, pose='chi', expr='gian', talk=True), CM(x=740, pose='dung', expr='ngac', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông ta ngớ người, rồi kể: một người bán giấy gửi thêm một bao nhờ chở, trả gấp đôi tiền công, dặn giao tận tay người gác cổng trước.",
     sh(CM(x=540, pose='dung', expr='so', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông ta không biết trong bao có gì, và khi nghe đến hai chữ thư giả, mặt ông xám lại như tro.",
     sh(CM(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông ta không phải kẻ xấu, chỉ là một người buôn thấy tiền công gấp đôi thì không hỏi thêm.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong_ngay'), 'buon'),
    ("Một người buôn chở hàng vào trại mà bị bắt với thư giả trong bao, thì không chỉ mất hàng.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Phong từ hàng nước chạy sang, dẫn theo viên quan coi chợ phía bên ta, người lo việc yên ổn cho khu chợ suốt những ngày bàn bạc.",
     sh(PH(x=380, pose='di', expr='gian'), QC(x=740, pose='di', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Chủ sạp tự tay cắt chỉ, trước mặt viên quan, và từ giữa lớp muối, lôi ra một ống tre nhỏ bịt sáp.",
     sh(CM(x=380, pose='cam', expr='so'), QC(x=740, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay', card=ban('ỐNG TRE BỊT SÁP', 44)), 'cang'),
    ("Viên quan cầm ống tre, không mở, chỉ hỏi tôi một câu: ngươi là ai, mà biết nó ở đây?",
     sh(QC(x=540, pose='cam', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Tôi đáp: một người chép sổ, biết đếm bao, còn người tìm ra nó là cô gái này, người biết nhìn đường khâu.",
     sh(K(x=380, pose='chao', expr='gian', talk=True), NA(x=740, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Ống tre được giữ lại, đoàn xe muối hai mươi bao đi vào trại đúng giờ, như chưa có chuyện gì xảy ra.",
     sh(bg='3d:trai_tong_ngay', card=ban('ĐOÀN XE ĐI ĐÚNG GIỜ – 20 BAO', 36)), 'lang'),
    ("Chúng tôi không bước qua cổng, và trong trại, không ai biết từng có một lá thư suýt đến tay họ.",
     sh(K(x=330, pose='dung', expr='cuoi'), NA(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Lịch sử sẽ chép rằng hai bên bàn bạc ở trại Vĩnh Bình, và sẽ không có một dòng nào về một bao muối thừa.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Như thế mới đúng, vì những gì sử đã chép thì phải giữ nguyên như vậy.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Nếu là bạn, bạn sẽ tìm bao muối thừa bằng cách nào?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay', card=dict(type='choice', a='CÂN NẶNG', b='NHÌN ĐƯỜNG KHÂU')), 'lang'),
    # CẢNH 5 – HỔ Ở CỔNG SAU
    ("Trong khi ấy, ở cổng sau, ông Hổ đang gặp một thử thách lớn hơn cả lá thư.",
     sh(HO(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:trai_tong_ngay', label='CỔNG SAU'), 'ket'),
    ("Một bà cụ đến hỏi mua gạo thật, ông Hổ cuống lên, vì ông chưa bao giờ nghĩ người ta sẽ mua gạo của người bán gạo.",
     sh(dict(id='ongdo', name='BÀ CỤ', x=380, pose='dung', expr='gian', talk=True), HO(x=740, pose='ngoi', expr='so', flip=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Ông bán cho bà một đấu, rồi đòi mua lại nửa đấu, vì ông bảo đó là nửa đấu ngon nhất.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Bà cụ nhìn ông một lúc, rồi cho lại ông nửa đấu, bảo ông trông đói hơn bà.",
     sh(dict(id='ongdo', name='BÀ CỤ', x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Đúng giờ Ngọ, một thằng bé chạy đến cổng sau, tay cầm một ống tre bịt sáp, y hệt cái ống ở bến muối.",
     sh(dict(id='co', name='THẰNG BÉ', x=540, pose='di', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông Hổ không đuổi, không quát, ông chỉ giơ ra một nắm cơm nắm vừa nấu bằng chính gạo đem bán.",
     sh(HO(x=380, pose='cam', expr='cuoi'), dict(id='co', name='THẰNG BÉ', x=740, pose='dung', expr='ngac', flip=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Thằng bé đổi ống tre lấy nắm cơm, kể rằng có người cho nó mười đồng, dặn đứng đây đến khi có người ra lấy.",
     sh(dict(id='co', name='THẰNG BÉ', x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Người đó là ai, ông Hổ hỏi, thằng bé chỉ tay về phía chợ: chị bán giấy, chữ đẹp, hay cười.",
     sh(dict(id='co', name='THẰNG BÉ', x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Lính gác cổng thấy một người bán gạo nấu cơm cho trẻ con ăn ngay trước cổng thì sinh nghi, ra hỏi, ông Hổ bị đuổi đi, cùng một bao rưỡi gạo còn lại.",
     sh(LINH(380, pose='chi'), HO(x=740, pose='di', expr='buon', flip=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Ống tre của thằng bé, khi chúng tôi mở ra trước mặt viên quan coi chợ, chỉ là một tờ giấy trắng tinh.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:trai_tong_ngay', card=ban('GIẤY TRẮNG – MỒI NHỬ', 42)), 'cang'),
    ("Lam đã đoán chúng tôi đọc được mật thư, và đã gửi một tờ giấy trắng để chúng tôi đứng nhầm chỗ.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Chỉ có điều Lam không đoán được, Ngọc Anh biết nhìn vân giấy, và ông Hổ thì có cơm nắm.",
     sh(NA(x=330, pose='dung', expr='cuoi'), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:trai_tong_ngay'), 'ket'),
    # CẢNH 6 – LAM TRỞ LẠI
    ("Đêm ấy, Lam đến thuyền của Phong, một mình, không nấp, không trốn.",
     sh(LA(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem', label='ĐÊM'), 'cang'),
    ("Lam ngồi xuống mũi thuyền, nhìn chúng tôi rất lâu, rồi nói: các anh chặn được lá thư.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Tôi không giận, tôi chỉ muốn biết, các anh làm thế nào.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Ngọc Anh kể, không giấu điều gì: bao thừa, đường khâu, vân giấy.",
     sh(NA(x=380, pose='ngoi', expr='gian', talk=True), LA(x=740, pose='ngoi', expr='gian', flip=True), bg='3d:de_song_dem'), 'lang'),
    ("Lam nghe xong, cười rất khẽ: ở năm 2026 tôi chụp ảnh cả đời, mà chưa bao giờ nhìn kỹ một đường khâu.",
     sh(LA(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:de_song_dem'), 'buon'),
    ("Rồi Lam lấy từ trong áo ra cuốn sách lịch sử, đặt lên đầu gối.",
     sh(LA(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:de_song_dem', card=ban('CUỐN SÁCH LỊCH SỬ', 44)), 'cang'),
    ("Nhưng tôi vẫn còn cái này, và trong này viết rõ ngày nào hai bên bàn xong.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Phong đứng dậy, bước một bước về phía Lam, và tôi thấy trong tay anh là cái hộp diêm cuối cùng anh mang từ năm 2026.",
     sh(PH(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Lam nhìn hộp diêm, rồi nhìn cuốn sách, và lần đầu tiên từ khi tôi gặp Lam, nụ cười ấy biến mất.",
     sh(LA(x=540, pose='ngoi', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Trên sông, gió đêm thổi tắt ngọn đèn dầu, chỉ còn lại tiếng nước vỗ vào mạn thuyền.",
     sh(K(x=330, pose='dung', expr='so'), NA(x=740, pose='dung', expr='so', flip=True), bg='3d:de_song_dem'), 'cang'),
    ("Theo bạn, Phong định làm gì với hộp diêm ấy, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:de_song_dem'), 'ket'),
]

PARA_STARTS = ('Chúng tôi chia làm ba ngả', 'Hai mươi bao muối giống hệt', 'Tôi thử nhấc từng bao', 'Tôi không tự mở bao', 'Trong khi ấy, ở cổng sau', 'Đêm ấy, Lam đến thuyền')
CHOICE_STARTS = ('Nếu là bạn, bạn sẽ tìm bao muối',)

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
        end_next='TẬP 52: HỘP DIÊM CUỐI CÙNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
