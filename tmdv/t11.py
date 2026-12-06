#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 11: Thử thách của quan thuế (dàn ý chương 13).

Nối tập 10: gà gáy, Lê Văn Thịnh nói "sáng mai quan coi thuế sẽ tự đến thử ngươi".
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 11" to (06/12).
Chủ chốt 06/12 20:11: tập dài khoảng 2 phút 55 (≈ 60 câu).

CÓ THẬT (mỗi ý ≥ 2 nguồn, đã kiểm ở tập 10):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên, Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; VTC News 21/11/2024; hcmussh.edu.vn/static/document/12938.pdf.
- Kinh đô nhà Lý là Thăng Long; vua năm 1075 là Lý Nhân Tông (sinh 1066).
  Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn.
HƯ CẤU: Đỗ Minh Túc (quan coi thuế, nhân vật hư cấu theo hồ sơ), kho muối, thủ kho, số bao/số thăng,
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 11
JOB = 'tmdv-t11'
TITLE = 'Thử thách của quan thuế'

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
    ("Tôi là kỹ sư năm 2026, bị nước sông Cầu cuốn đi trong một chiều giông.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.12, 420, 1060]]), 'mo'),
    ("Tỉnh dậy, tôi đang nằm trên bãi sông năm 1075.",
     dict(bg='lang_song', cast=[K(x=420, pose='ngoi', expr='ngac', talk=True)], cam=[[1.08, 470, 1060], [1.0, 540, 960]]), 'mo'),
    # --- tóm tập trước
    ("Tập trước, tân khoa Lê Văn Thịnh vào ngục tranh luận với tôi suốt đêm.",
     dict(bg='nguc_dem', label='TẬP TRƯỚC', lantern=(540, 980), mat=True,
          cast=[K(x=330, pose='ngoi', expr='thuong'), TH(x=730, pose='ngoi', expr='thuong', flip=True, talk=True)]), 'lang'),
    ("Gà gáy, ông dặn: sáng mai quan coi thuế sẽ tự đến thử ngươi.",
     dict(bg='nguc', cast=[K(x=300, pose='ngoi', expr='ngac'), TH(x=730, pose='chi', expr='gian', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='QUAN THUẾ SẼ ĐẾN', fs=40, y=566, delay=0.8)), 'cang'),
    # --- quan thuế đến
    ("Sáng ra, cửa ngục mở, một ông quan béo trắng bước vào.",
     dict(bg='nguc_sang', label='SÁNG HÔM SAU', fg_bars=[600, 1080],
          cast=[K(x=300, pose='ngoi', expr='ngac'), TC(x=760, pose='di', expr='cuoi', flip=True)]), 'cang'),
    ("Ông cười rất hiền, tay lần một chuỗi hạt.",
     dict(bg='nguc_sang', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1040]]), 'cang'),
    ("Quan coi ngục cúi rạp, gọi ông là quan Đỗ Minh Túc, coi thuế muối.",
     dict(bg='nguc_sang', cast=[TC(x=330, pose='dung', expr='cuoi'), Q(x=740, pose='cui', expr='so', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='ĐỖ MINH TÚC · QUAN COI THUẾ', fs=32, y=566, delay=0.9)), 'lang'),
    ("Ông không hỏi tôi từ đâu tới.",
     dict(bg='nguc_sang', cast=[K(x=330, pose='ngoi', expr='thuong'), TC(x=740, pose='dung', expr='cuoi', flip=True)]), 'lang'),
    ("Ông chỉ đặt xuống chiếu một quyển sổ dày.",
     dict(bg='nguc_sang', mat=True, cast=[K(x=330, pose='ngoi', expr='ngac'), TC(x=740, pose='cui', prop='so', expr='cuoi', flip=True, focus=True)]), 'lang'),
    ("Đây là sổ kho muối, chở từ một châu ven biển phía đông về kinh.",
     dict(bg='kho', baskets=[MUOI(250), MUOI(470), MUOI(690)],
          cast=[TC(x=900, pose='chi', expr='cuoi', talk=True, flip=True)],
          card=dict(type='paper', title='SỔ KHO MUỐI', lines=['CHỞ TỪ CHÂU VEN BIỂN', 'VỀ KINH THÀNH'], fs=38, y=580)), 'lang'),
    ("Sổ ghi sáu trăm bao, mỗi bao mười thăng.",
     dict(bg='kho', baskets=[MUOI(330), MUOI(560)], cast=[TC(x=860, pose='chi', expr='cuoi', talk=True, flip=True)],
          card=dict(type='table', title='SỔ GHI', cols=['BAO', 'THĂNG/BAO', 'TỔNG'], rows=[['600', '10', '6.000 thăng']], cw=[200, 240, 260], y=580)), 'lang'),
    ("Ngươi giỏi tính thì đếm lại cho ta, hạn ba ngày.",
     dict(bg='nguc_sang', cast=[K(x=330, pose='ngoi', expr='so'), TC(x=740, pose='chi', expr='gian', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='HẠN: 3 NGÀY', fs=44, y=566)), 'cang'),
    ("Đúng số thì ra khỏi ngục, sai một bao thì ở lại đây.",
     dict(bg='nguc_sang', fg_bars=[620, 1080], cast=[K(x=330, pose='ngoi', expr='so', focus=True), TC(x=800, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='paper', lines=['ĐÚNG → RA NGỤC', '!SAI → Ở LẠI'], fs=44, y=580)), 'cang'),
    ("Ông vừa cười vừa nói, mà tôi thấy lạnh sống lưng.",
     dict(bg='nguc_sang', cast=[K(x=540, pose='ngoi', expr='so', focus=True)], cam=[[1.1, 540, 1060], [1.2, 540, 1080]]), 'cang'),
    # --- NGÀY 1
    ("Người áp giải tôi ra kho lại là người quen, Đinh Văn Hổ.",
     dict(bg='lang_song', label='NGÀY THỨ NHẤT', cast=[K(x=360, pose='di', expr='thuong'), HO(x=700, pose='di', prop='giao', expr='thuong', flip=True)]), 'lang'),
    ("Ông lính tập tễnh đã giải tôi từ làng lên kinh.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='cuoi', focus=True)]), 'lang'),
    ("Kho muối nằm sát bến sông, mái thấp, tối và mặn chát.",
     dict(bg='kho', label='KHO MUỐI BẾN SÔNG', baskets=[MUOI(150, 150), MUOI(330, 150), MUOI(510, 150), MUOI(690, 150), MUOI(870, 150)], cast=[]), 'lang'),
    ("Bao chồng lên bao, cao quá đầu người.",
     dict(bg='kho', baskets=[MUOI(200, 190), MUOI(420, 190), MUOI(640, 190), MUOI(860, 190)],
          cast=[K(x=540, pose='dung', expr='ngac', s=.8)], cam=[[1.0, 540, 960], [1.14, 540, 900]]), 'lang'),
    ("Thủ kho chắp tay chào, mắt cứ liếc về phía cửa.",
     dict(bg='kho', baskets=[MUOI(220), MUOI(440)], cast=[TK(x=640, pose='cui', expr='so', focus=True), K(x=900, pose='dung', expr='thuong', flip=True)]), 'cang'),
    ("Tôi thử đong một bao bằng cái thăng gỗ.",
     dict(bg='kho', baskets=[MUOI(330, 190, 'BAO SỐ 1', 1), [620, 120, 'THĂNG GỖ', .4]], cast=[K(x=860, pose='cam', expr='thuong', flip=True, focus=True)]), 'lang'),
    ("Một bao mất gần một khắc.",
     dict(bg='kho', baskets=[[420, 120, 'THĂNG GỖ', .7]], cast=[K(x=660, pose='cui', expr='buon', focus=True)],
          card=dict(type='paper', lines=['1 BAO ≈ 1 KHẮC'], fs=44, y=600)), 'buon'),
    ("Sáu trăm bao thì phải đong cả tháng, không phải ba ngày.",
     dict(bg='kho', baskets=[MUOI(250), MUOI(470), MUOI(690)], cast=[K(x=900, pose='ngoi', expr='buon', flip=True)],
          card=dict(type='table', cols=['ĐONG TỪNG BAO', 'CẦN'], rows=[['600 bao', '≈ 1 tháng']], cw=[320, 260], hl=0, y=590)), 'buon'),
    ("Ông Túc biết điều đó, nên mới ra đề như thế.",
     dict(bg='nguc_sang', cast=[TC(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.12, 540, 1040]]), 'cang'),
    ("Đề thi này không để thử tôi, mà để tôi thua.",
     dict(bg='nguc_sang', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.18, 540, 1060]],
          card=dict(type='banner', text='ĐỀ THI ĐỂ THUA', fs=40, y=566)), 'cang'),
    ("Đêm ấy, tôi ngồi bên đống bao, cầm mẩu than vẽ xuống nền đất.",
     dict(bg='kho', label='ĐÊM THỨ NHẤT', lantern=(540, 960), baskets=[MUOI(200), MUOI(880)],
          cast=[K(x=540, pose='ngoi_than', expr='thuong', focus=True)]), 'lang'),
    ("Ở năm 2026, chẳng ai đếm từng hạt gạo trong kho.",
     dict(bg='song_mua', cast=[dict(id='khai2026', name='KHẢI', x=540, pose='dung', prop='dt', ps=1, expr='thuong', focus=True)],
          card=dict(type='banner', text='NĂM 2026', fs=44, y=566)), 'mo'),
    ("Người ta chia kho thành lô, rồi đong kỹ vài bao làm mẫu.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=860, pose='chi', expr='cuoi', talk=True, flip=True)],
          card=dict(type='table', title='CHIA LÔ', cols=['LÔ', 'SỐ BAO', 'ĐONG MẪU'], rows=[['Lô 1', '10', '1 bao'], ['Lô 2', '10', '1 bao']], cw=[180, 220, 240], y=570)), 'lang'),
    # --- NGÀY 2: chia nhóm
    ("Sáng hôm sau, tôi xin ông Hổ gọi thêm phu bến.",
     dict(bg='lang_song', label='NGÀY THỨ HAI', cast=[K(x=360, pose='chi', expr='thuong', talk=True), HO(x=720, pose='dung', prop='giao', expr='thuong', flip=True)]), 'lang'),
    ("Tôi chia họ làm ba nhóm.",
     dict(bg='kho', baskets=[MUOI(540, 150)], cast=[PHU(180), PHU(340), K(x=560, pose='chi', expr='cuoi', talk=True, focus=True), PHU(780, flip=True), PHU(930, flip=True)],
          card=dict(type='banner', text='CHIA BA NHÓM', fs=44, y=566)), 'lang'),
    ("Nhóm thứ nhất khiêng bao, xếp thành từng lô mười bao một.",
     dict(bg='kho', baskets=[MUOI(560, 160, 'LÔ 1 · 10 BAO'), MUOI(800, 160, 'LÔ 2 · 10 BAO')], cast=[PHU(180), PHU(340)],
          card=dict(type='paper', lines=['NHÓM 1: KHIÊNG · XẾP LÔ'], fs=40, y=590)), 'lang'),
    ("Nhóm thứ hai đong kỹ một bao bất kỳ trong mỗi lô.",
     dict(bg='kho', baskets=[MUOI(300, 180, 'BAO MẪU', 1), [600, 120, 'THĂNG GỖ', .7]], cast=[dict(id='tu', x=820, s=.8, pose='cam', flip=True)],
          card=dict(type='paper', lines=['NHÓM 2: ĐONG MẪU'], fs=40, y=590)), 'lang'),
    ("Nhóm thứ ba ghi sổ, theo bốn cột tôi đã dạy ở làng.",
     dict(bg='kho', cast=[NA(x=380, pose='ngoi_giay', expr='thuong', focus=True), K(x=760, pose='dung', expr='ngac', flip=True)],
          card=dict(type='table', title='SỔ BỐN CỘT', cols=['LÔ', 'BAO', 'MẪU', 'GHI CHÚ'], rows=[['1', '10', '10 thăng', ''], ['2', '10', '9,5 thăng', '!']], y=560)), 'lang'),
    ("Người cầm bút nhóm ba lại là Ngọc Anh.",
     dict(bg='kho', cast=[NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True)], cam=[[1.0, 540, 960], [1.14, 540, 1040]]), 'lang'),
    ("Cô nghe tin tôi ra kho, liền xin vào chép sổ giúp.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='cuoi'), NA(x=740, pose='ngoi_giay', expr='gian', talk=True, flip=True)]), 'lang'),
    ("Cô bảo, cô đến để xem tôi thua chứ không phải để giúp.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='ngac'), NA(x=740, pose='ngoi_giay', expr='cuoi', talk=True, flip=True, focus=True)]), 'lang'),
    # --- gậy thước
    ("Còn một chuyện nữa: bao to bao nhỏ không đều nhau.",
     dict(bg='kho', baskets=[MUOI(300, 210, 'BAO TO'), MUOI(600, 130, 'BAO NHỎ')], cast=[K(x=860, pose='chi', expr='thuong', talk=True, flip=True)]), 'lang'),
    ("Tôi xin một cây gậy tre, khắc vạch theo đúng chiều cao một bao chuẩn.",
     dict(bg='kho', baskets=[MUOI(360, 180, 'BAO CHUẨN')], cast=[K(x=700, pose='cam', prop='giao', expr='thuong', focus=True)],
          card=dict(type='banner', text='GẬY THƯỚC CHUẨN', fs=40, y=566)), 'lang'),
    ("Bao nào thấp hơn vạch, đánh dấu than, đem đong riêng.",
     dict(bg='kho', baskets=[MUOI(300, 180, 'ĐỦ VẠCH'), MUOI(600, 130, 'THẤP · ĐONG RIÊNG', .6)], cast=[K(x=880, pose='chi', expr='thuong', flip=True)],
          card=dict(type='paper', lines=['ĐỦ VẠCH → ĐẾM', '!THẤP → ĐONG RIÊNG'], fs=40, y=580)), 'lang'),
    ("Nếu là bạn, bạn sẽ đong từng bao, hay chia lô rồi đong mẫu?",
     dict(bg='kho', baskets=[MUOI(540, 160)], cast=[K(x=540, pose='dung', expr='thuong', s=.85)],
          card=dict(type='choice', a='ĐONG TỪNG BAO', b='CHIA LÔ · ĐONG MẪU', fs=34, y=580)), 'lang'),
    ("Đến trưa, phu bến bắt đầu làm chậm lại.",
     dict(bg='kho', label='TRƯA NGÀY THỨ HAI', baskets=[MUOI(540, 150)], cast=[dict(id='tu', x=250, s=.78, pose='ngoi'), dict(id='tu', x=820, s=.78, pose='ngoi', flip=True)]), 'buon'),
    ("Ai cũng sợ đếm nhanh xong thì mất việc.",
     dict(bg='kho', cast=[dict(id='tu', x=330, s=.8, pose='ngoi', expr='buon', talk=True), dict(id='tu', x=740, s=.8, pose='ngoi', expr='buon', flip=True)]), 'buon'),
    ("Tôi hứa, lô nào xếp xong đúng vạch, cả nhóm được thêm một bát cơm.",
     dict(bg='kho', cast=[K(x=540, pose='chi', expr='cuoi', talk=True, focus=True), PHU(220), PHU(860, flip=True)],
          card=dict(type='banner', text='XONG 1 LÔ = THÊM 1 BÁT CƠM', fs=32, y=566)), 'lang'),
    ("Ông Hổ cười lớn, bảo đời ông chưa thấy ai đếm muối kiểu ấy.",
     dict(bg='kho', cast=[HO(x=540, pose='dung', prop='giao', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Nhưng ông vẫn đứng canh cửa kho, không rời mắt khỏi tôi.",
     dict(bg='kho', cast=[HO(x=820, pose='dung', prop='giao', expr='thuong', flip=True), K(x=330, pose='chi', expr='thuong')]), 'lang'),
    ("Chiều xuống, kho đã chia xong sáu mươi lô.",
     dict(bg='kho', label='CHIỀU NGÀY THỨ HAI', baskets=[MUOI(180, 140, 'LÔ 1'), MUOI(360, 140, 'LÔ 2'), MUOI(540, 140, '…'), MUOI(720, 140, 'LÔ 59'), MUOI(900, 140, 'LÔ 60')], cast=[],
          card=dict(type='paper', lines=['60 LÔ × 10 BAO = 600 BAO'], fs=40, y=590)), 'lang'),
    ("Số bao đúng sáu trăm, không thiếu một bao.",
     dict(bg='kho', cast=[NA(x=330, pose='ngoi_giay', expr='ngac'), K(x=740, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='table', cols=['', 'SỔ', 'ĐẾM'], rows=[['Số bao', '600', '600']], cw=[220, 180, 180], y=590)), 'lang'),
    ("Tôi tưởng mình sắp được ra ngục.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.12, 540, 1040]]), 'lang'),
    # --- NGÀY 3
    ("Sang ngày thứ ba, nhóm đong mẫu mang sổ tới cho tôi.",
     dict(bg='kho', label='NGÀY THỨ BA', cast=[dict(id='tu', x=330, s=.8, pose='giay', talk=True), K(x=740, pose='dung', expr='thuong', flip=True)]), 'cang'),
    ("Lô đầu đủ mười thăng một bao.",
     dict(bg='kho', baskets=[MUOI(330, 170, 'LÔ 1', 1)], cast=[K(x=760, pose='dung', expr='thuong', flip=True)],
          card=dict(type='table', cols=['LÔ', 'MẪU'], rows=[['1', '10 thăng']], cw=[200, 240], y=600)), 'cang'),
    ("Lô thứ hai chỉ chín thăng rưỡi.",
     dict(bg='kho', baskets=[MUOI(330, 170, 'LÔ 2', .9)], cast=[K(x=760, pose='dung', expr='ngac', flip=True)],
          card=dict(type='table', cols=['LÔ', 'MẪU'], rows=[['1', '10 thăng'], ['2', '9,5 thăng']], cw=[200, 240], hl=1, y=590)), 'cang'),
    ("Lô thứ ba, thứ tư, rồi cả một dãy lô phía trong cũng vậy.",
     dict(bg='kho', baskets=[MUOI(220, 150, 'LÔ 3', .9), MUOI(420, 150, 'LÔ 4', .9), MUOI(620, 150, 'LÔ 5', .9)], cast=[K(x=880, pose='dung', expr='so', flip=True)]), 'cang'),
    ("Bao vẫn đủ bao, nhưng muối trong bao đã vơi đi.",
     dict(bg='kho', baskets=[MUOI(360, 190, 'BAO ĐỦ', .85)], cast=[K(x=760, pose='cam', expr='so', flip=True, focus=True)],
          card=dict(type='paper', lines=['ĐỦ BAO', '!THIẾU MUỐI'], fs=46, y=580)), 'cang'),
    ("Tôi bắt cả nhóm đong lại từ đầu, lần này tôi đứng xem từng thăng.",
     dict(bg='kho', baskets=[[400, 120, 'THĂNG GỖ', .9]], cast=[K(x=700, pose='cam', expr='gian', focus=True), dict(id='tu', x=200, s=.8, pose='cam')]), 'cang'),
    ("Kết quả vẫn thế.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.15, 540, 1060]]), 'cang'),
    ("Muối không thể tự bay đi khỏi những cái bao buộc kín.",
     dict(bg='kho', baskets=[MUOI(540, 200, 'BAO BUỘC KÍN', .85)], cast=[K(x=860, pose='chi', expr='gian', flip=True)]), 'cang'),
    ("Ngọc Anh cộng sổ ba lần, rồi đọc to con số cuối cùng.",
     dict(bg='kho', lantern=(540, 960), cast=[NA(x=540, pose='ngoi_giay', expr='ngac', talk=True, focus=True)]), 'cang'),
    ("Kho thiếu ba trăm thăng muối.",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='so'), NA(x=740, pose='ngoi_giay', expr='so', flip=True)],
          card=dict(type='table', title='KẾT QUẢ', cols=['', 'SỔ', 'THẬT'], rows=[['Tổng muối', '6.000 thăng', '5.700 thăng']], cw=[220, 230, 230], hl=0, y=570)), 'cang'),
    ("Ba trăm thăng, đủ cho cả một làng ăn mặn mấy tháng.",
     dict(bg='lang_song', cast=[PHU(220), PHU(540), PHU(860)],
          card=dict(type='banner', text='THIẾU 300 THĂNG', fs=46, y=566)), 'buon'),
    ("Tôi quay sang tìm thủ kho.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.0, 540, 960], [1.12, 600, 1040]]), 'cang'),
    ("Hắn đã biến mất từ lúc nào.",
     dict(bg='kho', baskets=[MUOI(220), MUOI(880)], cast=[], lantern=(540, 960)), 'cang'),
    ("Ông Hổ chỉ ra cửa sau, nơi có dấu chân còn ướt.",
     dict(bg='kho', cast=[HO(x=360, pose='chi', prop='giao', expr='gian', talk=True, focus=True), K(x=760, pose='dung', expr='so', flip=True)]), 'cang'),
    # --- kết
    ("Đúng lúc ấy, ngoài cửa vang lên tiếng lần chuỗi hạt.",
     dict(bg='kho', label='HẾT NGÀY THỨ BA', cast=[K(x=330, pose='dung', expr='so'), TC(x=800, pose='di', expr='cuoi', flip=True)]), 'cang'),
    ("Ông Túc bước vào, vẫn cười hiền như ngày đầu.",
     dict(bg='kho', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.0, 540, 960], [1.18, 540, 1040]]), 'cang'),
    ("Ông hỏi khẽ: ngươi đếm xong chưa?",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='so'), TC(x=740, pose='dung', expr='cuoi', talk=True, flip=True, focus=True)]), 'cang'),
    ("Tay tôi cầm sổ, nhưng không biết nên mở miệng thế nào.",
     dict(bg='kho', cast=[K(x=540, pose='cam', prop='so', expr='so', focus=True)], cam=[[1.15, 540, 1060]]), 'cang'),
    ("Kỹ sư năm 2026 như tôi, cuối cùng cũng đếm ra một con số không ai muốn nghe.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='thuong', focus=True)], cam=[[1.0, 540, 960], [1.15, 540, 1060]]), 'ket'),
    ("Ba trăm thăng muối ấy đã đi đâu?",
     dict(bg='kho', baskets=[MUOI(540, 180, 'BAO VƠI', .85)], cast=[],
          card=dict(type='banner', text='300 THĂNG ĐI ĐÂU?', fs=44, y=566)), 'ket'),
    ("Bạn nghĩ tôi nên nói thật với ông Túc, hay giấu con số lại?",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='thuong'), TC(x=740, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='choice', a='NÓI THẬT', b='GIẤU CON SỐ', fs=36, y=580)), 'ket'),
]

PARA_STARTS = ('Tập trước', 'Sáng ra, cửa ngục', 'Người áp giải', 'Đêm ấy, tôi ngồi', 'Sáng hôm sau', 'Còn một chuyện',
               'Đến trưa', 'Sang ngày thứ ba', 'Tôi quay sang', 'Đúng lúc ấy', 'Kỹ sư năm 2026')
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
        end_next='TẬP 12: SAI LỆCH 300 THĂNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t11.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
