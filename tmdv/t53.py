#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 53: Ngày hai bên bàn xong (HỒI 3, tmdv/DAN_Y_HOI_3.md t54 + mở t55).

Kiến thức qua hành động: cọc đo nước (chỗ nước lặng, đóng sâu tới đất cứng, dây néo, vạch đều, ghi giờ); đọc tốc độ lên nhanh dần (2-2-3 vạch/canh);
cảnh báo hiệu quả = người được tin + thứ ai cũng thấy. THẤT BẠI: Hổ cắm cọc chỗ bùn non nước xiết → cọc nghiêng, đo sai; Khải hô cả chợ không ai tin.
Sử: cuộc bàn bạc 1084 ở Vĩnh Bình diễn ra đúng như sử (chỉ nói 'hai bên ngồi lại định đường biên'; đã kiểm ≥2 nguồn, TAP.md). Khải đứng xa ngoài chợ, không vào trại.
Nước lên ở chợ biên, người chú trong làng Ngọc Anh mất khi đắp đê: HƯ CẤU, không gắn năm/sự kiện có thật. Không ai bị hại trên hình.
Lưu ý liên tục: Phong rơi 1073, Khải 1075, Lam 1077 – cả ba mùa nước lớn.
"""
import json, sys

EP = 53
JOB = 'tmdv-t53'
TITLE = 'Ngày hai bên bàn xong'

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
BN = lambda **kw: dict(dict(id='ongdo', name='BÀ BÁN NƯỚC'), **kw)
D = '3d:de_song'
T = '3d:trai_tong_ngay'

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và sáng nay, lần đầu tiên sau chín năm, tôi thấy nước sông lên nhanh đến mức có thể đo bằng mắt.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=D, label='BẾN CHỢ BIÊN – NĂM 1084'), 'cang'),
    ("Tập trước, Phong đốt cuốn sách lịch sử trong một nồi đất, và Lam hỏi vì sao cả ba người xuyên không chúng tôi đều rơi xuống sông vào mùa nước lớn.",
     sh(LA(x=540, pose='dung', expr='so', focus=True), bg='3d:ben_dem', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – NƯỚC LÊN
    ("Mấy đêm liền mưa trên thượng nguồn, sáng ra, bậc đá cuối cùng của bến chợ đã chìm dưới nước đục.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg=D), 'cang'),
    ("Người buôn vẫn bày hàng sát mép nước như mọi ngày, muối, gạo, vải, giấy, vì ai cũng bảo mọi năm nước chỉ lên đến đây là cùng.",
     sh(BN(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg=D, baskets=[[300, 160, 'MUỐI', .7], [780, 160, 'GẠO', .7]]), 'lang'),
    ("Lam đứng nhìn dòng nước rất lâu, rồi nói khẽ: mẹ tôi cũng từng bảo như thế.",
     sh(LA(x=540, pose='dung', expr='buon', talk=True, focus=True), bg=D), 'buon'),
    ("Phong nhìn mặt nước, thấy cả những cành cây, những bó rạ trôi qua rất nhanh, dấu hiệu nước trên nguồn đang đổ về.",
     sh(PH(x=540, pose='chi', expr='so', focus=True), bg=D), 'cang'),
    ("Mọi năm không có nghĩa là năm nay, và thứ đáng sợ nhất của lũ không phải nước sâu, mà là nước lên nhanh trong khi người ta không biết nó nhanh đến đâu.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=D, card=ban('ĐÁNG SỢ: NƯỚC LÊN NHANH MÀ KHÔNG AI BIẾT', 30)), 'cang'),
    # CẢNH 2 – CỌC ĐO NƯỚC + THẤT BẠI
    ("Tôi đề nghị cắm một cây cọc đo nước, khắc vạch, cứ mỗi canh giờ xem nước lên đến vạch nào.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Một lần nhìn chỉ cho biết nước đang ở đâu, còn nhiều lần nhìn cách đều nhau mới cho biết nước đang đi nhanh hay chậm.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D, card=pap('NHÌN 1 LẦN: NƯỚC Ở ĐÂU', 'NHÌN NHIỀU LẦN: NƯỚC NHANH CỠ NÀO', fs=32)), 'lang'),
    ("Ông Hổ xung phong vác cây tre dài nhất chợ, cắm phập xuống chỗ nước sâu ngang gối, khắc vạch bằng con dao ăn cơm của mình.",
     sh(HO(x=540, pose='cam', expr='cuoi', focus=True), bg=D), 'ket'),
    ("Một canh giờ sau ra xem, cây cọc đã nghiêng hẳn sang một bên, các vạch khắc chỉ lung tung lên trời.",
     sh(HO(x=540, pose='dung', expr='ngac', focus=True), bg=D, card=ban('CỌC NGHIÊNG – ĐO SAI', 42)), 'buon'),
    ("Chỗ ông cắm là bùn non, dòng nước xiết đẩy chân cọc trôi dần, và một cây cọc nghiêng thì vạch nào cũng đọc sai.",
     sh(K(x=540, pose='cui', expr='buon', focus=True), bg=D), 'buon'),
    ("Ông Hổ cãi: cây cọc nghiêng là vì nó sợ nước, giống tôi.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    ("Lần thứ hai, chúng tôi làm đúng: chọn chỗ nước lặng sau một mỏm đá, đóng cọc sâu đến đất cứng, buộc thêm hai dây néo vào gốc cây trên bờ.",
     sh(K(x=380, pose='cam', expr='gian'), PH(x=740, pose='cam', expr='gian', flip=True), bg=D, card=pap('NƯỚC LẶNG', 'ĐÓNG SÂU ĐẾN ĐẤT CỨNG', 'HAI DÂY NÉO', fs=36)), 'lang'),
    ("Ngọc Anh khắc vạch đều nhau, mỗi vạch cách nhau đúng một đốt ngón tay, và ghi giờ vào sổ.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg=D), 'lang'),
    ("Lam đứng cạnh, lặng lẽ cầm cái bình nước có đục lỗ nhỏ mà Lam tự làm từ hồi mới đến, nước nhỏ giọt hết một bình là tròn một canh, thay cho chiếc đồng hồ đã chết của tôi.",
     sh(LA(x=540, pose='cam', expr='gian', focus=True), bg=D, card=ban('BÌNH NHỎ GIỌT – ĐO MỘT CANH', 38)), 'lang'),
    ("Ông Hổ thì được giao việc quan trọng nhất: ngồi canh cây cọc, và không được ăn gì trong lúc canh, vì lần trước ông ăn xong là quên mất mình canh cái gì.",
     sh(HO(x=540, pose='ngoi', expr='buon', focus=True), bg=D), 'ket'),
    # CẢNH 3 – TÍNH TỐC ĐỘ
    ("Sau ba canh giờ, số liệu hiện ra trên sổ của Ngọc Anh.",
     sh(NA(x=540, pose='cam', prop='so', expr='gian', focus=True), bg=D, card=dict(type='table', cols=['CANH', 'VẠCH'], rows=[['1', '2'], ['2', '4'], ['3', '7']], hl=2)), 'cang'),
    ("Canh đầu lên hai vạch, canh sau lên hai vạch nữa, canh thứ ba lên hẳn ba vạch, nước không chỉ lên, mà còn lên nhanh dần.",
     sh(K(x=540, pose='chi', expr='so', talk=True, focus=True), bg=D), 'cang'),
    ("Từ mặt nước đến chỗ bày hàng còn chừng mười vạch, nếu cứ nhanh dần như thế, chưa đến tối nước đã tràn vào chợ.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=D, card=pap('CÒN ~10 VẠCH', 'LÊN NHANH DẦN', '→ TỐI TRÀN VÀO CHỢ', fs=36)), 'cang'),
    ("Lam nhìn con số, tay run lên: năm 2026, nếu có ai ngồi đếm vạch như thế này ở làng tôi, mẹ tôi đã có thêm nửa ngày để đi.",
     sh(LA(x=540, pose='dung', expr='buon', talk=True, focus=True), bg=D), 'buon'),
    ("Nếu là bạn, thấy nước lên nhanh dần, bạn sẽ báo cho cả chợ ngay, hay đợi thêm một canh nữa cho chắc?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=D, card=dict(type='choice', a='BÁO NGAY', b='ĐỢI THÊM')), 'lang'),
    # CẢNH 4 – BÁO CHỢ
    ("Chúng tôi không đợi.",
     sh(K(x=330, pose='di', expr='gian'), LA(x=740, pose='di', expr='gian', flip=True), bg=T), 'cang'),
    ("Nhưng một người lạ đi khắp chợ hô nước sắp lên, thì chẳng ai tin, người ta chỉ cười rồi quay đi.",
     sh(K(x=540, pose='chi', expr='so', talk=True, focus=True), bg=T), 'buon'),
    ("Một ông bán vải còn bảo tôi: cậu là người chép sổ, lo chép sổ đi, nước sông để người sông lo.",
     sh(dict(dict(id='tongdan', name='ÔNG BÁN VẢI'), x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg=T), 'ket'),
    ("Tôi đã mang cả một bảng số ra, mà không thuyết phục nổi một người, vì với họ tôi chỉ là một người lạ nói những điều lạ.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg=T), 'buon'),
    ("Ngọc Anh nghĩ khác: cô không đi hô, cô đến gặp bà bán nước đầu chợ, người đã bán nước ở đây hai mươi năm, ai cũng nghe lời bà.",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), BN(x=740, pose='dung', expr='gian', flip=True), bg=T), 'lang'),
    ("Cô dắt bà ra tận cây cọc, chỉ cho bà từng vạch, để chính mắt bà thấy nước lên trong lúc hai người đứng nói chuyện.",
     sh(NA(x=380, pose='chi', expr='gian'), BN(x=740, pose='dung', expr='ngac', flip=True), bg=D), 'lang'),
    ("Bà bán nước nhìn một lúc, rồi quay về chợ, gõ vào cái nồi đồng ba tiếng, và cả chợ bắt đầu dọn hàng lên chỗ cao.",
     sh(BN(x=540, pose='cam', expr='gian', talk=True, focus=True), bg=T), 'cang'),
    ("Người già dắt trẻ con lên trước, đàn ông khiêng hàng sau, thuyền được kéo lên bờ và buộc chặt vào gốc cây.",
     sh(bg=T, card=pap('NGƯỜI GIÀ, TRẺ EM LÊN TRƯỚC', 'HÀNG HÓA SAU', 'THUYỀN KÉO LÊN, BUỘC CHẶT', fs=32)), 'lang'),
    ("Lời cảnh báo tốt nhất không phải lời nói to nhất, mà là lời đến từ người mà ai cũng tin, kèm theo thứ ai cũng tận mắt thấy được.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg=T, card=pap('NGƯỜI AI CŨNG TIN', '+ THỨ AI CŨNG THẤY', fs=40)), 'lang'),
    ("Ông Hổ giúp khiêng hai mươi bao muối lên gò, và theo lời ông kể lại, ông chỉ nếm thử mỗi bao một chút để chắc là muối không bị ướt.",
     sh(HO(x=540, pose='cam', expr='cuoi', focus=True), bg=T, baskets=[[540, 160, 'MUỐI', 1]]), 'ket'),
    # CẢNH 5 – NGÀY BÀN XONG
    ("Chiều hôm ấy, nước tràn qua chỗ bày hàng cũ, đúng như cây cọc báo trước, nhưng trên bãi chỉ còn lại mấy cái sạp tre trống không.",
     sh(bg=D, card=ban('NƯỚC TRÀN – CHỢ ĐÃ DỌN LÊN CAO', 36)), 'lang'),
    ("Cũng chiều hôm ấy, từ phía trại, chúng tôi thấy đoàn người của phía ta cưỡi ngựa đi ra, thong thả, không vội vàng.",
     sh(K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='gian', flip=True), bg=T), 'cang'),
    ("Chúng tôi đứng rất xa, ngoài chợ, đúng như đã hứa, không bước lại gần.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=T), 'lang'),
    ("Cuộc bàn bạc năm 1084 ở trại Vĩnh Bình đã diễn ra, đúng như sử chép, hai bên ngồi lại định đường biên, không có lá thư giả nào chen vào.",
     sh(bg=T, card=ban('1084 – VĨNH BÌNH – ĐÚNG NHƯ SỬ CHÉP', 34)), 'lang'),
    ("Sử chỉ chép vài dòng về cuộc bàn bạc ấy, và đó là vài dòng mà chúng tôi đã cố hết sức để giữ nguyên.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=T), 'lang'),
    ("Không ai biết có một bao muối thừa, một tờ giấy trắng, một cuốn sách đã cháy, và như thế là đúng.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg=T), 'lang'),
    # CẢNH 6 – LAM KHÓC
    ("Lam ngồi xuống bậc đất trên gò, nhìn đoàn người đi xa dần, và lần đầu tiên, Lam khóc.",
     sh(LA(x=540, pose='ngoi', expr='buon', focus=True), bg=T), 'buon'),
    ("Không phải khóc vì thua, Lam nói, mà vì bảy năm nay tôi sống với một hy vọng, và hôm nay tôi phải buông nó ra.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=T), 'buon'),
    ("Ngọc Anh ngồi xuống cạnh Lam, rất lâu không nói gì, chỉ để Lam dựa vào vai mình.",
     sh(NA(x=380, pose='ngoi', expr='buon'), LA(x=740, pose='ngoi', expr='buon', flip=True), bg=T), 'buon'),
    ("Rồi cô kể: năm cô mười tuổi, một người chú trong làng đi đắp đê mùa lũ và không trở về, cô đã từng ước có ai đó biết trước để giữ chú ở nhà.",
     sh(NA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=T), 'buon'),
    ("Hôm nay, có một cái chợ được dọn lên cao trước khi nước đến, và người đếm từng vạch nước ấy là cô, Lam ạ.",
     sh(NA(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg=T), 'lang'),
    ("Lam không cứu được mẹ, nhưng hôm nay Lam đã giúp cả một cái chợ.",
     sh(LA(x=540, pose='ngoi', expr='buon', focus=True), bg=T), 'buon'),
    ("Bà bán nước đi lên gò, mang cho Lam một bát nước chè nóng, không lấy tiền, bảo đó là chè của người đã cứu hàng cho cả chợ.",
     sh(BN(x=380, pose='cam', prop='bat', expr='cuoi'), LA(x=740, pose='ngoi', expr='ngac', flip=True), bg=T), 'lang'),
    ("Ông bán vải sáng nay cười tôi cũng lên gò, ôm theo mấy súc vải khô ráo, gật đầu với Lam một cái thật sâu.",
     sh(dict(dict(id='tongdan', name='ÔNG BÁN VẢI'), x=540, pose='chao', expr='cuoi', focus=True), bg=T), 'lang'),
    ("Lam cầm bát chè, nước mắt vẫn chảy, nhưng lần này là cười.",
     sh(LA(x=540, pose='ngoi', prop='bat', expr='cuoi', focus=True), bg=T), 'lang'),
    # CẢNH 7 – NGÀY RƠI XUỐNG
    ("Phong đứng xa một chút, khẽ nói với tôi: chín năm tôi giữ cuốn sách để biết trước mọi chuyện, còn Lam chỉ cần một cây tre và một cuốn sổ.",
     sh(PH(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg=T), 'lang'),
    ("Biết trước tương lai không phải điều quý nhất, quý nhất là biết nhìn kỹ thứ đang xảy ra ngay trước mắt.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg=T, card=ban('NHÌN KỸ THỨ ĐANG XẢY RA TRƯỚC MẮT', 32)), 'lang'),
    ("Tối đó, bốn người chúng tôi ngồi quanh bếp than của ông Hổ, và Lam lại hỏi câu hỏi của đêm trước.",
     sh(K(x=280, pose='ngoi', expr='gian'), PH(x=540, pose='ngoi', expr='gian'), LA(x=800, pose='ngoi', expr='gian', flip=True), bg='3d:ben_dem'), 'cang'),
    ("Lần này, chúng tôi lần lượt kể lại ngày mình rơi xuống.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:ben_dem'), 'cang'),
    ("Phong rơi xuống sông năm 1073, giữa mùa nước lớn, sau một đêm mưa dài.",
     sh(PH(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:ben_dem', card=ban('PHONG – 1073 – MÙA NƯỚC LỚN', 36)), 'cang'),
    ("Tôi rơi xuống sông Cầu, rồi tỉnh dậy ở năm 1075, cũng vào một ngày nước sông lên cao.",
     sh(K(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='3d:ben_dem', card=ban('KHẢI – 1075 – MÙA NƯỚC LỚN', 36)), 'cang'),
    ("Lam rơi xuống năm 1077, mùa hè, khi nước sông lên cao nhất.",
     sh(LA(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='3d:ben_dem', card=ban('LAM – 1077 – MÙA NƯỚC LỚN', 36)), 'cang'),
    ("Cứ hai năm lại có một người, năm 1073, năm 1075, năm 1077, như thể có một cánh cửa mở ra theo nhịp.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:ben_dem', card=pap('1073 → 1075 → 1077', 'CỨ 2 NĂM 1 NGƯỜI?', fs=40)), 'cang'),
    ("Ngọc Anh, người vẫn im lặng nãy giờ, đặt tay lên túi áo, nơi cô vẫn cất mảnh giấy ba chữ mà cô chưa bao giờ mở ra.",
     sh(NA(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:ben_dem'), 'cang'),
    ("Nếu cánh cửa ấy có thật, thì có thể nó đã mở ra ở những mùa nước sau đó, chỉ là không ai biết ai đã đi qua, và đi về hướng nào.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:ben_dem'), 'cang'),
    ("Theo bạn, cánh cửa ấy chỉ mở một chiều, hay còn một con đường về, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:ben_dem'), 'ket'),
]

PARA_STARTS = ('Mấy đêm liền mưa trên thượng nguồn', 'Tôi đề nghị cắm một cây cọc', 'Sau ba canh giờ, số liệu', 'Chúng tôi không đợi.', 'Chiều hôm ấy, nước tràn', 'Lam ngồi xuống bậc đất', 'Tối đó, bốn người chúng tôi')
CHOICE_STARTS = ('Nếu là bạn, thấy nước lên nhanh dần',)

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
        end_next='TẬP 54: CÁNH CỬA', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
