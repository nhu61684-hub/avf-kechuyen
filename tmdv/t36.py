#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 36: Tầm đá bay (KỊCH BẢN CHỦ 16/12, KHỔ DÀI).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: máy bắn đá (chỉ là hình); Khải nói về vật ném (định tính, để PHÒNG THỦ); dời kho lương;
Hổ làm mẫu dưới mái che; đá rơi đúng kho lương cũ; dấu vết kẻ chỉ điểm.

CÓ THẬT (≥ 2 nguồn): quân Tống và quân Lý đối đầu hai bờ sông Như Nguyệt khoảng 4 tuần, từ tháng 1 đến cuối tháng 2/1077.
  Nguồn: en.wikipedia "Battle of Như Nguyệt River (1077)" (18/1–28/2/1077); vi.wikiwand "Trận Như Nguyệt".
HƯ CẤU (theo kịch bản chủ, KHÔNG nói "sử chép"): máy bắn đá bên bờ bắc – CHỈ LÀ HÌNH, không cấu tạo, không cách làm, không cách ngắm;
  kho lương, mái che, kẻ chỉ điểm THƯ LẠI PHÙNG (nhân vật bịa: viết tay trái, từng làm ở đội thuyền kinh thành), mọi lời thoại.
KHOA HỌC (định tính, chỉ để tránh): vật bị ném bay theo đường cong rồi rơi; ném càng xa thì càng khó trúng một điểm; dàn trải kho để một lần trúng không mất hết.
Không máu me, không ai chết; đá chỉ rơi vào đất trống và kho trống.
"""
import json, sys

EP = 36
JOB = 'tmdv-t36'
TITLE = 'Tầm đá bay'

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

CO = lambda **kw: dict(id='tu', name='THẰNG CÒ', s=.62, **kw)
QY = lambda **kw: dict(id='ongdo', name='THẦY THUỐC QUÂN', **kw)
TUONG = lambda **kw: dict(id='quan', name='MỘT VỊ TƯỚNG', **kw)

PHUNG = lambda **kw: dict(id='quan', name='THƯ LẠI PHÙNG', **kw)
TUONG = lambda **kw: dict(id='quan', name='MỘT VỊ TƯỚNG', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, đá bắt đầu bay qua sông Như Nguyệt, mà tôi không được phép làm ra thứ gì để bắn trả.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', label='PHÒNG TUYẾN NHƯ NGUYỆT – 1077'), 'cang'),
    ("Tập trước, tôi cùng cả doanh trại đánh trận với muỗi, ông Hổ tự nhốt mình trong cái kén màn, và một thùng nước ở bến thứ tư bị kẻ xách đèn tay trái làm bẩn.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='lang_song', night=True, label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1
    ("Sáng hôm ấy, bên bờ bắc dựng lên mấy cái giàn gỗ cao, đen sì.",
     sh(bg='lang_song', label='BỜ BẮC: GIÀN GỖ CAO'), 'cang'),
    ("Một tiếng rầm, một vật đen bay vọt lên trời, vạch một đường cong qua sông, rồi rơi đánh huỵch xuống bãi đất trống sau lũy.",
     sh(LINH(330, pose='dung', expr='so'), LINH(760, pose='dung', expr='so', flip=True), bg='lang_song', card=ban('ĐÁ BAY QUA SÔNG', 42)), 'cang'),
    ("Một hòn đá to bằng cái cối giã gạo, lún sâu nửa người xuống đất.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='lang_song', cam=[[1.15, 540, 1050]]), 'cang'),
    ("Ông Hổ đứng nhìn theo, nuốt nước bọt, nếu nó rơi vào đầu ta thì sao.",
     sh(HO(x=540, pose='dung', expr='so', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Thì ông sẽ không còn cơ hội hỏi câu đó nữa.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Ông Hổ lùi lại ba bước, rồi lùi thêm ba bước nữa cho chắc.",
     sh(HO(x=540, pose='di', expr='so', focus=True), bg='lang_song'), 'ket'),
    ("Rồi ông nhặt một mảnh đá vỡ lên ngắm nghía, bảo đá bên ấy tốt thật, mang về kê chân giường được.",
     sh(HO(x=540, pose='cam', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Các tướng bàn nhau, có người muốn làm ngay những cái giàn giống thế để bắn trả.",
     sh(TUONG(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Họ quay sang hỏi tôi, người biết nhiều thứ lạ nhất trại.",
     sh(TUONG(x=330, pose='chi', expr='gian'), K(x=740, pose='dung', expr='gian', flip=True), bg='cung'), 'lang'),
    ("Tôi lắc đầu, có những thứ tôi biết nhưng không làm, và tôi không đến đây để dạy người ta cách ném đá vào nhau.",
     sh(K(x=540, pose='dung', expr='thuong', talk=True, focus=True), bg='cung', card=ban('KHÔNG LÀM VŨ KHÍ', 42)), 'ket'),
    ("Việc tôi làm được, là giúp người bên này đừng đứng vào chỗ đá rơi.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung'), 'lang'),
    # CẢNH 2
    ("Tôi nhặt một hòn sỏi, ném lên cao trước mặt mọi người.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Sỏi bay lên, chậm dần, rồi cong xuống, chẳng có hòn đá nào bay thẳng mãi được, vì đất cứ kéo nó xuống.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('BAY LÊN – CHẬM DẦN', 'CONG XUỐNG', 'ĐẤT KÉO MỌI THỨ RƠI', fs=34)), 'lang'),
    ("Rồi tôi lấy que vạch xuống đất mấy đường cong, đường cao thì rơi gần, đường thấp thì bay xa hơn.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Mấy người lính đứng xem, thì thầm, anh ta đang vẽ đường bay của chim à.",
     sh(LINH(330, pose='dung', expr='gian', talk=True), LINH(760, pose='dung', expr='cuoi', flip=True), bg='lang_song'), 'ket'),
    ("Điều tôi cần không phải cách bắn, mà là biết đá của họ rơi được đến đâu.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Cả ngày hôm ấy, tôi với Ngọc Anh ngồi sau lũy, mỗi hòn đá rơi xuống, cắm một cọc tre đúng chỗ ấy.",
     sh(K(x=330, pose='cam', expr='gian'), NA(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='lang_song'), 'lang'),
    ("Ông Hổ đòi đi cắm cọc giúp, nhưng cứ nghe tiếng rầm bên kia là ông ôm cọc chạy ngược, có cọc cắm xa chỗ đá rơi cả chục bước.",
     sh(HO(x=540, pose='di', expr='so', focus=True), bg='lang_song'), 'ket'),
    ("Ngọc Anh phải ghi chú thêm bên cạnh, cọc của ông Hổ, cộng trừ mười bước.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='lang_song'), 'ket'),
    ("Đến chiều, mười bảy cọc tre nằm rải trong một dải đất dài, chẳng cọc nào vượt quá con mương thứ hai sau lũy.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('17 CỌC – KHÔNG QUÁ MƯƠNG THỨ HAI', 34)), 'lang'),
    ("Đá của họ không trúng được một điểm, nó rơi lung tung trong cả một dải, nhưng dải ấy có giới hạn.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Ngoài dải ấy là chỗ an toàn, trong dải ấy, không được để người đông và không được để lương.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('TRONG DẢI ĐÁ RƠI: KHÔNG TỤ NGƯỜI', 'NGOÀI DẢI: AN TOÀN HƠN', fs=32)), 'ket'),
    # CẢNH 3
    ("Và kho lương chính của quân ta, nằm ngay giữa dải cọc tre ấy.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='kho'), 'cang'),
    ("Tôi xin Thái úy cho dời kho, không dời về một chỗ, mà chia ra năm kho nhỏ, cách xa nhau.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True), bg='kho'), 'lang'),
    ("Một hòn đá trúng một kho lớn là mất sạch, trúng một kho nhỏ thì chỉ mất một phần năm.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='kho', card=pap('1 KHO LỚN: MẤT HẾT', '5 KHO NHỎ: MẤT 1/5', fs=38)), 'lang'),
    ("Thái úy gật đầu, nhưng dặn dời trong đêm, và chỉ những người khuân vác mới biết kho mới ở đâu.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='kho', night=True), 'ket'),
    ("Đêm ấy, các đội khuân theo thứ tự, đội nào xong đội ấy rút, không ai chen ai, giống hệt dây chuyền đắp dốc ở thành Ung.",
     sh(PHU(330), PHU(560), PHU(790), bg='kho', night=True, lantern=(540, 960)), 'lang'),
    ("Ngọc Anh ghi lại từng kho, bao nhiêu bao, nằm ở đâu, rồi cất sổ vào trong áo.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='kho', night=True, lantern=(540, 960)), 'lang'),
    ("Ông Hổ khuân giỏi nhất đêm ấy, nhưng sáng ra hỏi kho mới ở đâu thì ông chỉ nhớ được kho nào gần bếp nhất.",
     sh(HO(x=540, pose='cam', expr='cuoi', focus=True), bg='kho', night=True), 'ket'),
    ("Kho cũ, chúng tôi để nguyên mái, nguyên cờ, chỉ có bên trong là trống rỗng.",
     sh(bg='kho', night=True, label='KHO CŨ: CÒN MÁI, CÒN CỜ, BÊN TRONG TRỐNG'), 'ket'),
    ("Bảng kê kho cũ vẫn treo ở lều thư lại như mọi khi, tôi cố ý không gỡ xuống.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True), 'cang'),
    # CẢNH 4 – HỔ LÀM MẪU
    ("Sáng hôm sau, thợ dựng thêm những mái che cho chòi canh, khung tre dày, phủ ba lớp đất và cỏ.",
     sh(dict(id='tu', name='THỢ ĐẮP ĐÊ', x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Mái này không đỡ nổi một hòn đá to, nó chỉ đỡ được đá vụn văng ra, và giúp người bên dưới khỏi bị trông thấy.",
     sh(K(x=540, pose='chi', expr='thuong', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ông Hổ xung phong làm mẫu, chui vào dưới mái che mới, giơ chiếc khiên mây lên đầu.",
     sh(HO(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song'), 'lang'),
    ("Ta đã sẵn sàng.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'lang'),
    ("Sẵn sàng làm gì.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Nếu có đá rơi, ta sẽ dùng khiên đỡ, khiên không đỡ nổi thì ta dùng đầu.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song', card=ban('"KHIÊN KHÔNG ĐỠ NỔI THÌ DÙNG ĐẦU"', 32)), 'ket'),
    ("Ông ra ngoài ngay.",
     sh(K(x=540, pose='chi', expr='so', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Tôi kéo ông ra, giải thích rằng mái che không phải để đứng chịu đá, mà để khi nghe tiếng giàn gỗ bên kia rầm lên, người ta có chỗ núp trong lúc chờ đá rơi xong.",
     sh(K(x=330, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='buon', flip=True), bg='lang_song'), 'lang'),
    ("Từ lúc tiếng rầm vang lên đến lúc đá chạm đất, đủ để một người chạy mươi bước.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', card=ban('NGHE RẦM → CHẠY MƯƠI BƯỚC → NÚP', 32)), 'lang'),
    ("Ông Hổ lập tức tập chạy, mỗi lần nghe tiếng ai đánh rơi cái nồi trong bếp là ông lao vào mái che.",
     sh(HO(x=540, pose='di', expr='so', focus=True), bg='lang_song'), 'ket'),
    ("Đến trưa, cả bếp phải hô to trước mỗi lần đặt nồi xuống, để ông Hổ khỏi chạy.",
     sh(LINH(540, pose='cam', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Nếu là bạn, bạn có dồn hết người vào những mái che, hay để họ tản ra thật xa trong lúc đá bay?",
     sh(K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', card=dict(type='choice', a='DỒN VÀO MÁI CHE', b='TẢN RA XA', fs=36, y=580)), 'cang'),
    ("Tôi chọn tản ra, mỗi mái che không quá năm người, vì một chỗ đông người là một chỗ đáng để kẻ bên kia nhắm vào.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'ket'),
    # CẢNH 5 – KHO CŨ BỊ TRÚNG
    ("Chiều ngày thứ ba, các giàn gỗ bên kia bỗng đổi hướng.",
     sh(bg='lang_song', label='CHIỀU NGÀY THỨ BA'), 'cang'),
    ("Từng hòn đá một, nhắm thẳng về đúng một chỗ, kho lương cũ.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='kho'), 'cang'),
    ("Hòn thứ tư rơi trúng mái, mái kho sập xuống, bụi đất bốc lên mù mịt.",
     sh(bg='kho', card=ban('KHO CŨ BỊ ĐÁ TRÚNG', 42)), 'cang'),
    ("Bên trong không có một bao gạo nào, cũng không có một người nào.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='kho'), 'ket'),
    ("Lính ta reo lên, nhưng tôi thì lạnh người.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='kho'), 'cang'),
    ("Một vị tướng vỗ vai tôi, khen kế dời kho hay, đá giặc bắn vào chỗ không người.",
     sh(TUONG(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='kho'), 'ket'),
    ("Tôi chỉ hỏi lại ông, giữa hàng chục mái tranh, sao họ biết bắn đúng vào mái ấy.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), TUONG(x=740, pose='dung', expr='so', flip=True), bg='kho'), 'cang'),
    ("Từ bờ bắc, kho cũ chỉ là một mái tranh giữa hàng chục mái tranh giống hệt nhau.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'cang'),
    ("Muốn nhắm đúng mái ấy, phải có người chỉ cho họ biết đâu là kho lương.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'cang'),
    ("Và người chỉ ấy biết kho cũ, nhưng không biết kho đã dời, nghĩa là hắn chỉ được nhìn bảng kê treo ở lều thư lại, chứ không có mặt đêm khuân kho.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=pap('BIẾT KHO CŨ', 'KHÔNG BIẾT KHO MỚI', '= CHỈ ĐỌC BẢNG KÊ', fs=36)), 'cang'),
    ("Đó là lý do tôi không gỡ tấm bảng ấy xuống.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='cung'), 'ket'),
    ("Cùng lúc ấy, chòi canh phía đông báo về, mấy chiếc thuyền Tống lượn lờ suốt buổi sáng ở khúc quanh đông, đúng chỗ tin giả của tôi nói có thuyền lương đi qua.",
     sh(LINH(540, pose='chi', expr='so', talk=True, focus=True), bg='lang_song', baskets=[THUYEN(540, 180, '')]), 'cang'),
    ("Bức thư giả ấy, tôi chỉ để lộ ở đúng một chỗ, trên bàn chép sổ trong lều thư lại.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', card=ban('TIN GIẢ: CHỈ Ở BÀN CHÉP SỔ', 38)), 'cang'),
    # CẢNH 6 – KẺ CHỈ ĐIỂM
    ("Tối hôm ấy, Ngọc Anh mang đến cho tôi một xấp giấy chép sổ của lều thư lại mấy ngày qua.",
     sh(NA(x=540, pose='cam', prop='so', expr='gian', focus=True), bg='cung', night=True, lantern=(540, 960)), 'lang'),
    ("Cô chỉ vào những trang chép của một người, mực trên mỗi dòng đều bị quệt nhòe về phía bên trái.",
     sh(NA(x=330, pose='chi', expr='gian', talk=True), K(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='cung', night=True, lantern=(540, 960)), 'cang'),
    ("Người viết tay phải đi từ trái sang phải, tay đi trước, mực khô sau, còn người viết tay trái thì bàn tay kéo lê qua chữ vừa viết.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True, card=pap('TAY PHẢI: CHỮ SẠCH', 'TAY TRÁI: TAY KÉO QUA MỰC ƯỚT', '→ CHỮ NHÒE', fs=32)), 'lang'),
    ("Cả lều thư lại chỉ có một người viết tay trái, thư lại Phùng.",
     sh(PHUNG(x=540, pose='ngoi_giay', expr='thuong', focus=True), bg='cung'), 'cang'),
    ("Người xách đèn tay trái đến thùng nước ở bến thứ tư, cũng là người cầm đèn tay trái.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='cung', night=True), 'cang'),
    ("Ngọc Anh giở thêm sổ nhân sự, thư lại Phùng trước khi vào quân, từng làm chép sổ cho đội thuyền kinh thành dưới bến Đông.",
     sh(NA(x=540, pose='ngoi_giay', expr='so', talk=True, focus=True), bg='cung', night=True, card=ban('TỪNG Ở ĐỘI THUYỀN KINH THÀNH', 36)), 'cang'),
    ("Đội thuyền kinh thành, nút dây vòng kép, bến thứ tư, thùng nước, bảng kê kho, bàn chép sổ.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True, card=pap('NÚT VÒNG KÉP', 'TAY TRÁI', 'BẢNG KÊ KHO CŨ', 'TIN GIẢ KHÚC QUANH ĐÔNG', fs=32)), 'cang'),
    ("Và một điều nữa làm tôi thở phào, phòng chép sổ ở phủ là nơi Ngọc Anh cất cuốn sổ mã cũ năm ngoái, mà người ra vào phòng ấy mỗi ngày, có cả thư lại Phùng.",
     sh(K(x=330, pose='ngoi_giay', expr='thuong'), NA(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='cung', night=True), 'ket'),
    ("Hạt nghi ngờ Túc gieo vào lòng tôi, rơi sai chỗ.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='cung', night=True), 'ket'),
    ("Tôi nhìn danh sách những người được tiếp cận tài liệu, chúng ta có thể đã tìm được người cung cấp tin.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='cung', night=True, card=ban('CÓ THỂ ĐÃ TÌM RA NGƯỜI ĐƯA TIN', 34)), 'cang'),
    ("Nhưng có thể thôi, vì nét chữ nhòe, cái đèn tay trái, chưa đủ để bắt một người.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True), 'lang'),
    ("Tôi cần bắt được hắn lúc đang đưa tin, và tôi biết hắn sẽ đưa tin ở đâu.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True), 'cang'),
    ("Mỗi tối, thư lại Phùng đều xin ra ngôi đền nhỏ bên bờ sông thắp hương.",
     sh(PHUNG(x=540, pose='di', expr='thuong', focus=True), bg='lang_song', night=True, lantern=(540, 960)), 'cang'),
    ("Còn bạn, bạn có tin một người viết tay trái là kẻ chỉ điểm, chỉ vì những dấu vết ấy không?",
     sh(K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='gian', flip=True), bg='cung', night=True, card=dict(type='choice', a='TIN', b='CHƯA ĐỦ', fs=40, y=580)), 'cang'),
]

PARA_STARTS = ('Sáng hôm ấy, bên bờ bắc', 'Tôi nhặt một hòn sỏi', 'Và kho lương chính', 'Sáng hôm sau, thợ dựng', 'Chiều ngày thứ ba', 'Tối hôm ấy, Ngọc Anh mang')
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
        end_next='TẬP 37: BÀI THƠ TRONG ĐỀN', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
