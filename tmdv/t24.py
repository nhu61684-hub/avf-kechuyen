#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 24: Lá cờ trắng ở Khâm châu (HƯỚNG MỚI 09/12).

Nối tập 23: sương tan, bờ Khâm châu không bóng quân, một lá cờ trắng trên bãi; Thái úy hỏi "đầu hàng hay bẫy?".
Luật: mở đầu 2 câu, bìa "TẬP 24" to, ~2:55. KHÔNG cảnh giao chiến, không máu me.

CÓ THẬT (≥ 2 nguồn):
- Giữa tháng 11/1075 Lý Thường Kiệt đem thủy quân từ châu Vĩnh An vượt biển đổ bộ đánh Khâm châu; Khâm, Liêm là căn cứ lương thảo của Tống.
  Nguồn: Đại Đoàn Kết "Tông Đản – danh tướng phạt Tống"; SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập".
- Quân Lý chiếm được Khâm châu, Liêm châu (1075).
  Nguồn: en.wikipedia "Timeline of the Lý dynasty"; en.wikipedia "Lý Nhân Tông"; Dân Việt 12/12/2023.
- Lý Thường Kiệt là tác giả "Phạt Tống lộ bố văn" (bài văn công bố lý do đánh Tống). Trong truyện chỉ nói Thái úy cho yết bảng nói rõ quân sang làm gì, KHÔNG trích nguyên văn.
  Nguồn: en.wikipedia "Lý Thường Kiệt"; zh.wikipedia "南國山河" (mục liên quan 伐宋露布文); doc.surf "Ly Thuong Kiet".
