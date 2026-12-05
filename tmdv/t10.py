#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 10: Lê Văn Thịnh (dàn ý chương 12).

Nối tập 9: canh ba, một người áo nho sinh cầm bài thi viết bằng mẩu than của Khải, hỏi ai viết.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước.

CÓ THẬT (mỗi ý ≥ 2 nguồn):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên (Minh kinh bác học / Nho học tam trường), Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; Báo Pháp Luật "Cửa sổ tri thức: Thái sư hóa hổ"; ĐH KHXH&NV TP.HCM (hcmussh.edu.vn/static/document/12938.pdf); VTC News 21/11/2024.
- Quê làng Đông Cứu, huyện Gia Định, nay thuộc Gia Bình, Bắc Ninh.
  Nguồn: en.wikipedia "Lê Văn Thịnh"; hcmussh 12938.pdf; VTC News 21/11/2024; Báo Pháp Luật.
- Đỗ xong được vào hầu vua học / dạy vua. Nguồn: Đại Việt sử ký toàn thư (Bản kỷ q.3, năm Ất Mão 1075) qua en.wikipedia; VTC News ("trở thành thầy dạy của vua Lý Nhân Tông").
- Vua Lý Nhân Tông sinh 1066 (năm 1075 mới 9 tuổi). Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn (sinh tháng Giêng Bính Ngọ 1066).
HƯ CẤU: Khải, ông đồ, quan coi ngục, lính ngục, cuộc tranh luận trong ngục, số 300/270 đấu (đã có ở tập 9).
Không nói chuyện vụ án 1096 (luật hồ sơ nhân vật).
"""
import json, os, sys

EP = 10
JOB = 'tmdv-t10'
TITLE = 'Lê Văn Thịnh'

K = lambda **kw: dict(id='khai', name='KHẢI', **kw)
TH = lambda **kw: dict(id='thinh', **kw)
Q = lambda **kw: dict(id='quan', name='QUAN COI NGỤC', **kw)
OD = lambda **kw: dict(id='ongdo', name='ÔNG ĐỒ', **kw)
TU = lambda x, **kw: dict(id='tu', x=x, s=.62, pose='ngoi', **kw)

# (câu, cảnh, nhạc)
S = [
    # --- HOOK xuyên không
    ("Tôi là kỹ sư năm 2026, trượt chân xuống sông Cầu giữa cơn giông.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.12, 420, 1060]]), 'mo'),
    ("Mở mắt ra, tôi đã ở năm 1075, thời vua Lý Nhân Tông.",
     dict(bg='lang_song', cast=[K(x=420, pose='ngoi', expr='ngac', talk=True)], cam=[[1.08, 470, 1060], [1.0, 540, 960]]), 'mo'),
    # --- tóm tập trước
    ("Tập trước, tôi làm bài thi của triều đình ngay trong ngục, bằng một mẩu than.",
     dict(bg='nguc', label='TẬP TRƯỚC', cast=[K(x=520, pose='ngoi_than', expr='thuong', talk=True)],
          card=dict(type='banner', text='MỘT ĐỀ THI · MỘT MẨU THAN', fs=32, y=566, delay=1.2)), 'lang'),
    ("Đêm ấy, một người áo nho sinh cầm bài của tôi, đứng ngoài song ngục.",
     dict(bg='nguc_dem', fg_bars=[600, 1080], lantern=(840, 1000),
          cast=[K(x=300, pose='ngoi', expr='ngac'), TH(x=820, pose='giay', name='TÂN KHOA', expr='thuong')]), 'cang'),
    # --- CANH BA
    ("Ông giơ tờ giấy lên, hỏi kẻ nào đã viết bài này.",
     dict(bg='nguc_dem', label='CANH BA', lantern=(760, 980), fg_bars=[470, 1080],
          cast=[K(x=230, pose='ngoi', expr='ngac'), TH(x=660, pose='giay', name='TÂN KHOA', expr='gian', talk=True, focus=True), Q(x=920, pose='cam', prop='den', s=.92)]), 'cang'),
    ("Cả buồng giam im phăng phắc.",
     dict(bg='nguc_dem', cast=[TU(170, flip=True), TU(330), K(x=560, pose='ngoi', expr='so'), TU(860, flip=True)],
          cam=[[1.0, 540, 960], [1.14, 560, 1080]]), 'cang'),
    ("Tôi đứng dậy, giơ bàn tay còn đen nhọ than.",
     dict(bg='nguc_dem', lantern=(820, 1000), fg_bars=[640, 1080], cast=[K(x=400, pose='gio', expr='thuong', ink=True, focus=True), TH(x=840, pose='giay', name='TÂN KHOA', expr='ngac', flip=True)]), 'cang'),
    # --- danh tính
    ("Quan coi ngục khúm núm, gọi người ấy là quan tân khoa Lê Văn Thịnh.",
     dict(bg='nguc_dem', label='LÊ VĂN THỊNH · ĐỖ ĐẦU 1075', lantern=(820, 960),
          cast=[TH(x=380, pose='dung', name='LÊ VĂN THỊNH', expr='thuong', focus=True), Q(x=760, pose='cui', expr='so', talk=True, flip=True)]), 'lang'),
    ("Người đỗ đầu khoa thi Nho học đầu tiên của nhà Lý.",
     dict(bg='truong_thi', cast=[TH(x=330, pose='dung', name='LÊ VĂN THỊNH', expr='cuoi', focus=True),
                                  dict(id='tu', x=560, s=.6), dict(id='linh', x=640, s=.6), dict(id='tu', x=180, s=.6, flip=True)],
          card=dict(type='banner', text='KHOA THI NHO HỌC ĐẦU TIÊN · 1075', fs=30, y=566)), 'lang'),
    ("Sách sử ghi ông quê làng Đông Cứu, nay thuộc tỉnh Bắc Ninh.",
     dict(bg='lang_song', cast=[],
          card=dict(type='map', title='QUÊ LÊ VĂN THỊNH', y=600,
                    pts=[[330, 300, 'THĂNG LONG', (200, 60, 40)], [720, 250, 'ĐÔNG CỨU', (214, 170, 60)]]),
          cam=[[1.0, 540, 960]]), 'lang'),
    ("Thi đỗ xong, ông được vào cung hầu vua học.",
     dict(bg='cung', cast=[TH(x=300, pose='chi', name='LÊ VĂN THỊNH', expr='thuong', talk=True, focus=True),
                           dict(id='vua', x=720, s=.7, pose='dung', name='VUA LÝ NHÂN TÔNG', expr='cuoi', flip=True)]), 'lang'),
    ("Mà vua năm ấy mới chín tuổi.",
     dict(bg='cung', cast=[TH(x=300, pose='dung', name='LÊ VĂN THỊNH', expr='cuoi'),
                           dict(id='vua', x=720, s=.7, pose='gio', name='VUA LÝ NHÂN TÔNG', expr='cuoi', flip=True, focus=True)],
          card=dict(type='banner', text='VUA LÝ NHÂN TÔNG · SINH 1066', fs=30, y=566)), 'lang'),
    # --- vào ngục
    ("Một người như thế, sao lại vào ngục lúc nửa đêm?",
     dict(bg='nguc_dem', label='BUỒNG GIAM', lantern=(540, 960),
          cast=[K(x=300, pose='ngoi', expr='ngac'), TH(x=700, pose='dung', name='LÊ VĂN THỊNH', expr='thuong', flip=True)]), 'cang'),
    ("Ông sai mở cửa, rồi ngồi xếp bằng trên chiếu rơm, ngay trước mặt tôi.",
     dict(bg='nguc_dem', lantern=(540, 980), mat=True,
          cast=[K(x=330, pose='ngoi', expr='thuong'), TH(x=730, pose='ngoi', name='LÊ VĂN THỊNH', expr='thuong', flip=True, focus=True)]), 'lang'),
    ("Ông hỏi câu đầu tiên: đấu đồng ai đúc, tiền đâu mà đúc?",
     dict(bg='nguc_dem', lantern=(540, 980),
          cast=[K(x=330, pose='ngoi', expr='thuong'), TH(x=730, pose='ngoi_tay', name='LÊ VĂN THỊNH', expr='gian', flip=True, talk=True, focus=True)],
          card=dict(type='paper', title='CÂU HỎI 1', lines=['ĐẤU ĐỒNG: AI ĐÚC?', 'TIỀN ĐÂU MÀ ĐÚC?'], fs=40, y=580, delay=0.8)), 'lang'),
    ("Tôi nói, mỗi châu chỉ cần một cái, đúc một lần, đong cả trăm năm.",
     dict(bg='kho', baskets=[[330, 190, 'ĐẤU MẪU BẰNG ĐỒNG', 1], [690, 170, 'ĐẤU LÀNG', .8]],
          cast=[K(x=880, pose='chi', expr='thuong', talk=True, flip=True)],
          card=dict(type='banner', text='1 CHÂU · 1 ĐẤU MẪU · DÙNG TRĂM NĂM', fs=30, y=566)), 'lang'),
    ("Ông hỏi tiếp: sổ bốn cột, ai giữ sổ?",
     dict(bg='nguc_dem', lantern=(540, 980),
          cast=[K(x=330, pose='ngoi', expr='thuong'), TH(x=730, pose='ngoi_giay', name='LÊ VĂN THỊNH', expr='gian', flip=True, talk=True, focus=True)],
          card=dict(type='table', title='SỔ KHO BỐN CỘT', cols=['NGÀY', 'NHẬP', 'XUẤT', 'CÒN'], rows=[['Mùng 1', 40, 0, 40], ['Mùng 2', 0, 3, 37]], y=560)), 'lang'),
    ("Tôi đáp: làng giữ một bản, châu giữ một bản, cuối vụ đem ra đối chiếu.",
     dict(bg='nguc_dem', lantern=(540, 980),
          cast=[K(x=330, pose='ngoi_tay', expr='thuong', talk=True, focus=True), TH(x=730, pose='ngoi', name='LÊ VĂN THỊNH', expr='thuong', flip=True)],
          card=dict(type='paper', title='HAI BẢN SỔ', lines=['LÀNG GIỮ 1 BẢN', 'CHÂU GIỮ 1 BẢN', '!CUỐI VỤ: ĐỐI CHIẾU'], fs=38, y=570, stagger=0.7)), 'lang'),
    ("Ông bật cười: ngươi coi cả làng như kẻ trộm à?",
     dict(bg='nguc_dem', lantern=(540, 980),
          cast=[K(x=330, pose='ngoi', expr='ngac'), TH(x=730, pose='ngoi_tay', name='LÊ VĂN THỊNH', expr='cuoi', flip=True, talk=True, focus=True)]), 'cang'),
    # --- suốt đêm tranh luận
    ("Câu ấy làm tôi cứng họng.",
     dict(bg='nguc_dem', label='SUỐT ĐÊM', lantern=(540, 980), cast=[K(x=540, pose='ngoi', expr='buon', focus=True)],
          cam=[[1.12, 540, 1080]]), 'buon'),
    ("Tôi quen nghĩ bằng bảng tính, quên rằng người ta còn có danh dự.",
     dict(bg='nguc_dem', lantern=(540, 980), cast=[K(x=540, pose='ngoi', expr='buon', focus=True)],
          card=dict(type='paper', lines=['BẢNG TÍNH ≠ CON NGƯỜI'], fs=44, y=600)), 'buon'),
    ("Nếu là bạn, bạn tin cái đấu bằng đồng, hay tin lời hào trưởng?",
     dict(bg='lang_song', cast=[K(x=300, pose='dung', expr='thuong'), dict(id='haotruong', x=780, name='HÀO TRƯỞNG', expr='gian', flip=True)],
          baskets=[[540, 150, 'ĐẤU ĐỒNG', 1]],
          card=dict(type='choice', a='ĐẤU BẰNG ĐỒNG', b='LỜI HÀO TRƯỞNG', fs=36, y=580)), 'lang'),
    ("Ông Thịnh nói, thuế nặng hay nhẹ là việc của triều đình.",
     dict(bg='nguc_dem', lantern=(540, 980),
          cast=[K(x=330, pose='ngoi', expr='thuong'), TH(x=730, pose='ngoi_tay', name='LÊ VĂN THỊNH', expr='thuong', flip=True, talk=True, focus=True)]), 'lang'),
    ("Tôi cãi, nặng nhẹ chưa đáng sợ bằng đong sai.",
     dict(bg='nguc_dem', lantern=(540, 980),
          cast=[K(x=330, pose='ngoi_tay', expr='gian', talk=True, focus=True), TH(x=730, pose='ngoi', name='LÊ VĂN THỊNH', expr='ngac', flip=True)]), 'cang'),
    ("Làng tôi, sổ ghi 300 đấu, kho thật chỉ có 270.",
     dict(bg='nguc_dem', cast=[K(x=540, pose='ngoi_tay', expr='thuong', talk=True)],
          card=dict(type='table', cols=['LÀNG TÔI', 'SỔ', 'THẬT'], rows=[['Thóc nộp châu', '300 đấu', '270 đấu']], cw=[260, 200, 200], hl=0, y=600)), 'cang'),
    ("Ba mươi đấu ấy chẳng ai thấy, nhưng cả làng phải gánh.",
     dict(bg='lang_song', cast=[dict(id='tu', x=200, s=.8, pose='di', ganh=True), dict(id='tu', x=540, s=.8, pose='di', ganh=True), dict(id='tu', x=880, s=.8, pose='di', ganh=True)],
          card=dict(type='paper', lines=['!HỤT 30 ĐẤU', 'CẢ LÀNG GÁNH'], fs=46, y=580)), 'buon'),
    # --- ông đồ
    ("Đúng lúc ấy, ông đồ trong góc buồng ngồi dậy.",
     dict(bg='nguc_dem', label='GÓC BUỒNG', cast=[TU(160, flip=True), OD(x=520, pose='ngoi', expr='thuong', focus=True), TU(860, flip=True)]), 'lang'),
    ("Ông nói khẽ, ba mươi đấu ấy, có phần nhà tôi.",
     dict(bg='nguc_dem', cast=[OD(x=540, pose='ngoi_tay', expr='buon', talk=True, focus=True)], cam=[[1.08, 540, 1040], [1.18, 540, 1080]]), 'buon'),
    ("Ông bị giam vì nợ thuế, nợ đúng phần thóc mà cái đấu hụt ăn mất.",
     dict(bg='nguc_dem', cast=[OD(x=300, pose='ngoi', expr='buon')], baskets=[[700, 170, 'ĐẤU HỤT', .5]],
          card=dict(type='paper', lines=['NỢ THUẾ', '!= PHẦN ĐẤU HỤT'], fs=44, y=590)), 'buon'),
    ("Ông Thịnh quay sang nhìn ông đồ rất lâu.",
     dict(bg='nguc_dem', lantern=(540, 980),
          cast=[OD(x=330, pose='ngoi', expr='buon'), TH(x=730, pose='ngoi', name='LÊ VĂN THỊNH', expr='buon', flip=True, focus=True, look=-1)],
          cam=[[1.0, 540, 960], [1.14, 680, 1080]]), 'buon'),
    # --- gà gáy
    ("Gà gáy, ông Thịnh cuộn tờ giấy lại, đứng dậy.",
     dict(bg='nguc', label='GÀ GÁY', cast=[K(x=330, pose='ngoi', expr='thuong'), TH(x=730, pose='giay', name='LÊ VĂN THỊNH', expr='thuong', flip=True, focus=True)]), 'cang'),
    ("Ông bảo, nói hay thì ai cũng nói được.",
     dict(bg='nguc', cast=[TH(x=560, pose='chi', name='LÊ VĂN THỊNH', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Sáng mai, quan coi thuế sẽ tự đến thử ngươi.",
     dict(bg='nguc', cast=[K(x=300, pose='ngoi', expr='ngac'), TH(x=730, pose='chi', name='LÊ VĂN THỊNH', expr='gian', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='QUAN THUẾ SẼ ĐẾN', fs=40, y=566)), 'cang'),
    ("Rồi ông dặn quan coi ngục đem sổ nợ của ông đồ ra soát lại.",
     dict(bg='nguc', cast=[TH(x=330, pose='chi', name='LÊ VĂN THỊNH', expr='thuong', talk=True), Q(x=720, pose='cui', prop='so', expr='so', flip=True)]), 'lang'),
    ("Quan coi ngục tiễn ông ra.",
     dict(bg='nguc', cast=[TH(x=420, pose='di', name='LÊ VĂN THỊNH', expr='thuong', flip=True), Q(x=760, pose='cui', expr='so', flip=True)]), 'ket'),
    ("Lúc quay lại, hắn không còn gọi tôi là gian tế.",
     dict(bg='nguc', fg_bars=[640, 1080], cast=[K(x=320, pose='ngoi', expr='cuoi', focus=True), Q(x=840, pose='dung', expr='thuong', flip=True)]), 'ket'),
    # --- kết
    ("Kỹ sư năm 2026 như tôi, mở cánh cửa đầu tiên bằng một mẩu than.",
     dict(bg='nguc_sang', cast=[K(x=540, pose='ngoi_than', expr='cuoi', focus=True)], cam=[[1.0, 540, 960], [1.15, 560, 1060]]), 'ket'),
    ("Giờ đến lượt bạn chọn giúp tôi.",
     dict(bg='nguc_sang', cast=[K(x=540, pose='chi', expr='cuoi', talk=True, focus=True)]), 'ket'),
    ("Xin ông Thịnh tự do cho tôi, hay xoá nợ cho ông đồ?",
     dict(bg='nguc_sang', cast=[K(x=330, pose='ngoi', expr='thuong'), OD(x=730, pose='ngoi', expr='thuong', flip=True)],
          card=dict(type='choice', a='TỰ DO CHO KHẢI', b='XOÁ NỢ ÔNG ĐỒ', fs=34, y=580)), 'ket'),
]

# đoạn đọc (mỗi đoạn xuống dòng = nghỉ dài hơn)
PARA_STARTS = ('Tập trước', 'Ông giơ tờ giấy', 'Quan coi ngục khúm', 'Một người như thế', 'Câu ấy làm', 'Đúng lúc ấy', 'Gà gáy', 'Kỹ sư năm 2026')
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
        end_next='TẬP 11: THỬ THÁCH CỦA QUAN THUẾ', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t10.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
