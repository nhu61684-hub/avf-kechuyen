#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 12: Sai lệch 300 thăng (dàn ý chương 14).

Nối tập 11: kho muối thiếu 300 thăng, thủ kho biến mất, ông Túc bước vào hỏi "ngươi đếm xong chưa?".
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 12" to (06/12).
Chủ chốt 06/12 20:11: tập dài khoảng 2 phút 55 (≈ 60 câu).

CÓ THẬT (mỗi ý ≥ 2 nguồn, đã kiểm ở tập 10):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên, Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; VTC News 21/11/2024; hcmussh.edu.vn/static/document/12938.pdf.
- Kinh đô nhà Lý là Thăng Long; vua năm 1075 là Lý Nhân Tông (sinh 1066).
  Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn.
HƯ CẤU: thẻ gỗ nhà họ Đỗ, thuyền ở bến, lời khai thủ kho, lời mời của Túc, Đỗ Minh Túc (quan coi thuế, nhân vật hư cấu theo hồ sơ), kho muối, thủ kho, số bao/số thăng,
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 12
JOB = 'tmdv-t12'
TITLE = 'Sai lệch 300 thăng'

K = lambda **kw: dict(id='khai', name='KHẢI', **kw)
TH = lambda **kw: dict(id='thinh', name='LÊ VĂN THỊNH', **kw)
TC = lambda **kw: dict(id='tuc', name='ĐỖ MINH TÚC', **kw)
Q = lambda **kw: dict(id='quan', name='QUAN COI NGỤC', **kw)
HO = lambda **kw: dict(id='linh', name='ĐINH VĂN HỔ', **kw)
NA = lambda **kw: dict(id='ngocanh', name='NGỌC ANH', **kw)
TK = lambda **kw: dict(id='tu', name='THỦ KHO', **kw)
PHU = lambda x, **kw: dict(id='tu', x=x, s=.78, pose='di', ganh=True, **kw)

MUOI = lambda x, w=170, lab='BAO MUỐI', f=1: [x, w, lab, f]

