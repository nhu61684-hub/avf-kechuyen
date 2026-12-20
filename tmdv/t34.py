#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 34: Mã cờ bị lộ (KỊCH BẢN CHỦ 16/12, KHỔ DÀI).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: tín hiệu bị đọc; bảng mã mới đổi theo ngày; Hổ học mã (con gà không chân); Hổ dùng mã hôm qua; Túc xuất hiện; tin giả có kiểm soát.
NỐI LIÊN TỤC: Túc đang ở phương Bắc (t31) và t37–38 Túc còn ở doanh trại Tống → ở tập này Túc KHÔNG bị bắt: hắn đến dưới cờ trắng trên một chiếc thuyền giữa sông, xin nói chuyện với Khải, rồi quay về (Thái úy giữ lời không bắt sứ dưới cờ trắng).

CÓ THẬT (≥ 2 nguồn):
- Đầu năm 1077 quân Tống kéo đến đóng ở bờ bắc sông Như Nguyệt, quân Lý giữ phòng tuyến bờ nam.
  Nguồn: vi.wikiwand "Trận Như Nguyệt"; en.wikipedia "Battle of Như Nguyệt River (1077)".
- PHƯƠNG PHÁP: mã thay thế + khóa đổi theo ngày; người nhận đọc lại tin để xác nhận; tin quan trọng không gửi bằng tín hiệu dễ đoán.
HƯ CẤU: đài cờ dọc phòng tuyến (nối t20), bảng mã, chìa khóa ngày, thông báo bị đọc nhầm, Túc trên thuyền cờ trắng, mọi lời thoại.
"""
import json, sys

EP = 34
JOB = 'tmdv-t34'
TITLE = 'Mã cờ bị lộ'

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
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay tôi phát hiện, bên kia sông có người đang đọc được những lá cờ của chúng tôi.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg='lang_song', label='PHÒNG TUYẾN NHƯ NGUYỆT – ĐẦU NĂM 1077'), 'cang'),
    ("Tập trước, tôi dạy cả đạo quân đắp lũy từng lớp, ông Hổ suýt đâm giáo vào chân mình, và một đoạn lũy gần bến thứ tư bị đào rỗng từ bên trong.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='lang_song', night=True, label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1
    ("Đầu năm 1077, quân Tống đã kéo đến, đóng trại kín bờ bắc sông Như Nguyệt.",
     sh(bg='lang_song', fire=[[300, 820, .3], [560, 820, .3], [820, 820, .3]], label='BỜ BẮC: TRẠI QUÂN TỐNG'), 'cang'),
    ("Dọc bờ nam, các chòi canh của ta truyền tin cho nhau bằng cờ, đúng như hệ thống đài tín hiệu năm ngoái ở biên giới.",
     sh(HO(x=540, pose='chi', expr='gian', focus=True), bg='lang_song', card=pap('CỘT TRÁI: 1–5 CỜ = HÀNG', 'CỘT PHẢI: 1–5 CỜ = CỘT', '25 Ô CHỮ', fs=34)), 'lang'),
    ("Sáng hôm ấy, chòi số ba kéo cờ báo, tối nay đổi gác ở bến thứ tư.",
     sh(LINH(540, pose='chi', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Đến tối, đúng giờ đổi gác, bên kia sông bỗng sáng lên một dãy đuốc, chĩa thẳng về phía bến thứ tư.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True, fire=[[400, 820, .3], [680, 820, .3]]), 'cang'),
    ("Hôm sau, chòi số năm báo, chiều nay thuyền lương cập bến ba, và đúng chiều ấy, quân Tống đem thuyền nhỏ ra lượn ngay trước bến ba.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg='lang_song', baskets=[THUYEN(540, 160, '')]), 'cang'),
    ("Một lần là trùng hợp, hai lần là có người đang đọc cờ của ta.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', card=ban('2 LẦN = KHÔNG PHẢI TRÙNG HỢP', 36)), 'cang'),
    ("Ông Hổ đứng cạnh, lập tức nhìn sang bờ bắc, nheo mắt, bảo chắc bên ấy có người mắt tinh hơn ông.",
     sh(HO(x=540, pose='cam', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Mắt tinh thì nhìn được cờ, nhưng muốn hiểu cờ thì phải có thời gian ngồi đoán, và chúng ta đã cho họ cả một tháng.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Tôi hỏi các chòi, sổ mã có đổi mỗi ngày như đã dặn không.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LINH(760, pose='dung', expr='so', flip=True), bg='lang_song'), 'lang'),
    ("Người lính đứng chòi gãi đầu, bảo đổi mỗi ngày thì khó nhớ quá, nên cả tháng nay dùng chung một tờ.",
     sh(LINH(540, pose='dung', expr='buon', talk=True, focus=True), bg='lang_song'), 'buon'),
    ("Một bảng mã cả tháng không đổi, người bên kia chỉ cần ngồi nhìn cờ, nhìn việc ta làm sau đó, là đoán ra từng ô.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Tôi xin Thái úy cho dừng ngay cách truyền tin cũ.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', card=ban('DỪNG MÃ CŨ', 42)), 'ket'),
    # CẢNH 2
    ("Đêm ấy, tôi ngồi làm bảng mã mới cùng Ngọc Anh.",
     sh(K(x=330, pose='ngoi_giay', expr='gian'), NA(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='cung', night=True, lantern=(540, 960)), 'lang'),
    ("Vẫn hai cột cờ, vẫn hai mươi lăm ô, nhưng mỗi ngày tất cả các chữ trong bảng dịch đi một số bước, con số ấy gọi là chìa khóa ngày.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True, card=pap('BẢNG 25 Ô', '+ CHÌA KHÓA NGÀY', '= MỖI NGÀY MỘT BẢNG KHÁC', fs=34)), 'lang'),
    ("Hôm nay chìa khóa là ba, thì chữ đứng ở ô một sẽ được kéo bằng cờ của ô bốn.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', night=True, card=dict(type='table', cols=['CHỮ Ở Ô', 'KÉO CỜ Ô'], rows=[['1', '4'], ['2', '5'], ['3', '6']], fs=34, y=560)), 'lang'),
    ("Kẻ đọc lén có đoán được bảng hôm nay, sáng mai cũng phải đoán lại từ đầu.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='cung', night=True), 'ket'),
    ("Đổi bảng thì mất công, nhưng đổi một con số mỗi sáng thì nhẹ như đổi một bát nước.",
     sh(K(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='cung', night=True), 'lang'),
    ("Ngọc Anh giữ bảng chữ, ông Hổ lo kéo cờ, còn chìa khóa mỗi ngày chỉ mình tôi biết, sáng nào cũng gửi riêng cho từng chòi trong một ống tre niêm sáp.",
     sh(NA(x=330, pose='ngoi_giay', expr='gian'), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='cung', night=True, card=pap('NGỌC ANH: BẢNG CHỮ', 'HỔ: KÉO CỜ', 'KHẢI: CHÌA KHÓA', fs=34)), 'lang'),
    ("Ngọc Anh hỏi, sao không để ta giữ cả chìa khóa.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='cung', night=True), 'lang'),
    ("Vì người giữ bảng mà giữ luôn chìa khóa, thì chỉ cần một người bị mua chuộc là lộ hết.",
     sh(K(x=540, pose='ngoi_giay', expr='thuong', talk=True, focus=True), bg='cung', night=True), 'lang'),
    ("Cô nhìn tôi một lúc lâu, bảo, vậy ngươi đang không tin ta.",
     sh(NA(x=540, pose='ngoi_giay', expr='buon', talk=True, focus=True), bg='cung', night=True), 'buon'),
    ("Không, ta đang không tin vào cái may, ai cũng có thể bị ép, bị lừa, kể cả ta.",
     sh(K(x=540, pose='ngoi_giay', expr='thuong', talk=True, focus=True), bg='cung', night=True), 'lang'),
    # CẢNH 3 – HỔ HỌC MÃ
    ("Sáng hôm sau, tôi dạy ông Hổ cách nhớ bảng mã.",
     sh(K(x=330, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='gian', flip=True), bg='lang_song'), 'lang'),
    ("Ông nhìn tấm bảng hai mươi lăm ô, mặt nhăn như quả táo tàu.",
     sh(HO(x=540, pose='dung', expr='buon', focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'lang'),
    ("Sao không dùng hình con gà, con vịt cho dễ nhớ, kéo cờ con gà là tiến, cờ con vịt là lùi.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Vì người bên kia cũng nhìn thấy con gà, con vịt, và họ cũng sẽ đoán được.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ông Hổ ngẫm một lúc, vậy dùng hình con gà không có chân.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song', card=ban('"CON GÀ KHÔNG CÓ CHÂN"', 40)), 'ket'),
    ("Ông đang làm mọi chuyện phức tạp hơn đấy.",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Cuối cùng tôi dạy ông nhớ bằng ngón tay, tay trái là hàng, tay phải là cột, giơ mấy ngón là kéo mấy cờ.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('TAY TRÁI = HÀNG', 'TAY PHẢI = CỘT', 'MẤY NGÓN = MẤY CỜ', fs=36)), 'lang'),
    ("Ông Hổ học rất nhanh, chỉ có điều cứ đến ô thứ hai mươi lăm thì ông hết ngón tay và bắt đầu cởi giày.",
     sh(HO(x=540, pose='ngoi', expr='so', focus=True), bg='lang_song'), 'ket'),
    ("Người lính chòi bên cạnh nhìn ông giơ cả chân lên đếm, liền xin chuyển sang chòi khác cho đỡ mùi.",
     sh(LINH(540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    # CẢNH 4 – TIN CŨ
    ("Ba ngày trôi qua, quân Tống không còn đoán trúng lần nào nữa.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song', label='BA NGÀY SAU'), 'ket'),
    ("Đến sáng ngày thứ tư, chòi số bốn kéo cờ một tin mà tôi không hề gửi.",
     sh(LINH(540, pose='chi', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Chòi bốn rút về.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', card=ban('"CHÒI 4 RÚT VỀ"', 42)), 'cang'),
    ("Đã thấy một toán lính lục tục xách đồ rời chòi, đi dọc lũy về phía sau, bỏ trống một quãng bờ sông.",
     sh(LINH(330, pose='di', expr='so'), LINH(760, pose='di', expr='so', flip=True), bg='lang_song'), 'cang'),
    ("Tôi chạy như bay ra chặn họ lại, rồi chạy tiếp về đài cờ chính.",
     sh(K(x=540, pose='di', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Người dẫn toán lính còn ngơ ngác hỏi tôi, cờ bảo rút thì rút, sao ông lại cản.",
     sh(LINH(540, pose='dung', expr='so', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Anh ta không sai, cái sai nằm ở chỗ một lá cờ có thể ra lệnh bỏ trống cả một quãng sông, mà không ai hỏi lại.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Tin thật tôi giao cho ông Hổ sáng nay chỉ là, chòi bốn cần thêm dầu đèn.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', card=ban('TIN THẬT: "CHÒI 4 CẦN DẦU ĐÈN"', 34)), 'lang'),
    ("Ông dùng mã hôm qua à.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='lang_song'), 'cang'),
    ("Ông Hổ gãi đầu, ta thấy hôm qua dễ hiểu hơn, mã mới nhiều quá, nhìn đau đầu.",
     sh(HO(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Kéo bằng chìa khóa hôm qua, đọc bằng chìa khóa hôm nay, chữ dầu đèn hóa thành chữ rút về.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Một bảng mã hay đến đâu cũng hỏng, nếu người dùng nó thấy nó khó.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song'), 'buon'),
    ("Tôi thêm một luật nữa, chòi nhận tin phải kéo lại đúng tin ấy để chòi gửi xác nhận, không khớp thì coi như chưa nhận.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('GỬI → NHẬN KÉO LẠI', 'KHỚP MỚI LÀM THEO', fs=38)), 'lang'),
    ("Và lệnh rút quân, lệnh dời chòi, không bao giờ được gửi bằng cờ, chỉ bằng người cầm lệnh có dấu của Thái úy.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('LỆNH RÚT: CHỈ BẰNG NGƯỜI + DẤU', 34)), 'lang'),
    ("Ông Hổ thì tự phạt mình, cả buổi chiều ngồi kéo đi kéo lại tin dầu đèn cho đến khi thuộc.",
     sh(HO(x=540, pose='chi', expr='buon', focus=True), bg='lang_song'), 'ket'),
    ("Nếu là bạn, bạn có để ông Hổ tiếp tục kéo cờ không?",
     sh(K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='buon', flip=True), bg='lang_song', card=dict(type='choice', a='GIỮ HỔ', b='ĐỔI NGƯỜI', fs=40, y=580)), 'cang'),
    ("Tôi giữ ông, vì người vừa mắc lỗi và đã sợ lỗi ấy, là người cẩn thận nhất đài cờ.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song'), 'ket'),
    # CẢNH 5 – TÚC
    ("Chiều hôm ấy, một chiếc thuyền nhỏ treo cờ trắng chèo ra giữa sông.",
     sh(bg='lang_song', baskets=[THUYEN(540, 200, '')], card=ban('THUYỀN CỜ TRẮNG GIỮA SÔNG', 38)), 'cang'),
    ("Người đứng ở mũi thuyền béo trắng, mặt tươi cười, tay lần một chuỗi hạt mới.",
     sh(TC(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song', baskets=[THUYEN(540, 200, '')]), 'cang'),
    ("Đỗ Minh Túc.",
     sh(TC(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song', cam=[[1.2, 540, 1000]], card=ban('ĐỖ MINH TÚC', 44)), 'cang'),
    ("Hắn gọi to, xin được nói chuyện với người tên Khải.",
     sh(TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Mấy tướng muốn bắn ngay, Thái úy giơ tay ngăn lại.",
     sh(dict(id='quan', name='MỘT VỊ TƯỚNG', x=330, pose='chi', expr='gian'), LTK(x=740, pose='chi', expr='gian', flip=True), bg='lang_song'), 'cang'),
    ("Thái úy cho tôi xuống một chiếc thuyền khác, chèo ra giữa dòng, hai thuyền cách nhau một sào, cung thủ hai bờ đều hạ cung.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ông dặn, người đến dưới cờ trắng thì ra về dưới cờ trắng, đó là chữ tín của quân Đại Việt.",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('ĐẾN DƯỚI CỜ TRẮNG – VỀ DƯỚI CỜ TRẮNG', 30)), 'ket'),
    ("Túc nhìn tôi, cười, cậu đổi mã cờ rồi à, tiếc thật, cái bảng cũ dễ đọc lắm.",
     sh(TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Ô Giáp Một, năm cờ, tin đầu tiên của đài biên giới năm ngoái, hắn đọc lại không sai một chữ.",
     sh(TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Ngươi biết cuốn sổ mã cũ từ đâu.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Ta không phải người duy nhất từng nhìn thấy nó.",
     sh(TC(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'cang'),
    ("Sổ mã năm ấy chỉ có hai bản, một bản ông Hổ giữ ở đài biên, một bản Ngọc Anh giữ ở phủ.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', card=pap('BẢN 1: HỔ – ĐÀI BIÊN', 'BẢN 2: NGỌC ANH – PHỦ', fs=36)), 'cang'),
    ("Túc nhìn thấy mặt tôi biến sắc, liền cười to hơn, rồi bảo người chèo quay thuyền về bờ bắc.",
     sh(TC(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song', baskets=[THUYEN(540, 200, '')]), 'cang'),
    ("Hắn đến đây không phải để nói thật, hắn đến để gieo một hạt nghi ngờ.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'buon'),
    ("Nếu tôi tin hắn, tôi sẽ nghi chính người của mình, và đó là lúc phòng tuyến này yếu nhất.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'buon'),
    ("Và hạt nghi ngờ ấy rơi đúng vào hai người tôi tin nhất.",
     sh(K(x=330, pose='dung', expr='buon'), NA(x=760, pose='dung', expr='gian', flip=True), bg='lang_song'), 'buon'),
    # CẢNH 6 – TIN GIẢ
    ("Đêm ấy, tôi không hỏi ông Hổ, cũng không hỏi Ngọc Anh.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='cung', night=True, lantern=(540, 960)), 'lang'),
    ("Hỏi thẳng thì người có tội sẽ chối, còn người vô tội sẽ bị tổn thương.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='cung', night=True), 'buon'),
    ("Tôi viết một bức thư giả, nói rằng ba ngày nữa, thuyền lương lớn của ta sẽ đi vòng qua khúc quanh phía đông, nơi chẳng có thuyền lương nào cả.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True, lantern=(540, 960), card=ban('TIN GIẢ: THUYỀN LƯƠNG ĐI KHÚC QUANH ĐÔNG', 30)), 'lang'),
    ("Bức thư ấy sẽ được để lộ đúng một chỗ, rồi tôi chỉ việc chờ xem, bên kia sông có ai kéo thuyền ra khúc quanh đông hay không.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True), 'lang'),
    ("Ngọc Anh nhìn tờ giấy, rồi nhìn tôi, ngươi định lấy tin giả bắt kẻ thật.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='cung', night=True), 'cang'),
    ("Đúng.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='cung', night=True, cam=[[1.15, 540, 1000]]), 'cang'),
    ("Cô không hỏi tôi định để lộ nó ở đâu, và tôi cũng không nói.",
     sh(NA(x=330, pose='ngoi_giay', expr='buon'), K(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='cung', night=True), 'buon'),
    ("Túc có thể là một mắt xích quan trọng, nhưng hắn chưa chắc là người đứng sau.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True, card=ban('TÚC CHỈ LÀ MẮT XÍCH?', 40)), 'buon'),
    ("Kẻ đứng sau đang ngồi ở chỗ nào đó rất xa, và vừa dùng chính Túc làm lá cờ để đọc phản ứng của tôi.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True), 'cang'),
    ("Còn bạn, bạn nghĩ cuốn sổ mã cũ đã lọt ra từ tay ai?",
     sh(HO(x=330, pose='dung', expr='gian'), NA(x=760, pose='dung', expr='gian', flip=True), bg='cung', night=True, card=dict(type='choice', a='TỪ ĐÀI BIÊN', b='TỪ PHỦ', fs=40, y=580)), 'cang'),
]

PARA_STARTS = ('Đầu năm 1077, quân Tống', 'Đêm ấy, tôi ngồi làm', 'Sáng hôm sau, tôi dạy', 'Ba ngày trôi qua', 'Chiều hôm ấy, một chiếc thuyền', 'Đêm ấy, tôi không hỏi')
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
        end_next='TẬP 35: MUỖI Ở BỜ SÔNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
