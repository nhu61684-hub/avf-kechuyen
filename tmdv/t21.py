#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 21: Tiên phát chế nhân (HƯỚNG MỚI 09/12: kiến thức hiện đại giúp triều đình trị nước, đánh giặc; chủ cho phép chi tiết phi lý miễn không bôi xấu tiền nhân, không xuyên tạc lịch sử).

Nối tập 20: chuỗi 30 đài tín hiệu; tin thật: bên kia biên giới quân Tống tụ hàng nghìn; Thái úy gọi các tướng trong đêm.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 21" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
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
HƯ CẤU: vai trò của Khải trong buổi bàn (chỉ góp bản đồ, tín hiệu, ống nhòm, quân y; QUYẾT ĐỊNH là của Lý Thường Kiệt và triều đình), túi quân y, phép tính lương đường biển, chiếc thuyền lương bị khoan; mọi lời thoại. Không cảnh giao chiến, không vũ khí chi tiết.
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 21
JOB = 'tmdv-t21'
TITLE = 'Tiên phát chế nhân'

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
GAO = lambda x, w=170, lab='BAO GẠO', f=1: [x, w, lab, f]
HO = lambda **kw: dict(id='linh', name='ĐINH VĂN HỔ', **kw)
NA = lambda **kw: dict(id='ngocanh', name='NGỌC ANH', **kw)
TK = lambda **kw: dict(id='tu', name='THỦ KHO', **kw)
PHU = lambda x, **kw: dict(id='tu', x=x, s=.78, pose='di', ganh=True, **kw)

MUOI = lambda x, w=170, lab='BAO MUỐI', f=1: [x, w, lab, f]

