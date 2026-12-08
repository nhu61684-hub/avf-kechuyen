#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 14: Phủ Thái úy (dàn ý chương 16).

Nối tập 13: Khải từ chối Túc, nhà trọ bị đốt, rạng sáng quân hầu phủ Thái úy đến gọi.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 14" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
Chủ chốt 06/12 20:11: tập dài khoảng 2 phút 55 (≈ 60 câu).

CÓ THẬT (mỗi ý ≥ 2 nguồn, đã kiểm ở tập 10):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên, Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; VTC News 21/11/2024; hcmussh.edu.vn/static/document/12938.pdf.
- Kinh đô nhà Lý là Thăng Long; vua năm 1075 là Lý Nhân Tông (sinh 1066).
  Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn.
- Năm 1075 Lý Thường Kiệt giữ chức Thái úy (Đôn quốc thái úy sau khi Lý Nhân Tông lên ngôi).
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; en.wikipedia "Lý Thường Kiệt" (bia "Cồ Việt quốc Thái úy Lý công thạch bi").
- Phòng tuyến sông Như Nguyệt (sông Cầu) năm 1077 do Lý Thường Kiệt chỉ huy (Khải chỉ NHỚ, chưa xảy ra).
  Nguồn: en.wikipedia "Battle of Như Nguyệt River (1077)"; SGGP (bài trên).
HƯ CẤU: cuộc gặp ở phủ Thái úy, lá đơn tố cáo của họ Đỗ, bài toán lương "giả sử" (1 thăng/người/ngày, phu gánh 60 thăng, đi 10 ngày), mọi lời thoại; Đỗ Minh Túc (quan coi thuế, nhân vật hư cấu theo hồ sơ), kho muối, thủ kho, số bao/số thăng,
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 14
JOB = 'tmdv-t14'
TITLE = 'Phủ Thái úy'

K = lambda **kw: dict(id='khai', name='KHẢI', **kw)
TH = lambda **kw: dict(id='thinh', name='LÊ VĂN THỊNH', **kw)
TC = lambda **kw: dict(id='tuc', name='ĐỖ MINH TÚC', **kw)
Q = lambda **kw: dict(id='quan', name='QUAN COI NGỤC', **kw)
LTK = lambda **kw: dict(id='ltk', name='THÁI ÚY LÝ THƯỜNG KIỆT', **kw)
QH = lambda **kw: dict(id='linh', name='QUÂN HẦU', **kw)
HO = lambda **kw: dict(id='linh', name='ĐINH VĂN HỔ', **kw)
NA = lambda **kw: dict(id='ngocanh', name='NGỌC ANH', **kw)
TK = lambda **kw: dict(id='tu', name='THỦ KHO', **kw)
PHU = lambda x, **kw: dict(id='tu', x=x, s=.78, pose='di', ganh=True, **kw)

MUOI = lambda x, w=170, lab='BAO MUỐI', f=1: [x, w, lab, f]

PHU_ = 'cung'   # phủ Thái úy: dùng nền cung

