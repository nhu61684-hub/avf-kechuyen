#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 22: Thuyền lương ra biển (HƯỚNG MỚI 09/12: kiến thức hiện đại giúp triều đình trị nước, đánh giặc; chủ cho phép chi tiết phi lý miễn không bôi xấu tiền nhân, không xuyên tạc lịch sử).

Nối tập 21: thuyền lương có 3 lỗ khoan nút sáp, dưới mũi thuyền rơi một chuỗi hạt.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 22" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
Chủ chốt 06/12 20:11: tập dài khoảng 2 phút 55 (≈ 60 câu).

CÓ THẬT (mỗi ý ≥ 2 nguồn, đã kiểm ở tập 10):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên, Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; VTC News 21/11/2024; hcmussh.edu.vn/static/document/12938.pdf.
- Kinh đô nhà Lý là Thăng Long; vua năm 1075 là Lý Nhân Tông (sinh 1066).
  Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn.
- Năm 1075 Lý Thường Kiệt giữ chức Thái úy (Đôn quốc thái úy sau khi Lý Nhân Tông lên ngôi).
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; en.wikipedia "Lý Thường Kiệt" (bia "Cồ Việt quốc Thái úy Lý công thạch bi").
- Cuối năm 1075 nhà Lý theo kế "Tiên phát chế nhân", đánh các căn cứ hậu cần của Tống ở Ung, Khâm, Liêm; triều đình ủng hộ kế sách.
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; Đại Đoàn Kết "Tông Đản – danh tướng phạt Tống"; Dân Việt 12/12/2023.
- Lý Thường Kiệt dẫn quân thủy đi đường biển từ châu Vĩnh An; Tông Đản (người Nùng) được giao đánh Châu Ung, Lý Thường Kiệt đánh Châu Khâm, Châu Liêm.
  Nguồn: SGGP (bài trên); Đại Đoàn Kết (bài trên).
- Nhà Tống tăng cường quân sự vùng biên (Thẩm Khởi, Lưu Di phụ trách Quế Châu).
  Nguồn: quanlynhanuoc.vn 13/10/2026; en.wikipedia "Lý–Song War".
- Y HỌC (kiến thức thật, không phải sự kiện lịch sử): bệnh tả gây tiêu chảy như nước vo gạo, mất nước nhanh; nước cháo loãng pha ít muối (ORS gốc gạo) bù nước hiệu quả; chỉ uống nước đun sôi.
  Nguồn: WHO EMRO "Information for the general public on oral rehydration solution"; rehydrate.org "ORS – WHO/UNICEF update" (rice-based ORS); PMC2486731.
- Sông Tô Lịch chảy sát thành Thăng Long, là đường thủy quan trọng của kinh thành.
  Nguồn: VnExpress "Tái sinh dòng Tô Lịch"; Báo Pháp Luật "Sông Tô xưa và nay".
- Phòng tuyến sông Như Nguyệt (sông Cầu) năm 1077 do Lý Thường Kiệt chỉ huy (Khải chỉ NHỚ, chưa xảy ra).
  Nguồn: en.wikipedia "Battle of Như Nguyệt River (1077)"; SGGP (bài trên).
HƯ CẤU: kẻ khoan thuyền, bẫy bắt, phép đo tốc độ thuyền bằng khúc gỗ và dây thắt nút, tính vị trí trên bản đồ, gừng chống say sóng; mọi lời thoại. Không cảnh giao chiến.
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 22
JOB = 'tmdv-t22'
TITLE = 'Thuyền lương ra biển'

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

MUOI = lambda x, w=170, lab='BAO MUỐI', f=1: [x, w, lab, f]

