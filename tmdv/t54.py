#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 54: Cánh cửa (HỒI 3, DAN_Y_HOI_3 t55–56 phần 1).

Kiến thức qua hành động: ghi dữ liệu đủ trước rồi mới tìm điểm chung (bảng cột); 3 lần giống nhau = điểm chung ≠ quy luật; tương quan ≠ nhân quả (gà gáy – mặt trời);
thử nghiệm an toàn: không ai xuống nước lũ, chỉ quan sát trên bờ cao có dây, đuốc, người canh. THẤT BẠI/hài: Hổ đòi buộc dây nhảy sông thử – cả nhóm cấm.
Nối t47: Lam nhận đã viết lá thư không tên bảy năm trước (đêm rằm, chùa trên gò, sổ đo đạc) vì nghi đêm rằm.
Mọi chi tiết xuyên không là HƯ CẤU. Không có sự kiện lịch sử mới. Phong đã sống ~11 năm (1073→1084).
"""
import json, sys

EP = 54
JOB = 'tmdv-t54'
TITLE = 'Cánh cửa'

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
D = '3d:de_song'
N = '3d:ben_dem'

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và chín năm nay, tôi chưa bao giờ dám hỏi thành tiếng câu hỏi ấy: liệu có đường về không.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=N, label='NĂM 1084'), 'cang'),
    ("Tập trước, chúng tôi nhận ra Phong rơi xuống năm 1073, tôi năm 1075, Lam năm 1077, cả ba đều vào mùa nước lớn.",
     sh(LA(x=540, pose='ngoi', expr='so', focus=True), bg=N, label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – BẢNG DỮ LIỆU
    ("Sáng hôm sau, Ngọc Anh trải một tờ giấy lớn lên mui thuyền, kẻ thành từng cột như sổ kho.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg=D), 'lang'),
    ("Chín năm trước, cũng cô là người chép sổ kho muối cho tôi ở bến sông Thăng Long, và bây giờ cô chép sổ cho một thứ còn khó đếm hơn cả muối.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg=D), 'lang'),
    ("Mỗi người kể lại ngày mình rơi xuống, cô ghi hết, không bỏ chi tiết nào, kể cả những chi tiết tưởng như vô nghĩa.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg=D), 'lang'),
    ("Năm, mùa, giờ, thời tiết, con sông, và trăng đêm ấy ra sao.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg=D, card=dict(type='table', cols=['AI', 'NĂM', 'TRĂNG'], rows=[['PHONG', '1073', '?'], ['KHẢI', '1075', '?'], ['LAM', '1077', '?']], hl=2)), 'lang'),
    ("Có những cột trùng nhau ngay: cả ba đều rơi xuống vào ban đêm, cả ba đều có mưa, cả ba đều là sông lớn chảy xuống từ phía bắc.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Nhưng những điều ấy năm nào mùa lũ cũng có, nên chưa nói lên được gì.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=D), 'lang'),
    ("Tôi bảo: khi chưa biết nguyên nhân, việc đầu tiên là ghi lại thật đủ, rồi mới tìm điểm chung, chứ đừng đoán trước rồi đi tìm thứ hợp với mình.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Ông Hổ hỏi ghi nhiều thế để làm gì, tôi bảo: giống như đi tìm con trâu lạc, ông phải ghi hết những chỗ nó từng đi qua, chứ không chỉ chỗ ông đoán nó sẽ đến.",
     sh(K(x=380, pose='chi', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='gian', flip=True), bg=D), 'ket'),
    ("Ông Hổ cũng xin ghi tên mình vào bảng, vì ông bảo năm ngoái ông cũng từng ngã xuống ao.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    ("Ngọc Anh vẫn ghi vào bảng thật, một hàng riêng, đề là: ông Hổ, ngã ao, không đi đâu cả.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg=D), 'ket'),
    ("Ngọc Anh hỏi: rồi ông có tỉnh dậy ở năm khác không?",
     sh(NA(x=380, pose='ngoi', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='gian', flip=True), bg=D), 'ket'),
    ("Ông Hổ nghĩ rất lâu, rồi đáp: tôi tỉnh dậy ở nhà, và vợ tôi bảo tôi già đi mười tuổi.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    # CẢNH 2 – TRĂNG
    ("Đến cột trăng thì cả ba chúng tôi cùng im lặng.",
     sh(K(x=280, pose='ngoi', expr='so'), PH(x=540, pose='ngoi', expr='so'), LA(x=800, pose='ngoi', expr='so', flip=True), bg=D), 'cang'),
    ("Phong nhớ rõ đêm anh rơi xuống, trăng tròn vằng vặc, anh còn chụp một tấm ảnh con sông dưới trăng trước khi trượt chân.",
     sh(PH(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=D), 'cang'),
    ("Chiếc điện thoại ấy đã chết từ năm thứ hai, nhưng tấm ảnh thì anh vẫn nhớ từng chi tiết, như nhớ mặt một người quen.",
     sh(PH(x=540, pose='ngoi', expr='buon', focus=True), bg=D), 'buon'),
    ("Tôi nhớ đêm ở sông Cầu, trời mưa nhưng có lúc mây tan, và tôi thấy một vầng trăng rất to trên mặt nước đục.",
     sh(K(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg=D), 'cang'),
    ("Lam không cần nhớ, Lam mở điện thoại, thứ duy nhất trong bốn người chúng tôi còn sáng, nhờ tấm pin mặt trời gập.",
     sh(LA(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg=D), 'lang'),
    ("Trong nhật ký điện thoại, dòng cuối cùng Lam viết trước khi mất lái: trăng rằm to quá, nước lên kinh khủng.",
     sh(LA(x=540, pose='cam', prop='dt', expr='so', focus=True), bg=D, card=ban('“TRĂNG RẰM TO QUÁ, NƯỚC LÊN KINH KHỦNG”', 30)), 'cang'),
    ("Ngọc Anh điền vào ba ô trống, cùng một chữ: rằm.",
     sh(NA(x=540, pose='ngoi_giay', expr='so', focus=True), bg=D, card=dict(type='table', cols=['AI', 'NĂM', 'TRĂNG'], rows=[['PHONG', '1073', 'RẰM'], ['KHẢI', '1075', 'RẰM'], ['LAM', '1077', 'RẰM']], hl=2)), 'cang'),
    ("Mùa nước lớn, đêm trăng rằm, và một con sông.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=D, card=pap('MÙA NƯỚC LỚN', 'ĐÊM RẰM', 'MỘT CON SÔNG', fs=40)), 'cang'),
    # CẢNH 3 – LÁ THƯ NĂM XƯA
    ("Trăng rằm thì tháng nào cũng có, mùa lũ thì năm nào cũng có, nhưng đêm rằm rơi đúng vào lúc nước lớn nhất mùa thì không phải năm nào cũng gặp.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Rồi tôi chợt nhớ ra một chuyện, và quay sang nhìn Lam.",
     sh(K(x=380, pose='dung', expr='so'), LA(x=740, pose='ngoi', expr='gian', flip=True), bg=D), 'cang'),
    ("Bảy năm trước, có một lá thư không tên kẹp ở then cửa nhà Ngọc Anh, bảo cô mang sổ đo đạc của tôi lên chùa trên gò, vào đêm rằm.",
     sh(NA(x=540, pose='dung', expr='so', focus=True), bg=D, card=ban('“ĐÊM RẰM… LÊN CHÙA TRÊN GÒ”', 36)), 'cang'),
    ("Lam gật đầu, không chối: tôi viết lá thư đó.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=D), 'buon'),
    ("Từ năm ấy tôi đã nghi đêm rằm có gì đó, và tôi muốn xem sổ đo nước của anh, xem những đêm rằm mùa lũ nước sông dâng lên đến đâu.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Ngọc Anh nhìn Lam rất lâu, rồi nói: cô có thể hỏi thẳng, sao phải viết thư dọa người ta.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Lam cười buồn: vì hồi ấy tôi không tin ai cả.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=D), 'buon'),
    # CẢNH 4 – BA LẦN CHƯA PHẢI QUY LUẬT
    ("Ông Hổ thì nhớ ra chuyện khác: lá thư ấy còn đoán ông sẽ vỡ bát, và đúng là ông vỡ bát thật.",
     sh(HO(x=540, pose='dung', expr='ngac', talk=True, focus=True), bg=D), 'ket'),
    ("Lam bảo: cái đó tôi không đoán, ông Hổ tuần nào chẳng vỡ một cái bát.",
     sh(LA(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    ("Phong hào hứng hẳn lên: vậy là rõ rồi, rằm mùa lũ, xuống sông là về.",
     sh(PH(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg=D), 'cang'),
    ("Tôi phải giữ anh lại, vì chính tôi cũng muốn tin như thế, và đó là lúc dễ sai nhất.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Mùa lũ nào cũng có rằm, năm nào cũng có người ngã xuống sông, mà chỉ có ba người chúng ta đến được đây.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Ba lần giống nhau mới là một điểm chung, chưa phải là một quy luật, và càng chưa phải là một cánh cửa.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=D, card=pap('3 LẦN GIỐNG NHAU', '= ĐIỂM CHUNG', '≠ QUY LUẬT', fs=40)), 'lang'),
    ("Muốn biết chắc, phải có thêm những lần khác để so, và phải tìm cả những lần có đủ rằm, có đủ lũ, mà không ai đi đâu cả.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Nếu chúng ta thấy gà gáy rồi mặt trời mọc, không có nghĩa là gà gọi mặt trời lên.",
     sh(K(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg=D, card=ban('GÀ GÁY ≠ GỌI MẶT TRỜI LÊN', 38)), 'lang'),
    ("Ông Hổ nghe đến đó thì phản đối kịch liệt, vì ông tin chắc con gà nhà ông có công rất lớn với mặt trời.",
     sh(HO(x=540, pose='dung', expr='ngac', talk=True, focus=True), bg=D), 'ket'),
    # CẢNH 5 – HỔ MUỐN THỬ (THẤT BẠI/AN TOÀN)
    ("Ông Hổ đề nghị một cách thử nhanh nhất: đêm rằm tới, ông buộc dây vào bụng, nhảy xuống sông, xem mình có bay về nghìn năm sau không.",
     sh(HO(x=540, pose='cam', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    ("Cả bốn người đồng thanh: không.",
     sh(K(x=280, pose='chi', expr='so'), NA(x=540, pose='chi', expr='so'), LA(x=800, pose='chi', expr='so', flip=True), bg=D), 'ket'),
    ("Nước lũ đêm rằm là thứ đã suýt lấy mạng cả ba người chúng tôi, không ai được đem mạng mình ra làm phép thử.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg=D, card=ban('KHÔNG AI XUỐNG NƯỚC LŨ ĐỂ THỬ', 34)), 'cang'),
    ("Chúng tôi chỉ được quan sát, đứng trên bờ cao, có dây, có đuốc, có người canh, và ghi lại.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg=D, card=pap('ĐỨNG BỜ CAO', 'DÂY – ĐUỐC – NGƯỜI CANH', 'CHỈ QUAN SÁT, GHI LẠI', fs=34)), 'lang'),
    ("Ông Hổ cởi dây khỏi bụng, thở phào, thú thật rằng ông cũng chẳng muốn về nghìn năm sau, vì ông nghe nói ở đó cơm phải trả tiền.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    ("Ngọc Anh bổ sung: mà ở đó cũng không ai nấu cơm nắm cho ông đâu.",
     sh(NA(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    ("Ông Hổ nghe vậy thì quyết định, dứt khoát, rằng ông sẽ đứng canh trên bờ cao nhất.",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg=D), 'ket'),
    ("Nếu là bạn, biết có thể có một cánh cửa về nhà nhưng không chắc chắn, bạn sẽ thử hay ở lại?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=D, card=dict(type='choice', a='THỬ', b='Ở LẠI')), 'lang'),
    # CẢNH 6 – MỖI NGƯỜI MỘT Ý
    ("Tối đó, bên bếp than, tôi hỏi từng người một câu: nếu cánh cửa có thật, anh có đi không.",
     sh(K(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=N), 'cang'),
    ("Phong nhìn lên chiếc thuyền của mình, nơi anh đã sống mười một năm, rồi nói: tôi không biết, ở đây tôi có bạn hàng, có con đường buôn tôi tự mở, còn ở kia, chẳng còn ai đợi tôi.",
     sh(PH(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=N), 'buon'),
    ("Anh nói thêm: mười một năm, lâu hơn cả thời gian tôi sống ở thành phố kia.",
     sh(PH(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=N), 'buon'),
    ("Lam trả lời không chút do dự: tôi sẽ đi.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=N), 'cang'),
    ("Không phải để cứu mẹ, tôi biết mình không cứu được nữa, mà để về dựng những cây cọc đo nước ở làng tôi, để lần sau không ai phải chờ đến lúc quá muộn.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=N), 'buon'),
    ("Ông Hổ thì chẳng ai hỏi, nhưng ông vẫn giơ tay xin trả lời: ông ở lại, vì ông còn một con gà phải trông.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg=N), 'ket'),
    ("Rồi mọi người quay sang tôi.",
     sh(K(x=540, pose='ngoi', expr='so', focus=True), bg=N), 'cang'),
    ("Lam nói câu đó nhẹ như nói chuyện mua giấy, nhưng tôi biết Lam đã nghĩ về nó suốt bảy năm.",
     sh(LA(x=540, pose='ngoi', expr='gian', focus=True), bg=N), 'lang'),
    ("Tôi không trả lời được, vì ngồi đối diện tôi bên bếp lửa là Ngọc Anh, và cô không hỏi gì cả.",
     sh(K(x=380, pose='ngoi', expr='buon'), NA(x=740, pose='ngoi', expr='buon', flip=True), bg=N), 'buon'),
    # CẢNH 7 – CHÍN NGÀY
    ("Cô chỉ cời lại bếp than, đặt thêm một thanh củi, như thể câu hỏi ấy không dành cho cô.",
     sh(NA(x=540, pose='ngoi', expr='buon', focus=True), bg=N), 'buon'),
    ("Nhưng tôi thấy tay cô khẽ chạm vào túi áo, nơi cô vẫn cất mảnh giấy ba chữ năm nào.",
     sh(NA(x=540, pose='ngoi', expr='buon', focus=True), bg=N), 'buon'),
    ("Lam bật điện thoại, mở lịch âm mà Lam tự ghi tay suốt bảy năm, đếm từng ngày.",
     sh(LA(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg=N), 'cang'),
    ("Chín ngày nữa là rằm, và nếu nước còn lên như thế này, đó sẽ là đêm nước lớn nhất mùa.",
     sh(LA(x=540, pose='cam', prop='dt', expr='so', talk=True, focus=True), bg=N, card=ban('9 NGÀY NỮA – RẰM – NƯỚC LỚN NHẤT', 32)), 'cang'),
    ("Phong hỏi Lam sao chắc được, Lam chỉ vào cây cọc đo nước ngoài bến: mấy hôm nay nước rút chậm hơn mọi năm, mưa trên nguồn vẫn chưa dứt.",
     sh(LA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=N), 'lang'),
    ("Ngọc Anh lặng lẽ thêm một dòng vào cuối bảng: đêm rằm tới, bãi bồi, quan sát, không ai xuống nước.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg=N, card=ban('RẰM TỚI – BÃI BỒI – CHỈ QUAN SÁT', 34)), 'lang'),
    ("Lam sẽ đến bãi bồi nơi Lam tỉnh dậy năm 1077, Lam hỏi tôi có đi cùng không.",
     sh(LA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg=N), 'cang'),
    ("Đêm ấy tôi không ngủ, tôi ngồi nhìn trăng khuyết trên sông, và lần đầu tiên sau chín năm, tôi sợ cánh cửa ấy có thật.",
     sh(K(x=540, pose='ngoi', expr='so', focus=True), bg=N), 'buon'),
    ("Theo bạn, Khải sẽ đi hay ở lại, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=N), 'ket'),
]

PARA_STARTS = ('Sáng hôm sau, Ngọc Anh trải', 'Đến cột trăng thì', 'Rồi tôi chợt nhớ ra', 'Phong hào hứng hẳn lên', 'Ông Hổ đề nghị một cách thử', 'Tối đó, bên bếp than', 'Lam bật điện thoại, mở lịch âm')
CHOICE_STARTS = ('Nếu là bạn, biết có thể có một cánh cửa',)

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
        end_next='TẬP 55: BA CHỮ', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
