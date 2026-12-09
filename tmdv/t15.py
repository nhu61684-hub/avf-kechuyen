#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 15: Bài toán gạo (dàn ý chương 17 + mở chương 18).

Nối tập 14: Lý Thường Kiệt giao Khải kiểm các kho lương phía bắc, Hổ đi kèm; "sai một lần, ta giao ngươi cho họ Đỗ".
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 15" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
Chủ chốt 06/12 20:11: tập dài khoảng 2 phút 55 (≈ 60 câu).

CÓ THẬT (mỗi ý ≥ 2 nguồn, đã kiểm ở tập 10):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên, Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; VTC News 21/11/2024; hcmussh.edu.vn/static/document/12938.pdf.
- Kinh đô nhà Lý là Thăng Long; vua năm 1075 là Lý Nhân Tông (sinh 1066).
  Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn.
- Năm 1075 Lý Thường Kiệt giữ chức Thái úy (Đôn quốc thái úy sau khi Lý Nhân Tông lên ngôi).
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; en.wikipedia "Lý Thường Kiệt" (bia "Cồ Việt quốc Thái úy Lý công thạch bi").
- Sông Tô Lịch chảy sát thành Thăng Long, là đường thủy quan trọng của kinh thành.
  Nguồn: VnExpress "Tái sinh dòng Tô Lịch"; Báo Pháp Luật "Sông Tô xưa và nay".
- Phòng tuyến sông Như Nguyệt (sông Cầu) năm 1077 do Lý Thường Kiệt chỉ huy (Khải chỉ NHỚ, chưa xảy ra).
  Nguồn: en.wikipedia "Battle of Như Nguyệt River (1077)"; SGGP (bài trên).
HƯ CẤU: các kho lương (không nêu địa danh), quan giữ kho, đấu kho lệch đấu kinh, gạo mốc, chuyện cái chân của Hổ, thợ rèn Phạm Văn Thiết; mọi lời thoại.
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 15
JOB = 'tmdv-t15'
TITLE = 'Bài toán gạo'

K = lambda **kw: dict(id='khai', name='KHẢI', **kw)
TH = lambda **kw: dict(id='thinh', name='LÊ VĂN THỊNH', **kw)
TC = lambda **kw: dict(id='tuc', name='ĐỖ MINH TÚC', **kw)
Q = lambda **kw: dict(id='quan', name='QUAN COI NGỤC', **kw)
LTK = lambda **kw: dict(id='ltk', name='THÁI ÚY LÝ THƯỜNG KIỆT', **kw)
QH = lambda **kw: dict(id='linh', name='QUÂN HẦU', **kw)
QK = lambda **kw: dict(id='quan', name='QUAN GIỮ KHO', **kw)
TT = lambda **kw: dict(id='thiet', name='PHẠM VĂN THIẾT', **kw)
GAO = lambda x, w=170, lab='BAO GẠO', f=1: [x, w, lab, f]
HO = lambda **kw: dict(id='linh', name='ĐINH VĂN HỔ', **kw)
NA = lambda **kw: dict(id='ngocanh', name='NGỌC ANH', **kw)
TK = lambda **kw: dict(id='tu', name='THỦ KHO', **kw)
PHU = lambda x, **kw: dict(id='tu', x=x, s=.78, pose='di', ganh=True, **kw)

MUOI = lambda x, w=170, lab='BAO MUỐI', f=1: [x, w, lab, f]