# (câu, cảnh, nhạc)
S = [
    # --- HOOK xuyên không
    ("Tôi là kỹ sư năm 2026, trượt chân xuống sông Cầu giữa một trận giông.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.12, 420, 1060]]), 'mo'),
    ("Mở mắt ra, tôi đã ở năm 1075, giữa kinh thành Thăng Long thời nhà Lý.",
     dict(bg='lang_song', cast=[K(x=420, pose='ngoi', expr='ngac', talk=True)], cam=[[1.08, 470, 1060], [1.0, 540, 960]]), 'mo'),
    # --- tóm tập trước
    ("Tập trước, quan thuế Đỗ Minh Túc bắt tôi đếm lại kho muối trong ba ngày.",
     dict(bg='kho', label='TẬP TRƯỚC', baskets=[MUOI(220), MUOI(440)], cast=[TC(x=800, pose='chi', expr='cuoi', talk=True, flip=True)],
          card=dict(type='banner', text='HẠN: 3 NGÀY', fs=44, y=566, delay=1.0)), 'lang'),
    ("Đếm xong, kho thiếu ba trăm thăng, còn thủ kho thì biến mất.",
     dict(bg='kho', baskets=[MUOI(540, 180, 'BAO VƠI', .85)], cast=[K(x=860, pose='dung', expr='so', flip=True)],
          card=dict(type='paper', lines=['!THIẾU 300 THĂNG', 'THỦ KHO BỎ TRỐN'], fs=42, y=580)), 'cang'),
    # --- nói thật
    ("Ông Túc hỏi tôi đếm xong chưa.",
     dict(bg='kho', label='CHIỀU NGÀY THỨ BA', cast=[K(x=330, pose='dung', expr='so'), TC(x=740, pose='dung', expr='cuoi', talk=True, flip=True, focus=True)]), 'cang'),
    ("Tôi mở sổ, đọc to: thiếu ba trăm thăng muối.",
     dict(bg='kho', cast=[K(x=420, pose='cam', prop='so', expr='gian', talk=True, focus=True), TC(x=820, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='table', cols=['', 'SỔ', 'THẬT'], rows=[['Muối', '6.000 thăng', '5.700 thăng']], cw=[180, 240, 240], hl=0, y=590)), 'cang'),
    ("Cả kho im lặng, chỉ còn tiếng chuỗi hạt lách cách.",
     dict(bg='kho', cast=[NA(x=200, pose='ngoi_giay', expr='so'), K(x=450, pose='dung', expr='so'), TC(x=760, pose='dung', expr='cuoi', flip=True, focus=True)],
          cam=[[1.0, 540, 960], [1.16, 700, 1040]]), 'cang'),
    ("Tôi tưởng ông sẽ nổi giận.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.14, 540, 1060]]), 'cang'),
    ("Nhưng ông chỉ cười, khen tôi đếm giỏi hơn cả quan coi kho của ông.",
     dict(bg='kho', cast=[TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Rồi ông hỏi: vậy kẻ nào lấy?",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='thuong'), TC(x=740, pose='chi', expr='gian', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='KẺ NÀO LẤY?', fs=46, y=566)), 'cang'),
    ("Tôi nói, tôi chưa biết, nhưng muối không tự bay khỏi bao buộc kín.",
     dict(bg='kho', baskets=[MUOI(330, 190, 'BAO BUỘC KÍN', .85)], cast=[K(x=760, pose='chi', expr='thuong', talk=True, flip=True)]), 'lang'),
    ("Tôi xin đi theo dấu chân ở cửa sau, ngay trước khi trời tối.",
     dict(bg='kho', cast=[K(x=330, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', prop='giao', expr='thuong', flip=True)]), 'cang'),
    # --- lần dấu
    ("Ông Hổ cầm giáo đi trước, tôi đi sau.",
     dict(bg='lang_song', label='BẾN SÔNG · CHẠNG VẠNG', cast=[HO(x=420, pose='di', prop='giao', expr='gian'), K(x=720, pose='di', expr='thuong')]), 'cang'),
    ("Dấu chân dẫn qua bãi cát, xuống thẳng bến sông.",
     dict(bg='lang_song', cast=[HO(x=300, pose='di', prop='giao', expr='gian'), K(x=560, pose='di', expr='so')],
          cam=[[1.0, 540, 960], [1.1, 420, 1060]]), 'cang'),
    ("Một con thuyền nhỏ đang tháo dây, dưới khoang phủ kín rơm.",
     dict(bg='lang_song', baskets=[[620, 230, 'THUYỀN · PHỦ RƠM', .7]], cast=[TK(x=880, pose='cui', expr='so', flip=True)]), 'cang'),
    ("Người đang cúi đẩy thuyền chính là thủ kho.",
     dict(bg='lang_song', baskets=[[460, 230, 'THUYỀN', .7]], cast=[TK(x=760, pose='cui', expr='so', focus=True, flip=True)],
          cam=[[1.0, 540, 960], [1.16, 700, 1060]]), 'cang'),
    ("Ông Hổ quát một tiếng, hắn đứng sững, hai tay buông thõng.",
     dict(bg='lang_song', cast=[HO(x=330, pose='chi', prop='giao', expr='gian', talk=True), TK(x=760, pose='dung', expr='so', flip=True, focus=True)]), 'cang'),
    ("Tôi vén lớp rơm lên.",
     dict(bg='lang_song', baskets=[[540, 240, 'THUYỀN', .7]], cast=[K(x=820, pose='cui', expr='thuong', flip=True)]), 'cang'),
    ("Dưới đó là mấy chục cái túi nhỏ, túi nào cũng đầy muối trắng.",
     dict(bg='lang_song', baskets=[[260, 140, 'TÚI MUỐI', 1], [440, 140, 'TÚI MUỐI', 1], [620, 140, 'TÚI MUỐI', 1], [800, 140, 'TÚI MUỐI', 1]], cast=[],
          card=dict(type='banner', text='MUỐI GIẤU DƯỚI RƠM', fs=40, y=566)), 'cang'),
    # --- lời khai
    ("Muối trong túi còn ẩm, như vừa mới xúc ra đêm qua.",
     dict(bg='lang_song', baskets=[[540, 160, 'TÚI MUỐI ẨM', 1]], cast=[K(x=840, pose='cui', expr='gian', flip=True)]), 'cang'),
    ("Thủ kho quỳ xuống, khai hết.",
     dict(bg='lang_song', label='LỜI KHAI', cast=[TK(x=540, pose='ngoi', expr='so', talk=True, focus=True)]), 'buon'),
    ("Mỗi đêm hắn mở vài bao, xúc ra mỗi bao nửa thăng, rồi buộc lại như cũ.",
     dict(bg='kho', lantern=(540, 960), baskets=[MUOI(330, 180, 'XÚC NỬA THĂNG', .9), [640, 110, 'TÚI', .6]], cast=[TK(x=880, pose='cui', expr='so', flip=True)],
          card=dict(type='paper', lines=['MỖI BAO: −½ THĂNG', 'BUỘC LẠI NHƯ CŨ'], fs=40, y=580)), 'buon'),
    ("Đếm bao thì đủ, nên chẳng ai phát hiện.",
     dict(bg='kho', baskets=[MUOI(300), MUOI(540), MUOI(780)], cast=[],
          card=dict(type='table', cols=['', 'SỐ BAO', 'MUỐI'], rows=[['Kiểm kiểu cũ', 'ĐỦ', '?']], cw=[260, 200, 180], y=590)), 'buon'),
    ("Sáu trăm bao, mỗi bao nửa thăng, đúng ba trăm thăng.",
     dict(bg='kho', cast=[K(x=860, pose='chi', expr='gian', flip=True)],
          card=dict(type='table', title='PHÉP TÍNH', cols=['BAO', 'MỖI BAO', 'TỔNG'], rows=[['600', '½ thăng', '300 thăng']], cw=[180, 220, 240], hl=0, y=570)), 'cang'),
    ("Tôi hỏi, muối này bán cho ai, tiền nộp về đâu?",
     dict(bg='lang_song', cast=[K(x=330, pose='chi', expr='gian', talk=True, focus=True), TK(x=740, pose='ngoi', expr='so', flip=True)]), 'cang'),
    ("Hắn run run móc trong người ra một cái thẻ gỗ.",
     dict(bg='lang_song', cast=[TK(x=540, pose='ngoi_tay', expr='so', focus=True)], cam=[[1.12, 540, 1060]]), 'cang'),
    ("Trên thẻ khắc một chữ Hán, nét rất sâu.",
     dict(bg='lang_song', cast=[], card=dict(type='paper', title='THẺ GỖ', lines=['MỘT CHỮ HÁN', 'KHẮC RẤT SÂU'], fs=44, y=590)), 'cang'),
    ("Tôi chưa đọc được chữ Hán, nhưng ông Hổ đọc ra ngay: chữ Đỗ.",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='ngac'), HO(x=740, pose='chi', prop='giao', expr='so', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='CHỮ KHẮC: ĐỖ', fs=48, y=566)), 'cang'),
    ("Họ Đỗ, đúng họ của ông quan vừa ra đề cho tôi.",
     dict(bg='nguc_sang', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.0, 540, 960], [1.18, 540, 1040]]), 'cang'),
    # --- đối chiếu
    ("Về kho, Ngọc Anh lật sổ đối chiếu lại một lần nữa.",
     dict(bg='kho', label='ĐÊM NGÀY THỨ BA', lantern=(540, 960), cast=[NA(x=540, pose='ngoi_giay', expr='thuong', focus=True)]), 'lang'),
    ("Các lô thiếu đều nằm sát cửa sau, chỗ tối nhất kho.",
     dict(bg='kho', lantern=(540, 960), baskets=[MUOI(220, 150, 'CỬA TRƯỚC · ĐỦ', 1), MUOI(820, 150, 'CỬA SAU · THIẾU', .85)], cast=[NA(x=520, pose='chi', expr='gian', talk=True)]), 'cang'),
    ("Cô nói nhỏ, người làm việc này biết rõ ai sẽ kiểm, và kiểm kiểu gì.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=330, pose='dung', expr='so'), NA(x=740, pose='ngoi_tay', expr='gian', talk=True, flip=True, focus=True)]), 'cang'),
    ("Nếu là bạn, bạn có đưa cái thẻ gỗ này cho chính ông Túc không?",
     dict(bg='kho', cast=[K(x=540, pose='cam', expr='thuong', s=.85)],
          card=dict(type='choice', a='ĐƯA CHO ÔNG TÚC', b='GIỮ LẠI LÀM CHỨNG', fs=32, y=580)), 'cang'),
    ("Tôi chọn đặt cả thẻ gỗ lẫn sổ lên chiếu, trước mặt mọi người.",
     dict(bg='kho', mat=True, cast=[K(x=420, pose='cui', prop='so', expr='gian', focus=True), HO(x=820, pose='dung', prop='giao', expr='thuong', flip=True)]), 'cang'),
    ("Có ông Hổ làm chứng, có Ngọc Anh giữ sổ, không ai giấu được nữa.",
     dict(bg='kho', mat=True, cast=[NA(x=220, pose='ngoi_giay', expr='thuong'), K(x=540, pose='dung', expr='gian', talk=True), HO(x=860, pose='dung', prop='giao', expr='thuong', flip=True)]), 'lang'),
    # --- Túc phản ứng
    ("Ông Túc cầm thẻ gỗ lên, xoay xoay trong tay.",
     dict(bg='kho', label='ÔNG TÚC', cast=[TC(x=540, pose='cam', expr='cuoi', focus=True)], cam=[[1.12, 540, 1040]]), 'cang'),
    ("Ông thở dài, bảo thủ kho là người họ hàng xa, nhà nghèo nên dại dột.",
     dict(bg='kho', cast=[TC(x=540, pose='dung', expr='buon', talk=True, focus=True)]), 'cang'),
    ("Rồi ông sai lính trói thủ kho, giải lên quan xử theo phép nước.",
     dict(bg='kho', cast=[TC(x=300, pose='chi', expr='gian', talk=True), dict(id='linh', x=620, s=.9, pose='dung', prop='giao', flip=True), TK(x=860, pose='cui', expr='so', flip=True)]), 'cang'),
    ("Ông xử nhanh đến mức tôi chưa kịp hỏi thêm một câu.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='ngac', focus=True)], cam=[[1.14, 540, 1060]]), 'cang'),
    ("Người duy nhất biết chuyện, giờ đã không còn đứng đây để khai thêm.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.0, 540, 960], [1.12, 540, 1060]]), 'buon'),
    ("Thủ kho bị giải đi, mắt vẫn không dám nhìn về phía ông Túc.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.9, pose='di', prop='giao'), TK(x=560, pose='di', expr='buon'), TC(x=880, pose='dung', expr='cuoi', flip=True)]), 'buon'),
    # --- lời mời
    ("Lúc ấy, ông Túc mới quay sang tôi.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=330, pose='dung', expr='thuong'), TC(x=740, pose='dung', expr='cuoi', flip=True, focus=True)]), 'cang'),
    ("Ông nói, đúng số thì ra khỏi ngục, ta giữ lời.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='cuoi'), TC(x=740, pose='chi', expr='cuoi', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='ĐƯỢC RA KHỎI NGỤC', fs=40, y=566)), 'lang'),
    ("Từ đêm nay, ngươi ở nhà trọ cạnh bến, có người đưa cơm.",
     dict(bg='lang_song', cast=[TC(x=420, pose='chi', expr='cuoi', talk=True), K(x=760, pose='dung', expr='ngac', flip=True)]), 'lang'),
    ("Rồi ông nói thêm, giọng nhỏ như kể chuyện nhà.",
     dict(bg='kho', lantern=(540, 960), cast=[TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True)], cam=[[1.16, 540, 1040]]), 'cang'),
    ("Người tính giỏi như ngươi, ở ngục thì phí.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=330, pose='dung', expr='thuong'), TC(x=740, pose='dung', expr='cuoi', talk=True, flip=True, focus=True)]), 'cang'),
    ("Về làm dưới trướng ta, coi sổ muối cho cả vùng biển.",
     dict(bg='kho', baskets=[MUOI(200), MUOI(420)], cast=[TC(x=740, pose='chi', expr='cuoi', talk=True, flip=True, focus=True)],
          card=dict(type='paper', title='LỜI MỜI', lines=['VỀ DƯỚI TRƯỚNG HỌ ĐỖ', 'COI SỔ MUỐI VÙNG BIỂN'], fs=38, y=580)), 'cang'),
    ("Có nhà, có lương, không ai còn gọi ngươi là gian tế.",
     dict(bg='kho', cast=[TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True)],
          card=dict(type='paper', lines=['CÓ NHÀ', 'CÓ LƯƠNG', 'HẾT TIẾNG GIAN TẾ'], fs=40, y=580, stagger=0.6)), 'cang'),
    ("Ngọc Anh đứng sau lưng tôi, khẽ nói: hắn đang mua anh đấy.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=420, pose='dung', expr='thuong'), NA(x=700, pose='dung', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Ông Hổ thì quay mặt ra cửa, như không nghe thấy gì.",
     dict(bg='kho', cast=[HO(x=540, pose='dung', prop='giao', expr='thuong', flip=True, focus=True)]), 'cang'),
    # --- suy nghĩ
    ("Ông là lính, ông biết có những chuyện không nên nghe.",
     dict(bg='kho', cast=[HO(x=540, pose='dung', prop='giao', expr='buon', flip=True, focus=True)], cam=[[1.14, 540, 1040]]), 'buon'),
    ("Tôi nhìn cái thẻ gỗ, rồi nhìn nụ cười của ông Túc.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=330, pose='cam', expr='so', focus=True), TC(x=760, pose='dung', expr='cuoi', flip=True)]), 'buon'),
    ("Ông vừa mất một thủ kho, mà mặt không đổi sắc.",
     dict(bg='kho', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.18, 540, 1040]]), 'buon'),
    ("Ở năm 2026, tôi đã thấy kiểu người này trong những bản báo cáo đẹp.",
     dict(bg='song_mua', cast=[dict(id='khai2026', name='KHẢI', x=540, pose='dung', prop='dt', ps=1, expr='thuong', focus=True)],
          card=dict(type='banner', text='NĂM 2026', fs=44, y=566)), 'mo'),
    ("Họ không sợ người đếm giỏi, họ chỉ sợ người đếm giỏi mà không về phe mình.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='paper', lines=['!KHÔNG SỢ NGƯỜI ĐẾM GIỎI', 'CHỈ SỢ NGƯỜI KHÔNG VỀ PHE'], fs=36, y=580)), 'buon'),
    ("Nhận lời, tôi ra khỏi ngục, có chỗ đứng ở kinh thành.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)],
          card=dict(type='paper', lines=['NHẬN: RA NGỤC · CÓ CHỖ ĐỨNG'], fs=36, y=590)), 'buon'),
    ("Từ chối, tôi có thêm một kẻ thù biết cười.",
     dict(bg='kho', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)],
          card=dict(type='paper', lines=['!TỪ CHỐI: THÊM 1 KẺ THÙ'], fs=40, y=590)), 'buon'),
    # --- kết
    ("Ông Túc không đợi tôi trả lời.",
     dict(bg='kho', label='ĐÊM', cast=[K(x=330, pose='dung', expr='so'), TC(x=740, pose='di', expr='cuoi', flip=True)]), 'cang'),
    ("Ông đặt cái thẻ gỗ vào tay tôi, bảo sáng mai cho ông câu trả lời.",
     dict(bg='kho', cast=[K(x=380, pose='cam', expr='ngac'), TC(x=700, pose='chi', expr='cuoi', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='HẠN: SÁNG MAI', fs=44, y=566)), 'cang'),
    ("Tiếng chuỗi hạt xa dần ngoài bến sông.",
     dict(bg='lang_song', cast=[TC(x=760, pose='di', expr='cuoi', s=.8)], cam=[[1.0, 540, 960], [1.08, 760, 1000]]), 'ket'),
    ("Đêm ấy, tôi được ngủ ngoài song sắt lần đầu từ khi lên kinh.",
     dict(bg='lang_song', label='NHÀ TRỌ CẠNH BẾN', lantern=(540, 960), cast=[K(x=540, pose='ngoi', expr='thuong', focus=True)]), 'ket'),
    ("Vậy mà tôi không chợp mắt nổi.",
     dict(bg='lang_song', lantern=(540, 960), cast=[K(x=540, pose='ngoi', expr='buon', focus=True)], cam=[[1.14, 540, 1060]]), 'ket'),
    ("Cái thẻ gỗ họ Đỗ nằm trên ngực tôi, nặng như một hòn đá.",
     dict(bg='lang_song', lantern=(540, 960), cast=[K(x=540, pose='ngoi', expr='buon', focus=True)],
          card=dict(type='paper', title='THẺ GỖ', lines=['HỌ ĐỖ'], fs=50, y=590)), 'ket'),
    ("Kỹ sư năm 2026 như tôi đếm đúng ba trăm thăng muối, mà không biết đếm lòng người.",
     dict(bg='lang_song', lantern=(540, 960), cast=[K(x=540, pose='ngoi_tay', expr='thuong', focus=True)], cam=[[1.0, 540, 960], [1.15, 540, 1060]]), 'ket'),
    ("Ngày mai, tôi nhận lời ông Túc, hay từ chối?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong'), TC(x=740, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='choice', a='NHẬN LỜI', b='TỪ CHỐI', fs=40, y=580)), 'ket'),
]

PARA_STARTS = ('Tập trước', 'Ông Túc hỏi tôi', 'Ông Hổ cầm giáo', 'Thủ kho quỳ', 'Về kho, Ngọc Anh', 'Ông Túc cầm thẻ',
               'Lúc ấy, ông Túc', 'Tôi nhìn cái thẻ', 'Ông Túc không đợi', 'Kỹ sư năm 2026')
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
        end_next='TẬP 13: LỜI TỪ CHỐI', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t12.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
