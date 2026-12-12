#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 19: Bản đồ có tỉ lệ (HƯỚNG MỚI 09/12: kiến thức hiện đại giúp triều đình trị nước, đánh giặc; chủ cho phép chi tiết phi lý miễn không bôi xấu tiền nhân, không xuyên tạc lịch sử).

Nối tập 18: ống nhòm; Hổ thấy đoàn "buôn" cờ viền đỏ từ phương bắc, cả trăm ngựa, đi đúng đường vào kho lương.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 19" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
Chủ chốt 06/12 20:11: tập dài khoảng 2 phút 55 (≈ 60 câu).

CÓ THẬT (mỗi ý ≥ 2 nguồn, đã kiểm ở tập 10):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên, Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; VTC News 21/11/2024; hcmussh.edu.vn/static/document/12938.pdf.
- Kinh đô nhà Lý là Thăng Long; vua năm 1075 là Lý Nhân Tông (sinh 1066).
  Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn.
- Năm 1075 Lý Thường Kiệt giữ chức Thái úy (Đôn quốc thái úy sau khi Lý Nhân Tông lên ngôi).
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; en.wikipedia "Lý Thường Kiệt" (bia "Cồ Việt quốc Thái úy Lý công thạch bi").
- Y HỌC (kiến thức thật, không phải sự kiện lịch sử): bệnh tả gây tiêu chảy như nước vo gạo, mất nước nhanh; nước cháo loãng pha ít muối (ORS gốc gạo) bù nước hiệu quả; chỉ uống nước đun sôi.
  Nguồn: WHO EMRO "Information for the general public on oral rehydration solution"; rehydrate.org "ORS – WHO/UNICEF update" (rice-based ORS); PMC2486731.
- Sông Tô Lịch chảy sát thành Thăng Long, là đường thủy quan trọng của kinh thành.
  Nguồn: VnExpress "Tái sinh dòng Tô Lịch"; Báo Pháp Luật "Sông Tô xưa và nay".
- Phòng tuyến sông Như Nguyệt (sông Cầu) năm 1077 do Lý Thường Kiệt chỉ huy (Khải chỉ NHỚ, chưa xảy ra).
  Nguồn: en.wikipedia "Battle of Như Nguyệt River (1077)"; SGGP (bài trên).
HƯ CẤU: đoàn lái buôn vẽ trộm đường, bản đồ của chúng, cách Khải đo đạc (dây thắt nút, đo sông bằng tam giác, lưới ô vuông), mọi lời thoại. Không có vũ khí.
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 19
JOB = 'tmdv-t19'
TITLE = 'Bản đồ có tỉ lệ'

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
GAO = lambda x, w=170, lab='BAO GẠO', f=1: [x, w, lab, f]
HO = lambda **kw: dict(id='linh', name='ĐINH VĂN HỔ', **kw)
NA = lambda **kw: dict(id='ngocanh', name='NGỌC ANH', **kw)
TK = lambda **kw: dict(id='tu', name='THỦ KHO', **kw)
PHU = lambda x, **kw: dict(id='tu', x=x, s=.78, pose='di', ganh=True, **kw)

MUOI = lambda x, w=170, lab='BAO MUỐI', f=1: [x, w, lab, f]

