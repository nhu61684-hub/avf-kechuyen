#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 42: Người lạ ở bến Đông (HỒI 2, tmdv/DAN_Y_HOI_2.md, chủ duyệt 24/12).

Kiến thức qua hành động: đơn vị "cm" lộ người tương lai; máy phát điện quay tay (nam châm quay trong cuộn dây đồng sinh điện – chỉ là hình, không hướng dẫn);
NA lập bảng ngày/giờ xuất hiện → quy luật 3 ngày, giờ Thìn; thư viết chữ quốc ngữ (mẫu tự La tinh) – ở thế kỷ 11 chỉ người xuyên không đọc được.
THẤT BẠI: Khải đoán nhầm bản vẽ là đồng hồ; mai phục hỏng vì Hổ hắt xì (mùi ốc) – người lạ biết bị theo dõi.
Hài: "ô kê" → Hổ hiểu "ốc", ra chợ ốc rình (12 người khả nghi, 1 thúng ốc); "chữ giun bò".
HƯ CẤU toàn bộ; không sự kiện lịch sử mới.
"""
import json, sys

EP = 42
JOB = 'tmdv-t42'
TITLE = 'Người lạ ở bến Đông'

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

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và sáng nay, ở lò rèn quen, tôi thấy một bản vẽ mà cả thế kỷ này chưa ai vẽ nổi.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh', label='LÒ RÈN ĐẦU PHỐ'), 'cang'),
    ("Tập trước, chiếc điện thoại dẫn tôi đến bến Đông, một tiếng huýt sáo của năm 2026 vọng lên, rồi máy tắt hẳn vì hết pin.",
     sh(K(x=330, pose='cam', prop='dt', expr='so'), NA(x=740, pose='dung', expr='ngac', flip=True), bg='3d:ben_dem', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – BẢN VẼ
    ("Thiết, thợ rèn đã cùng tôi làm ống nhòm năm nào, gọi tôi ra lò từ sớm, mặt nhăn như miếng sắt nguội.",
     sh(TT(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh'), 'lang'),
    ("Lò của Thiết vẫn đỏ lửa như mọi ngày, nhưng hôm nay anh không đập sắt, chỉ ngồi xoay đi xoay lại một cái trục bóng loáng.",
     sh(TT(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Có một người lạ đặt anh rèn mấy thứ, trả tiền sòng phẳng, nhưng anh làm ba ngày vẫn chẳng hiểu mình đang làm cái gì.",
     sh(TT(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Anh trải ra một tờ giấy, nét vẽ thẳng tắp như kẻ bằng thước, có cả những con số chia rất nhỏ.",
     sh(K(x=540, pose='cam', prop='giay', expr='ngac', focus=True), bg='3d:pho_kinh', card=pap('NÉT KẺ THƯỚC', 'SỐ CHIA RẤT NHỎ', 'CHỮ LẠ: CM', fs=36)), 'cang'),
    ("Người thời này vẽ bằng bút lông, nét đậm nét nhạt, còn đây là những nét đều như sợi chỉ, như vẽ bằng một ngòi bút cứng.",
     sh(K(x=380, pose='chi', expr='gian'), TT(x=740, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'cang'),
    ("Một cái trục sắt, hai thanh sắt uốn hình móng ngựa, và một cuộn sợi đồng quấn quanh một cái lõi, ghi chú bằng hai chữ: c, m.",
     sh(K(x=380, pose='chi', expr='gian'), TT(x=740, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'cang'),
    ("Xăng ti mét.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh', card=ban('CM = XĂNG TI MÉT', 44)), 'cang'),
    ("Đơn vị đo ấy, phải tám trăm năm nữa mới có người nghĩ ra.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Thoạt đầu tôi đoán đó là một cái đồng hồ, vì có trục, có vòng quay, có những vạch chia đều.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Tôi đoán sai, đồng hồ không cần đến hàng chục vòng sợi đồng quấn chặt như thế.",
     sh(K(x=540, pose='cam', prop='giay', expr='buon', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Nhìn lại lần nữa, tôi mới hiểu: thanh sắt có từ tính quay bên trong cuộn dây đồng, mỗi vòng quay sinh ra một dòng điện nhỏ.",
     sh(K(x=540, pose='chi', expr='ngac', focus=True), bg='3d:pho_kinh', card=pap('NAM CHÂM QUAY', 'TRONG CUỘN DÂY ĐỒNG', '→ SINH RA ĐIỆN', fs=36)), 'cang'),
    ("Đó là một cái máy phát điện quay tay.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Người kia cũng hết pin như tôi, và người ấy đang tìm cách sạc lại.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Nhưng nhìn kỹ bản vẽ, tôi thấy người ấy cũng đang gặp khó.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Thiết kể, sợi đồng anh kéo chỉ mảnh được chừng này, lại không có thứ gì bọc ngoài, quấn sát nhau là chạm vào nhau.",
     sh(TT(x=540, pose='chi', expr='buon', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Hai vòng dây chạm nhau thì dòng điện đi tắt, cả cuộn dây coi như bỏ, nên người kia đã bắt anh làm lại hai lần.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('DÂY CHẠM NHAU → ĐIỆN ĐI TẮT', 36)), 'lang'),
    ("Có vẻ người ấy biết nhiều thứ, nhưng cũng như tôi, đang vấp vào những giới hạn của thế kỷ mười một.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Thiết hỏi: rốt cuộc nó để làm gì, xay bột à?",
     sh(TT(x=540, pose='dung', expr='ngac', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Tôi bảo: để nuôi một cái gương biết nói, và anh ta suy nghĩ rất lâu, rồi quyết định không hỏi nữa.",
     sh(K(x=380, pose='dung', expr='cuoi', talk=True), TT(x=740, pose='dung', expr='so', flip=True), bg='3d:pho_kinh'), 'ket'),
    # CẢNH 2 – ỐC
    ("Tôi hỏi Thiết người lạ ấy trông thế nào.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Thiết bảo: đội nón rộng vành, nói ít, đứng thẳng như cột cờ, và lúc nào cũng kết thúc bằng một tiếng rất lạ.",
     sh(TT(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Anh nhại lại: ô kê.",
     sh(TT(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh', card=ban('“Ô KÊ”', 50)), 'ket'),
    ("Tôi đứng chết lặng, còn ông Hổ, vừa đến, nghe được chữ cuối thì sáng mắt lên.",
     sh(K(x=330, pose='dung', expr='so'), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Ông bảo: ốc à, người này thích ăn ốc, cứ ra chợ ốc mà tìm.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Tôi định giải thích, nhưng ông đã giơ tay lên: người thích ăn ốc thì sớm muộn cũng ra chợ ốc, đó là lẽ trời.",
     sh(HO(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Rồi không ai kịp cản, ông vác ngay một cái thúng ra chợ, đứng cạnh hàng ốc, nhìn chằm chằm từng người mua.",
     sh(HO(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', baskets=[[540, 150, 'THÚNG ỐC', 1]]), 'ket'),
    ("Đến trưa, ông về với một thúng ốc đầy, mười hai người khả nghi, và không có ai đội nón rộng vành.",
     sh(HO(x=540, pose='cam', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh', card=pap('ỐC: 1 THÚNG', 'NGƯỜI KHẢ NGHI: 12', 'NÓN RỘNG VÀNH: 0', fs=36)), 'ket'),
    ("Ngọc Anh nhìn thúng ốc, rồi nhìn tôi: tối nay luộc.",
     sh(NA(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:pho_kinh'), 'ket'),
    # CẢNH 3 – NGỌC ANH THEO DÕI
    ("Đêm ấy cả nhà ăn ốc, ông Hổ vừa khều vừa khẳng định, mai ông sẽ ra chợ ốc lần nữa, vì ông vẫn chưa thua.",
     sh(HO(x=380, pose='ngoi', expr='cuoi', talk=True), NA(x=740, pose='ngoi', expr='cuoi', flip=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Từ hôm ở bến Đông, Ngọc Anh đã tin tôi, và cô có một cách làm việc khiến tôi phải học theo.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Cô không đi tìm người, cô đi tìm những lần người ấy xuất hiện.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Cô hỏi Thiết từng ngày người lạ đến lò, hỏi bà bán nước đầu phố, hỏi cả người lái đò ở bến.",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), TT(x=740, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'lang'),
    ("Bà bán nước nhớ rõ nhất, vì người lạ uống nước mà không bao giờ thổi, lại cứ nhìn lên trời như xem giờ.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Nhìn trời xem giờ, tôi hiểu thói quen ấy, đó là cái thói của người quen nhìn đồng hồ, giờ không có đồng hồ để nhìn.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Rồi cô xếp tất cả lên một tờ giấy, theo ngày và theo giờ.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh', card=dict(type='table', cols=['NGÀY', 'GIỜ', 'NƠI'], rows=[['MÙNG 2', 'THÌN', 'LÒ RÈN'], ['MÙNG 5', 'THÌN', 'LÒ RÈN'], ['MÙNG 8', 'THÌN', 'LÒ RÈN'], ['MÙNG 11', '?', '?']], hl=3)), 'lang'),
    ("Ba ngày một lần, luôn vào giờ Thìn, chưa lần nào sai.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Mùng mười một, tức là sáng mai.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('SÁNG MAI – GIỜ THÌN', 40)), 'cang'),
    ("Tôi hỏi cô học cách ấy ở đâu, cô nhún vai: ở chỗ ngươi, ngươi làm thế với đống lửa bếp quân Tống còn gì.",
     sh(NA(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh'), 'lang'),
    ("Bạn đoán xem, sáng mai người lạ có đến không?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', card=dict(type='choice', a='CÓ ĐẾN', b='KHÔNG ĐẾN')), 'lang'),
    # CẢNH 4 – THẤT BẠI
    ("Sáng hôm sau, chúng tôi chia nhau nấp quanh lò rèn từ lúc gà gáy.",
     sh(K(x=300, pose='dung', expr='gian'), NA(x=540, pose='dung', expr='gian'), HO(x=800, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh', label='GIỜ THÌN'), 'cang'),
    ("Tôi ở sau đống than, Ngọc Anh ngồi hàng nước, còn ông Hổ nấp sau cái thúng ốc hôm qua, vì ông bảo không ai nghi một thúng ốc.",
     sh(HO(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:pho_kinh', baskets=[[540, 150, 'THÚNG ỐC', 1]]), 'ket'),
    ("Ngọc Anh dặn: không ai được nhúc nhích, không ai được nói, dù có chuyện gì xảy ra.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Đúng giờ Thìn, một người đội nón rộng vành rẽ vào đầu phố, bước đều, thẳng lưng.",
     sh(bg='3d:pho_kinh', card=ban('NÓN RỘNG VÀNH', 44)), 'cang'),
    ("Còn hai chục bước nữa.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Mười bước.",
     sh(NA(x=540, pose='ngoi', expr='so', focus=True), bg='3d:pho_kinh'), 'cang'),
    ("Đúng lúc ấy, mùi ốc để qua đêm bốc lên, và ông Hổ hắt xì một cái to như tiếng trống trận.",
     sh(HO(x=540, pose='dung', expr='ngac', focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Người đội nón khựng lại, nhìn về phía cái thúng, quay lưng, và biến vào con ngõ bên cạnh trước khi tôi kịp đứng dậy.",
     sh(K(x=540, pose='di', expr='so', focus=True), bg='3d:pho_kinh'), 'buon'),
    ("Tôi đuổi theo đến cuối ngõ, chỉ còn mấy con gà đang bới đất.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:pho_kinh'), 'buon'),
    ("Ông Hổ chạy đến sau, thở hổn hển, giải thích rằng ông nhịn được tất cả, trừ mùi ốc.",
     sh(HO(x=380, pose='dung', expr='buon', talk=True), K(x=740, pose='dung', expr='buon', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Rồi ông nói thêm một câu làm tôi không giận nổi: ít ra giờ ta biết hắn sợ ốc.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Ngọc Anh không trách ai, cô chỉ gạch ô mùng mười một, ghi thêm: người này biết mình bị theo dõi.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('NGƯỜI NÀY BIẾT MÌNH BỊ THEO DÕI', 34)), 'buon'),
    ("Và lần sau, người ấy sẽ không đến vào giờ Thìn nữa.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'buon'),
    # CẢNH 5 – LÁ THƯ QUỐC NGỮ
    ("Tối hôm ấy, tôi ngồi rất lâu trước tờ giấy trắng.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem', label='TỐI'), 'lang'),
    ("Đuổi theo thì người ấy chạy, vậy thì phải để người ấy tự tìm đến mình.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Tôi cần một bức thư mà ở thế kỷ này, chỉ có đúng một người đọc được.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Cả kinh thành viết chữ Hán, nhưng không ai biết thứ chữ mà mọi đứa trẻ năm 2026 đều học từ lớp một: chữ quốc ngữ, viết bằng mẫu tự La tinh.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=pap('KINH THÀNH: CHỮ HÁN', 'NĂM 2026: CHỮ QUỐC NGỮ', '→ CHỈ 1 NGƯỜI ĐỌC ĐƯỢC', fs=34)), 'cang'),
    ("Tôi viết bằng thứ chữ ấy, để dù ai có nhặt được, cũng chỉ thấy những nét móc ngoằn ngoèo vô nghĩa.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Tôi viết thật ngắn, vì người đọc thư lén thường không có nhiều thời gian.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Tôi cũng từ năm 2026, tôi không đuổi theo nữa, gặp tôi ở sân chùa trên gò, lúc nào anh muốn.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=ban('“TÔI CŨNG TỪ NĂM 2026…”', 40)), 'cang'),
    ("Ông Hổ ghé đầu nhìn, rồi phán: chữ này giống con giun bò, người đọc được chắc phải giỏi lắm.",
     sh(HO(x=380, pose='cui', expr='ngac', talk=True), K(x=740, pose='ngoi_giay', expr='cuoi', flip=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Ngọc Anh cầm lên, xoay ngang xoay dọc, rồi bắt tôi hứa sau này phải dạy cô thứ chữ giun bò ấy.",
     sh(NA(x=540, pose='cam', prop='giay', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Sáng hôm sau, tôi gửi Thiết, dặn: ai đến lấy đồ rèn, kẹp lá thư này vào giữa.",
     sh(K(x=380, pose='cam', prop='giay', expr='gian', talk=True), TT(x=740, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'lang'),
    # CẢNH 6 – THƯ TRẢ LỜI
    ("Ba ngày sau, không vào giờ Thìn mà vào lúc chạng vạng, cái trục sắt đã có người lấy.",
     sh(TT(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem', label='BA NGÀY SAU'), 'cang'),
    ("Thiết đưa lại cho tôi lá thư, gấp làm tư, nhưng không phải lá thư tôi viết.",
     sh(TT(x=380, pose='cam', prop='giay', expr='gian'), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Bên dưới dòng chữ của tôi là mấy dòng chữ quốc ngữ khác, nét viết nhỏ, nghiêng, đều tăm tắp.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Đó là nét chữ của người đã viết bút bi suốt nhiều năm, chứ không phải người cầm bút lông.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Tôi biết anh là ai, Khải.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh_dem', card=ban('“TÔI BIẾT ANH LÀ AI, KHẢI.”', 40)), 'cang'),
    ("Tôi chưa bao giờ nói tên mình với Thiết bằng chữ ấy, càng chưa bao giờ ký tên.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Dòng thứ hai: đừng tìm ở sân chùa, hãy tìm cái ba lô của anh, nó không ở chỗ tôi, nó ở chỗ người đang bị xét.",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=pap('“BA LÔ CỦA ANH”', '“KHÔNG Ở CHỖ TÔI”', '“Ở CHỖ NGƯỜI ĐANG BỊ XÉT”', fs=34)), 'cang'),
    ("Người đang bị xét, chỉ có một người: vị quan bến Đông.",
     sh(K(x=330, pose='dung', expr='so'), NA(x=740, pose='dung', expr='so', flip=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Ông ta đã bị tước ấn, đang bị giữ chờ triều đình xét tiếp, và tất cả đồ đạc trong phủ ông ta đều đã bị niêm phong.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Nghĩa là cái ba lô năm 2026 của tôi đang nằm đâu đó trong một căn kho có giấy niêm của triều đình.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh_dem', card=ban('BA LÔ 2026 – TRONG KHO NIÊM PHONG?', 34)), 'cang'),
    ("Còn dòng cuối cùng, chỉ có một chữ, viết hoa, gạch chân hai lần.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Ô kê.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh_dem', card=ban('OK.', 60)), 'cang'),
    ("Theo bạn, trong cái ba lô năm 2026 của Khải có thứ gì nguy hiểm nhất, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'ket'),
]

PARA_STARTS = ('Thiết, thợ rèn đã cùng tôi', 'Tôi hỏi Thiết người lạ', 'Từ hôm ở bến Đông, Ngọc Anh', 'Sáng hôm sau, chúng tôi chia nhau', 'Tối hôm ấy, tôi ngồi rất lâu', 'Ba ngày sau, không vào giờ Thìn')
CHOICE_STARTS = ('Bạn đoán xem, sáng mai',)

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
        end_next='TẬP 43: THỨ ĐÁNH RƠI BÊN SÔNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
