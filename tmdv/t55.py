#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 55: Ba chữ (KẾT HỒI 3, DAN_Y_HOI_3 t55–56 phần 2).

Kiến thức qua hành động: đọc VẾT LŨ CŨ (vệt bùn trên thân cây) để chọn chỗ đứng; mức an toàn = vết cao nhất + thêm một người đứng;
chỗ đứng phải có ĐƯỜNG LUI luôn khô (gò cao giữa bãi bị lạch cắt → thành đảo). THẤT BẠI: Khải chọn gò giữa bãi, Hổ hỏi "về bằng đường nào".
Đêm rằm: không ai xuống nước; Lam biến mất trong sương, dấu chân dừng giữa cát khô cách mép nước 20 bước (không gợi chết đuối); để lại tấm pin cho Khải.
Mảnh giấy 3 chữ của Ngọc Anh: "CỨ VỀ ĐI." – Khải viết: "TÔI Ở LẠI." Cuối: điện thoại Khải sáng lại sau 7 năm, 1 tin nhắn chưa đọc từ LAM. HẾT HỒI 3.
Toàn bộ là HƯ CẤU, không có sự kiện lịch sử mới.
"""
import json, sys

EP = 55
JOB = 'tmdv-t55'
TITLE = 'Ba chữ'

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
N = '3d:de_song_dem'

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và đêm nay, đêm rằm mùa nước lớn năm 1084, tôi đứng trên một bãi bồi, cách cánh cửa có thể đưa tôi về nhà chừng hai mươi bước chân.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=N, label='ĐÊM RẰM – BÃI BỒI'), 'cang'),
    ("Tập trước, chúng tôi tìm ra cả ba người xuyên không đều rơi xuống sông vào một đêm rằm mùa lũ, và Lam quyết định sẽ đi.",
     sh(LA(x=540, pose='dung', expr='gian', focus=True), bg='3d:ben_dem', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – CHỌN CHỖ ĐỨNG
    ("Chín ngày trước đêm rằm, chúng tôi ngược lên bãi bồi nơi Lam tỉnh dậy năm 1077, để chọn chỗ đứng.",
     sh(K(x=330, pose='di', expr='gian'), LA(x=740, pose='di', expr='gian', flip=True), bg=D, label='9 NGÀY TRƯỚC'), 'lang'),
    ("Bãi bồi rộng và phẳng, cát mịn, lau sậy mọc thành từng đám, nhìn yên bình đến mức khó tin rằng mùa lũ nào nó cũng chìm dưới nước.",
     sh(bg=D, card=ban('BÃI BỒI – MÙA CẠN', 44)), 'lang'),
    ("Luật của chúng tôi vẫn như cũ: không ai xuống nước, chỉ đứng trên chỗ cao mà quan sát.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Nhưng chỗ nào là đủ cao, khi nước đêm rằm có thể lên hơn mọi năm?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=D), 'cang'),
    ("Ngọc Anh chỉ cho tôi những vệt bùn khô bám quanh thân cây ven bãi, cao ngang ngực người.",
     sh(NA(x=540, pose='chi', expr='gian', focus=True), bg=D, card=ban('VẾT BÙN TRÊN THÂN CÂY', 42)), 'lang'),
    ("Đó là vết lũ cũ, nước lên đến đâu thì để lại một lớp bùn đến đó, như một cây cọc đo nước mà con sông tự khắc.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Có cây vết bùn thấp, có cây vết bùn cao, vì mỗi trận lũ lên một mức, và cây càng già thì càng nhớ được nhiều trận.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=D), 'lang'),
    ("Ông Hổ cũng xem một thân cây rất kỹ, rồi tuyên bố cây này từng bị lũ lên đến tận ngọn, vì ông thấy trên ngọn có một tổ chim bằng bùn.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    ("Vết cao nhất trên các thân cây, lại cộng thêm cho chắc một quãng bằng người đứng, đó là mức chúng tôi không bao giờ được đứng thấp hơn.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg=D, card=pap('VẾT LŨ CAO NHẤT', '+ THÊM 1 NGƯỜI ĐỨNG', '→ MỨC AN TOÀN', fs=38)), 'lang'),
    # THẤT BẠI
    ("Tôi chọn một gò đất nhô cao giữa bãi, cao hơn vết lũ cả một sải tay, và tự hào gọi nó là đài quan sát.",
     sh(K(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg=D), 'lang'),
    ("Ông Hổ ra đứng thử, rồi hỏi một câu khiến tôi lạnh người: nước lên rồi thì ta đi về bằng đường nào?",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg=D), 'ket'),
    ("Sau lưng gò đất là một con lạch cạn, nước lên một chút thôi là gò thành một hòn đảo, và chúng tôi sẽ bị kẹt giữa dòng lũ suốt đêm.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=D, card=ban('GÒ CAO – NHƯNG BỊ NƯỚC BAO QUANH', 34)), 'cang'),
    ("Chỗ đứng an toàn không chỉ cần cao, mà còn phải có đường lui lúc nào cũng nằm trên mặt nước.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg=D, card=pap('CAO HƠN VẾT LŨ', '+ ĐƯỜNG LUI LUÔN KHÔ', fs=40)), 'lang'),
    ("Chúng tôi dời lên mép đồi phía sau, nối liền với đường đất, xa hơn, khó nhìn hơn, nhưng đêm có chuyện gì thì cả nhóm vẫn lui về được.",
     sh(K(x=330, pose='di', expr='gian'), HO(x=740, pose='di', expr='cuoi', flip=True), bg=D), 'lang'),
    ("Ông Hổ được khen là người cứu cả nhóm, và ông đòi được thưởng bằng hai nắm cơm thay vì một.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg=D), 'ket'),
    # CẢNH 2 – CHIA TAY
    ("Tôi thưởng ông thật, vì một câu hỏi đúng lúc đáng giá hơn cả một cái gò đẹp.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg=D), 'lang'),
    ("Những ngày còn lại, Lam đi khắp chợ biên, dạy bà bán nước và mấy người buôn cách cắm cọc, cách đếm vạch, cách đo một canh bằng bình nhỏ giọt.",
     sh(LA(x=380, pose='chi', expr='cuoi', talk=True), dict(dict(id='ongdo', name='BÀ BÁN NƯỚC'), x=740, pose='dung', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Lam bảo: nếu tôi đi được, thì những thứ này ở lại, còn nếu tôi không đi được, thì tôi ở lại cùng chúng.",
     sh(LA(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Bà bán nước không hiểu đi là đi đâu, bà chỉ dúi vào tay Lam một gói chè khô, bảo đi đường xa thì mang theo mà uống.",
     sh(dict(dict(id='ongdo', name='BÀ BÁN NƯỚC'), x=540, pose='cam', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Phong đưa cho Lam hộp diêm với que diêm cuối cùng, bảo: về đến nơi, thắp giúp tôi một nén hương cho bố mẹ tôi.",
     sh(PH(x=380, pose='cam', expr='buon', talk=True), LA(x=740, pose='dung', expr='buon', flip=True), bg=D), 'buon'),
    ("Ông Hổ thì đưa một nắm cơm gói lá chuối, dặn đi dặn lại: nghìn năm sau mà người ta bắt trả tiền cơm, thì cứ nói là cơm của Hổ.",
     sh(HO(x=380, pose='cam', expr='buon', talk=True), LA(x=740, pose='dung', expr='cuoi', flip=True), bg=D), 'ket'),
    ("Còn Ngọc Anh, cô viết cho Lam một trang chữ quốc ngữ, cách làm giếng lọc ngược, để Lam mang theo nếu có ngày cần.",
     sh(NA(x=380, pose='cam', prop='giay', expr='gian'), LA(x=740, pose='dung', expr='cuoi', flip=True), bg=D), 'lang'),
    # CẢNH 3 – ĐÊM RẰM
    ("Lam ôm từng người một, đến lượt tôi thì Lam nói nhỏ: anh đã giữ được lịch sử, giờ đến lượt anh giữ lấy mình.",
     sh(LA(x=380, pose='dung', expr='buon', talk=True), K(x=740, pose='dung', expr='buon', flip=True), bg=D), 'buon'),
    ("Đêm rằm, trăng lên tròn và to như đêm Lam kể trong nhật ký, nước sông dâng lên, đục ngầu, chảy xiết.",
     sh(bg=N, card=ban('ĐÊM RẰM – NƯỚC LỚN NHẤT MÙA', 36)), 'cang'),
    ("Cả năm chúng tôi đứng trên mép đồi, có đuốc, có dây buộc vào gốc cây, ông Hổ canh đường lui.",
     sh(K(x=280, pose='dung', expr='gian'), NA(x=540, pose='dung', expr='gian'), PH(x=800, pose='dung', expr='gian', flip=True), bg=N), 'cang'),
    ("Chúng tôi thay nhau nhìn xuống bãi, cứ mỗi lần bình nước nhỏ giọt cạn, Ngọc Anh lại ghi một dòng: mức nước, trăng, gió.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg=N), 'lang'),
    ("Lam đứng ở mép dưới cùng của chỗ an toàn, đúng vạch chúng tôi đã cắm, không bước thêm một bước nào.",
     sh(LA(x=540, pose='dung', expr='gian', focus=True), bg=N), 'cang'),
    ("Gần nửa đêm, sương từ mặt sông bốc lên, dày đến mức tôi không nhìn thấy bàn tay mình.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=N), 'cang'),
    ("Điện thoại của Lam bỗng sáng lên, màn hình nhấp nháy những con số ngày tháng chạy lung tung, rồi dừng ở một năm: 2026.",
     sh(LA(x=540, pose='cam', prop='dt', expr='so', focus=True), bg=N, card=ban('MÀN HÌNH: 2026', 46)), 'cang'),
    ("Trên trời, trăng vẫn tròn, nhưng quanh nó có một vầng sáng mờ, thứ mà ở năm 2026 người ta gọi là quầng trăng, do hơi nước trong sương làm ánh trăng tỏa ra.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=N, card=ban('QUẦNG TRĂNG – DO HƠI NƯỚC', 38)), 'lang'),
    ("Tôi biết quầng trăng chẳng có gì kỳ lạ, nhưng đêm ấy, tôi không giải thích được vì sao chiếc điện thoại lại hiện lên năm 2026.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=N), 'cang'),
    ("Lam quay lại nhìn chúng tôi, lần cuối, rồi cúi xuống viết lên mặt cát khô mấy chữ in hoa.",
     sh(LA(x=540, pose='cui', expr='cuoi', focus=True), bg=N), 'cang'),
    ("Tôi về dựng cọc đo nước.",
     sh(bg=N, card=ban('“TÔI VỀ DỰNG CỌC ĐO NƯỚC”', 38)), 'buon'),
    ("Sương trùm kín bãi bồi, tôi nắm chặt sợi dây, gọi tên Lam, không có tiếng trả lời.",
     sh(K(x=540, pose='cam', expr='so', talk=True, focus=True), bg=N), 'cang'),
    # CẢNH 4 – SƯƠNG TAN
    ("Sợi dây vẫn buộc chặt vào gốc cây, đầu kia trong tay tôi, căng và nằm yên, không ai kéo, không ai giật.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg=N), 'cang'),
    ("Khi sương tan, gần sáng, trên bãi cát chỉ còn hàng chữ in hoa, và một hàng dấu chân.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg=D, label='RẠNG SÁNG'), 'cang'),
    ("Hàng dấu chân không dẫn xuống sông, nó dừng lại giữa bãi cát khô, cách mép nước hơn hai mươi bước, như thể người đi đã bước vào một chỗ nào đó không có trên mặt đất.",
     sh(K(x=540, pose='chi', expr='so', focus=True), bg=D, card=pap('DẤU CHÂN DỪNG GIỮA CÁT KHÔ', 'CÁCH MÉP NƯỚC 20 BƯỚC', fs=36)), 'cang'),
    ("Tôi đã từng đọc dấu chân để đuổi theo Lam, và đây là lần đầu tôi gặp một hàng dấu chân không có điểm kết thúc.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg=D), 'buon'),
    ("Chỗ dấu chân cuối cùng, có một tấm pin mặt trời gập lại ngay ngắn, kèm mảnh giấy chữ in hoa: cho anh Khải, để điện thoại sáng lại.",
     sh(K(x=540, pose='cam', expr='buon', focus=True), bg=D, card=ban('“CHO ANH KHẢI – ĐỂ ĐIỆN THOẠI SÁNG LẠI”', 30)), 'buon'),
    ("Lam đã đi, hay Lam chỉ đi đâu đó, chúng tôi không biết, và tôi đã hứa với chính mình sẽ không vội tin điều mình muốn tin.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg=D), 'buon'),
    ("Theo bạn, Lam đã về được năm 2026 chưa?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg=D, card=dict(type='choice', a='ĐÃ VỀ', b='CHƯA')), 'lang'),
    # CẢNH 5 – BA CHỮ
    ("Tôi đã không bước về phía sương mù, dù cánh cửa, nếu có, ở ngay đó, hai mươi bước chân.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg=D), 'buon'),
    ("Ngọc Anh đứng cạnh tôi suốt đêm, và đến lúc ấy, cô mới lấy ra mảnh giấy ba chữ mà cô giấu từ bảy năm trước.",
     sh(NA(x=540, pose='cam', prop='giay', expr='buon', focus=True), bg=D), 'buon'),
    ("Cô bảo: em viết nó cái năm em biết anh đến từ một nơi rất xa, định bụng có ngày anh tìm được đường về thì đưa anh.",
     sh(NA(x=540, pose='cam', prop='giay', expr='buon', talk=True, focus=True), bg=D), 'buon'),
    ("Tôi mở ra, nét chữ quốc ngữ đầu tiên cô học được, còn run run.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg=D), 'cang'),
    ("Tôi đã đoán ba chữ ấy cả trăm lần, trong những đêm trực ở vọng lâu, những ngày đi kiểm kho lương, và chưa lần nào tôi đoán đúng.",
     sh(K(x=540, pose='cam', prop='giay', expr='buon', focus=True), bg=D), 'buon'),
    ("Cứ về đi.",
     sh(bg=D, card=ban('“CỨ VỀ ĐI.”', 56)), 'buon'),
    ("Bảy năm, cô giữ ba chữ ấy, ba chữ để tôi được đi mà không phải áy náy.",
     sh(K(x=540, pose='cam', prop='giay', expr='buon', focus=True), bg=D), 'buon'),
    ("Tôi mượn cây bút của cô, viết thêm ba chữ vào bên dưới, rồi gấp lại, đặt vào tay cô.",
     sh(K(x=380, pose='cam', prop='giay', expr='gian'), NA(x=740, pose='dung', expr='buon', flip=True), bg=D), 'lang'),
    ("Tôi ở lại.",
     sh(bg=D, card=ban('“TÔI Ở LẠI.”', 56)), 'lang'),
    ("Ngọc Anh đọc, không nói gì, chỉ cúi đầu, và ông Hổ đứng sau lưng chúng tôi quay mặt đi, giả vờ bảo sương sớm làm cay mắt.",
     sh(NA(x=380, pose='dung', expr='cuoi'), HO(x=740, pose='dung', expr='buon', flip=True), bg=D), 'buon'),
    ("Phong vỗ vai tôi: vậy là nghìn năm nay, ở đây có thêm hai người không về.",
     sh(PH(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg=D), 'lang'),
    # CẢNH 6 – ĐIỆN THOẠI SÁNG
    ("Chúng tôi dọn đuốc, cuộn dây, xóa đi vạch đứng đã cắm trên đồi, nhưng không ai nỡ xóa hàng chữ của Lam trên cát.",
     sh(K(x=330, pose='cam', expr='buon'), PH(x=740, pose='cam', expr='buon', flip=True), bg=D), 'buon'),
    ("Đến mùa lũ tới, con sông sẽ tự xóa nó, như xóa mọi dấu chân trên bãi bồi này.",
     sh(bg=D, card=ban('“TÔI VỀ DỰNG CỌC ĐO NƯỚC”', 38)), 'buon'),
    ("Trưa hôm ấy, trên thuyền của Phong, tôi mở tấm pin mặt trời của Lam, nối vào chiếc điện thoại đã nằm im bảy năm dưới đáy rương.",
     sh(K(x=540, pose='ngoi', prop='dt', expr='gian', focus=True), bg=D), 'cang'),
    ("Một canh giờ, rồi hai canh giờ, không có gì xảy ra, ông Hổ bắt đầu bảo tôi đem phơi cả cái rương cho khỏe.",
     sh(HO(x=380, pose='ngoi', expr='cuoi', talk=True), K(x=740, pose='ngoi', prop='dt', expr='buon', flip=True), bg=D), 'ket'),
    ("Rồi màn hình sáng lên, yếu ớt, và hiện ra một dòng chữ khiến cả thuyền nín thở.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg=D), 'cang'),
    ("Một tin nhắn chưa đọc, người gửi: LAM.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg=D, card=ban('1 TIN NHẮN CHƯA ĐỌC – LAM', 38)), 'cang'),
    ("Hết hồi ba, theo bạn, tin nhắn ấy gửi từ năm nào, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=D, card=ban('HẾT HỒI 3', 48)), 'ket'),
]

PARA_STARTS = ('Chín ngày trước đêm rằm', 'Tôi chọn một gò đất', 'Những ngày còn lại, Lam đi khắp', 'Đêm rằm, trăng lên tròn', 'Khi sương tan, gần sáng', 'Tôi đã không bước về phía', 'Trưa hôm ấy, trên thuyền')
CHOICE_STARTS = ('Theo bạn, Lam đã về được',)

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
        end_next='TẬP 56: TIN NHẮN CỦA LAM – MỞ HỒI 4', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