# (câu, cảnh, nhạc)
S = [
    # --- MỞ ĐẦU 2 CÂU (luật 07/12)
    ("Tôi từ năm 2026 rơi về năm 1075, và sáng nay bị đưa thẳng vào phủ của Thái úy Lý Thường Kiệt.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Đêm qua nhà trọ của tôi bị đốt, sau khi tôi từ chối về phe quan thuế Đỗ Minh Túc.",
     dict(bg='lang_song', label='TẬP TRƯỚC', night=True, fire=[[800, 860, .7]], cast=[K(x=360, pose='dung', prop='so', expr='so')]), 'cang'),
    # --- vào phủ
    ("Cổng phủ cao, lính đứng hai hàng, không ai nói một lời.",
     dict(bg=PHU_, label='PHỦ THÁI ÚY', cast=[dict(id='linh', x=200, s=.85, pose='dung', prop='giao'), K(x=540, pose='di', prop='so', expr='so'),
                                              dict(id='linh', x=880, s=.85, pose='dung', prop='giao', flip=True)]), 'cang'),
    ("Quân hầu dẫn tôi qua sân, vào một gian nhà gỗ chỉ có án thư và một chồng sổ.",
     dict(bg=PHU_, mat=True, cast=[QH(x=330, pose='di', expr='thuong'), K(x=640, pose='di', prop='so', expr='thuong')]), 'cang'),
    ("Người ngồi sau án thư mặc áo màu chàm, tóc đã điểm bạc, mắt rất sắc.",
     dict(bg=PHU_, mat=True, cast=[LTK(x=540, pose='ngoi', expr='thuong', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1040]]), 'cang'),
    ("Ông không mời tôi ngồi.",
     dict(bg=PHU_, mat=True, cast=[K(x=300, pose='dung', expr='so'), LTK(x=760, pose='ngoi', expr='thuong', flip=True)]), 'cang'),
    ("Ông đẩy về phía tôi hai tờ giấy.",
     dict(bg=PHU_, mat=True, cast=[LTK(x=540, pose='ngoi_tay', expr='thuong', focus=True)],
          card=dict(type='paper', lines=['TỜ 1', 'TỜ 2'], fs=46, y=590)), 'cang'),
    ("Tờ thứ nhất là sổ đối chiếu kho muối, nét chữ của Ngọc Anh, có lời chú của tân khoa Lê Văn Thịnh.",
     dict(bg=PHU_, cast=[], card=dict(type='paper', title='TỜ 1 · SỔ ĐỐI CHIẾU', lines=['NGỌC ANH CHÉP', 'LÊ VĂN THỊNH CHÚ'], fs=38, y=580)), 'lang'),
    ("Tờ thứ hai là đơn của họ Đỗ, tố tôi là gián điệp phương bắc trà trộn vào kho triều đình.",
     dict(bg=PHU_, cast=[], card=dict(type='paper', title='TỜ 2 · ĐƠN HỌ ĐỖ', lines=['!GIÁN ĐIỆP PHƯƠNG BẮC', 'TRÀ TRỘN VÀO KHO'], fs=38, y=580)), 'cang'),
    ("Ông Túc đã ra tay trước tôi một bước.",
     dict(bg='kho', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.16, 540, 1040]]), 'cang'),
    ("Thái úy chỉ hỏi một câu: ngươi là gián điệp của ai?",
     dict(bg=PHU_, mat=True, cast=[K(x=300, pose='dung', expr='so'), LTK(x=760, pose='ngoi', expr='gian', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='NGƯƠI LÀ GIÁN ĐIỆP CỦA AI?', fs=36, y=566)), 'cang'),
    # --- đối đáp
    ("Tôi nhớ lời Ngọc Anh: chỉ nói về con số.",
     dict(bg='lang_song', cast=[NA(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='CHỈ NÓI VỀ CON SỐ', fs=40, y=566)), 'lang'),
    ("Tôi thưa, gián điệp thì cần kho triều đình rối, còn tôi vừa làm cho nó rõ.",
     dict(bg=PHU_, mat=True, cast=[K(x=360, pose='chi', expr='gian', talk=True, focus=True), LTK(x=780, pose='ngoi', expr='thuong', flip=True)]), 'cang'),
    ("Ba trăm thăng muối hụt, thủ kho bị bắt, cái thẻ gỗ còn nằm trong sổ.",
     dict(bg=PHU_, cast=[K(x=860, pose='chi', expr='thuong', flip=True)],
          card=dict(type='table', cols=['ĐÃ RÕ', ''], rows=[['Muối hụt', '300 thăng'], ['Thủ kho', 'đã bắt'], ['Thẻ gỗ', 'họ Đỗ']], cw=[260, 260], y=570)), 'cang'),
    ("Thái úy nói, gián điệp khôn sẽ làm đúng như thế, để được tin.",
     dict(bg=PHU_, mat=True, cast=[LTK(x=540, pose='ngoi', expr='gian', talk=True, focus=True)], cam=[[1.18, 540, 1040]]), 'cang'),
    ("Tôi không cãi được câu ấy.",
     dict(bg=PHU_, cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.14, 540, 1060]]), 'buon'),
    ("Lời nói thì ai cũng nói được, chỉ có việc làm mới khó giả.",
     dict(bg=PHU_, cast=[K(x=540, pose='dung', expr='thuong', focus=True)],
          card=dict(type='banner', text='VIỆC LÀM MỚI KHÓ GIẢ', fs=40, y=566)), 'buon'),
    ("Ông im một lúc lâu, rồi rút trong chồng sổ ra một tờ trắng.",
     dict(bg=PHU_, mat=True, cast=[LTK(x=540, pose='ngoi_giay', expr='thuong', focus=True)]), 'cang'),
    ("Ngươi giỏi tính, vậy tính cho ta một việc.",
     dict(bg=PHU_, mat=True, cast=[K(x=300, pose='dung', expr='ngac'), LTK(x=760, pose='chi', expr='thuong', talk=True, flip=True, focus=True)]), 'cang'),
    ("Giả sử mười vạn quân đi xa một tháng, cần bao nhiêu lương, bao nhiêu người gánh?",
     dict(bg=PHU_, cast=[LTK(x=860, pose='chi', expr='gian', talk=True, flip=True)],
          card=dict(type='paper', title='ĐỀ CỦA THÁI ÚY', lines=['10 VẠN QUÂN', 'ĐI XA 1 THÁNG', 'LƯƠNG? NGƯỜI GÁNH?'], fs=38, y=570, stagger=0.5)), 'cang'),
    ("Đây không còn là đếm muối nữa.",
     dict(bg=PHU_, cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.16, 540, 1060]]), 'cang'),
    # --- bài toán
    ("Tôi xin một mẩu than, quỳ xuống nền gạch mà tính.",
     dict(bg=PHU_, mat=True, cast=[K(x=540, pose='ngoi_than', expr='gian', focus=True)]), 'lang'),
    ("Giả sử mỗi người lính ăn một thăng gạo một ngày.",
     dict(bg=PHU_, mat=True, cast=[K(x=860, pose='ngoi_than', expr='thuong', flip=True)],
          card=dict(type='paper', lines=['GIẢ SỬ:', '1 LÍNH = 1 THĂNG / NGÀY'], fs=40, y=580)), 'lang'),
    ("Mười vạn quân, mỗi ngày đã là mười vạn thăng.",
     dict(bg=PHU_, cast=[K(x=860, pose='ngoi_than', expr='thuong', flip=True)],
          card=dict(type='table', cols=['QUÂN', 'MỖI NGÀY'], rows=[['100.000', '100.000 thăng']], cw=[260, 300], y=590)), 'lang'),
    ("Một tháng là ba triệu thăng.",
     dict(bg=PHU_, cast=[K(x=860, pose='ngoi_than', expr='thuong', flip=True)],
          card=dict(type='table', cols=['QUÂN', 'MỖI NGÀY', '30 NGÀY'], rows=[['100.000', '100.000', '3.000.000 thăng']], cw=[200, 220, 300], hl=0, y=590)), 'lang'),
    ("Đến đây thì ai cũng tính được.",
     dict(bg=PHU_, cast=[LTK(x=540, pose='ngoi', expr='thuong', focus=True)]), 'lang'),
    ("Cái khó nằm ở người gánh.",
     dict(bg='lang_song', cast=[PHU(260), PHU(540), PHU(820)], card=dict(type='banner', text='CÁI KHÓ: NGƯỜI GÁNH', fs=40, y=566)), 'cang'),
    ("Giả sử một phu gánh được sáu mươi thăng, đi mười ngày mới tới chỗ quân đóng.",
     dict(bg='lang_song', cast=[PHU(540, focus=True)], card=dict(type='paper', lines=['1 PHU GÁNH 60 THĂNG', 'ĐI 10 NGÀY · VỀ 10 NGÀY'], fs=38, y=580)), 'cang'),
    ("Nhưng người gánh cũng phải ăn.",
     dict(bg='lang_song', cast=[dict(id='tu', x=540, s=.85, pose='ngoi', expr='buon', focus=True)]), 'cang'),
    ("Đi mười ngày, về mười ngày, mỗi ngày một thăng, hắn ăn mất hai mươi thăng trên đường.",
     dict(bg='lang_song', cast=[PHU(860, flip=True)],
          card=dict(type='table', cols=['GÁNH', 'ĂN DỌC ĐƯỜNG', 'CÒN GIAO'], rows=[['60', '20', '40 thăng']], cw=[180, 280, 240], hl=0, y=580)), 'cang'),
    ("Sáu mươi thăng gánh đi, chỉ bốn mươi thăng tới tay lính.",
     dict(bg='lang_song', baskets=[[360, 150, '60 THĂNG', 1], [720, 150, '40 THĂNG', .66]], cast=[]), 'cang'),
    ("Mỗi ngày quân cần mười vạn thăng, tức là hai nghìn năm trăm lượt phu phải tới nơi.",
     dict(bg='lang_song', cast=[PHU(200), PHU(380), PHU(560), PHU(740), PHU(920)],
          card=dict(type='paper', lines=['100.000 ÷ 40', '= 2.500 LƯỢT PHU / NGÀY'], fs=40, y=570)), 'cang'),
    ("Đường càng xa, lương ăn dọc đường càng nhiều, quân đi càng xa càng dễ chết đói.",
     dict(bg=PHU_, mat=True, cast=[K(x=540, pose='ngoi_than', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='ĐƯỜNG XA = LƯƠNG HAO', fs=40, y=566)), 'buon'),
    ("Nếu là bạn, bạn sẽ chở lương theo quân, hay đánh nhanh rồi lấy lương ngay tại chỗ?",
     dict(bg=PHU_, cast=[K(x=540, pose='dung', expr='thuong', s=.85)],
          card=dict(type='choice', a='CHỞ LƯƠNG THEO', b='ĐÁNH NHANH · LẤY TẠI CHỖ', fs=30, y=580)), 'cang'),
    # --- phản ứng
    ("Tôi ngẩng lên, thấy Thái úy đã đứng dậy từ lúc nào.",
     dict(bg=PHU_, mat=True, cast=[K(x=300, pose='ngoi_than', expr='ngac'), LTK(x=760, pose='dung', expr='thuong', flip=True, focus=True)]), 'cang'),
    ("Ông nhìn những con số trên nền gạch rất lâu.",
     dict(bg=PHU_, mat=True, cast=[LTK(x=540, pose='cui', expr='thuong', focus=True)], cam=[[1.0, 540, 960], [1.14, 540, 1080]]), 'cang'),
    ("Rồi ông hỏi, ngươi học cách tính này ở đâu?",
     dict(bg=PHU_, cast=[K(x=300, pose='ngoi', expr='so'), LTK(x=760, pose='chi', expr='gian', talk=True, flip=True, focus=True)]), 'cang'),
    ("Tôi không thể kể chuyện chiếc điện thoại hay con sông năm 2026.",
     dict(bg=PHU_, cast=[K(x=540, pose='ngoi', expr='so', focus=True)], cam=[[1.16, 540, 1060]]), 'cang'),
    ("Tôi chỉ thưa, tôi học từ những đội quân đã thua vì đói.",
     dict(bg=PHU_, cast=[K(x=540, pose='dung', expr='thuong', talk=True, focus=True)],
          card=dict(type='banner', text='HỌC TỪ NHỮNG ĐỘI QUÂN THUA VÌ ĐÓI', fs=30, y=566)), 'buon'),
    ("Câu ấy không sai, mà cũng không đủ.",
     dict(bg=PHU_, cast=[LTK(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Thái úy không hỏi thêm.",
     dict(bg=PHU_, cast=[LTK(x=540, pose='dung', expr='thuong', focus=True)], cam=[[1.12, 540, 1040]]), 'cang'),
    # --- phán quyết
    ("Ông cầm hai tờ giấy lên, một tờ khen, một tờ tố.",
     dict(bg=PHU_, cast=[LTK(x=540, pose='cam', prop='so', expr='thuong', focus=True)],
          card=dict(type='paper', lines=['TỜ KHEN', '!TỜ TỐ'], fs=46, y=580)), 'cang'),
    ("Ông nói, lời người khác về ngươi, ta đều nghe, nhưng ta chỉ tin con số.",
     dict(bg=PHU_, cast=[K(x=300, pose='dung', expr='so'), LTK(x=760, pose='chi', expr='thuong', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='TA CHỈ TIN CON SỐ', fs=44, y=566)), 'cang'),
    ("Phía bắc có mấy kho lương lâu nay sổ sách mập mờ.",
     dict(bg='kho', baskets=[[260, 170, 'KHO LƯƠNG', 1], [540, 170, 'KHO LƯƠNG', .7], [820, 170, 'KHO LƯƠNG', .5]], cast=[],
          card=dict(type='banner', text='KHO LƯƠNG PHÍA BẮC', fs=40, y=566)), 'cang'),
    ("Ngươi đi kiểm cho ta, đếm thật, ghi thật.",
     dict(bg=PHU_, cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Đi cùng ngươi là Đinh Văn Hổ, vừa để giữ ngươi, vừa để canh ngươi.",
     dict(bg=PHU_, cast=[HO(x=330, pose='dung', prop='giao', expr='thuong'), K(x=600, pose='dung', expr='ngac'), LTK(x=880, pose='chi', expr='thuong', talk=True, flip=True)]), 'cang'),
    ("Rồi ông nói thêm một câu, giọng rất bình thường.",
     dict(bg=PHU_, cast=[LTK(x=540, pose='dung', expr='thuong', talk=True, focus=True)], cam=[[1.16, 540, 1040]]), 'cang'),
    ("Số của ngươi sai một lần, ta tự tay giao ngươi cho họ Đỗ.",
     dict(bg=PHU_, cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['!SAI 1 LẦN', '→ GIAO CHO HỌ ĐỖ'], fs=44, y=580)), 'cang'),
    ("Tôi hiểu, ông không tha cho tôi, ông đang đặt cược vào tôi.",
     dict(bg=PHU_, cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='KHÔNG PHẢI THA · LÀ ĐẶT CƯỢC', fs=34, y=566)), 'buon'),
    ("Và người đặt cược thì không bao giờ chỉ đặt vào một quân.",
     dict(bg=PHU_, cast=[LTK(x=540, pose='ngoi', expr='thuong', focus=True)], cam=[[1.18, 540, 1040]]), 'buon'),
    # --- kết
    ("Tôi bước ra sân, trời đã sáng hẳn.",
     dict(bg=PHU_, label='SÂN PHỦ', cast=[K(x=360, pose='di', prop='so', expr='thuong'), HO(x=700, pose='di', prop='giao', expr='thuong')]), 'ket'),
    ("Ông Hổ đi sau, lẩm bẩm rằng từ nay tôi ngủ đâu thì ông ngủ đấy.",
     dict(bg=PHU_, cast=[HO(x=540, pose='di', prop='giao', expr='cuoi', talk=True, focus=True)]), 'ket'),
    ("Đến cổng phủ, tôi đứng sững lại.",
     dict(bg=PHU_, cast=[K(x=540, pose='dung', expr='ngac', focus=True)], cam=[[1.0, 540, 960], [1.12, 540, 1040]]), 'cang'),
    ("Một cỗ kiệu vừa hạ xuống, người bước ra béo trắng, tay lần chuỗi hạt.",
     dict(bg=PHU_, cast=[TC(x=760, pose='di', expr='cuoi', flip=True, focus=True)]), 'cang'),
    ("Ông Túc cũng được Thái úy cho gọi.",
     dict(bg=PHU_, cast=[K(x=300, pose='dung', expr='so'), TC(x=760, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='banner', text='ÔNG TÚC CŨNG ĐƯỢC GỌI', fs=38, y=566)), 'cang'),
    ("Ông đi ngang qua tôi, cười hiền, nói khẽ: đường lên phía bắc xa lắm đấy.",
     dict(bg=PHU_, cast=[K(x=360, pose='dung', expr='so'), TC(x=620, pose='di', expr='cuoi', talk=True, flip=True, focus=True)]), 'ket'),
    ("Ông biết tôi được giao việc gì, trước cả khi tôi ra khỏi cổng.",
     dict(bg=PHU_, cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.16, 540, 1060]]), 'ket'),
    ("Bạn nghĩ Thái úy đang tin tôi, hay đang dùng tôi làm mồi nhử họ Đỗ?",
     dict(bg=PHU_, cast=[K(x=330, pose='dung', expr='thuong'), LTK(x=760, pose='ngoi', expr='thuong', flip=True)],
          card=dict(type='choice', a='ĐANG TIN TÔI', b='DÙNG TÔI LÀM MỒI', fs=34, y=580)), 'ket'),
]

PARA_STARTS = ('Đêm qua nhà trọ', 'Cổng phủ cao', 'Tôi nhớ lời Ngọc Anh', 'Tôi xin một mẩu than', 'Cái khó nằm', 'Tôi ngẩng lên', 'Ông cầm hai tờ', 'Tôi bước ra sân', 'Đến cổng phủ')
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
        end_next='TẬP 15: KHO LƯƠNG PHÍA BẮC', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t14.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
