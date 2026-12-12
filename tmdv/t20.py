#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 20: Tin đi nhanh hơn ngựa (HƯỚNG MỚI 09/12: kiến thức hiện đại giúp triều đình trị nước, đánh giặc; chủ cho phép chi tiết phi lý miễn không bôi xấu tiền nhân, không xuyên tạc lịch sử).

Nối tập 19: bản đồ tỉ lệ + lưới ô; bản đồ của đoàn "buôn" đã đánh dấu kho lương; cần báo tin từ biên về kinh nhanh hơn ngựa.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 20" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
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
HƯ CẤU: chuỗi đài tín hiệu (cờ, khói, gương đồng, lửa đêm), bảng mã theo lưới ô, sổ mã đổi theo ngày, bức tin đầu tiên; mọi lời thoại. Không có vũ khí.
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 20
JOB = 'tmdv-t20'
TITLE = 'Tin đi nhanh hơn ngựa'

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
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay phải gửi một bức tin đi ba trăm dặm chỉ trong một buổi.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Bản đồ của giặc đã đánh dấu sẵn kho lương của ta, và Thái úy cần biết tin từ biên giới trước khi quá muộn.",
     dict(bg='cung', label='TẬP TRƯỚC', mat=True, cast=[LTK(x=540, pose='cui', expr='gian', focus=True)],
          card=dict(type='paper', title='CHẤM ĐỎ', lines=['= KHO LƯƠNG CỦA TA'], fs=40, y=590)), 'cang'),
    # --- vấn đề
    ("Ngựa trạm khoẻ nhất, chạy thay ngựa liên tục, cũng mất bốn năm ngày từ biên về kinh.",
     dict(bg='lang_song', cast=[dict(id='linh', x=540, s=.9, pose='di', prop='giao', expr='gian', focus=True)],
          card=dict(type='paper', lines=['NGỰA TRẠM', 'BIÊN → KINH: 4–5 NGÀY'], fs=40, y=580)), 'cang'),
    ("Tin đến nơi thì giặc đã đi được nửa đường.",
     dict(bg='cung', cast=[LTK(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Tôi hỏi Thái úy: ánh sáng chạy nhanh hơn ngựa bao nhiêu lần?",
     dict(bg='cung', cast=[K(x=330, pose='chi', expr='gian', talk=True, focus=True), LTK(x=740, pose='dung', expr='ngac', flip=True)]), 'cang'),
    ("Ông không trả lời, chỉ nhìn tôi như nhìn một kẻ nói mê.",
     dict(bg='cung', cast=[LTK(x=540, pose='dung', expr='ngac', focus=True)], cam=[[1.16, 540, 1040]]), 'lang'),
    # --- ý tưởng
    ("Tôi trải bản đồ ra, chấm một hàng điểm trên các đỉnh núi, từ biên giới về kinh thành.",
     dict(bg='cung', mat=True, cast=[K(x=540, pose='cui', expr='gian', focus=True)],
          card=dict(type='paper', title='CHUỖI ĐÀI TÍN HIỆU', lines=['BIÊN · · · · · · · · KINH', 'MỖI ĐÀI CÁCH ~10 DẶM'], fs=34, y=580)), 'cang'),
    ("Mỗi đỉnh dựng một đài canh, đài nọ nhìn thấy đài kia qua ống nhòm.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.6, pose='cam'), dict(id='linh', x=760, s=.6, pose='cam', flip=True)],
          card=dict(type='banner', text='ĐÀI NỌ THẤY ĐÀI KIA', fs=40, y=566)), 'lang'),
    ("Ban ngày dùng cờ và khói, trời nắng thì dùng gương đồng loé sáng, ban đêm dùng lửa.",
     dict(bg='lang_song', fire=[[820, 1000, .4]], cast=[dict(id='linh', x=360, s=.85, pose='chi', prop='giao')],
          card=dict(type='paper', lines=['NGÀY: CỜ · KHÓI', 'NẮNG: GƯƠNG ĐỒNG', 'ĐÊM: LỬA'], fs=38, y=570, stagger=0.5)), 'lang'),
    ("Một đài nhìn thấy, chép lại, rồi phát tiếp cho đài sau, chỉ mất vài khắc.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.8, pose='cam'), dict(id='linh', x=760, s=.8, pose='chi', flip=True)]), 'lang'),
    ("Ba mươi đài nối nhau, tin từ biên về kinh chỉ trong một buổi.",
     dict(bg='cung', cast=[K(x=860, pose='chi', expr='cuoi', talk=True, flip=True)],
          card=dict(type='table', cols=['', 'NGỰA TRẠM', '30 ĐÀI TÍN HIỆU'], rows=[['Biên → Kinh', '4–5 ngày', '≈ 1 buổi']], cw=[200, 230, 300], hl=0, y=580)), 'ket'),
    ("Thái úy nói, khói lửa báo giặc thì người xưa đã có, nhưng khói chỉ báo được là có giặc thôi.",
     dict(bg='cung', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Ông muốn biết giặc ở đâu, bao nhiêu, đi về hướng nào.",
     dict(bg='cung', cast=[LTK(x=540, pose='dung', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['Ở ĐÂU?', 'BAO NHIÊU?', 'HƯỚNG NÀO?'], fs=42, y=570, stagger=0.5)), 'cang'),
    # --- mã
    ("Đó chính là chỗ cái lưới ô vuông trên bản đồ phát huy tác dụng.",
     dict(bg='cung', mat=True, cast=[K(x=540, pose='chi', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Tôi dựng hai cây cột, mỗi cây treo được năm lá cờ.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='thuong', talk=True, s=.85)],
          card=dict(type='paper', lines=['CỘT TRÁI: 1–5 CỜ', 'CỘT PHẢI: 1–5 CỜ'], fs=40, y=580)), 'lang'),
    ("Cột trái kéo mấy lá là hàng thứ mấy, cột phải kéo mấy lá là cột thứ mấy.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.85, pose='chi'), dict(id='linh', x=760, s=.85, pose='chi', flip=True)],
          card=dict(type='table', cols=['CỘT TRÁI', 'CỘT PHẢI', 'Ô'], rows=[['2 cờ', '5 cờ', 'Ất Năm']], cw=[220, 220, 220], hl=0, y=580)), 'lang'),
    ("Chỉ hai cây cột, ta báo được hai mươi lăm ô trên bản đồ.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)],
          card=dict(type='banner', text='5 × 5 = 25 Ô', fs=46, y=566)), 'lang'),
    ("Thêm một lần kéo nữa cho số quân: một lá là trăm người, năm lá là nghìn người trở lên.",
     dict(bg='lang_song', cast=[dict(id='linh', x=540, s=.85, pose='chi', focus=True)],
          card=dict(type='table', cols=['CỜ', 'SỐ QUÂN'], rows=[['1', '~100'], ['3', '~500'], ['5', '1.000+']], cw=[180, 240], y=570)), 'lang'),
    ("Thứ ngôn ngữ này, người không có bảng mã thì nhìn cả đời cũng chỉ thấy cờ bay.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='KHÔNG CÓ BẢNG MÃ = CHỈ THẤY CỜ BAY', fs=32, y=566)), 'cang'),
    # --- bí mật mã
    ("Ngọc Anh hỏi một câu khiến tôi giật mình: giặc cũng có mắt, chúng đọc trộm thì sao?",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=330, pose='dung', expr='ngac'), NA(x=740, pose='chi', expr='gian', talk=True, flip=True, focus=True)]), 'cang'),
    ("Cô nói đúng, một bảng mã dùng mãi thì sớm muộn cũng lộ.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='so', focus=True)]), 'cang'),
    ("Tôi bảo cô chép một cuốn sổ mã, mỗi ngày đổi thứ tự hàng cột một lần.",
     dict(bg='kho', lantern=(540, 960), cast=[NA(x=540, pose='ngoi_giay', expr='thuong', focus=True)],
          card=dict(type='paper', title='SỔ MÃ', lines=['NGÀY 1: GIÁP–ẤT–BÍNH…', 'NGÀY 2: BÍNH–GIÁP–ẤT…'], fs=34, y=580)), 'lang'),
    ("Sổ chỉ có hai bản giống nhau, một bản ở đài đầu, một bản ở phủ Thái úy.",
     dict(bg='kho', lantern=(540, 960), cast=[NA(x=330, pose='cam', prop='so', expr='thuong'), K(x=740, pose='cam', prop='so', expr='thuong', flip=True)]), 'lang'),
    ("Kẻ địch có chép được cờ hôm nay, thì ngày mai cũng thành vô nghĩa.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='cuoi', focus=True)]), 'lang'),
    ("Nếu là bạn, bạn giao cuốn sổ mã cho ai giữ ở đài biên giới?",
     dict(bg='kho', cast=[K(x=540, pose='cam', prop='so', expr='thuong', s=.85)],
          card=dict(type='choice', a='MỘT VỊ QUAN', b='MỘT NGƯỜI LÍNH', fs=38, y=580)), 'cang'),
    ("Tôi chọn giao cho ông Hổ, người đã trả lương ba tháng cho một cái cân.",
     dict(bg='kho', cast=[K(x=330, pose='cam', prop='so', expr='thuong'), HO(x=740, pose='cam', prop='so', expr='ngac', flip=True)]), 'lang'),
    ("Người như thế không bán sổ cho ai.",
     dict(bg='kho', cast=[HO(x=540, pose='dung', prop='giao', expr='thuong', focus=True)], cam=[[1.14, 540, 1040]]), 'lang'),
    # --- dựng đài, thử
    ("Hai tháng, lính và dân phu dựng ba mươi đài trên các đỉnh đồi.",
     dict(bg='lang_song', label='HAI THÁNG SAU', cast=[PHU(260), PHU(540), dict(id='linh', x=820, s=.85, pose='cam', prop='giao', flip=True)]), 'lang'),
    ("Ông Thiết đúc cho mỗi đài một tấm gương đồng mài bóng.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='cam', expr='cuoi', focus=True)],
          card=dict(type='paper', lines=['30 GƯƠNG ĐỒNG', 'MÀI BÓNG'], fs=40, y=590)), 'lang'),
    ("Ngày thử đầu tiên, Thái úy đứng chờ ở đài cuối cùng, trên đỉnh vọng lâu.",
     dict(bg='cung', label='NGÀY THỬ', cast=[LTK(x=540, pose='dung', expr='thuong', focus=True)]), 'cang'),
    ("Ông Hổ ở tận đài biên giới, gửi đi một câu ông tự nghĩ ra, không ai được biết trước.",
     dict(bg='lang_song', cast=[HO(x=540, pose='chi', prop='giao', expr='gian', focus=True)]), 'cang'),
    ("Từng đài một loé sáng, tấm gương này nối tấm gương kia, như sợi chỉ bạc kéo qua núi.",
     dict(bg='lang_song', cast=[dict(id='linh', x=240, s=.5, pose='chi'), dict(id='linh', x=540, s=.5, pose='chi'), dict(id='linh', x=840, s=.5, pose='chi')],
          card=dict(type='banner', text='GƯƠNG NỐI GƯƠNG', fs=42, y=566)), 'ket'),
    ("Chưa hết một buổi chiều, người lính ở vọng lâu đọc to bức tin.",
     dict(bg='cung', cast=[dict(id='linh', x=360, s=.9, pose='cam', prop='so', expr='cuoi', talk=True), LTK(x=740, pose='dung', expr='ngac', flip=True)]), 'ket'),
    ("Lính biên cương vẫn còn cơm ăn, nhờ một cái cân đúng.",
     dict(bg='cung', cast=[], card=dict(type='paper', title='BỨC TIN ĐẦU TIÊN', lines=['LÍNH BIÊN CƯƠNG VẪN CÒN CƠM ĂN', 'NHỜ MỘT CÁI CÂN ĐÚNG'], fs=34, y=580)), 'ket'),
    ("Thái úy bật cười thành tiếng, cả vọng lâu cười theo.",
     dict(bg='cung', cast=[LTK(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1040]]), 'ket'),
    ("Một bức tin bốn năm ngày, giờ chỉ còn nửa buổi.",
     dict(bg='cung', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)],
          card=dict(type='banner', text='4–5 NGÀY → NỬA BUỔI', fs=44, y=566)), 'ket'),
    # --- móc: tin thật
    ("Nhưng chỉ ba hôm sau, ba mươi đài lại loé sáng, lần này không phải thử.",
     dict(bg='lang_song', label='BA HÔM SAU', night=True, fire=[[300, 1000, .4], [780, 1000, .4]], cast=[]), 'cang'),
    ("Người lính ở vọng lâu tra sổ mã, tay run lên.",
     dict(bg='cung', night=True, lantern=(540, 960), cast=[dict(id='linh', x=540, s=.9, pose='cam', prop='so', expr='so', focus=True)]), 'cang'),
    ("Ô Giáp Một, năm lá cờ: phía bên kia biên giới, quân Tống đang tụ về hàng nghìn người.",
     dict(bg='cung', night=True, lantern=(540, 960), cast=[],
          card=dict(type='paper', title='TIN BIÊN GIỚI', lines=['Ô GIÁP MỘT', '5 CỜ: 1.000+ QUÂN', 'BÊN KIA BIÊN GIỚI'], fs=36, y=570)), 'cang'),
    ("Thái úy đứng dậy, khoác áo, cho gọi các tướng ngay trong đêm.",
     dict(bg='cung', night=True, lantern=(540, 960), cast=[LTK(x=540, pose='di', expr='gian', focus=True)]), 'cang'),
    ("Tôi biết, đêm nay ông sẽ nói ra câu mà sử sách còn ghi lại đến tận bây giờ.",
     dict(bg='cung', night=True, lantern=(540, 960), cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1060]]), 'ket'),
    ("Bạn có đoán được, đó là câu nói nổi tiếng nào của Lý Thường Kiệt không?",
     dict(bg='cung', cast=[K(x=330, pose='dung', expr='thuong'), LTK(x=760, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='TIÊN PHÁT CHẾ NHÂN', b='NAM QUỐC SƠN HÀ', fs=34, y=580)), 'ket'),
]

PARA_STARTS = ('Bản đồ của giặc', 'Ngựa trạm khoẻ', 'Tôi trải bản đồ', 'Đó chính là chỗ', 'Ngọc Anh hỏi', 'Hai tháng, lính', 'Nhưng chỉ ba hôm')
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
        end_next='TẬP 21: TIÊN PHÁT CHẾ NHÂN', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t20.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
