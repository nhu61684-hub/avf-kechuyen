#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 16: Lò rèn ven sông Tô (dàn ý chương 18–19).

Nối tập 15: mỗi kho một cái đấu, cần thước/cân mẫu bằng đồng; Thiết quát "lại thêm một thằng cầm sổ".
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 16" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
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
HƯ CẤU: phép thử hai cái cân ở chợ ven sông (không nêu tên chợ: chợ Bạch Mã mới 1 nguồn), số cân, tiền của Hổ, dấu khắc trên đe của Thiết; mọi lời thoại.
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 16
JOB = 'tmdv-t16'
TITLE = 'Lò rèn ven sông Tô'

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
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay phải thuyết phục một ông thợ rèn ghét người cầm sổ.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Các kho lương phía bắc mỗi nơi một cái đấu, sổ thì đủ mà quân vẫn có thể đói.",
     dict(bg='kho', label='TẬP TRƯỚC', baskets=[[260, 120, 'ĐẤU A', .8], [540, 150, 'ĐẤU B', .8], [820, 135, 'ĐẤU C', .8]], cast=[],
          card=dict(type='banner', text='SỔ ĐỦ · QUÂN ĐÓI', fs=42, y=566)), 'cang'),
    # --- gáo nước
    ("Ông Thiết không nói thêm lời nào, múc nguyên gáo nước dội ra cửa.",
     dict(bg='lang_song', label='LÒ RÈN VEN SÔNG TÔ', fire=[[860, 1000, .5]], cast=[K(x=330, pose='dung', prop='so', expr='ngac'), TT(x=640, pose='chi', expr='gian', flip=True, focus=True)]), 'cang'),
    ("Tôi ướt từ đầu đến chân, cuốn sổ kịp giấu vào trong áo.",
     dict(bg='lang_song', rain=True, cast=[K(x=540, pose='cam', prop='so', expr='so', focus=True)], cam=[[1.12, 540, 1060]]), 'cang'),
    ("Ông Hổ đứng ngoài cười khẩy, như thể đã đoán trước.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='cuoi', focus=True)]), 'lang'),
    ("Tôi không đi.",
     dict(bg='lang_song', fire=[[860, 1000, .5]], cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.18, 540, 1060]]), 'cang'),
    ("Tôi hỏi ông một câu: dao ông rèn ra, khi bán thì cân bằng cân của ai?",
     dict(bg='lang_song', fire=[[860, 1000, .5]], cast=[K(x=330, pose='chi', expr='gian', talk=True, focus=True), TT(x=680, pose='cam', expr='gian', flip=True)]), 'cang'),
    ("Ông đáp cụt lủn: cân của người mua.",
     dict(bg='lang_song', fire=[[860, 1000, .5]], cast=[TT(x=540, pose='dung', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Vậy ông đã bao giờ bị cân thiếu chưa?",
     dict(bg='lang_song', cast=[K(x=330, pose='chi', expr='thuong', talk=True), TT(x=680, pose='dung', expr='gian', flip=True)]), 'cang'),
    ("Ông đặt búa xuống, lần đầu tiên nhìn thẳng vào tôi.",
     dict(bg='lang_song', fire=[[860, 1000, .5]], cast=[TT(x=540, pose='dung', expr='thuong', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1040]]), 'cang'),
    ("Đời thợ, ai mà chẳng bị.",
     dict(bg='lang_song', cast=[TT(x=540, pose='dung', expr='buon', talk=True, focus=True)]), 'buon'),
    ("Người thu sắt cân xong là trả tiền ngay, thợ nghèo cần tiền đong gạo nên chẳng ai dám cãi.",
     dict(bg='lang_song', cast=[TT(x=540, pose='dung', expr='buon', talk=True, focus=True)]), 'buon'),
    ("Tôi xin ông một thỏi sắt, và một buổi đi chợ.",
     dict(bg='lang_song', cast=[K(x=330, pose='chi', expr='thuong', talk=True), TT(x=680, pose='dung', expr='ngac', flip=True)],
          card=dict(type='paper', lines=['1 THỎI SẮT', '1 BUỔI CHỢ'], fs=44, y=580)), 'lang'),
    ("Nếu hai cái cân trong chợ cân ra bằng nhau, tôi đi luôn, không bao giờ quay lại.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='BẰNG NHAU → TÔI ĐI', fs=42, y=566)), 'cang'),
    # --- chợ
    ("Chợ ven sông buổi sáng đông nghịt, thuyền đậu kín bến.",
     dict(bg='lang_song', label='CHỢ VEN SÔNG', cast=[PHU(160), dict(id='tu', x=360, s=.75, pose='di'), dict(id='tu', x=720, s=.75, pose='di', flip=True), PHU(900, flip=True)]), 'lang'),
    ("Đầu chợ có hàng muối, cuối chợ có hàng thu mua sắt cũ.",
     dict(bg='lang_song', baskets=[[260, 150, 'HÀNG MUỐI', 1], [820, 150, 'HÀNG THU SẮT', .8]], cast=[dict(id='tu', x=540, s=.75, pose='dung')]), 'lang'),
    ("Tôi đặt thỏi sắt lên cân hàng muối trước.",
     dict(bg='lang_song', baskets=[[400, 150, 'CÂN HÀNG MUỐI', .6]], cast=[K(x=700, pose='cam', expr='thuong', flip=True)]), 'cang'),
    ("Năm cân tròn.",
     dict(bg='lang_song', cast=[], card=dict(type='table', cols=['CÂN', 'THỎI SẮT'], rows=[['Hàng muối', '5 cân']], cw=[260, 240], y=590)), 'cang'),
    ("Người bán muối gật gù, bảo cái cân này cả phố vẫn mua của ông.",
     dict(bg='lang_song', cast=[dict(id='tu', name='NGƯỜI BÁN MUỐI', x=540, pose='chi', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Rồi tôi mang đúng thỏi sắt ấy xuống cuối chợ.",
     dict(bg='lang_song', cast=[K(x=380, pose='di', expr='thuong'), TT(x=640, pose='di', expr='gian'), HO(x=880, pose='di', prop='giao', expr='thuong')]), 'cang'),
    ("Người thu sắt cân xong, phán: bốn cân.",
     dict(bg='lang_song', baskets=[[400, 150, 'CÂN HÀNG THU SẮT', .6]], cast=[dict(id='tu', name='NGƯỜI THU SẮT', x=720, pose='chi', expr='cuoi', talk=True, flip=True)]), 'cang'),
    ("Cùng một thỏi sắt, lệch nhau đúng một phần năm.",
     dict(bg='lang_song', cast=[],
          card=dict(type='table', cols=['CÂN', 'THỎI SẮT'], rows=[['Hàng muối', '5 cân'], ['Hàng thu sắt', '4 cân']], cw=[280, 240], hl=1, y=580)), 'cang'),
    ("Ông Thiết đứng lặng, tay nắm chặt thỏi sắt.",
     dict(bg='lang_song', cast=[TT(x=540, pose='cam', expr='so', focus=True)], cam=[[1.0, 540, 960], [1.18, 540, 1040]]), 'buon'),
    ("Mười năm nay ông bán sắt cho đúng hàng này.",
     dict(bg='lang_song', cast=[TT(x=540, pose='dung', expr='buon', talk=True, focus=True)],
          card=dict(type='banner', text='MƯỜI NĂM', fs=46, y=566)), 'buon'),
    ("Ông tính nhẩm trên đốt ngón tay, rồi im bặt.",
     dict(bg='lang_song', cast=[TT(x=540, pose='dung', expr='so', focus=True)], cam=[[1.16, 540, 1060]]), 'buon'),
    ("Cứ năm thỏi ông rèn ra, có một thỏi ông làm không công.",
     dict(bg='lang_song', fire=[[700, 1000, .5]], cast=[TT(x=420, pose='cam', expr='buon')],
          card=dict(type='paper', lines=['5 THỎI RÈN', '!1 THỎI KHÔNG CÔNG'], fs=42, y=580)), 'buon'),
    ("Tôi bảo ông, không phải mình ông.",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong', talk=True), TT(x=680, pose='dung', expr='buon', flip=True)]), 'buon'),
    ("Cả chợ này ai cũng thiệt chỗ này, lời chỗ kia, nên chẳng ai biết mình thiệt bao nhiêu.",
     dict(bg='lang_song', cast=[PHU(200), dict(id='tu', x=420, s=.75, pose='dung'), dict(id='tu', x=660, s=.75, pose='dung', flip=True), PHU(880, flip=True)],
          card=dict(type='banner', text='THIỆT CHỖ NÀY · LỜI CHỖ KIA', fs=36, y=566)), 'buon'),
    ("Người ta gọi thế là may rủi, nhưng thật ra là thiếu một cái cân chung.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', talk=True, focus=True)]), 'buon'),
    ("Kẻ cân gian không cần lừa ai cả, chỉ cần không ai có gì để so.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='CHỈ CẦN KHÔNG AI CÓ GÌ ĐỂ SO', fs=34, y=566)), 'buon'),
    ("Người thu sắt chột dạ, vội cất cái cân vào gầm sạp.",
     dict(bg='lang_song', cast=[dict(id='tu', name='NGƯỜI THU SẮT', x=540, pose='cui', expr='so', focus=True)]), 'cang'),
    # --- đề nghị
    ("Trên đường về lò, tôi nói rõ điều mình cần.",
     dict(bg='lang_song', cast=[K(x=380, pose='di', prop='so', expr='thuong', talk=True), TT(x=660, pose='di', expr='thuong')]), 'lang'),
    ("Một bộ quả cân mẫu bằng đồng, một cây thước mẫu, một cái đấu mẫu.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[K(x=380, pose='chi', expr='thuong', talk=True)],
          card=dict(type='paper', title='BỘ MẪU BẰNG ĐỒNG', lines=['QUẢ CÂN', 'THƯỚC', 'ĐẤU'], fs=40, y=560, stagger=0.5)), 'lang'),
    ("Đặt ở cửa chợ, ai nghi bị cân thiếu thì mang hàng ra cân lại.",
     dict(bg='lang_song', baskets=[[540, 140, 'CÂN MẪU · CỬA CHỢ', 1]], cast=[PHU(240), dict(id='tu', x=840, s=.75, pose='dung', flip=True)]), 'lang'),
    ("Một cái cân đúng ở cửa chợ, còn hơn mười người lính đứng canh.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='1 CÂN ĐÚNG > 10 LÍNH CANH', fs=38, y=566)), 'cang'),
    ("Ông Thiết nghe hết, rồi hỏi một câu rất thợ: ai trả tiền đồng?",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='AI TRẢ TIỀN ĐỒNG?', fs=42, y=566)), 'cang'),
    ("Đồng đắt, lò ông không làm không công cho ai nữa, kể cả triều đình.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='dung', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Phải trả trước, một nửa.",
     dict(bg='lang_song', cast=[TT(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['TRẢ TRƯỚC 1/2'], fs=48, y=600)), 'cang'),
    ("Lời hứa của người cầm sổ, ông nghe nhiều rồi, đồng nào về tay mới là thật.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='dung', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Tôi vừa ra khỏi ngục, trong người không có lấy một đồng tiền.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='buon', focus=True)], cam=[[1.14, 540, 1060]]), 'buon'),
    ("Việc kiểm kho cho Thái úy chưa xong, chưa ai trả công.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', prop='so', expr='buon', focus=True)]), 'buon'),
    # --- Hổ trả tiền
    ("Đúng lúc ấy, ông Hổ bước tới, đặt lên đe một túi vải nhỏ.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[HO(x=480, pose='cui', prop='giao', expr='thuong', focus=True), TT(x=800, pose='dung', expr='ngac', flip=True)]), 'cang'),
    ("Lương ba tháng của tôi đấy, ông nói.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='thuong', talk=True, focus=True)],
          card=dict(type='paper', lines=['LƯƠNG 3 THÁNG', 'CỦA ĐINH VĂN HỔ'], fs=40, y=580)), 'buon'),
    ("Tôi từng đói mười ngày vì lương phát thiếu.",
     dict(bg='lang_song', night=True, cast=[dict(id='linh', x=300, s=.8, pose='ngoi', expr='buon'), dict(id='linh', x=560, s=.8, pose='ngoi', expr='buon'), dict(id='linh', x=820, s=.8, pose='ngoi', expr='buon', flip=True)]), 'buon'),
    ("Nếu cái cân này giúp đứa lính nào đó khỏi đói, tiền này đáng.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='buon', talk=True, focus=True)], cam=[[1.16, 540, 1060]]), 'buon'),
    ("Tôi chưa từng thấy ai đem tiền của mình đi mua một cái cân cho người khác.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='buon', focus=True)], cam=[[1.14, 540, 1060]]), 'buon'),
    ("Nếu là bạn, bạn có nhận tiền của ông Hổ không?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong'), HO(x=740, pose='dung', prop='giao', expr='thuong', flip=True)],
          card=dict(type='choice', a='NHẬN', b='TỪ CHỐI', fs=42, y=580)), 'cang'),
    ("Tôi nhận, nhưng mở sổ ra, ghi một dòng ở trang đầu.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='thuong', focus=True)]), 'lang'),
    ("Nợ Đinh Văn Hổ: lương ba tháng.",
     dict(bg='lang_song', cast=[], card=dict(type='paper', title='SỔ CỦA KHẢI', lines=['NỢ ĐINH VĂN HỔ:', 'LƯƠNG 3 THÁNG'], fs=40, y=580)), 'lang'),
    ("Đó là món nợ đầu tiên tôi mang ở thời này.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='buon', focus=True)], cam=[[1.14, 540, 1060]]), 'buon'),
    # --- Thiết nhận lời
    ("Ông Thiết cầm túi tiền lên, cân thử trong tay, rồi cười lần đầu tiên.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='cam', expr='cuoi', focus=True)]), 'lang'),
    ("Lính mà còn dám trả, thì ta đúc.",
     dict(bg='lang_song', fire=[[820, 1000, .6]], cast=[TT(x=540, pose='chi', expr='cuoi', talk=True, focus=True)],
          card=dict(type='banner', text='THÌ TA ĐÚC', fs=46, y=566)), 'lang'),
    ("Nhưng ông nói trước: quả cân nào đúc ra mà sai, ông tự tay đập nát.",
     dict(bg='lang_song', fire=[[820, 1000, .6]], cast=[TT(x=540, pose='cam', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Một người thợ chịu đập sản phẩm của mình thì đáng tin hơn một ông quan biết cười.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)]), 'lang'),
    # --- kết + móc
    ("Lúc ông quay vào lò, tôi để ý mặt cái đe sắt.",
     dict(bg='lang_song', fire=[[820, 1000, .6]], cast=[TT(x=700, pose='cam', expr='thuong', flip=True), K(x=330, pose='dung', expr='thuong')]), 'ket'),
    ("Trên đó khắc một dấu nhỏ, hình mũi tên chĩa xuống.",
     dict(bg='lang_song', cast=[], card=dict(type='paper', title='DẤU TRÊN ĐE', lines=['MŨI TÊN', 'CHĨA XUỐNG'], fs=44, y=590)), 'ket'),
    ("Lò rèn nào cũng có dấu riêng, ông bảo, để người ta biết hàng của ai.",
     dict(bg='lang_song', fire=[[820, 1000, .6]], cast=[TT(x=540, pose='dung', expr='thuong', talk=True, focus=True)]), 'ket'),
    ("Sắt mang dấu này đi đến đâu, người ta cũng biết là của lò ông.",
     dict(bg='lang_song', fire=[[820, 1000, .6]], cast=[TT(x=540, pose='cam', expr='cuoi', talk=True, focus=True)]), 'ket'),
    ("Tôi chép cái dấu ấy vào góc sổ, không biết vì sao, chỉ thấy cần chép.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='thuong', focus=True)], cam=[[1.0, 540, 960], [1.14, 540, 1060]]), 'ket'),
    ("Bạn nghĩ ông Thiết có giữ lời, đúc bộ cân thật đúng không?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong'), TT(x=740, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='choice', a='GIỮ LỜI', b='CÓ ẨN Ý', fs=40, y=580)), 'ket'),
]

PARA_STARTS = ('Các kho lương phía bắc', 'Ông Thiết không nói', 'Chợ ven sông', 'Trên đường về lò', 'Đúng lúc ấy, ông Hổ', 'Ông Thiết cầm túi', 'Lúc ông quay vào lò')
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
        end_next='TẬP 17: QUẢ CÂN BẰNG ĐỒNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t16.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