# (câu, cảnh, nhạc)
S = [
    # --- MỞ ĐẦU 2 CÂU
    ("Tôi từ năm 2026 rơi về năm 1075, và sáng nay suýt nữa một thuyền lương của Đại Việt chìm giữa biển.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Đáy thuyền có ba lỗ khoan nút sáp, dưới mũi thuyền là một chuỗi hạt ai đó đánh rơi.",
     dict(bg='lang_song', label='TẬP TRƯỚC', baskets=[THUYEN(540)], cast=[],
          card=dict(type='paper', lines=['3 LỖ KHOAN · NÚT SÁP', 'MỘT CHUỖI HẠT'], fs=40, y=580)), 'cang'),
    # --- bẫy
    ("Tôi không la lên.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.16, 540, 1060]]), 'cang'),
    ("Kẻ khoan thuyền chắc chắn sẽ quay lại xem việc mình làm còn nguyên không.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Tôi bảo ông Hổ đẽo ba cái nút gỗ, đóng chặt từ bên trong, còn lớp sáp bên ngoài vẫn để y nguyên.",
     dict(bg='lang_song', baskets=[THUYEN(700)], cast=[HO(x=330, pose='cui', prop='giao', expr='gian')],
          card=dict(type='paper', lines=['TRONG: NÚT GỖ', 'NGOÀI: SÁP Y NGUYÊN'], fs=40, y=580)), 'lang'),
    ("Rồi hai chúng tôi nằm dưới đống rơm trong khoang, chờ.",
     dict(bg='kho', night=True, lantern=(540, 1000), cast=[K(x=380, pose='ngoi', expr='gian'), HO(x=700, pose='ngoi', prop='giao', expr='gian', flip=True)]), 'cang'),
    ("Gần canh tư, có tiếng lội nước khẽ khàng ở mạn thuyền.",
     dict(bg='lang_song', night=True, baskets=[THUYEN(600)], cast=[TP(x=300, pose='cui', expr='so')]), 'cang'),
    ("Một bàn tay sờ đúng vào ba chỗ khoan, như đã thuộc lòng.",
     dict(bg='lang_song', night=True, cast=[TP(x=540, pose='cui', expr='gian', focus=True)], cam=[[1.2, 540, 1080]]), 'cang'),
    ("Ông Hổ chỉ cần bước ra, kẻ ấy đã quỳ sụp xuống bãi cát.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[HO(x=330, pose='chi', prop='giao', expr='gian', talk=True), TP(x=720, pose='ngoi', expr='so', flip=True, focus=True)]), 'cang'),
    ("Đó là một thuyền phu, nhà có mẹ già ốm.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[TP(x=540, pose='ngoi', expr='buon', talk=True, focus=True)]), 'buon'),
    ("Có người đưa cho anh ta một lạng bạc, dặn khoan ba lỗ, nút sáp, xong thì quên đi.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[TP(x=540, pose='ngoi', expr='buon', talk=True, focus=True)],
          card=dict(type='paper', lines=['1 LẠNG BẠC', 'KHOAN 3 LỖ · NÚT SÁP'], fs=40, y=580)), 'buon'),
    ("Người đưa bạc đeo một chuỗi hạt, nói giọng rất hiền.",
     dict(bg='lang_song', night=True, cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)]), 'cang'),
    ("Tôi không cần hỏi thêm cũng biết là ai.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Một lạng bạc, đổi lấy cả một thuyền lương và mấy chục mạng người chèo.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='buon', focus=True)],
          card=dict(type='banner', text='1 LẠNG BẠC = 1 THUYỀN LƯƠNG?', fs=38, y=566)), 'buon'),
    ("Cái ác thật sự không nằm ở bàn tay khoan thuyền, mà ở kẻ bỏ ra một lạng bạc rồi về nhà ngủ yên.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.12, 540, 1000]]), 'buon'),
    ("Nếu là bạn, bạn tha cho người thuyền phu nghèo này, hay giao anh ta cho quân pháp?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong'), TP(x=740, pose='ngoi', expr='buon', flip=True)],
          card=dict(type='choice', a='THA', b='GIAO QUÂN PHÁP', fs=40, y=580)), 'cang'),
    ("Tôi giải anh ta lên Thái úy, nhưng xin cho mẹ anh ta được lĩnh gạo trong lúc con bị giam.",
     dict(bg='cung', lantern=(540, 960), cast=[K(x=330, pose='chi', expr='thuong', talk=True), LTK(x=740, pose='ngoi', expr='thuong', flip=True)]), 'lang'),
    ("Thái úy gật đầu, bảo giữ người thuyền phu ấy cho kỹ, sau này sẽ cần một người làm chứng.",
     dict(bg='cung', lantern=(540, 960), cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='GIỮ NHÂN CHỨNG', fs=44, y=566)), 'cang'),
    # --- ra khơi
    ("Mấy hôm sau, thủy quân tập kết ở châu Vĩnh An, vùng biển phía đông.",
     dict(bg='lang_song', label='CHÂU VĨNH AN', baskets=[THUYEN(200, 200, 'THUYỀN'), THUYEN(540, 220, 'THUYỀN'), THUYEN(880, 200, 'THUYỀN')], cast=[]), 'ket'),
    ("Thuyền nối thuyền kín cả mặt nước, cờ bay rợp trời.",
     dict(bg='lang_song', baskets=[THUYEN(160, 180, ''), THUYEN(380, 200, ''), THUYEN(620, 200, ''), THUYEN(860, 180, '')], cast=[], cam=[[1.0, 540, 960], [1.1, 540, 900]]), 'ket'),
    ("Tôi đứng trên thuyền chỉ huy, ngay sau lưng Thái úy, ôm cuốn bản đồ có tỉ lệ.",
     dict(bg='lang_song', cast=[LTK(x=420, pose='dung', expr='gian', focus=True), K(x=700, pose='cam', prop='so', expr='thuong')]), 'cang'),
    ("Kế của Thái úy là đánh trước, đánh thẳng vào nơi nhà Tống đang dồn lương thảo để chuẩn bị tiến xuống phương nam.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='TIÊN PHÁT CHẾ NHÂN', fs=40, y=566)), 'cang'),
    ("Trên biển không có núi, không có làng, không có gì để đo bước chân.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)],
          card=dict(type='banner', text='TRÊN BIỂN ĐO BẰNG GÌ?', fs=40, y=566)), 'cang'),
    # --- log line
    ("Tôi xin một khúc gỗ, buộc vào cuộn dây dài, cứ mười bước dây lại thắt một nút.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['KHÚC GỖ', '+ DÂY: 10 BƯỚC 1 NÚT'], fs=40, y=580)), 'lang'),
    ("Thả khúc gỗ xuống nước ở đuôi thuyền, nó đứng yên, còn thuyền thì chạy đi.",
     dict(bg='lang_song', baskets=[THUYEN(700, 220, 'THUYỀN CHẠY')], cast=[dict(id='linh', x=300, s=.85, pose='cam')]), 'lang'),
    ("Một người lật đồng hồ cát, một người đếm số nút dây tuột qua tay.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.85, pose='cam', expr='gian'), dict(id='linh', x=760, s=.85, pose='cam', expr='gian', flip=True)],
          card=dict(type='paper', lines=['1 LẦN ĐỒNG HỒ CÁT', '= ĐẾM MẤY NÚT?'], fs=40, y=580)), 'lang'),
    ("Đếm được bao nhiêu nút, là biết thuyền đang chạy nhanh bao nhiêu.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='cuoi', talk=True, focus=True)],
          card=dict(type='banner', text='SỐ NÚT = TỐC ĐỘ', fs=44, y=566)), 'lang'),
    ("Đến giờ, thủy thủ khắp thế giới vẫn đo tốc độ tàu bằng chữ nút, chính là từ cách làm này.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)]), 'lang'),
    ("Biết nhanh bao nhiêu, đi bao lâu, theo hướng nào, là chấm được thuyền đang ở đâu trên bản đồ.",
     dict(bg='lang_song', cast=[K(x=860, pose='ngoi_giay', expr='thuong', flip=True)],
          card=dict(type='paper', lines=['TỐC ĐỘ × THỜI GIAN', '+ HƯỚNG', '= VỊ TRÍ TRÊN BẢN ĐỒ'], fs=36, y=570)), 'lang'),
    ("Những con tàu vượt đại dương đã đi đúng như thế suốt mấy trăm năm, trước khi con người có vệ tinh dẫn đường.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)],
          card=dict(type='banner', text='DỰ ĐOÁN VỊ TRÍ', fs=40, y=566)), 'lang'),
    ("Mỗi canh giờ, tôi lại chấm một chấm than lên bản đồ, nối thành một đường đi.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', lines=['· · · · · → KHÂM CHÂU'], fs=42, y=600)), 'lang'),
    ("Lão hoa tiêu già nhìn đường chấm của tôi, rồi so với kinh nghiệm ba mươi năm đi biển của mình.",
     dict(bg='lang_song', cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='cam', prop='so', expr='gian', focus=True)]), 'lang'),
    ("Ông bảo, lệch nhau chưa tới nửa buổi đường.",
     dict(bg='lang_song', cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='chi', expr='cuoi', talk=True, focus=True)],
          card=dict(type='banner', text='LỆCH CHƯA TỚI NỬA BUỔI', fs=40, y=566)), 'ket'),
    ("Tối hôm ấy, ông ngồi xuống cạnh tôi, xin học cách thắt nút dây và cách chấm bản đồ.",
     dict(bg='lang_song', night=True, cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=330, pose='ngoi', expr='thuong'), K(x=720, pose='ngoi_giay', expr='cuoi', flip=True)]), 'lang'),
    ("Kiến thức tôi mang theo không phải để hơn ai, mà để người giỏi nghề sẵn càng giỏi hơn nữa.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='thuong', focus=True)], cam=[[1.1, 540, 1000]]), 'lang'),
    # --- say sóng
    ("Đêm đầu tiên ra khơi, nửa thuyền lính nôn thốc nôn tháo vì say sóng.",
     dict(bg='lang_song', label='ĐÊM ĐẦU TRÊN BIỂN', night=True, cast=[dict(id='linh', x=300, s=.85, pose='cui', expr='so'), dict(id='linh', x=760, s=.85, pose='cui', expr='so', flip=True)]), 'buon'),
    ("Lính trên cạn thì giỏi, mà xuống biển thì đứng còn không vững.",
     dict(bg='lang_song', night=True, cast=[dict(id='linh', x=540, s=.9, pose='ngoi', expr='buon', focus=True)]), 'buon'),
    ("Tôi bảo họ nhìn thẳng ra đường chân trời, đừng nhìn xuống sàn thuyền.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='chi', expr='thuong', talk=True, focus=True)],
          card=dict(type='paper', lines=['NHÌN ĐƯỜNG CHÂN TRỜI', 'ĐỪNG NHÌN SÀN THUYỀN'], fs=38, y=580)), 'lang'),
    ("Rồi nhai vài lát gừng, uống từng ngụm nước nhỏ, nằm ở giữa thuyền là chỗ ít chòng chành nhất.",
     dict(bg='lang_song', night=True, cast=[dict(id='linh', x=360, s=.85, pose='ngoi', expr='thuong'), CO(x=680, pose='cam', expr='cuoi')],
          card=dict(type='paper', lines=['NHAI GỪNG', 'UỐNG NGỤM NHỎ', 'NẰM GIỮA THUYỀN'], fs=36, y=570, stagger=0.5)), 'lang'),
    ("Sáng ra, lính đã đứng dậy được, có người còn chọc tôi là thầy lang biển.",
     dict(bg='lang_song', label='SÁNG HÔM SAU', cast=[dict(id='linh', x=320, s=.85, pose='dung', expr='cuoi', talk=True), K(x=700, pose='dung', expr='cuoi', flip=True)]), 'ket'),
    ("Thái úy cho truyền cách ấy sang mọi thuyền, kèm lệnh mỗi thuyền phải mang theo một bao gừng.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='chi', expr='cuoi', talk=True, focus=True)],
          card=dict(type='banner', text='MỖI THUYỀN 1 BAO GỪNG', fs=40, y=566)), 'ket'),
    ("Một đạo quân muốn thắng trận, trước hết phải là một đạo quân còn đứng vững trên chân mình.",
     dict(bg='lang_song', cast=[dict(id='linh', x=320, s=.85, pose='dung', expr='gian'), dict(id='linh', x=760, s=.85, pose='dung', expr='gian', flip=True)]), 'ket'),
    # --- móc: sương mù
    ("Nhưng sang ngày thứ ba, một màn sương trắng đặc từ biển trùm xuống cả đoàn thuyền.",
     dict(bg='lang_song', label='NGÀY THỨ BA', rain=True, night=True, baskets=[THUYEN(540, 220, '')], cast=[]), 'cang'),
    ("Đứng ở mũi thuyền, không nhìn thấy đuôi thuyền.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.16, 540, 1060]]), 'cang'),
    ("Không thấy trời, không thấy bờ, khúc gỗ đo nút cũng vô dụng khi chẳng biết mình đang quay về hướng nào.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='cam', prop='so', expr='so', focus=True)],
          card=dict(type='banner', text='MẤT HƯỚNG GIỮA BIỂN', fs=42, y=566)), 'cang'),
    ("Lão hoa tiêu nói, gặp sương thế này, có đoàn thuyền đã lạc ra giữa biển khơi không bao giờ về.",
     dict(bg='lang_song', night=True, cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='dung', expr='so', talk=True, focus=True)]), 'cang'),
    ("Tôi thò tay vào túi, chạm phải cây kim khâu Ngọc Anh gài trong túi thơm.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.0, 540, 960], [1.18, 540, 1060]]), 'ket'),
    ("Bạn có đoán được, một cây kim khâu thì giúp được gì giữa biển sương mù?",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='thuong', s=.85)],
          card=dict(type='choice', a='LÀM LA BÀN', b='CÂU CÁ', fs=40, y=580)), 'ket'),
]

PARA_STARTS = ('Đáy thuyền có ba lỗ', 'Tôi không la lên', 'Đó là một thuyền phu', 'Mấy hôm sau', 'Tôi xin một khúc gỗ', 'Đêm đầu tiên ra khơi', 'Nhưng sang ngày thứ ba')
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
        end_next='TẬP 23: CÂY KIM CHỈ HƯỚNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t22.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