# (câu, cảnh, nhạc)
S = [
    # --- MỞ ĐẦU 2 CÂU
    ("Tôi từ năm 2026 rơi về năm 1075, và giờ phải đếm kho lương cho Thái úy Lý Thường Kiệt.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Ông giao việc kèm một lời cảnh cáo: sai một con số, tôi sẽ bị giao cho họ Đỗ.",
     dict(bg='cung', label='TẬP TRƯỚC', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['!SAI 1 CON SỐ', '→ GIAO CHO HỌ ĐỖ'], fs=42, y=580)), 'cang'),
    # --- lên đường, Hổ
    ("Ba ngày đường lên phía bắc, ông Hổ đi sát bên tôi, không rời nửa bước.",
     dict(bg='lang_song', label='ĐƯỜNG LÊN PHÍA BẮC', cast=[K(x=380, pose='di', prop='so', expr='thuong'), HO(x=660, pose='di', prop='giao', expr='thuong')]), 'lang'),
    ("Đêm nào ông cũng chờ tôi ngủ rồi mới chợp mắt.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=360, pose='ngoi', expr='thuong'), HO(x=720, pose='ngoi', prop='giao', expr='thuong', flip=True)]), 'lang'),
    ("Đêm thứ hai, tôi hỏi về cái chân tập tễnh của ông.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=360, pose='ngoi', expr='thuong', talk=True), HO(x=720, pose='ngoi', prop='giao', expr='thuong', flip=True)]), 'lang'),
    ("Ông kể, năm xưa ông gánh lương qua đèo, đói lả rồi trượt chân ngã xuống vực.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[HO(x=540, pose='ngoi', prop='giao', expr='buon', talk=True, focus=True)]), 'buon'),
    ("Lương đi chậm, đồng đội ông phải đào củ chuối mà ăn suốt mười ngày.",
     dict(bg='lang_song', night=True, cast=[dict(id='linh', x=300, s=.8, pose='ngoi', expr='buon'), dict(id='linh', x=560, s=.8, pose='ngoi', expr='buon'), dict(id='linh', x=820, s=.8, pose='ngoi', expr='buon', flip=True)],
          card=dict(type='banner', text='MƯỜI NGÀY ĂN CỦ CHUỐI', fs=40, y=566)), 'buon'),
    ("Ông bảo, người cầm bút ít ai biết một bao gạo đến muộn thì nặng thế nào.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[HO(x=540, pose='ngoi', prop='giao', expr='thuong', talk=True, focus=True)], cam=[[1.16, 540, 1060]]), 'buon'),
    ("Từ đêm đó, tôi hiểu ông canh tôi không chỉ vì lệnh của Thái úy.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=540, pose='ngoi', expr='thuong', focus=True)]), 'buon'),
    # --- kho thứ nhất
    ("Kho thứ nhất nằm dưới chân đồi, quan giữ kho ra tận cổng đón.",
     dict(bg='kho', label='KHO LƯƠNG THỨ NHẤT', baskets=[GAO(220), GAO(440)], cast=[QK(x=620, pose='cui', expr='cuoi'), K(x=880, pose='dung', expr='thuong', flip=True)]), 'lang'),
    ("Sổ của ông viết rất đẹp: một nghìn hộc gạo, không thiếu hộc nào.",
     dict(bg='kho', cast=[QK(x=820, pose='chi', expr='cuoi', talk=True, flip=True)],
          card=dict(type='paper', title='SỔ KHO 1', lines=['1.000 HỘC GẠO', 'ĐỦ'], fs=44, y=580)), 'lang'),
    ("Tôi đong thử bằng cái đấu của kho, đúng là đủ.",
     dict(bg='kho', baskets=[GAO(300, 180), [600, 120, 'ĐẤU KHO', .8]], cast=[K(x=860, pose='cam', expr='thuong', flip=True)]), 'lang'),
    ("Rồi tôi lấy cái đấu mang từ kinh, đong lại cùng một bao.",
     dict(bg='kho', baskets=[GAO(300, 180), [600, 120, 'ĐẤU KINH', .8]], cast=[K(x=860, pose='cam', expr='gian', flip=True, focus=True)]), 'cang'),
    ("Cùng một bao gạo, mà đấu kinh ra ít hơn hẳn.",
     dict(bg='kho', baskets=[[360, 140, 'ĐẤU KHO', .7], [700, 140, 'ĐẤU KINH', .9]], cast=[],
          card=dict(type='table', cols=['CÙNG 1 BAO', 'SỐ ĐẤU'], rows=[['Đấu kho', '10'], ['Đấu kinh', '9']], cw=[260, 200], hl=1, y=580)), 'cang'),
    ("Cái đấu của kho nhỏ hơn đấu kinh chừng một phần mười.",
     dict(bg='kho', baskets=[[360, 120, 'ĐẤU KHO', .8], [700, 150, 'ĐẤU KINH', .8]], cast=[K(x=540, pose='chi', expr='gian', s=.8)],
          card=dict(type='banner', text='ĐẤU KHO NHỎ HƠN ~1/10', fs=40, y=566)), 'cang'),
    ("Sổ ghi một nghìn hộc, tính theo đấu kinh chỉ còn chín trăm.",
     dict(bg='kho', cast=[K(x=860, pose='chi', expr='so', flip=True)],
          card=dict(type='table', cols=['', 'SỔ', 'ĐẤU KINH'], rows=[['Gạo', '1.000 hộc', '≈ 900 hộc']], cw=[180, 230, 240], hl=0, y=590)), 'cang'),
    ("Quan giữ kho tái mặt, thề rằng cái đấu ấy có từ đời cha ông.",
     dict(bg='kho', cast=[QK(x=540, pose='cui', expr='so', talk=True, focus=True)]), 'cang'),
    ("Tôi hỏi, thế lúc thu thóc của dân, kho dùng đấu nào?",
     dict(bg='kho', cast=[K(x=330, pose='chi', expr='gian', talk=True, focus=True), QK(x=760, pose='dung', expr='so', flip=True)]), 'cang'),
    ("Ông im lặng một lúc, rồi chỉ vào cái đấu to hơn, treo ở góc kho.",
     dict(bg='kho', baskets=[[260, 120, 'ĐẤU PHÁT', .8], [760, 170, 'ĐẤU THU', .8]], cast=[QK(x=540, pose='chi', expr='so', s=.8)]), 'cang'),
    ("Thu bằng đấu to, phát bằng đấu nhỏ.",
     dict(bg='kho', baskets=[[300, 170, 'THU: ĐẤU TO', .9], [760, 120, 'PHÁT: ĐẤU NHỎ', .9]], cast=[],
          card=dict(type='banner', text='THU ĐẤU TO · PHÁT ĐẤU NHỎ', fs=36, y=566)), 'cang'),
    ("Người nộp thóc thiệt một lần, người lính ăn gạo thiệt thêm lần nữa.",
     dict(bg='lang_song', cast=[PHU(300), dict(id='linh', x=720, s=.85, pose='ngoi', expr='buon', flip=True)],
          card=dict(type='paper', lines=['!DÂN NỘP: THIỆT', '!LÍNH ĂN: THIỆT'], fs=42, y=580)), 'buon'),
    ("Phần chênh ở giữa thì chẳng ai ghi vào sổ cả.",
     dict(bg='kho', cast=[K(x=540, pose='cam', prop='so', expr='buon', focus=True)],
          card=dict(type='paper', title='PHẦN CHÊNH', lines=['KHÔNG GHI', 'ĐI ĐÂU?'], fs=42, y=580)), 'buon'),
    # --- kho thứ hai
    ("Kho thứ hai thì quan giữ kho là người thật thà, sổ sách không gian lận.",
     dict(bg='kho', label='KHO LƯƠNG THỨ HAI', baskets=[GAO(300), GAO(540)], cast=[dict(id='quan', name='QUAN KHO 2', x=800, pose='dung', expr='thuong', flip=True)]), 'lang'),
    ("Vậy mà vẫn hụt gần một phần năm.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='ngac', focus=True)],
          card=dict(type='banner', text='VẪN HỤT ~1/5', fs=44, y=566)), 'cang'),
    ("Tôi bới đến đáy chồng bao, gạo ở dưới đã mốc xanh, chuột làm tổ.",
     dict(bg='kho', baskets=[GAO(360, 200, 'GẠO MỐC', .5)], cast=[K(x=780, pose='cui', expr='so', flip=True)]), 'buon'),
    ("Bao kê sát nền đất, mùa nồm hơi nước ngấm từ dưới lên.",
     dict(bg='kho', baskets=[GAO(300, 180, 'SÁT NỀN ĐẤT', .6), GAO(560, 180, 'SÁT NỀN ĐẤT', .6)], cast=[],
          card=dict(type='paper', lines=['KÊ SÁT ĐẤT', '+ MÙA NỒM', '= MỐC'], fs=40, y=570)), 'buon'),
    ("Gạo không chỉ mất vì kẻ trộm, mà mất vì ẩm, vì chuột, vì không ai để ý.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='buon', talk=True, focus=True)],
          card=dict(type='banner', text='MẤT VÌ KHÔNG AI ĐỂ Ý', fs=40, y=566)), 'buon'),
    ("Tôi bảo họ kê bao lên sàn tre cao một gang, chừa lối gió giữa các chồng.",
     dict(bg='kho', baskets=[GAO(300, 170, 'SÀN TRE · CAO 1 GANG'), GAO(700, 170, 'SÀN TRE · CAO 1 GANG')], cast=[K(x=520, pose='chi', expr='thuong', talk=True, s=.85)]), 'lang'),
    ("Sổ thêm một cột mới, ghi riêng phần hao, để hao không bị lẫn với trộm.",
     dict(bg='kho', cast=[K(x=860, pose='ngoi_giay', expr='thuong', flip=True)],
          card=dict(type='table', title='SỔ KHO', cols=['NHẬP', 'XUẤT', 'CÒN', 'HAO'], rows=[['1.000', '200', '780', '20']], y=570)), 'lang'),
    # --- vấn đề lớn
    ("Đêm ấy tôi ngồi cộng lại số của hai kho.",
     dict(bg='kho', label='ĐÊM', lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='thuong', focus=True)]), 'cang'),
    ("Và tôi thấy một chuyện còn đáng sợ hơn kẻ gian.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='so', focus=True)], cam=[[1.16, 540, 1060]]), 'cang'),
    ("Mỗi kho một cái đấu, mỗi chợ một cái cân, mỗi làng một cây thước.",
     dict(bg='kho', lantern=(540, 960), baskets=[[200, 110, 'ĐẤU A', .8], [420, 140, 'ĐẤU B', .8], [660, 125, 'ĐẤU C', .8], [880, 150, 'ĐẤU D', .8]], cast=[]), 'cang'),
    ("Một nghìn hộc ở kho này không bằng một nghìn hộc ở kho kia.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=860, pose='chi', expr='gian', flip=True)],
          card=dict(type='paper', lines=['1.000 HỘC (A)', '≠', '1.000 HỘC (B)'], fs=42, y=570)), 'cang'),
    ("Thái úy đọc sổ, sẽ tưởng lương đủ, mà quân thì vẫn đói.",
     dict(bg='cung', cast=[LTK(x=540, pose='cam', prop='so', expr='thuong', focus=True)],
          card=dict(type='banner', text='SỔ ĐỦ · QUÂN ĐÓI', fs=42, y=566)), 'buon'),
    ("Kho không thiếu gạo bằng thiếu một cái đấu chung.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='THIẾU MỘT CÁI ĐẤU CHUNG', fs=40, y=566)), 'buon'),
    ("Nếu là bạn, bạn báo về con số theo đấu kho cho êm, hay viết thật là chưa đo được?",
     dict(bg='kho', cast=[K(x=540, pose='cam', prop='so', expr='thuong', s=.85)],
          card=dict(type='choice', a='BÁO CHO ÊM', b='VIẾT THẬT', fs=40, y=580)), 'cang'),
    ("Tôi viết thật: số này chưa đáng tin, vì cái thước đo nó đã sai.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', title='BÁO CÁO', lines=['SỐ CHƯA ĐÁNG TIN', 'VÌ THƯỚC ĐO ĐÃ SAI'], fs=38, y=580)), 'cang'),
    ("Viết thế là tự nhận mình chưa làm xong việc Thái úy giao.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='buon', focus=True)]), 'buon'),
    ("Nhưng một con số đẹp mà sai còn nguy hiểm hơn một con số xấu mà thật.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='SỐ ĐẸP MÀ SAI > SỐ XẤU MÀ THẬT', fs=32, y=566)), 'buon'),
    # --- giải pháp
    ("Muốn đếm cho đúng, phải có một bộ thước và quả cân mẫu, cả nước cùng theo.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=860, pose='chi', expr='thuong', talk=True, flip=True)],
          card=dict(type='paper', title='CẦN', lines=['THƯỚC MẪU', 'QUẢ CÂN MẪU', 'ĐẤU MẪU'], fs=40, y=560, stagger=0.5)), 'lang'),
    ("Đẽo bằng gỗ thì mưa nắng làm cong, phải đúc bằng đồng.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='thuong', talk=True, focus=True)]), 'lang'),
    ("Tôi không biết đúc đồng.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='buon', focus=True)], cam=[[1.14, 540, 1060]]), 'buon'),
    ("Ông Hổ nghe xong, gãi đầu.",
     dict(bg='kho', lantern=(540, 960), cast=[HO(x=540, pose='dung', prop='giao', expr='thuong', focus=True)]), 'lang'),
    ("Ông bảo, ở kinh có một lò rèn ven sông Tô Lịch, chủ lò đúc khéo nhất vùng.",
     dict(bg='lang_song', cast=[HO(x=540, pose='chi', prop='giao', expr='thuong', talk=True, focus=True)],
          card=dict(type='banner', text='LÒ RÈN VEN SÔNG TÔ LỊCH', fs=40, y=566)), 'lang'),
    ("Tên là Phạm Văn Thiết, nhưng tính khí cũng cứng như sắt.",
     dict(bg='lang_song', cast=[TT(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Người ta bảo, ai đến nhờ mà ông không ưa, ông dội nguyên gáo nước ra cửa.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='cuoi', talk=True, focus=True)]), 'lang'),
    # --- về kinh, gặp Thiết
    ("Năm ngày sau, chúng tôi về tới kinh.",
     dict(bg='lang_song', label='VỀ KINH', cast=[K(x=380, pose='di', prop='so', expr='thuong'), HO(x=660, pose='di', prop='giao', expr='thuong')]), 'lang'),
    ("Lò rèn nằm sát bờ sông Tô, khói đen bốc lên giữa trưa.",
     dict(bg='lang_song', label='VEN SÔNG TÔ LỊCH', fire=[[760, 980, .6]], cast=[], cam=[[1.0, 540, 960], [1.1, 700, 1000]]), 'cang'),
    ("Một người đàn ông vai u thịt bắp đang quai búa, không thèm ngẩng lên.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=560, pose='cam', expr='gian', focus=True)]), 'cang'),
    ("Tôi bước tới, chưa kịp mở lời.",
     dict(bg='lang_song', fire=[[860, 1000, .5]], cast=[K(x=330, pose='di', prop='so', expr='thuong'), TT(x=640, pose='cam', expr='gian', flip=True)]), 'cang'),
    ("Ông đã quát: lại thêm một thằng cầm sổ đến bắt ta làm không công.",
     dict(bg='lang_song', fire=[[860, 1000, .5]], cast=[K(x=330, pose='dung', expr='ngac'), TT(x=640, pose='chi', expr='gian', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='LẠI THÊM MỘT THẰNG CẦM SỔ', fs=36, y=566)), 'cang'),
    ("Ông Hổ lùi lại một bước, thì thầm: tôi đã bảo rồi mà.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Tôi nhìn cái lò, nhìn đôi tay đầy vết bỏng của ông thợ.",
     dict(bg='lang_song', fire=[[760, 1000, .6]], cast=[TT(x=520, pose='cam', expr='thuong', focus=True)], cam=[[1.16, 520, 1060]]), 'ket'),
    ("Người này không cần lời khen của triều đình, ông cần một lý do để tin.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', prop='so', expr='gian', focus=True)]), 'ket'),
    ("Bạn nghĩ tôi nên thuyết phục ông Thiết bằng tiền, hay bằng một phép đo cho ông tận mắt thấy?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong'), TT(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='BẰNG TIỀN', b='BẰNG PHÉP ĐO', fs=40, y=580)), 'ket'),
]

PARA_STARTS = ('Ông giao việc kèm', 'Ba ngày đường', 'Kho thứ nhất', 'Kho thứ hai', 'Đêm ấy tôi ngồi', 'Muốn đếm cho đúng', 'Năm ngày sau')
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
        end_next='TẬP 16: LÒ RÈN VEN SÔNG TÔ', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t15.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