# (câu, cảnh, nhạc)
S = [
    # --- MỞ ĐẦU 2 CÂU
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay tôi phát hiện có kẻ đang vẽ trộm đường vào đất nước này.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Qua ống nhòm, ông Hổ thấy một đoàn lái buôn cả trăm ngựa, đi đúng con đường vào kho lương.",
     dict(bg='lang_song', label='TẬP TRƯỚC', cast=[dict(id='linh', x=360, s=.6, pose='di'), dict(id='linh', x=440, s=.6, pose='di'), dict(id='linh', x=520, s=.6, pose='di')],
          card=dict(type='paper', lines=['CỜ VIỀN ĐỎ', 'CẢ TRĂM NGỰA'], fs=40, y=580)), 'cang'),
    # --- bám theo
    ("Chúng tôi bám theo đoàn ấy suốt hai ngày, giữ khoảng cách bằng ống nhòm.",
     dict(bg='lang_song', label='HAI NGÀY BÁM THEO', cast=[K(x=360, pose='cam', expr='gian'), HO(x=640, pose='cui', prop='giao', expr='gian')]), 'cang'),
    ("Lái buôn gì mà chẳng thấy bán buôn gì cả.",
     dict(bg='lang_song', cast=[LB(x=540, pose='di', expr='gian', focus=True)]), 'cang'),
    ("Cứ đến mỗi khúc sông, mỗi ngã ba, chúng lại dừng, một tên ngồi xuống ghi chép.",
     dict(bg='lang_song', cast=[LB(x=420, pose='ngoi_giay', expr='gian', focus=True), dict(id='tu', x=720, s=.8, pose='dung', flip=True)]), 'cang'),
    ("Chúng đếm bước chân giữa hai làng, ghi chỗ nào nước cạn lội qua được.",
     dict(bg='lang_song', cast=[LB(x=540, pose='di', expr='gian', focus=True)],
          card=dict(type='paper', lines=['ĐẾM BƯỚC CHÂN', 'GHI CHỖ NƯỚC CẠN'], fs=40, y=580)), 'cang'),
    ("Tôi hiểu ngay, chúng đang vẽ bản đồ cho một đạo quân.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='so', focus=True)], cam=[[1.16, 540, 1060]],
          card=dict(type='banner', text='BẢN ĐỒ CHO MỘT ĐẠO QUÂN', fs=38, y=566)), 'cang'),
    # --- bắt được bản đồ
    ("Đêm thứ hai, đoàn ấy nghỉ ở một quán bên đường.",
     dict(bg='kho', label='QUÁN BÊN ĐƯỜNG · ĐÊM', lantern=(540, 960), cast=[LB(x=540, pose='ngoi', expr='gian')]), 'cang'),
    ("Ông Hổ giả làm phu khuân vác, lẻn vào chuồng ngựa.",
     dict(bg='kho', night=True, lantern=(300, 960), cast=[HO(x=540, pose='cui', prop='giao', expr='gian', focus=True)]), 'cang'),
    ("Lúc trở ra, trong áo ông là một cuộn giấy dài.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[HO(x=420, pose='cam', prop='so', expr='gian'), K(x=720, pose='dung', expr='ngac', flip=True)]), 'cang'),
    ("Đó là bản đồ con đường từ biên giới về tới kinh thành.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[],
          card=dict(type='paper', title='BẢN ĐỒ CỦA ĐOÀN BUÔN', lines=['BIÊN GIỚI', '↓  ĐÈO · SÔNG · KHO', 'KINH THÀNH'], fs=36, y=570)), 'cang'),
    ("Từng khúc sông, từng chỗ cạn, từng kho lương, chúng đã ghi gần đủ.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', prop='so', expr='so', focus=True)]), 'cang'),
    ("Người ngoài biết rõ đường vào nhà mình hơn cả chính mình.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='dung', expr='buon', focus=True)],
          card=dict(type='banner', text='NGƯỜI NGOÀI BIẾT RÕ HƠN MÌNH', fs=36, y=566)), 'buon'),
    # --- bản đồ của ta
    ("Về kinh, tôi so cuộn giấy ấy với tấm bản đồ trên án thư của Thái úy.",
     dict(bg='cung', label='PHỦ THÁI ÚY', mat=True, cast=[K(x=330, pose='cam', prop='so', expr='thuong'), LTK(x=740, pose='ngoi', expr='gian', flip=True)]), 'cang'),
    ("Bản đồ của ta vẽ núi to như cái bánh, sông uốn theo ý người vẽ.",
     dict(bg='cung', mat=True, cast=[],
          card=dict(type='paper', title='BẢN ĐỒ CỦA TA', lines=['NÚI TO NHƯ CÁI BÁNH', 'SÔNG UỐN TÙY Ý', 'KHÔNG GHI KHOẢNG CÁCH'], fs=34, y=560)), 'buon'),
    ("Nhìn vào đó, không ai biết từ đồn này sang đồn kia đi mất mấy ngày.",
     dict(bg='cung', mat=True, cast=[LTK(x=540, pose='cam', prop='so', expr='buon', focus=True)]), 'buon'),
    ("Thái úy hỏi, ngươi vẽ được cái hơn thế không?",
     dict(bg='cung', cast=[K(x=300, pose='dung', expr='thuong'), LTK(x=760, pose='chi', expr='gian', talk=True, flip=True, focus=True)]), 'cang'),
    ("Tôi thưa, được, nếu cho tôi một sợi dây thừng dài, mấy người lính, và một tháng.",
     dict(bg='cung', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['1 SỢI DÂY DÀI', 'VÀI NGƯỜI LÍNH', '1 THÁNG'], fs=40, y=570, stagger=0.5)), 'cang'),
    # --- cách đo
    ("Điều đầu tiên là tỉ lệ.",
     dict(bg='lang_song', label='CÁCH VẼ BẢN ĐỒ', cast=[K(x=540, pose='chi', expr='thuong', talk=True, focus=True)],
          card=dict(type='banner', text='1. TỈ LỆ', fs=48, y=566)), 'lang'),
    ("Một đốt ngón tay trên giấy phải luôn bằng đúng một dặm ngoài đất.",
     dict(bg='lang_song', cast=[K(x=860, pose='chi', expr='thuong', talk=True, flip=True)],
          card=dict(type='paper', lines=['1 ĐỐT NGÓN TAY TRÊN GIẤY', '= 1 DẶM NGOÀI ĐẤT'], fs=36, y=580)), 'lang'),
    ("Có tỉ lệ, cầm thước đo trên giấy là biết quân phải đi bao xa.",
     dict(bg='cung', mat=True, cast=[LTK(x=540, pose='cam', prop='so', expr='thuong', focus=True)]), 'lang'),
    ("Sợi dây thừng tôi thắt nút đều nhau, cứ mười trượng một nút.",
     dict(bg='lang_song', cast=[dict(id='linh', x=260, s=.85, pose='cam'), dict(id='linh', x=780, s=.85, pose='cam', flip=True)],
          card=dict(type='paper', lines=['DÂY THẮT NÚT', '10 TRƯỢNG / NÚT'], fs=40, y=580)), 'lang'),
    ("Hai người lính căng dây, một người đếm nút, Ngọc Anh ghi số.",
     dict(bg='lang_song', cast=[dict(id='linh', x=200, s=.85, pose='cam'), dict(id='linh', x=480, s=.85, pose='dung'), NA(x=780, pose='ngoi_giay', expr='thuong', flip=True)]), 'lang'),
    # --- đo sông không cần qua sông
    ("Khó nhất là những con sông, đo bề ngang mà không thể bơi qua bờ bên kia.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)],
          card=dict(type='banner', text='ĐO SÔNG KHÔNG CẦN QUA SÔNG?', fs=36, y=566)), 'cang'),
    ("Tôi chọn một cái cây bên kia bờ làm mốc.",
     dict(bg='lang_song', cast=[K(x=360, pose='chi', expr='gian', talk=True)], baskets=[[820, 120, 'CÂY MỐC (BỜ KIA)', .5]]), 'lang'),
    ("Bên này bờ, tôi cắm hai cây sào cách nhau đúng một trăm bước, rồi ngắm góc tới cái cây ấy.",
     dict(bg='lang_song', cast=[K(x=300, pose='cam', prop='giao', expr='gian'), dict(id='linh', x=700, s=.85, pose='cam', prop='giao', flip=True)],
          card=dict(type='paper', lines=['SÀO A —100 BƯỚC— SÀO B', 'NGẮM GÓC TỚI CÂY MỐC'], fs=34, y=580)), 'lang'),
    ("Vẽ lại hình tam giác ấy thu nhỏ trên giấy, là đo ra được bề ngang con sông.",
     dict(bg='lang_song', cast=[K(x=860, pose='ngoi_giay', expr='cuoi', flip=True)],
          card=dict(type='paper', title='TAM GIÁC THU NHỎ', lines=['ĐÁY 100 BƯỚC', '+ 2 GÓC', '→ RA BỀ NGANG SÔNG'], fs=34, y=560)), 'lang'),
    ("Lính đứng xem, tưởng tôi làm phép.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.85, pose='dung', expr='ngac'), dict(id='linh', x=560, s=.85, pose='dung', expr='ngac'), HO(x=820, pose='dung', prop='giao', expr='cuoi', flip=True)]), 'lang'),
    ("Đó không phải phép, đó là thứ người Hy Lạp đã biết từ hơn một nghìn năm trước.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='cuoi', talk=True, focus=True)]), 'lang'),
    # --- lưới ô vuông, ký hiệu
    ("Điều thứ hai là lưới ô vuông.",
     dict(bg='cung', mat=True, cast=[K(x=540, pose='chi', expr='thuong', talk=True)],
          card=dict(type='banner', text='2. LƯỚI Ô VUÔNG', fs=46, y=566)), 'lang'),
    ("Kẻ cả tấm bản đồ thành ô, mỗi ô có tên, ví như ô Giáp Ba, ô Ất Năm.",
     dict(bg='cung', mat=True, cast=[],
          card=dict(type='table', cols=['', '1', '2', '3'], rows=[['GIÁP', '', 'ĐỒN', ''], ['ẤT', 'SÔNG', '', 'KHO']], y=570)), 'lang'),
    ("Đồn biên chỉ cần báo về: giặc ở ô Ất Năm, là cả phủ Thái úy biết ngay chỗ.",
     dict(bg='cung', cast=[QH(x=330, pose='chi', expr='thuong', talk=True), LTK(x=740, pose='ngoi', expr='gian', flip=True)],
          card=dict(type='banner', text='GIẶC Ở Ô ẤT NĂM', fs=42, y=566)), 'cang'),
    ("Điều thứ ba là ký hiệu: núi, sông, đèo, chỗ cạn, kho lương, mỗi thứ một dấu, ai đọc cũng hiểu.",
     dict(bg='cung', mat=True, cast=[],
          card=dict(type='paper', title='3. KÝ HIỆU', lines=['▲ NÚI   ~ SÔNG   = CHỖ CẠN', '■ KHO LƯƠNG   O ĐỒN'], fs=32, y=570)), 'lang'),
    ("Nếu là bạn, bạn có dám đưa tấm bản đồ này cho cả lính thường cùng xem không?",
     dict(bg='cung', cast=[K(x=540, pose='cam', prop='so', expr='thuong', s=.85)],
          card=dict(type='choice', a='CHO CẢ LÍNH XEM', b='CHỈ TƯỚNG ĐƯỢC XEM', fs=32, y=580)), 'cang'),
    # --- tháng làm việc
    ("Một tháng sau, tấm bản đồ đầu tiên vẽ theo tỉ lệ được trải lên án thư.",
     dict(bg='cung', label='MỘT THÁNG SAU', mat=True, cast=[K(x=330, pose='dung', expr='cuoi'), LTK(x=740, pose='cui', expr='thuong', flip=True)]), 'ket'),
    ("Thái úy cúi xuống, lấy thước đo thử từ kinh thành lên đồn biên.",
     dict(bg='cung', mat=True, cast=[LTK(x=540, pose='cui', expr='gian', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1080]]), 'ket'),
    ("Ông nói ra số ngày đi đường, rồi quay sang hỏi một viên tướng già từng đi lại con đường ấy.",
     dict(bg='cung', cast=[LTK(x=330, pose='chi', expr='thuong', talk=True), dict(id='quan', name='TƯỚNG GIÀ', x=740, pose='dung', expr='ngac', flip=True)]), 'cang'),
    ("Viên tướng gật đầu, không sai một ngày.",
     dict(bg='cung', cast=[dict(id='quan', name='TƯỚNG GIÀ', x=540, pose='cui', expr='ngac', focus=True)],
          card=dict(type='banner', text='KHÔNG SAI MỘT NGÀY', fs=44, y=566)), 'ket'),
    ("Rồi Thái úy đặt bản đồ của ta cạnh bản đồ của đoàn lái buôn.",
     dict(bg='cung', mat=True, cast=[LTK(x=540, pose='cam', prop='so', expr='gian', focus=True)]), 'cang'),
    ("Hai tấm giấy nằm cạnh nhau, như hai người đang nhìn nhau qua biên giới.",
     dict(bg='cung', mat=True, cast=[],
          card=dict(type='paper', lines=['BẢN ĐỒ CỦA TA', '↓↑', 'BẢN ĐỒ CỦA HỌ'], fs=40, y=570)), 'cang'),
    ("Ông im lặng rất lâu, ngón tay dừng ở những chấm đỏ trên bản đồ của chúng.",
     dict(bg='cung', mat=True, cast=[LTK(x=540, pose='cui', expr='gian', focus=True)], cam=[[1.18, 540, 1080]]), 'cang'),
    ("Đó là những kho lương của ta, mà chúng đã đánh dấu sẵn.",
     dict(bg='cung', mat=True, cast=[],
          card=dict(type='paper', title='CHẤM ĐỎ', lines=['= KHO LƯƠNG CỦA TA', '!ĐÃ BỊ ĐÁNH DẤU'], fs=38, y=580)), 'cang'),
    # --- móc
    ("Ông nói chậm từng chữ: kẻ muốn đánh mình đã đo xong đường rồi.",
     dict(bg='cung', cast=[LTK(x=540, pose='dung', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='KẺ MUỐN ĐÁNH MÌNH ĐÃ ĐO XONG ĐƯỜNG', fs=32, y=566)), 'cang'),
    ("Ngồi chờ người ta đến, hay đi trước một bước?",
     dict(bg='cung', cast=[LTK(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.0, 540, 960], [1.2, 540, 1040]]), 'ket'),
    ("Tôi biết câu trả lời của ông, vì tôi đã đọc nó trong sách sử.",
     dict(bg='cung', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'ket'),
    ("Nhưng muốn đi trước một bước, đồn biên phải báo tin về kinh nhanh hơn ngựa chạy.",
     dict(bg='lang_song', cast=[dict(id='linh', x=540, s=.9, pose='di', prop='giao', focus=True)],
          card=dict(type='banner', text='BÁO TIN NHANH HƠN NGỰA CHẠY', fs=36, y=566)), 'ket'),
    ("Bạn đoán xem, ở năm 1075, làm sao gửi tin qua ba trăm dặm chỉ trong một buổi?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong'), HO(x=740, pose='dung', prop='giao', expr='thuong', flip=True)],
          card=dict(type='choice', a='CỜ VÀ KHÓI', b='CHIM BỒ CÂU', fs=40, y=580)), 'ket'),
]

PARA_STARTS = ('Qua ống nhòm, ông Hổ', 'Chúng tôi bám theo', 'Đêm thứ hai, đoàn', 'Về kinh, tôi so', 'Điều đầu tiên', 'Khó nhất là', 'Điều thứ hai', 'Một tháng sau', 'Ông nói chậm')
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
        end_next='TẬP 20: TIN ĐI NHANH HƠN NGỰA', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t19.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