# (câu, cảnh, nhạc)
S = [
    # --- MỞ ĐẦU 2 CÂU
    ("Tôi từ năm 2026 rơi về năm 1075, và đêm nay tôi được đứng trong phòng bàn việc nước của Thái úy Lý Thường Kiệt.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Ba mươi đài tín hiệu vừa báo về: bên kia biên giới, quân Tống đang tụ lại hàng nghìn người.",
     dict(bg='cung', label='TẬP TRƯỚC', night=True, lantern=(540, 960), cast=[],
          card=dict(type='paper', title='TIN BIÊN GIỚI', lines=['Ô GIÁP MỘT', '5 CỜ: 1.000+ QUÂN'], fs=38, y=580)), 'cang'),
    # --- buổi bàn
    ("Trong phủ, đèn thắp sáng suốt đêm, các tướng lần lượt kéo đến.",
     dict(bg='cung', label='PHỦ THÁI ÚY · ĐÊM', lantern=(540, 960), cast=[dict(id='quan', name='TƯỚNG GIÀ', x=220, pose='dung', expr='gian'), LTK(x=540, pose='ngoi', expr='gian'), TD(x=860, pose='dung', expr='gian', flip=True)]), 'cang'),
    ("Người đứng gần Thái úy nhất là Tông Đản, một thủ lĩnh người Nùng ở miền biên, giọng trầm như tiếng núi.",
     dict(bg='cung', lantern=(540, 960), cast=[TD(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1040]]), 'cang'),
    ("Tôi chỉ là kẻ vẽ bản đồ, được cho đứng ở góc phòng.",
     dict(bg='cung', lantern=(540, 960), cast=[K(x=860, pose='dung', prop='so', expr='so', flip=True)]), 'lang'),
    ("Thái úy trải tấm bản đồ có tỉ lệ lên án, đặt bản đồ của đoàn lái buôn ngay bên cạnh.",
     dict(bg='cung', mat=True, lantern=(540, 960), cast=[LTK(x=540, pose='cui', expr='gian', focus=True)],
          card=dict(type='paper', lines=['BẢN ĐỒ CỦA TA', '↓↑', 'BẢN ĐỒ CỦA HỌ'], fs=40, y=570)), 'cang'),
    ("Có tướng bàn nên giữ đồn, đợi giặc sang rồi mới đánh.",
     dict(bg='cung', lantern=(540, 960), cast=[dict(id='quan', name='TƯỚNG GIÀ', x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='GIỮ ĐỒN · ĐỢI GIẶC SANG', fs=40, y=566)), 'cang'),
    ("Thái úy nghe hết, rồi lấy ngón tay chỉ vào ba chấm trên đất Tống: Ung Châu, Khâm Châu, Liêm Châu.",
     dict(bg='cung', mat=True, lantern=(540, 960), cast=[LTK(x=540, pose='chi', expr='gian', focus=True)],
          card=dict(type='paper', title='BA CĂN CỨ CỦA TỐNG', lines=['UNG CHÂU', 'KHÂM CHÂU', 'LIÊM CHÂU'], fs=38, y=560, stagger=0.5)), 'cang'),
    ("Đó là nơi giặc tích lương, nuôi ngựa, chuẩn bị cho cuộc tiến quân.",
     dict(bg='cung', mat=True, lantern=(540, 960), cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Ông nói, ngồi yên chờ giặc đến, không bằng đem quân ra trước, chặn thế mạnh của chúng.",
     dict(bg='cung', lantern=(540, 960), cast=[LTK(x=540, pose='dung', expr='gian', talk=True, focus=True)], cam=[[1.0, 540, 960], [1.2, 540, 1040]],
          card=dict(type='banner', text='TIÊN PHÁT CHẾ NHÂN', fs=48, y=566)), 'ket'),
    ("Cả phòng lặng đi.",
     dict(bg='cung', lantern=(540, 960), cast=[dict(id='quan', name='TƯỚNG GIÀ', x=220, pose='dung', expr='ngac'), TD(x=540, pose='dung', expr='gian'), K(x=860, pose='dung', expr='ngac', flip=True)]), 'cang'),
    ("Tôi đã đọc bốn chữ ấy trong sách sử, nhưng nghe tận tai thì người như nổi gai.",
     dict(bg='cung', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'ket'),
    ("Không ai trong phòng biết trước kết cục, chỉ có tôi biết, và tôi không được nói.",
     dict(bg='cung', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.16, 540, 1060]]), 'cang'),
    # --- đường biển
    ("Thái úy quay sang tôi: ngươi tính cho ta, đi đường bộ hay đường biển thì đỡ hao lương hơn?",
     dict(bg='cung', lantern=(540, 960), cast=[LTK(x=330, pose='chi', expr='gian', talk=True, focus=True), K(x=740, pose='dung', expr='ngac', flip=True)]), 'cang'),
    ("Tôi nhớ lại bài toán người gánh: phu đi mười ngày đã ăn mất một phần ba số gạo mình gánh.",
     dict(bg='lang_song', cast=[PHU(540, focus=True)],
          card=dict(type='table', cols=['GÁNH', 'ĂN DỌC ĐƯỜNG', 'CÒN GIAO'], rows=[['60', '20', '40']], cw=[180, 280, 200], y=580)), 'buon'),
    ("Một chiếc thuyền chở bằng cả trăm người gánh, mà chỉ cần vài chục tay chèo ăn cơm.",
     dict(bg='lang_song', baskets=[[540, 260, 'THUYỀN LƯƠNG', .9]], cast=[],
          card=dict(type='paper', lines=['1 THUYỀN ≈ 100 PHU GÁNH', 'CHỈ VÀI CHỤC TAY CHÈO'], fs=36, y=580)), 'lang'),
    ("Tôi thưa: đường biển, lương đến nơi gần như còn nguyên.",
     dict(bg='cung', lantern=(540, 960), cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Thái úy gật đầu, như đã tính ra điều ấy từ lâu, chỉ chờ con số khớp với mình.",
     dict(bg='cung', lantern=(540, 960), cast=[LTK(x=540, pose='dung', expr='cuoi', focus=True)]), 'lang'),
    ("Ông chia việc: Tông Đản dẫn quân đường bộ đánh Ung Châu, còn ông đích thân đem thủy quân đánh Khâm, Liêm.",
     dict(bg='cung', mat=True, lantern=(540, 960), cast=[TD(x=300, pose='cui', expr='gian'), LTK(x=740, pose='chi', expr='gian', talk=True, flip=True, focus=True)],
          card=dict(type='table', cols=['ĐƯỜNG', 'NGƯỜI DẪN', 'ĐÍCH'], rows=[['Bộ', 'Tông Đản', 'Ung Châu'], ['Biển', 'Lý Thường Kiệt', 'Khâm · Liêm']], cw=[160, 260, 240], y=560)), 'cang'),
    ("Người thì đông, đường thì xa, mà thắng thua nằm ở chỗ ai nhanh hơn.",
     dict(bg='cung', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='THẮNG THUA Ở CHỖ AI NHANH HƠN', fs=34, y=566)), 'cang'),
    # --- phần của Khải
    ("Rồi Thái úy giao cho tôi ba việc.",
     dict(bg='cung', lantern=(540, 960), cast=[LTK(x=540, pose='chi', expr='thuong', talk=True, focus=True)],
          card=dict(type='banner', text='BA VIỆC', fs=48, y=566)), 'lang'),
    ("Thứ nhất, chép bản đồ có tỉ lệ thành nhiều bản, mỗi tướng giữ một bản.",
     dict(bg='kho', lantern=(540, 960), cast=[NA(x=330, pose='ngoi_giay', expr='thuong'), K(x=700, pose='ngoi_giay', expr='thuong')],
          card=dict(type='paper', lines=['1. CHÉP BẢN ĐỒ', 'MỖI TƯỚNG 1 BẢN'], fs=40, y=580)), 'lang'),
    ("Thứ hai, đưa ống nhòm và người biết đọc cờ theo từng cánh quân.",
     dict(bg='lang_song', cast=[dict(id='linh', x=360, s=.9, pose='cam', expr='gian'), dict(id='linh', x=720, s=.9, pose='chi', flip=True)],
          card=dict(type='paper', lines=['2. ỐNG NHÒM', '+ NGƯỜI ĐỌC CỜ'], fs=40, y=580)), 'lang'),
    ("Thứ ba, khó nhất: giữ cho mấy vạn quân đi xa không gục vì bệnh.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.85, pose='ngoi', expr='buon'), dict(id='linh', x=720, s=.85, pose='ngoi', expr='buon', flip=True)],
          card=dict(type='paper', lines=['3. GIỮ QUÂN', '!KHÔNG GỤC VÌ BỆNH'], fs=40, y=580)), 'buon'),
    # --- quân y
    ("Tôi làm ra cái túi quân y đầu tiên của Đại Việt.",
     dict(bg='kho', label='TÚI QUÂN Y', lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)]), 'lang'),
    ("Trong túi có muối, một nắm gạo rang, vải băng đã luộc sạch, và một bầu rượu mạnh.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=860, pose='chi', expr='thuong', talk=True, flip=True)],
          card=dict(type='paper', title='TRONG TÚI', lines=['MUỐI', 'GẠO RANG', 'VẢI BĂNG LUỘC SẠCH', 'BẦU RƯỢU MẠNH'], fs=34, y=550, stagger=0.5)), 'lang'),
    ("Đau bụng đi ngoài thì nấu nước cháo muối, có vết thương thì rửa nước sôi để nguội rồi mới băng.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='chi', expr='thuong', talk=True, focus=True)],
          card=dict(type='table', cols=['GẶP', 'LÀM'], rows=[['Đi ngoài', 'Nước cháo muối'], ['Vết thương', 'Rửa nước sôi nguội · băng sạch']], cw=[200, 420], y=570)), 'lang'),
    ("Mỗi đội mười người có một nồi riêng, chỉ uống nước đã đun sôi, đến đâu đào hố xí xa chỗ lấy nước.",
     dict(bg='lang_song', fire=[[540, 1100, .4]], baskets=[[540, 120, 'NỒI CỦA ĐỘI', .8]], cast=[dict(id='linh', x=260, s=.85, pose='ngoi'), dict(id='linh', x=820, s=.85, pose='ngoi', flip=True)]), 'lang'),
    ("Thằng Cò, đứa trẻ suýt chết vì tả hôm nào, chạy khắp trại dạy lính nấu nước cháo muối.",
     dict(bg='lang_song', cast=[CO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), dict(id='linh', x=820, s=.85, pose='dung', expr='cuoi', flip=True)]), 'ket'),
    ("Lính già cười nó, nhưng ai cũng làm theo.",
     dict(bg='lang_song', fire=[[540, 1100, .35]], cast=[dict(id='linh', x=300, s=.85, pose='cam', expr='cuoi'), CO(x=560, pose='dung', expr='cuoi'), dict(id='linh', x=820, s=.85, pose='cam', expr='cuoi', flip=True)]), 'lang'),
    ("Nếu là bạn, bạn sẽ thêm thứ gì vào cái túi quân y ấy?",
     dict(bg='kho', cast=[K(x=540, pose='cam', expr='thuong', s=.85)],
          card=dict(type='choice', a='THẢO DƯỢC', b='KIM CHỈ KHÂU', fs=40, y=580)), 'cang'),
    # --- Ngọc Anh, Hổ
    ("Ông Hổ được cử theo thủy quân, giữ cuốn sổ mã cờ.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='gian', focus=True)],
          card=dict(type='paper', lines=['ĐINH VĂN HỔ', 'GIỮ SỔ MÃ CỜ'], fs=40, y=590)), 'lang'),
    ("Ngọc Anh ở lại kinh, giữ bản sổ mã thứ hai ở phủ Thái úy.",
     dict(bg='cung', cast=[NA(x=540, pose='cam', prop='so', expr='thuong', focus=True)]), 'lang'),
    ("Đêm trước khi lên đường, cô đưa tôi một cái túi thơm khâu vội.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=360, pose='dung', expr='ngac'), NA(x=700, pose='cam', expr='buon', flip=True, focus=True)]), 'buon'),
    ("Cô nói: anh tính được lương cho mười vạn quân, thì nhớ tính đường về cho mình.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[NA(x=540, pose='dung', expr='buon', talk=True, focus=True)], cam=[[1.16, 540, 1060]],
          card=dict(type='banner', text='NHỚ TÍNH ĐƯỜNG VỀ CHO MÌNH', fs=36, y=566)), 'buon'),
    ("Tôi chưa từng nghĩ, ở nghìn năm trước, lại có người đợi mình trở về.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    # --- móc
    ("Gần sáng, đoàn thuyền lương xếp hàng ở bến, chờ con nước lên.",
     dict(bg='lang_song', label='BẾN THUYỀN · GẦN SÁNG', baskets=[[260, 220, 'THUYỀN LƯƠNG', .9], [760, 220, 'THUYỀN LƯƠNG', .9]], cast=[]), 'cang'),
    ("Tôi đi dọc bến kiểm lần cuối, thì nghe tiếng nước róc rách dưới một chiếc thuyền.",
     dict(bg='lang_song', baskets=[[700, 240, 'THUYỀN LƯƠNG', .9]], cast=[K(x=360, pose='cui', expr='so', focus=True)]), 'cang'),
    ("Đáy thuyền có ba lỗ khoan nhỏ, nút bằng sáp ong.",
     dict(bg='lang_song', cast=[],
          card=dict(type='paper', title='ĐÁY THUYỀN', lines=['3 LỖ KHOAN NHỎ', 'NÚT BẰNG SÁP ONG'], fs=40, y=580)), 'cang'),
    ("Ra đến biển, nước ấm làm sáp chảy, thuyền sẽ chìm mà không ai biết vì sao.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1060]],
          card=dict(type='banner', text='SÁP CHẢY · THUYỀN CHÌM', fs=42, y=566)), 'cang'),
    ("Dưới mũi thuyền, có ai đó đã đánh rơi một chuỗi hạt.",
     dict(bg='lang_song', cast=[], card=dict(type='paper', lines=['MỘT CHUỖI HẠT', 'DƯỚI MŨI THUYỀN'], fs=42, y=590)), 'ket'),
    ("Bạn nghĩ tôi nên báo ngay cho Thái úy, hay giả vờ như chưa thấy để bắt kẻ đứng sau?",
     dict(bg='lang_song', cast=[K(x=330, pose='cam', expr='gian'), HO(x=740, pose='dung', prop='giao', expr='so', flip=True)],
          card=dict(type='choice', a='BÁO NGAY', b='GIẢ VỜ CHƯA THẤY', fs=36, y=580)), 'ket'),
]

PARA_STARTS = ('Ba mươi đài tín hiệu', 'Trong phủ, đèn', 'Thái úy quay sang tôi', 'Rồi Thái úy giao', 'Tôi làm ra cái túi', 'Ông Hổ được cử', 'Gần sáng, đoàn')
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
        end_next='TẬP 22: THUYỀN LƯƠNG RA BIỂN', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t21.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
