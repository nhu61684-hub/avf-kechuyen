#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 30: Người trong triều (KỊCH BẢN CHỦ 16/12, KHỔ DÀI).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: triều đình; ý tưởng tin giả; ba phiên bản A/B/C; sai lầm của Hổ; ba người đáng nghi;
bóng đen trong triều (vị quan HƯ CẤU, không tên). Nối t29: thuyền của lính áp giải xuôi về bến Đông kinh thành.

CÓ THẬT (≥ 2 nguồn):
- Năm 1076 nhà Lý lập Quốc Tử Giám ở kinh thành Thăng Long (chỉ làm bối cảnh một câu).
  Nguồn: en.wikipedia "Temple of Literature, Hanoi"; vi.wikipedia "Quốc Tử Giám (Thăng Long)".
- Nhà Tống chuẩn bị phản công Đại Việt trong năm 1076 (chỉ nói "lo quân Tống phản công").
  Nguồn: en.wikipedia "Lý–Song War"; vi.wikiwand "Trận Như Nguyệt".
- PHƯƠNG PHÁP: tin đánh dấu (mỗi nhóm một bản khác nhau để truy nơi rò), ai cần mới được biết.
HƯ CẤU: mọi vị quan trong triều xuất hiện ở tập này (không tên, không phải nhân vật có thật), ba nhóm nhận tin, bà bán nước chè, vị quan trong bóng tối, mọi lời thoại. Không xuất hiện vua.
"""
import json, sys

EP = 30
JOB = 'tmdv-t30'
TITLE = 'Người trong triều'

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
QUAN = lambda name, **kw: dict(id='quan', name=name, **kw)
BCHE = lambda **kw: dict(id='tu', name='BÀ BÁN NƯỚC CHÈ', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay tôi định bắt một kẻ phản bội trong triều, bằng ba lá thư nói dối.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', label='KINH THÀNH THĂNG LONG'), 'cang'),
    ("Tập trước, quân ta rút về nước, và tôi thấy chính người lính áp giải đã trao tay chiếc hòm chứng cứ, rồi xuôi thuyền về kinh.",
     sh(LAG(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', label='TẬP TRƯỚC', baskets=[THUYEN(540, 200, '')]), 'lang'),
    # CẢNH 1 – TRIỀU ĐÌNH
    ("Tôi về đến kinh thành đúng lúc cả kinh thành đang bàn tán về ngôi trường mới dựng cho con em quan lại, Quốc Tử Giám.",
     sh(K(x=540, pose='di', expr='thuong', focus=True), bg='truong_thi', label='NĂM 1076 – QUỐC TỬ GIÁM'), 'lang'),
    ("Nhưng trong công đường, chẳng ai nói chuyện học hành.",
     sh(QUAN('MỘT VỊ QUAN', x=330, pose='chi', expr='gian', talk=True), QUAN('VỊ QUAN KHÁC', x=760, pose='chi', expr='gian', talk=True, flip=True), bg='cung'), 'cang'),
    ("Người ta cãi nhau xem nhà Tống sẽ phản công lúc nào, đi đường nào, bao nhiêu quân.",
     sh(QUAN('MỘT VỊ QUAN', x=330, pose='chi', expr='so', talk=True), QUAN('VỊ QUAN KHÁC', x=760, pose='dung', expr='gian', flip=True), bg='cung', card=ban('NHÀ TỐNG SẼ PHẢN CÔNG?', 40)), 'cang'),
    ("Tôi đứng ở cuối công đường, và đếm.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Ông Hổ đứng cạnh tôi, thì thầm hỏi tôi đếm cái gì, đếm quan à.",
     sh(HO(x=330, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='gian', flip=True), bg='cung'), 'lang'),
    ("Tôi bảo, đếm tai, mỗi cái tai đang nghe là một cánh cửa tin có thể lọt ra ngoài.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ông Hổ lập tức đưa hai tay bịt tai mình lại, bảo vậy ta đóng hai cửa.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'ket'),
    ("Quan văn, quan võ, người hầu trà, người chép sổ, người canh cửa, hai mươi bảy người đang nghe cùng một bí mật.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', card=ban('27 NGƯỜI NGHE 1 BÍ MẬT', 40)), 'cang'),
    ("Một bí mật có hai mươi bảy người biết thì không còn là bí mật, nó chỉ là một tin đồn chưa kịp ra chợ.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='cung'), 'lang'),
    ("Khi đến lượt tôi trình chuyện chiếc hòm, tôi xin một điều, từ nay tin quân sự chỉ truyền cho ai cần biết.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=ban('AI CẦN BIẾT MỚI ĐƯỢC BIẾT', 38)), 'lang'),
    ("Một vị quan cười khẩy, ngươi nghĩ vài tấm giấy có thể giữ được bí mật của triều đình sao.",
     sh(QUAN('MỘT VỊ QUAN', x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'cang'),
    ("Không, nhưng vài tấm giấy có thể giúp chúng ta biết ai đã làm lộ bí mật.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), QUAN('MỘT VỊ QUAN', x=740, pose='dung', expr='gian', flip=True), bg='cung'), 'ket'),
    ("Công đường im lặng một lúc, rồi lại ồn lên, vì chẳng ai muốn mình là người đứng trong danh sách bị nghi.",
     sh(QUAN('MỘT VỊ QUAN', x=330, pose='dung', expr='so'), QUAN('VỊ QUAN KHÁC', x=760, pose='dung', expr='so', flip=True), bg='cung'), 'cang'),
    ("Tối hôm ấy, Thái úy gọi riêng tôi vào phủ, chỉ hỏi một câu, ngươi định làm thế nào.",
     sh(LTK(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung', night=True), 'lang'),
    # CẢNH 2 – TIN GIẢ
    ("Tôi trải ra ba tờ giấy giống hệt nhau, chỉ khác đúng một chỗ.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True, lantern=(540, 960)), 'lang'),
    ("Một ngày giả định để tập trung quân ở biên giới, tờ A ghi mùng năm, tờ B ghi mùng tám, tờ C ghi mười hai.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True, card=dict(type='table', cols=['TỜ', 'NGÀY GIẢ'], rows=[['A', 'MÙNG 5'], ['B', 'MÙNG 8'], ['C', 'NGÀY 12']], fs=36, y=560)), 'lang'),
    ("Ba nhóm người được trao ba tờ khác nhau, tin lọt ra ngoài mang ngày nào, thì biết nó lọt từ nhóm nào.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', night=True), 'lang'),
    ("Thái úy gật đầu, nhưng dặn, kế hoạch thật, không một ai ngoài ba người trong phòng này được biết.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', night=True, card=ban('KẾ HOẠCH THẬT: CHỈ 3 NGƯỜI BIẾT', 34)), 'ket'),
    ("Ba người ấy là Thái úy, tôi, và Ngọc Anh, người chép sổ.",
     sh(LTK(x=300, pose='ngoi', expr='gian'), K(x=540, pose='ngoi_giay', expr='gian'), NA(x=780, pose='ngoi_giay', expr='gian', flip=True), bg='cung', night=True), 'lang'),
    ("Ngay cả viên tướng sẽ cầm quân, cũng chỉ được biết ngày thật vào buổi sáng xuất phát.",
     sh(LTK(x=540, pose='ngoi', expr='gian', focus=True), bg='cung', night=True), 'lang'),
    ("Ngọc Anh đặt bút xuống, ngươi không sợ tin giả gây rối sao.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='cung', night=True), 'lang'),
    ("Chúng ta chỉ dùng nó trong phạm vi kiểm tra, không để nó chạm vào kế hoạch thật.",
     sh(K(x=540, pose='ngoi_giay', expr='thuong', talk=True, focus=True), bg='cung', night=True), 'lang'),
    ("Không có đạo quân nào thật sự đi theo ba cái ngày ấy, chỉ có ba tờ giấy đi theo ba nhóm người.",
     sh(K(x=540, pose='ngoi_giay', expr='thuong', focus=True), bg='cung', night=True), 'lang'),
    ("Ông Hổ ngồi gác cửa phủ, nghe lỏm được nửa câu, liền thò đầu vào.",
     sh(HO(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True), 'lang'),
    ("Vậy ta có được biết tin thật không.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', night=True), 'lang'),
    ("Không.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='cung', night=True), 'lang'),
    ("Thế ta làm việc này để làm gì.",
     sh(HO(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='cung', night=True, cam=[[1.15, 540, 1000]]), 'ket'),
    ("Để đứng ở cửa, nhìn xem ai ra vào phủ, ai hỏi han nhiều hơn mức cần hỏi.",
     sh(K(x=330, pose='ngoi_giay', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='cung', night=True), 'ket'),
    # CẢNH 3 – BA PHIÊN BẢN
    ("Sáng hôm sau, tôi trao từng tờ tận tay, mỗi tờ một nhóm.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='cung', label='SÁNG HÔM SAU'), 'lang'),
    ("Tờ A cho quan coi kho lương và hai người giúp việc.",
     sh(QUAN('QUAN COI KHO', x=540, pose='cam', expr='thuong', focus=True), bg='cung', card=ban('TỜ A → NHÓM KHO LƯƠNG', 38)), 'lang'),
    ("Tờ B cho quan coi thuyền ở bến Đông, nơi đội thuyền kinh thành neo đậu.",
     sh(QUAN('QUAN COI THUYỀN', x=540, pose='cam', expr='thuong', focus=True), bg='cung', card=ban('TỜ B → NHÓM BẾN ĐÔNG', 38)), 'lang'),
    ("Tờ C cho phòng chép sổ, nơi mọi giấy tờ quân sự đi qua.",
     sh(QUAN('QUAN CHÉP SỔ', x=540, pose='cam', expr='thuong', focus=True), bg='cung', card=ban('TỜ C → NHÓM CHÉP SỔ', 38)), 'lang'),
    ("Mỗi lần trao, tôi dặn đúng một câu giống nhau, việc này hệ trọng, không được nói với ai.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ngọc Anh ghi lại tất cả, ai nhận tờ nào, giờ nào, ai đứng cạnh lúc trao.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', card=dict(type='table', cols=['AI', 'TỜ', 'GIỜ'], rows=[['KHO LƯƠNG', 'A', 'THÌN'], ['BẾN ĐÔNG', 'B', 'TỴ'], ['CHÉP SỔ', 'C', 'NGỌ']], fs=32, y=560)), 'lang'),
    ("Còn ông Hổ, được giao đứng cửa phủ, quan sát người ra vào.",
     sh(HO(x=540, pose='dung', expr='cuoi', focus=True), bg='cung'), 'lang'),
    ("Ông làm rất hăng.",
     sh(HO(x=540, pose='chi', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Ông còn tự kẻ một tấm bảng gỗ, ai vào thì vạch một vạch, ai ra thì xóa một vạch.",
     sh(HO(x=540, pose='cam', expr='cuoi', focus=True), bg='cung'), 'lang'),
    ("Đến trưa, tấm bảng còn âm ba vạch, nghĩa là có ba người ra mà chưa từng vào, ông Hổ đứng gãi đầu mãi không hiểu.",
     sh(HO(x=540, pose='cam', expr='so', focus=True), bg='cung', card=ban('VÀO – RA = −3 ?', 42)), 'ket'),
    ("Ba người ấy ở trong phủ từ đêm trước, ra về sáng nay, lúc ông chưa đứng cửa.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'ket'),
    ("Ai đi qua ông cũng chặn lại, nhìn từ đầu đến chân, rồi hỏi to, ngươi có mang bí mật không.",
     sh(HO(x=330, pose='chi', expr='gian', talk=True), LINH(760, pose='dung', expr='ngac', flip=True), bg='cung'), 'ket'),
    ("Người bị hỏi nhiều nhất hôm ấy là chú bé bưng trà, bị hỏi bốn lần, lần nào cũng run đổ nửa ấm.",
     sh(dict(id='tu', name='CHÚ BÉ BƯNG TRÀ', s=.7, x=540, pose='cam', expr='so', focus=True), bg='cung'), 'ket'),
    ("Tôi phải ra kéo ông vào, dặn lại, quan sát là nhìn, không phải hỏi.",
     sh(K(x=330, pose='chi', expr='buon', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='cung'), 'lang'),
    ("Nếu là bạn, bạn có giao việc canh cửa cho ông Hổ nữa không?",
     sh(K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='cung', card=dict(type='choice', a='GIỮ HỔ', b='ĐỔI NGƯỜI', fs=40, y=580)), 'cang'),
    ("Tôi vẫn giữ ông, vì một người canh cửa ồn ào làm kẻ gian né cửa chính, mà kẻ gian né cửa chính thì phải đi cửa sau.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='cung'), 'ket'),
    ("Và cửa sau của phủ, tôi nhờ Ngọc Anh ngồi chép sổ ngay bên cạnh.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='cung'), 'ket'),
    # CẢNH 4 – SAI LẦM CỦA HỔ
    ("Chiều hôm ấy, tôi ra quán nước đầu bến Đông, ngồi xem thuyền nào cập bến.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='lang_song', label='QUÁN NƯỚC BẾN ĐÔNG', baskets=[THUYEN(780, 160, '')]), 'lang'),
    ("Từ bàn bên cạnh, tôi nghe thấy một giọng rất quen, rất to.",
     sh(K(x=540, pose='ngoi', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Ông Hổ đang ngồi uống bát nước chè thứ ba, ghé tai bà bán nước.",
     sh(HO(x=330, pose='ngoi', prop='bat', expr='cuoi', talk=True), BCHE(x=760, pose='dung', expr='thuong', flip=True), bg='lang_song'), 'lang'),
    ("Bà đừng nói với ai nhé, ngày mai sẽ không có quân tập trung đâu.",
     sh(HO(x=540, pose='ngoi', prop='bat', expr='cuoi', talk=True, focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'cang'),
    ("Tôi suýt đánh rơi bát.",
     sh(K(x=540, pose='ngoi', expr='ngac', focus=True), bg='lang_song'), 'cang'),
    ("Ông vừa nói gì.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='ngoi', prop='bat', expr='ngac', flip=True), bg='lang_song'), 'cang'),
    ("Ta đang bảo vệ bí mật.",
     sh(HO(x=540, pose='ngoi', prop='bat', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Bằng cách kể cho người khác à.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ta nói tin giả mà.",
     sh(HO(x=540, pose='ngoi', prop='bat', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ông biết đó là tin giả vì ông được biết, còn người khác thì không.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('ÔNG BIẾT LÀ GIẢ – NGƯỜI KHÁC THÌ KHÔNG', 30)), 'ket'),
    ("Ông Hổ ngẫm nghĩ rất lâu, rồi gật đầu, đặt bát nước xuống.",
     sh(HO(x=540, pose='ngoi', expr='buon', focus=True), bg='lang_song'), 'ket'),
    ("Cái khổ là, ông Hổ vừa tự bịa ra một phiên bản thứ tư, phiên bản D, và tung nó ra đúng cái bến mà tôi đang cần nghe ngóng.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song', card=pap('A: MÙNG 5', 'B: MÙNG 8', 'C: NGÀY 12', '!D: "MAI KHÔNG TẬP TRUNG" (HỔ)', fs=32)), 'buon'),
    ("Nếu mai có ai ở bến nói chuyện ngày tập trung, tôi sẽ không biết nó đến từ kẻ gian, hay từ bát nước chè của ông Hổ.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song'), 'buon'),
    ("Một phép thử dù hay đến đâu cũng hỏng, khi chính người làm thử lỡ tay bỏ thêm vào một thứ không ai ghi sổ.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song'), 'lang'),
    ("Tôi đành làm lại, lần này nhỏ hơn, mỗi tờ chỉ trao cho đúng một người, và ông Hổ không được biết có bao nhiêu tờ.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True, lantern=(540, 960), card=ban('LÀM LẠI: MỖI TỜ 1 NGƯỜI', 38)), 'lang'),
    ("Ông Hổ bảo không sao, không biết thì đỡ phải giữ.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung', night=True), 'ket'),
    ("Rồi ông xin thêm một bát nước chè, để chuộc lỗi với bà bán nước, vì hôm trước lỡ làm bà sợ.",
     sh(HO(x=330, pose='ngoi', prop='bat', expr='cuoi'), BCHE(x=760, pose='dung', expr='cuoi', flip=True), bg='lang_song'), 'ket'),
    # CẢNH 5 – BA NGƯỜI ĐÁNG NGHI
    ("Ba ngày sau, ở chính quán nước đầu bến Đông, một người lái thuyền buột miệng.",
     sh(dict(id='tu', name='NGƯỜI LÁI THUYỀN', x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='lang_song', label='BA NGÀY SAU'), 'cang'),
    ("Anh ta bảo nghe đâu mùng tám này quân ta dồn lên biên giới, thuyền phải chở lương gấp.",
     sh(dict(id='tu', name='NGƯỜI LÁI THUYỀN', x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='lang_song', card=ban('"MÙNG 8 DỒN QUÂN LÊN BIÊN GIỚI"', 36)), 'cang'),
    ("Mùng tám, là tờ B.",
     sh(K(x=540, pose='ngoi', expr='so', focus=True), bg='lang_song', cam=[[1.2, 540, 1000]]), 'cang'),
    ("Về phủ, Ngọc Anh giở sổ, dò từng dòng.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Tờ B lần này chỉ trao cho quan coi thuyền, nhưng lúc trao, có hai người đứng cạnh, một người giúp việc, và một thầy thư lại đến xin chữ ký.",
     sh(NA(x=330, pose='ngoi_giay', expr='gian', talk=True), K(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='cung', card=pap('QUAN COI THUYỀN', 'NGƯỜI GIÚP VIỆC', 'THẦY THƯ LẠI XIN CHỮ KÝ', fs=34)), 'cang'),
    ("Ba người, ba khuôn mặt.",
     sh(QUAN('QUAN COI THUYỀN', x=300, pose='dung', expr='gian'), dict(id='tu', name='NGƯỜI GIÚP VIỆC', x=540, pose='dung', expr='gian'), QUAN('THẦY THƯ LẠI', x=780, pose='dung', expr='gian', flip=True), bg='cung'), 'cang'),
    ("Tôi so thêm giờ, người lái thuyền nghe tin ấy từ chiều hôm kia, mà tờ B được trao lúc sáng cùng ngày.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', card=dict(type='table', cols=['GIỜ', 'VIỆC'], rows=[['SÁNG', 'TRAO TỜ B'], ['CHIỀU', 'TIN RA BẾN ĐÔNG']], fs=34, y=560)), 'lang'),
    ("Từ sáng đến chiều, tin đi từ phủ ra bến chỉ trong nửa ngày.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung'), 'cang'),
    ("Ngọc Anh nhìn tôi, ngươi chắc chắn chứ.",
     sh(NA(x=540, pose='ngoi_giay', expr='so', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ta chắc chắn rằng chúng ta cần điều tra ba người này, còn chưa thể kết luận ai là thủ phạm.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='cung', card=ban('CẦN ĐIỀU TRA ≠ ĐÃ CÓ TỘI', 38)), 'ket'),
    ("Một cái tin có thể đi qua cả ba người, hoặc chỉ một, và người nói ra chưa chắc là người cố ý.",
     sh(K(x=540, pose='ngoi_giay', expr='thuong', focus=True), bg='cung'), 'lang'),
    ("Ông Hổ ngó vào, vậy bắt cả ba cho chắc.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Bắt cả ba thì hai người ngay thẳng phải chịu oan, còn kẻ gian sẽ biết ngay mình đã bị lần ra.",
     sh(K(x=330, pose='ngoi_giay', expr='gian', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='cung'), 'ket'),
    ("Tôi xin Thái úy cho làm thêm một vòng nữa, mỗi người trong ba người nhận một tờ khác nhau, nhỏ hơn, riêng hơn.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='ngoi', expr='gian', flip=True), bg='cung'), 'lang'),
    ("Thái úy gật đầu, rồi nói thêm một điều làm tôi giật mình.",
     sh(LTK(x=540, pose='ngoi', expr='gian', focus=True), bg='cung'), 'cang'),
    ("Thầy thư lại ấy là người của phủ một vị quan rất có thế, người vẫn lo việc thuyền bè cho các phủ quan dưới bến Đông.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'cang'),
    ("Đội thuyền kinh thành, nút dây vòng kép, bến Đông, tất cả lại quay về một chỗ.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='cung', card=pap('NÚT VÒNG KÉP', 'ĐỘI THUYỀN KINH THÀNH', 'BẾN ĐÔNG', 'THẦY THƯ LẠI', fs=34)), 'cang'),
    # CẢNH 6 – BÓNG ĐEN
    ("Cùng đêm ấy, ở một phủ lớn gần bến Đông, đèn vẫn còn sáng.",
     sh(bg='cung', night=True, lantern=(540, 960), label='MỘT PHỦ LỚN GẦN BẾN ĐÔNG'), 'cang'),
    ("Thầy thư lại quỳ dưới thềm, kể lại từng tờ giấy, từng lời tôi đã dặn.",
     sh(QUAN('THẦY THƯ LẠI', x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='cung', night=True), 'cang'),
    ("Người ngồi trên chỉ là một cái bóng sau tấm rèm, tay xoay xoay chén trà.",
     sh(QUAN('???', x=540, pose='ngoi', expr='gian', focus=True), bg='cung', night=True, lantern=(540, 960)), 'cang'),
    ("Người ấy nghe hết, rồi đặt chén trà xuống, rất nhẹ.",
     sh(QUAN('???', x=540, pose='ngoi', expr='gian', focus=True), bg='cung', night=True, cam=[[1.2, 540, 1000]]), 'cang'),
    ("Tên Khải này, phải tìm hiểu xem hắn thực sự là ai.",
     sh(QUAN('???', x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung', night=True, card=ban('"HẮN THỰC SỰ LÀ AI?"', 40)), 'cang'),
    ("Hắn không đọc sách thánh hiền, không học binh thư, vậy mà biết cách làm mọi thứ ta chưa từng thấy.",
     sh(QUAN('???', x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung', night=True), 'cang'),
    ("Hãy tìm xem trước mùa xuân năm ngoái, hắn ở đâu.",
     sh(QUAN('???', x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung', night=True), 'cang'),
    ("Câu hỏi ấy, chính tôi cũng không thể trả lời mà không bị coi là kẻ điên.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='cung', night=True), 'buon'),
    ("Từ một chiếc hòm bị mất, cuộc điều tra của tôi giờ đã chạm vào một bàn tay nằm sâu trong triều đình.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True, card=ban('TỪ CHIẾC HÒM → ÂM MƯU TRONG TRIỀU', 32)), 'buon'),
    ("Và bàn tay ấy, cũng đang bắt đầu lần ngược về phía tôi.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='cung', night=True, cam=[[1.15, 540, 1000]]), 'cang'),
    ("Còn bạn, bạn nghĩ trong ba người, ai là người làm lộ tin?",
     sh(QUAN('QUAN COI THUYỀN', x=300, pose='dung', expr='gian'), dict(id='tu', name='NGƯỜI GIÚP VIỆC', x=540, pose='dung', expr='gian'), QUAN('THẦY THƯ LẠI', x=780, pose='dung', expr='gian', flip=True), bg='cung', card=dict(type='choice', a='QUAN COI THUYỀN', b='THẦY THƯ LẠI', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Tôi về đến kinh thành', 'Tôi trải ra ba tờ', 'Sáng hôm sau, tôi trao', 'Chiều hôm ấy, tôi ra quán', 'Ba ngày sau, ở chính', 'Cùng đêm ấy, ở một phủ')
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
        end_next='TẬP 31: BẾP LỬA BÊN KIA BIÊN GIỚI', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