- KHOA HỌC: thủy triều do Mặt Trăng hút nước biển, ngày trăng tròn/không trăng triều cường lớn; nước lên xuống chừng hai lần mỗi ngày, mỗi ngày trễ khoảng 50 phút.
HƯ CẤU: lá cờ trắng, cách đọc bãi (chim đậu, dấu chân), cụ già Khâm châu, giếng bị bỏ xác súc vật (chỉ nói "bẩn", không hình), kho sắt dấu mũi tên chĩa xuống, mọi lời thoại.
"""
import json, sys

EP = 24
JOB = 'tmdv-t24'
TITLE = 'Lá cờ trắng ở Khâm châu'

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


CG = lambda **kw: dict(id='tu', name='CỤ GIÀ KHÂM CHÂU', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, tôi phải đoán xem một lá cờ trắng trên bãi biển là lời đầu hàng, hay một cái bẫy.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)],
          card=dict(type='banner', text='ĐẦU HÀNG HAY CÁI BẪY?', fs=40, y=566)), 'cang'),
    ("Tập trước, nhờ cây kim nổi trong bát nước và nồi chưng cất nước biển, cả đoàn thuyền lương đã ra khỏi sương mù, đến trước bờ Khâm châu.",
     dict(bg='lang_song', label='TẬP TRƯỚC', baskets=[THUYEN(360, 200, ''), THUYEN(760, 170, '')], cast=[]), 'lang'),
    ("Tôi giương ống nhòm lên.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.15, 540, 1000]]), 'cang'),
    ("Một bãi cát dài, một rặng phi lao, và lá cờ trắng cắm lệch, như ai vội vàng cắm rồi bỏ chạy.",
     dict(bg='lang_song', label='BỜ BIỂN KHÂM CHÂU', cast=[], cam=[[1.0, 540, 960], [1.12, 540, 900]]), 'cang'),
    ("Đọc một bãi biển cũng giống như đọc một trang sổ, phải xem cái gì có, và cả cái gì không có.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'lang'),
    ("Thứ nhất, chim biển đang đậu kín bãi, ăn rất yên.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['1. CHIM ĐẬU YÊN TRÊN BÃI'], fs=40, y=580)), 'lang'),
    ("Nếu sau rặng phi lao có hàng trăm người nấp, chim đã bay hết từ lâu.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Thứ hai, dấu chân trên cát đều đi một chiều, từ biển chạy ngược vào làng, không có dấu nào quay ra.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['1. CHIM ĐẬU YÊN TRÊN BÃI', '2. DẤU CHÂN CHỈ ĐI VÀO'], fs=38, y=570)), 'lang'),
    ("Thứ ba, khói bếp trong làng không có, mà khói trên mặt thành thì rất nhiều.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['1. CHIM ĐẬU YÊN TRÊN BÃI', '2. DẤU CHÂN CHỈ ĐI VÀO', '3. LÀNG KHÔNG KHÓI BẾP'], fs=36, y=560)), 'lang'),
    ("Dân đã bỏ làng chạy vào thành, còn bãi biển thì bỏ trống, không ai canh.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Lá cờ trắng không phải bẫy, cũng không phải đầu hàng, đó là của một người dân sợ hãi cắm xuống để xin đừng đốt làng mình.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)], cam=[[1.1, 540, 1000]]), 'buon'),
    # --- thủy triều
    ("Nhưng muốn thuyền lớn vào được sát bờ, còn phải chờ nước.",
     dict(bg='lang_song', baskets=[THUYEN(540, 220, '')], cast=[]), 'cang'),
    ("Lão hoa tiêu nói nước sẽ lên vào lúc xế chiều, ông tính theo kinh nghiệm.",
     dict(bg='lang_song', cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Tôi nhìn lên trời, đêm qua trăng gần tròn.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'lang'),
    ("Nước biển lên xuống là vì Mặt Trăng kéo nước về phía nó, ngày trăng tròn kéo mạnh nhất, nước lên cao nhất.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='thuong', focus=True)],
          card=dict(type='paper', lines=['MẶT TRĂNG KÉO NƯỚC BIỂN', 'TRĂNG TRÒN → TRIỀU CƯỜNG'], fs=36, y=570)), 'lang'),
    ("Mỗi ngày, con nước lại đến muộn hơn hôm trước chừng nửa canh giờ, vì trăng mọc muộn dần.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', lines=['MỖI NGÀY TRỄ ~ 50 PHÚT'], fs=40, y=580)), 'lang'),
    ("Tôi với lão hoa tiêu ngồi tính, mỗi người một cách, rồi cùng ra một con số.",
     dict(bg='lang_song', cast=[K(x=330, pose='ngoi_giay', expr='gian'), dict(id='quan', name='HOA TIÊU GIÀ', x=760, pose='ngoi', expr='gian', flip=True)]), 'lang'),
    ("Đỉnh triều chiều nay sẽ cao hơn mọi ngày, thuyền lớn vào được sát bãi, nhưng chỉ trong một canh giờ.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='CHỈ CÓ 1 CANH GIỜ', fs=42, y=566)), 'cang'),
    ("Nếu là bạn, bạn cho đổ bộ ngay bây giờ bằng thuyền nhỏ, hay chờ con nước chiều cho cả đoàn thuyền lớn cùng vào?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='gian'), LTK(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='ĐỔ BỘ NGAY', b='CHỜ NƯỚC LÊN', fs=40, y=580)), 'cang'),
    ("Thái úy chọn chờ.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Ông bảo, một đội quân lên bờ lẻ tẻ là một đội quân tự chia mình ra cho kẻ khác đánh.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Ông dùng lúc chờ nước để chia đội, giao mỗi thuyền một khúc bãi, đánh dấu bằng cờ màu trên tấm bản đồ có tỉ lệ của tôi.",
     dict(bg='lang_song', cast=[LTK(x=330, pose='chi', expr='gian', talk=True), K(x=720, pose='cam', prop='so', expr='thuong', flip=True)],
          card=dict(type='paper', lines=['MỖI THUYỀN 1 KHÚC BÃI', 'CỜ MÀU TRÊN BẢN ĐỒ'], fs=38, y=570)), 'lang'),
    ("Đúng như tính toán, chiều hôm ấy nước dâng đầy bãi, thuyền nối thuyền áp sát bờ.",
     dict(bg='lang_song', label='XẾ CHIỀU', baskets=[THUYEN(300, 200, ''), THUYEN(560, 220, ''), THUYEN(820, 170, '')], cast=[]), 'ket'),
    ("Chẳng bao lâu sau, thành Khâm châu, nơi nhà Tống dồn lương thảo để đánh xuống phương nam, đã nằm trong tay quân Đại Việt.",
     dict(bg='kho', label='THÀNH KHÂM CHÂU', cast=[]), 'ket'),
    # --- trong thành
    ("Việc đầu tiên Thái úy làm, là cho yết bảng ở cổng thành, nói rõ quân Đại Việt sang đây để làm gì.",
     dict(bg='cung', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='YẾT BẢNG Ở CỔNG THÀNH', fs=40, y=566)), 'lang'),
    ("Việc thứ hai, là cấm lính đụng vào nhà dân, ai cướp một hạt gạo cũng bị phạt.",
     dict(bg='cung', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='KHÔNG ĐỤNG VÀO NHÀ DÂN', fs=40, y=566)), 'ket'),
    ("Một cụ già run run dẫn tôi ra giếng giữa phố, cả xóm mấy hôm nay uống vào là đau bụng.",
     dict(bg='lang_song', cast=[CG(x=330, pose='chi', expr='so', talk=True), K(x=720, pose='dung', expr='gian', flip=True)]), 'buon'),
    ("Có kẻ đã làm bẩn giếng trước khi bỏ chạy, để quân ta vào thành sẽ cùng đổ bệnh với dân.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Tôi lấy lại đúng những điều đã cứu xóm bến ở Thăng Long: lấp giếng bẩn, đun sôi nước, mỗi phố một nồi chung.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[K(x=330, pose='chi', expr='gian', talk=True), CG(x=760, pose='dung', expr='thuong', flip=True)],
          card=dict(type='paper', lines=['LẤP GIẾNG BẨN', 'ĐUN SÔI NƯỚC', 'MỖI PHỐ 1 NỒI CHUNG'], fs=36, y=560)), 'lang'),
    ("Thằng Cò không đi theo, nhưng cách nấu nước cháo muối của nó, lính quân y nhà ta đã thuộc lòng.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[dict(id='linh', x=330, s=.85, pose='cam', expr='thuong'), CG(x=760, pose='ngoi', expr='buon', flip=True)]), 'lang'),
    ("Người bệnh là dân Khâm châu, mà bát nước cháo muối thì do lính Đại Việt bưng.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[dict(id='linh', x=330, s=.85, pose='cam', expr='thuong'), CG(x=760, pose='ngoi', expr='cuoi', flip=True)]), 'lang'),
    ("Cụ già nhìn tôi rất lâu, rồi hỏi, quân các ông sang đánh, sao lại đi chữa bệnh cho chúng tôi?",
     dict(bg='lang_song', cast=[CG(x=540, pose='dung', expr='so', talk=True, focus=True)]), 'lang'),
    ("Tôi trả lời, chúng tôi sang để đốt kho lương của những kẻ định kéo quân sang nhà chúng tôi, không phải để đốt nhà của cụ.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', talk=True, focus=True)], cam=[[1.1, 540, 1000]]), 'ket'),
    ("Thắng một tòa thành thì dễ, thắng được lòng người trong thành mới khó.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)],
          card=dict(type='banner', text='THẮNG THÀNH DỄ, THẮNG LÒNG NGƯỜI KHÓ', fs=32, y=566)), 'lang'),
    ("Tối ấy, cụ già bưng sang cho lính gác một rổ khoai luộc, không ai bảo cụ làm thế.",
     dict(bg='lang_song', night=True, cast=[CG(x=330, pose='cam', expr='cuoi'), dict(id='linh', x=740, s=.85, pose='dung', expr='cuoi', flip=True)]), 'ket'),
    # --- móc
    ("Chiều hôm ấy, Thái úy sai tôi kiểm kho lương lớn nhất trong thành.",
     dict(bg='kho', label='KHO LƯƠNG KHÂM CHÂU', cast=[LTK(x=330, pose='chi', expr='gian', talk=True), K(x=720, pose='dung', expr='gian', flip=True)]), 'cang'),
    ("Gạo chất cao tới nóc, đủ nuôi một đạo quân đi đánh xa mấy tháng.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='so', focus=True)], baskets=[GAO(300), GAO(540), GAO(780)]), 'cang'),
    ("Nhưng ở góc kho, dưới lớp chiếu, là mấy chục thỏi sắt xếp ngay ngắn.",
     dict(bg='kho', cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.15, 540, 1050]]), 'cang'),
    ("Thứ sắt để rèn binh khí, mà nhà Tống vẫn thiếu.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Tôi lật một thỏi lên, ở đầu thỏi có khắc một dấu nhỏ.",
     dict(bg='kho', cast=[K(x=540, pose='cam', expr='so', focus=True)], cam=[[1.2, 540, 1050]]), 'cang'),
    ("Một mũi tên chĩa xuống.",
     dict(bg='kho', cast=[K(x=540, pose='cam', expr='so', focus=True)],
          card=dict(type='banner', text='DẤU ↓ MŨI TÊN CHĨA XUỐNG', fs=38, y=566)), 'cang'),
    ("Đó là dấu lò rèn của Phạm Văn Thiết, người thợ đã đúc ống nhòm và quả cân bằng đồng cho tôi ở bên sông Tô.",
     dict(bg='lang_song', label='LÒ RÈN SÔNG TÔ (NHỚ LẠI)', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='cam', expr='gian', focus=True)]), 'buon'),
    ("Sắt Đại Việt, mang dấu lò của người tôi tin, lại nằm trong kho của giặc.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Bạn nghĩ sao, ông Thiết bán sắt cho giặc thật, hay có kẻ đã mượn dấu lò của ông?",
     dict(bg='kho', cast=[K(x=330, pose='cam', expr='gian'), TT(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='THIẾT BÁN THẬT', b='KẺ KHÁC MƯỢN DẤU', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Tôi giương ống nhòm', 'Nhưng muốn thuyền lớn', 'Thái úy chọn chờ', 'Việc đầu tiên Thái úy', 'Chiều hôm ấy, Thái úy')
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
        end_next='TẬP 25: DẤU LÒ CỦA THỢ RÈN', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t24.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
