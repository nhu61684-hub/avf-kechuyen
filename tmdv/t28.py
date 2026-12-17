#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 28: Cái hòm biến mất (KỊCH BẢN CHỦ 16/12, KHỔ DÀI ~6 phút).

Theo tmdv/DAN_Y_HOI_1077.md: 6 cảnh – tin thành Ung thất thủ; lập danh sách người chạm hòm; điều tra hài; vật chứng;
bí mật nút thắt; hai bản sao + bóng người ngoài lều. Luật hài: kiến thức qua hành động, Hổ hiểu sai, có thất bại.

CÓ THẬT (≥ 2 nguồn):
- Quân Đại Việt hạ được thành Ung châu sau hơn 40 ngày vây (đầu 1076).
  Nguồn: en.wikipedia "Lý–Song War"; Đại Đoàn Kết "Tông Đản – danh tướng phạt Tống"; SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập".
  (Chỉ nói kết quả "thành Ung đã được hạ"; không cảnh giao chiến, không nhắc cái chết của tướng giữ thành.)
- KHOA HỌC/PHƯƠNG PHÁP: điều tra theo dòng thời gian, hỏi riêng – đối chiếu lời khai, giữ nguyên hiện trường, rắc bột mịn lên mặt gỗ để hiện dấu tay.
HƯ CẤU: chiếc hòm, đoàn áp giải, lính áp giải, người phu xe, nút thắt vòng kép kiểu đội thuyền kinh thành, bản sao do Thái úy sai chép, bóng người ngoài lều, mọi lời thoại.
"""
import json, sys

EP = 28
JOB = 'tmdv-t28'
TITLE = 'Cái hòm biến mất'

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
def sh(*cast, bg='kho', **kw):
    return dict(bg=bg, cast=list(cast), **kw)
def ban(t, fs=40): return dict(type='banner', text=t, fs=fs, y=566)
def pap(*lines, fs=36): return dict(type='paper', lines=list(lines), fs=fs, y=560)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và đúng ngày cả doanh trại reo hò mừng thắng trận, tôi lại ngồi một mình với một chiếc xe trống và một đoạn dây thừng.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), label='DOANH TRẠI TRƯỚC THÀNH UNG'), 'cang'),
    ("Tập trước, tôi chia lại doanh trại, bắt ông Hổ ghi cả tên mình vào sổ kho, rồi nhận tin đoàn giải Túc bị chặn, chiếc hòm chứng cứ biến mất, chỉ còn một nút dây lạ.",
     sh(K(x=330, pose='cam', expr='gian'), HO(x=740, pose='dung', expr='so', flip=True), label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – TIN THÀNH UNG
    ("Sáng hôm ấy, tiếng trống dồn từ phía cổng thành.",
     sh(LINH(330, pose='dung', expr='ngac'), LINH(760, pose='dung', expr='ngac', flip=True)), 'cang'),
    ("Lính liên lạc chạy khắp trại, vừa chạy vừa hét, thành Ung đã được hạ.",
     sh(LINH(540, pose='di', expr='cuoi', talk=True, focus=True), card=ban('THÀNH UNG ĐÃ ĐƯỢC HẠ', 42)), 'ket'),
    ("Hơn bốn mươi ngày vây, con dốc bao đất cuối cùng cũng chạm được mặt thành.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), label='SAU HƠN 40 NGÀY'), 'ket'),
    ("Cả doanh trại ồ lên, người ôm nhau, người tung nón lên trời.",
     sh(LINH(300, pose='chi', expr='cuoi'), LINH(540, pose='dung', expr='cuoi'), LINH(780, pose='chi', expr='cuoi', flip=True)), 'ket'),
    ("Người khiêng hòm xiểng, người đẩy xe lương từ trong thành ra, ai cũng cười.",
     sh(PHU(360), PHU(700)), 'ket'),
    ("Ông Hổ chạy bổ tới chỗ tôi, mặt đỏ gay.",
     sh(HO(x=540, pose='di', expr='cuoi', focus=True)), 'lang'),
    ("Thắng rồi, hôm nay có được ăn mừng không.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True)), 'lang'),
    ("Được.",
     sh(K(x=330, pose='ngoi', expr='thuong', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True)), 'lang'),
    ("Có được ăn hai phần không.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), cam=[[1.15, 540, 1000]]), 'lang'),
    ("Không.",
     sh(K(x=330, pose='ngoi', expr='gian', talk=True), HO(x=740, pose='dung', expr='buon', flip=True)), 'lang'),
    ("Ông Hổ quay đi, vai rũ xuống như vừa thua trận.",
     sh(HO(x=540, pose='di', expr='buon', focus=True)), 'buon'),
    ("Tôi không ra cổng thành.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True)), 'lang'),
    ("Tôi vẫn ngồi cạnh chiếc xe áp giải trống trơn, nơi đáng lẽ phải có chiếc hòm đựng năm mảnh chứng cứ chống lại Túc.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), cam=[[1.1, 540, 1000]]), 'buon'),
    ("Hạt gỗ, lời thuyền phu, thỏi sắt dấu giả, bức thư chữ ẩn, và chuỗi hạt.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), card=pap('HẠT GỖ', 'LỜI THUYỀN PHU', 'SẮT DẤU GIẢ', 'THƯ CHỮ ẨN', 'CHUỖI HẠT', fs=32)), 'buon'),
    ("Thắng một tòa thành thì cả trại cùng vui, còn mất một chiếc hòm thì chỉ người đi tìm mới thấy đau đầu.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True)), 'lang'),
    # CẢNH 2 – DANH SÁCH
    ("Chiều hôm ấy, tôi xin Thái úy cho gọi về đây tất cả những ai từng chạm vào chiếc hòm.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True), bg='cung'), 'lang'),
    ("Thái úy gật đầu, chỉ dặn một câu, không ai được đánh đập để lấy lời khai.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=ban('KHÔNG ĐÁNH ĐẬP LẤY LỜI KHAI', 36)), 'ket'),
    ("Tôi dựng một tấm bảng gỗ, kẻ năm dòng.",
     sh(K(x=540, pose='cam', expr='gian', focus=True)), 'lang'),
    ("Người khiêng hòm lên xe, người kiểm hòm, người áp giải, người giao nhận, và người cuối cùng nhìn thấy chiếc hòm.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), card=pap('1. NGƯỜI KHIÊNG', '2. NGƯỜI KIỂM', '3. NGƯỜI ÁP GIẢI', '4. NGƯỜI GIAO NHẬN', '5. NGƯỜI THẤY CUỐI', fs=32)), 'lang'),
    ("Bên cạnh mỗi dòng, tôi chừa một ô để ghi giờ.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), card=dict(type='table', cols=['AI', 'LÀM GÌ', 'GIỜ NÀO'], rows=[['?', '?', '?']], fs=36, y=560)), 'lang'),
    ("Ngọc Anh ngồi xuống cạnh tôi, mài mực, giở sổ.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True)), 'lang'),
    ("Thấy tôi ghi từng tờ, cô hỏi, ngươi định dùng mấy tờ giấy này để bắt trộm à.",
     sh(NA(x=330, pose='ngoi_giay', expr='gian', talk=True), K(x=740, pose='ngoi_giay', expr='thuong', flip=True)), 'lang'),
    ("Không, ta định dùng nó để chứng minh rằng người nói dối thường không nhớ mình đã nói dối những gì.",
     sh(K(x=540, pose='ngoi_giay', expr='cuoi', talk=True, focus=True)), 'ket'),
    ("Ngươi định hỏi tất cả những người này sao.",
     sh(NA(x=540, pose='ngoi_giay', expr='so', talk=True, focus=True)), 'lang'),
    ("Đúng.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True)), 'lang'),
    ("Nếu họ không chịu nói.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True)), 'lang'),
    ("Thì ta hỏi lại theo cách khác.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True)), 'lang'),
    ("Ông Hổ thò đầu vào, nếu họ vẫn không nói.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True)), 'lang'),
    ("Thì ông đứng sang một bên.",
     sh(K(x=330, pose='ngoi_giay', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='buon', flip=True)), 'ket'),
    # CẢNH 3 – ĐIỀU TRA HÀI
    ("Tôi gọi từng người vào lều, mỗi lần một người, không ai được nghe người trước nói gì.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='cung', card=ban('HỎI RIÊNG TỪNG NGƯỜI', 40)), 'lang'),
    ("Người phu khiêng hòm thề rằng anh ta thấy chiếc hòm buộc chặt trên xe từ sáng sớm.",
     sh(PX(x=540, pose='dung', expr='so', talk=True, focus=True), bg='cung'), 'lang'),
    ("Người kiểm hòm lại nói, đến tận chiều anh ta mới đem hòm ra xe.",
     sh(LINH(540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Người thứ ba, một lính áp giải, khẳng định hôm đó anh ta ốm, không hề có mặt.",
     sh(LAG(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='cung'), 'lang'),
    ("Nhưng tên anh ta lại có trong danh sách đoàn áp giải, do chính tay viên đội trưởng ghi.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung'), 'cang'),
    ("Sáng, chiều, và không có mặt, ba người, ba câu chuyện.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', card=pap('PHU XE: BUỔI SÁNG', 'NGƯỜI KIỂM: BUỔI CHIỀU', 'LÍNH ÁP GIẢI: KHÔNG CÓ MẶT', fs=32)), 'cang'),
    ("Ông Hổ vỗ đùi đánh đét, ta biết ai là thủ phạm rồi.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ai.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Tất cả.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='cung', cam=[[1.15, 540, 1000]]), 'ket'),
    ("Ngọc Anh không ngẩng lên, nếu tất cả đều là thủ phạm thì ngươi cũng nằm trong danh sách, hôm ấy ngươi là người giao hòm cho đoàn áp giải.",
     sh(NA(x=330, pose='ngoi_giay', expr='gian', talk=True), HO(x=740, pose='dung', expr='ngac', flip=True), bg='cung'), 'ket'),
    ("Ông Hổ lập tức im lặng, lùi ra sát cửa lều.",
     sh(HO(x=540, pose='dung', expr='so', focus=True), bg='cung'), 'ket'),
    ("Ba lời khai lệch nhau chưa nói ai là kẻ gian, nó chỉ nói chỗ nào cần hỏi tiếp.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Tôi xếp lại theo giờ, từ lúc hòm rời kho đến lúc đoàn bị chặn.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', card=dict(type='table', cols=['GIỜ', 'VIỆC'], rows=[['SÁNG', 'HÒM Ở KHO?'], ['CHIỀU', 'HÒM LÊN XE?'], ['TỐI', 'ĐOÀN BỊ CHẶN']], fs=32, y=560)), 'lang'),
    ("Hỏi lại người phu xe, anh ta mới nhận, cái anh ta thấy buổi sáng là một chiếc hòm khác, hòm đựng muối.",
     sh(PX(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='cung'), 'lang'),
    ("Một lời khai sai vì nhớ nhầm, chứ không phải vì gian.",
     sh(K(x=540, pose='ngoi_giay', expr='thuong', focus=True), bg='cung'), 'lang'),
    ("Còn người lính áp giải nói mình ốm, tôi hỏi ốm bệnh gì, ai cho thuốc, nằm ở lều nào.",
     sh(K(x=330, pose='ngoi_giay', expr='gian', talk=True), LAG(x=740, pose='dung', expr='so', flip=True), bg='cung'), 'cang'),
    ("Anh ta trả lời ba lần, ba lần ba cái lều khác nhau.",
     sh(LAG(x=540, pose='dung', expr='so', talk=True, focus=True), bg='cung', card=ban('3 LẦN HỎI – 3 CÁI LỀU', 40)), 'cang'),
    ("Nếu là bạn, bạn có cho bắt ngay người lính ấy không, hay cứ để anh ta đi lại như thường mà theo dõi?",
     sh(K(x=330, pose='ngoi_giay', expr='gian'), LAG(x=740, pose='dung', expr='so', flip=True), bg='cung', card=dict(type='choice', a='BẮT NGAY', b='ĐỂ YÊN THEO DÕI', fs=38, y=580)), 'cang'),
    ("Tôi để anh ta đi, nhưng dặn ông Hổ ngồi ở bếp, chỗ ai đi qua cũng phải đi ngang.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True)), 'lang'),
    ("Ông Hổ nhận lời ngay, vì bếp là nơi ông thích canh nhất.",
     sh(HO(x=540, pose='ngoi', prop='bat', expr='cuoi', focus=True)), 'ket'),
    # CẢNH 4 – VẬT CHỨNG
    ("Tối đến, tôi quay lại chiếc xe áp giải.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), night=True, lantern=(540, 960)), 'lang'),
    ("Tôi cắm bốn cọc tre quanh xe, căng một sợi dây, không ai được bước vào trong.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), night=True, lantern=(540, 960), card=ban('KHÔNG AI BƯỚC VÀO DÂY', 40)), 'lang'),
    ("Mỗi vật trên xe, tôi đánh dấu chỗ nằm bằng một mảnh giấy nhỏ, ghi giờ tìm thấy và ai tìm thấy.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), night=True, lantern=(540, 960), card=pap('VẬT GÌ', 'NẰM Ở ĐÂU', 'GIỜ NÀO', 'AI TÌM THẤY', fs=34)), 'lang'),
    ("Ngọc Anh hỏi sao phải khổ thế.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), night=True), 'lang'),
    ("Vì một vật bị mười người cầm lên đặt xuống, thì dấu vết của kẻ gian sẽ lẫn vào dấu tay của mười người ngay thẳng.",
     sh(K(x=540, pose='dung', expr='thuong', talk=True, focus=True), night=True), 'lang'),
    ("Tôi giao cho ông Hổ đứng giữ nguyên hiện trường, còn tôi đi lấy đèn.",
     sh(K(x=330, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), night=True), 'lang'),
    ("Lúc tôi quay lại, ông Hổ đang cầm đoạn dây thừng trên tay, nút thắt đã bị tháo tung.",
     sh(HO(x=540, pose='cam', expr='cuoi', focus=True), night=True, lantern=(540, 960), cam=[[1.15, 540, 1000]]), 'cang'),
    ("Ông giơ lên đầy tự hào, ta tìm ra manh mối rồi, dây này dài đúng ba sải tay.",
     sh(HO(x=540, pose='cam', expr='cuoi', talk=True, focus=True), night=True, lantern=(540, 960)), 'lang'),
    ("Tôi hỏi, ông có biết thế nào là bảo vệ hiện trường không.",
     sh(K(x=330, pose='dung', expr='buon', talk=True), HO(x=740, pose='cam', expr='cuoi', flip=True), night=True), 'lang'),
    ("Biết, ta đang bảo vệ nó khỏi cái nút thắt.",
     sh(HO(x=540, pose='cam', expr='cuoi', talk=True, focus=True), night=True, card=ban('BẢO VỆ NÓ KHỎI CÁI NÚT THẮT', 34)), 'ket'),
    ("Đặt xuống.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), night=True), 'cang'),
    ("Ông Hổ giật mình, ta chỉ muốn xem nó có chắc không.",
     sh(HO(x=540, pose='dung', expr='so', talk=True, focus=True), night=True), 'lang'),
    ("Ông có thể xem bằng mắt.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), night=True), 'lang'),
    ("Mắt ta không sờ được.",
     sh(HO(x=540, pose='dung', expr='buon', talk=True, focus=True), night=True, cam=[[1.15, 540, 1000]]), 'ket'),
    ("May mà lúc chiều tôi đã vẽ lại nút thắt vào sổ, từng vòng, từng nếp gấp, trước khi giao cho ông.",
     sh(K(x=540, pose='ngoi_giay', expr='cuoi', focus=True), night=True, lantern=(540, 960)), 'ket'),
    ("Rồi tôi thử thêm một cách, rây tro bếp thật mịn, rắc lên tấm ván sàn xe chỗ đặt hòm, thổi nhẹ.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), night=True, lantern=(540, 960), card=pap('TRO BẾP RÂY MỊN', 'RẮC LÊN VÁN', 'THỔI NHẸ', fs=36)), 'lang'),
    ("Chỗ nào có tay người dính mồ hôi, tro sẽ bám lại thành hình bàn tay.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), night=True, lantern=(540, 960)), 'lang'),
    ("Những bàn tay hiện ra thật, cả chục cái.",
     sh(K(x=540, pose='cui', expr='so', focus=True), night=True, lantern=(540, 960), cam=[[1.2, 540, 1050]]), 'cang'),
    ("Tôi đặt tay từng người trong danh sách lên so, rồi lặng người.",
     sh(K(x=540, pose='cui', expr='buon', focus=True), night=True, lantern=(540, 960)), 'buon'),
    ("Chín trong mười dấu tay là của ông Hổ, cái còn lại là của tôi.",
     sh(K(x=330, pose='dung', expr='buon'), HO(x=740, pose='dung', expr='cuoi', flip=True), night=True, card=ban('9 DẤU TAY CỦA HỔ – 1 CỦA TÔI', 34)), 'ket'),
    ("Cách hay đến đâu cũng vô ích, nếu hiện trường đã bị người nhà mình sờ nát trước.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), night=True), 'buon'),
    # CẢNH 5 – NÚT THẮT
    ("Sáng hôm sau, Ngọc Anh mang đến một đoạn dây khác, lấy từ chỗ người lính áp giải bị trói.",
     sh(NA(x=540, pose='cam', expr='gian', focus=True), label='SÁNG HÔM SAU'), 'lang'),
    ("Đoạn dây ấy được đội áp giải mang về nguyên vẹn, chưa ai kịp tháo, kể cả ông Hổ.",
     sh(NA(x=330, pose='cam', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='buon', flip=True)), 'ket'),
    ("Tôi đặt hai đoạn dây cạnh nhau, đoạn trên xe theo hình tôi vẽ trong sổ, và đoạn trói người.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), cam=[[1.15, 540, 1050]]), 'lang'),
    ("Cùng một kiểu, vòng kép, đầu dây giắt ngược vào trong.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), card=pap('VÒNG KÉP', 'ĐẦU DÂY GIẮT NGƯỢC', fs=38)), 'cang'),
    ("Lính trong trại buộc nút chéo cho nhanh, chẳng ai mất công giắt đầu dây.",
     sh(LINH(540, pose='cam', expr='thuong', focus=True)), 'lang'),
    ("Tôi gọi lão hoa tiêu già từ đội thuyền sang.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), dict(id='quan', name='HOA TIÊU GIÀ', x=740, pose='dung', expr='gian', flip=True)), 'lang'),
    ("Lão chỉ liếc một cái, đây là nút của đội thuyền kinh thành, thuyền chở đồ cho các phủ quan dưới bến Đông.",
     sh(dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='chi', expr='gian', talk=True, focus=True)), 'cang'),
    ("Buộc thế để sóng giật mấy cũng không tuột, mà người buộc kéo một đầu là mở ra ngay.",
     sh(dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='cam', expr='gian', talk=True, focus=True)), 'lang'),
    ("Ngọc Anh hỏi, vậy người lấy chiếc hòm có thể đến từ kinh thành.",
     sh(NA(x=330, pose='dung', expr='so', talk=True), K(x=740, pose='dung', expr='gian', flip=True)), 'cang'),
    ("Chưa chắc, nhưng chúng ta đã có một manh mối.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True)), 'lang'),
    ("Một nút dây không chứng minh được ai có tội, nó chỉ chỉ cho ta biết nên đi hỏi ở đâu.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True)), 'lang'),
    ("Đúng lúc ấy, ông Hổ chạy vào, người lính nói mình ốm vừa xin ra bến sông lấy nước, hai lần trong một buổi sáng.",
     sh(HO(x=540, pose='di', expr='so', talk=True, focus=True)), 'cang'),
    ("Lần nào cũng đi về phía mấy chiếc thuyền chở hàng của đội thuyền kinh thành vừa cập bến.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', baskets=[THUYEN(540, 200, '')]), 'cang'),
    ("Ông canh ở bếp, nhưng mắt không rời người ấy, kể cả lúc đang ăn.",
     sh(HO(x=540, pose='ngoi', prop='bat', expr='gian', focus=True)), 'ket'),
    # CẢNH 6 – HAI BẢN SAO
    ("Chiều hôm ấy, tôi vào lều Thái úy, kể hết từng chuyện, từng giờ, từng nút dây.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='ngoi', expr='gian', flip=True), bg='cung'), 'lang'),
    ("Tôi những tưởng ông sẽ giận vì năm mảnh chứng cứ đã mất.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='cung'), 'buon'),
    ("Thái úy chỉ hỏi, ngươi nghĩ ta để cả năm mảnh ấy vào đúng một chiếc hòm sao.",
     sh(LTK(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung'), 'cang'),
    ("Trước khi đoàn áp giải lên đường, ông đã cho người chép toàn bộ lời khai và thư chữ ẩn thành hai bản.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=ban('CHÉP THÀNH 2 BẢN', 42)), 'ket'),
    ("Một bản theo hòm, một bản ông giữ, niêm phong trong áo.",
     sh(LTK(x=540, pose='dung', expr='cuoi', focus=True), bg='cung'), 'ket'),
    ("Ngọc Anh khẽ cười, bảo hóa ra cách giữ hai cuốn sổ của mình, Thái úy đã làm từ lâu.",
     sh(NA(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'ket'),
    ("Tôi im lặng một lúc, rồi buột miệng nói ra điều làm chính mình lạnh gáy.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung'), 'cang'),
    ("Nếu có hai bản, vậy kẻ lấy hòm không cần giữ nó lâu.",
     sh(K(x=540, pose='dung', expr='so', talk=True, focus=True), bg='cung', cam=[[1.15, 540, 1000]]), 'cang'),
    ("Hắn không cần chứng cứ, hắn chỉ cần biết trong đó có gì, và ai đã khai những gì.",
     sh(K(x=540, pose='dung', expr='so', talk=True, focus=True), bg='cung'), 'cang'),
    ("Thái úy đặt chén trà xuống, không nói một lời.",
     sh(LTK(x=540, pose='ngoi', expr='gian', focus=True), bg='cung'), 'cang'),
    ("Bên ngoài lều, ngọn đèn hắt lên vách vải một cái bóng người đứng im, đã đứng đó từ lúc nào không ai biết.",
     sh(K(x=330, pose='dung', expr='so'), LTK(x=740, pose='ngoi', expr='gian', flip=True), bg='cung', night=True), 'cang'),
    ("Tôi vén cửa lều nhìn ra, chỉ còn tiếng bước chân đi rất nhanh về phía bến sông.",
     sh(K(x=540, pose='dung', expr='so', focus=True), night=True), 'cang'),
    ("Dưới đất, chỗ cái bóng vừa đứng, còn sót lại một mẩu dây thừng nhỏ, đầu dây giắt ngược vào trong.",
     sh(K(x=540, pose='cui', expr='so', focus=True), night=True, lantern=(540, 960), cam=[[1.2, 540, 1050]]), 'cang'),
    ("Cuộc điều tra của tôi, từ đêm nay, bắt đầu hướng về kinh thành.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), night=True, card=ban('MANH MỐI: ĐỘI THUYỀN KINH THÀNH', 34)), 'buon'),
    ("Còn bạn, bạn nghĩ ai đã đứng nghe trộm ngoài lều Thái úy?",
     sh(K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='so', flip=True), night=True, card=dict(type='choice', a='LÍNH ÁP GIẢI', b='NGƯỜI ĐỘI THUYỀN', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Sáng hôm ấy, tiếng trống', 'Chiều hôm ấy, tôi xin', 'Tôi gọi từng người', 'Tối đến, tôi quay lại', 'Sáng hôm sau, Ngọc Anh', 'Chiều hôm ấy, tôi vào lều')
CHOICE_STARTS = ('Nếu là bạn',)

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
        end_next='TẬP 29: ĐƯỜNG VỀ KHÔNG CÓ GOOGLE MAPS', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
