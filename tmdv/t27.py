#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 27: Bốn mươi ngày trước thành Ung (HƯỚNG MỚI 09/12).

Nối tập 26: thư chữ ẩn của Túc báo viện binh phương bắc sẽ đến Ung châu; Thái úy nhổ trại lên phía bắc.
Luật: mở đầu 2 câu, bìa "TẬP 27" to, ~2:55. KHÔNG cảnh giao chiến, không máu me, không cảnh chết; vũ khí chỉ là hình.

CÓ THẬT (≥ 2 nguồn):
- Sau Khâm, Liêm, Lý Thường Kiệt kéo quân lên phía bắc, chặn viện binh Tống, hội với Tông Đản vây Ung châu; Tô Giám giữ thành, thành rất kiên cố.
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; Đại Đoàn Kết "Tông Đản – danh tướng phạt Tống"; en.wikipedia "Lý–Song War".
- Thành Ung bị vây hơn 40 ngày (Wikipedia: 42 ngày).
  Nguồn: Đại Đoàn Kết (dẫn Khâm định Việt sử thông giám cương mục); en.wikipedia "Lý–Song War".
- Cương mục chép quân Đại Việt xếp bao đất sát chân thành làm bậc để lên thành.
  Nguồn: Đại Đoàn Kết (dẫn Cương mục quyển 3); tài liệu scribd "Asia" (quân Lý leo vào được thành sau nhiều ngày vây).
  (Trong truyện chỉ dừng ở việc ĐẮP dốc bao đất, chưa kể lúc hạ thành.)
- KHOA HỌC: ròng rọc động giảm một nửa lực kéo; xe một bánh (cút kít) dồn sức nặng lên bánh xe nên một người đẩy được gấp mấy lần sức gánh; doanh trại lâu ngày phải đặt hố xí cuối dòng, nước uống đầu dòng.
HƯ CẤU: mọi lời thoại, chiếc xe cút kít đầu tiên, giàn ròng rọc của thợ trong quân, tin đoàn áp giải Túc bị chặn.
"""
import json, sys

EP = 27
JOB = 'tmdv-t27'
TITLE = 'Bốn mươi ngày trước thành Ung'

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
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, thứ đáng sợ nhất trước một tòa thành bị vây không phải là gươm giáo, mà là thời gian.",
     dict(bg='kho', label='THÀNH UNG CHÂU', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Tập trước, tôi bắt được Đỗ Minh Túc nhờ một con nước ròng, giải được bức thư viết bằng nước chanh, và biết viện binh phương bắc đang đến Ung châu.",
     dict(bg='lang_song', label='TẬP TRƯỚC', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)]), 'lang'),
    ("Đạo quân của Thái úy kéo lên phía bắc, một cánh tách ra chặn con đường viện binh sẽ đi qua.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='MỘT CÁNH CHẶN ĐƯỜNG VIỆN BINH', fs=36, y=566)), 'cang'),
    ("Những đài tín hiệu ông Hổ dựng ở biên giới giờ được dựng tiếp trên các đỉnh đồi quanh đây, để tin viện binh bay về trước cả vó ngựa.",
     dict(bg='lang_song', cast=[HO(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['ĐÀI TÍN HIỆU', 'TRÊN CÁC ĐỈNH ĐỒI'], fs=40, y=570)), 'lang'),
    ("Trước cổng thành Ung, Tông Đản đã vây từ lâu, mà tường thành vẫn sừng sững, cao và dày hơn bất kỳ thành nào tôi từng thấy.",
     dict(bg='kho', label='THÀNH UNG CHÂU', cast=[TD(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Tông Đản nói, thành này không đánh nhanh được, chỉ có thể đọ sức xem ai bền hơn.",
     dict(bg='kho', cast=[TD(x=330, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='gian', flip=True)]), 'cang'),
    # --- doanh trại
    ("Một đạo quân đóng một chỗ lâu ngày, kẻ thù đầu tiên không ở trên mặt thành, mà ở ngay trong trại.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Bệnh tả, bệnh lỵ, những thứ đã quật ngã bao đạo quân trong lịch sử trước cả khi chúng kịp đánh.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Tôi xin Tông Đản cho dời toàn bộ hố xí xuống cuối dòng suối, còn chỗ lấy nước uống thì ở đầu dòng, có lính canh.",
     dict(bg='lang_song', cast=[K(x=330, pose='chi', expr='gian', talk=True), TD(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='paper', lines=['ĐẦU DÒNG: NƯỚC UỐNG', 'CUỐI DÒNG: HỐ XÍ'], fs=40, y=570)), 'lang'),
    ("Mỗi đội mười người một nồi nước sôi, rửa tay bằng tro trước bữa ăn, người sốt nằm riêng một lều.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[dict(id='linh', x=330, s=.85, pose='cam', expr='thuong'), dict(id='linh', x=760, s=.85, pose='ngoi', expr='thuong', flip=True)]), 'lang'),
    ("Lính Nùng của Tông Đản ban đầu cười, bảo người miền núi uống nước suối cả đời có sao đâu.",
     dict(bg='lang_song', cast=[dict(id='linh', x=540, s=.9, pose='dung', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Mười ngày sau, trại bên kia suối không làm theo có mấy chục người nằm bẹp, trại bên này không ai.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='paper', lines=['TRẠI KHÔNG LÀM: VÀI CHỤC NGƯỜI ỐM', 'TRẠI LÀM THEO: 0'], fs=32, y=570)), 'ket'),
    ("Từ hôm ấy không ai phải nhắc nữa.",
     dict(bg='lang_song', cast=[TD(x=540, pose='dung', expr='cuoi', focus=True)]), 'ket'),
    # --- ròng rọc, xe cút kít
    ("Ngày thứ hai mươi, Tông Đản quyết định đắp một con dốc bằng bao đất sát chân thành, cách sử sách sau này còn chép lại.",
     dict(bg='kho', label='NGÀY THỨ 20', cast=[TD(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='ĐẮP DỐC BẰNG BAO ĐẤT', fs=40, y=566)), 'cang'),
    ("Muốn cao bằng mặt thành, cần hàng vạn bao, mà mỗi người lính chỉ vác được một bao mỗi lượt.",
     dict(bg='kho', cast=[PHU(380), PHU(700)]), 'cang'),
    ("Tôi vẽ cho thợ trong quân một thứ mà ở quê tôi ai cũng biết, chiếc xe một bánh.",
     dict(bg='kho', cast=[K(x=330, pose='ngoi_giay', expr='gian', talk=True), dict(id='tu', name='THỢ TRONG QUÂN', x=740, pose='dung', expr='gian', flip=True)]), 'lang'),
    ("Bánh xe đặt phía trước, hai càng phía sau, sức nặng dồn hết xuống bánh, người đẩy chỉ phải nhấc một phần nhỏ.",
     dict(bg='kho', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['BÁNH TRƯỚC – CÀNG SAU', 'SỨC NẶNG DỒN XUỐNG BÁNH', '1 NGƯỜI ĐẨY = 4 BAO'], fs=34, y=560)), 'lang'),
    ("Một người vác một bao, một người đẩy xe chở được bốn bao, trên con đường đất nện phẳng.",
     dict(bg='kho', cast=[dict(id='linh', x=540, s=.9, pose='di', expr='cuoi', focus=True)]), 'ket'),
    ("Lên đến chỗ dốc đứng, xe không đẩy nổi nữa.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Tôi bảo thợ dựng một giàn gỗ trên đỉnh dốc, treo ròng rọc, một cái cố định, một cái chạy theo bao đất.",
     dict(bg='kho', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['RÒNG RỌC CỐ ĐỊNH', '+ RÒNG RỌC ĐỘNG', '= KÉO NHẸ MỘT NỬA'], fs=36, y=560)), 'lang'),
    ("Sợi dây vòng qua ròng rọc động chia sức nặng làm đôi, hai người kéo bằng sức bốn người.",
     dict(bg='kho', cast=[dict(id='linh', x=330, s=.85, pose='cam', expr='gian'), dict(id='linh', x=760, s=.85, pose='cam', expr='gian', flip=True)]), 'lang'),
    ("Đó là thứ học sinh ở thời của tôi học trong một tiết vật lý, ở đây nó tiết kiệm được cả nghìn đôi vai.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='thuong', focus=True)], cam=[[1.1, 540, 1000]]), 'lang'),
    ("Trên mặt thành, quân giữ thành nhìn con dốc mỗi ngày một cao, mà không hiểu vì sao nó cao nhanh đến thế.",
     dict(bg='kho', label='DỐC BAO ĐẤT', cast=[]), 'cang'),
    # --- lương
    ("Nhưng bốn mươi ngày vây thành, người vây cũng phải ăn.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Gạo lấy được trong kho Khâm châu, Liêm châu được chở lên bằng thuyền nhỏ ngược sông, rồi bằng chính những chiếc xe một bánh ấy.",
     dict(bg='lang_song', baskets=[THUYEN(360, 180, ''), THUYEN(760, 160, '')], cast=[]), 'lang'),
    ("Kho lương nhà Tống dồn để đánh Đại Việt, giờ nuôi quân Đại Việt đứng trước cổng thành của họ.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)], baskets=[GAO(300), GAO(780)]), 'ket'),
    ("Đó chính là cái lý của bốn chữ tiên phát chế nhân, đánh vào nơi giặc dồn sức, thì sức ấy thành của mình.",
     dict(bg='kho', cast=[LTK(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='TIÊN PHÁT CHẾ NHÂN', fs=44, y=566)), 'ket'),
    # --- lựa chọn
    ("Ngày thứ ba mươi lăm, đài tín hiệu phía bắc kéo năm cờ, viện binh đã đến cách đây hai ngày đường.",
     dict(bg='lang_song', label='NGÀY THỨ 35', cast=[HO(x=540, pose='chi', expr='so', talk=True, focus=True)],
          card=dict(type='banner', text='5 CỜ – VIỆN BINH CÒN 2 NGÀY ĐƯỜNG', fs=32, y=566)), 'cang'),
    ("Các tướng chia làm hai phe.",
     dict(bg='kho', cast=[TD(x=330, pose='dung', expr='gian'), LTK(x=740, pose='dung', expr='gian', flip=True)]), 'cang'),
    ("Một phe muốn rút quân vây đi đánh viện binh, một phe muốn giữ nguyên vòng vây, chỉ cho cánh quân chặn đường giữ chặt lối đi.",
     dict(bg='kho', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Nếu là bạn, bạn bỏ vòng vây để đánh viện binh, hay giữ vòng vây và tin vào cánh quân chặn đường?",
     dict(bg='kho', cast=[K(x=330, pose='dung', expr='gian'), LTK(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='ĐÁNH VIỆN BINH', b='GIỮ VÒNG VÂY', fs=38, y=580)), 'cang'),
    ("Thái úy giữ vòng vây.",
     dict(bg='kho', cast=[LTK(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Ông nói, đã bốn mươi ngày, buông tay lúc này là bốn mươi ngày thành vô ích.",
     dict(bg='kho', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)], cam=[[1.1, 540, 1000]]), 'ket'),
    ("Hai ngày sau, đài tín hiệu báo về, viện binh đã bị chặn lại ở đèo, không qua được.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True)],
          card=dict(type='banner', text='VIỆN BINH BỊ CHẶN Ở ĐÈO', fs=40, y=566)), 'ket'),
    ("Con dốc bao đất giờ chỉ còn thấp hơn mặt thành một tầm tay.",
     dict(bg='kho', label='NGÀY THỨ 40', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    # --- móc
    ("Đúng đêm ấy, đài tín hiệu phía nam lại sáng lửa, lần này là tin từ kinh thành.",
     dict(bg='lang_song', night=True, fire=[[540, 900, .6]], cast=[HO(x=540, pose='chi', expr='so', focus=True)]), 'cang'),
    ("Ông Hổ đọc từng cột cờ, rồi đọc lại lần nữa, mặt tái đi.",
     dict(bg='lang_song', night=True, cast=[HO(x=540, pose='dung', expr='so', focus=True)], cam=[[1.15, 540, 1000]]), 'cang'),
    ("Đoàn áp giải Đỗ Minh Túc về kinh đã bị chặn giữa đường.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='so', focus=True)],
          card=dict(type='banner', text='ĐOÀN ÁP GIẢI TÚC BỊ CHẶN', fs=40, y=566)), 'cang'),
    ("Lính áp giải bị trói vào gốc cây, còn Túc và cái hòm chứng cứ đã biến mất.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Ai đã biết trước giờ đoàn áp giải đi qua, ngoài những người trong chính quân ta?",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Còn bạn, bạn nghĩ kẻ tiết lộ là người trong quân, hay là người trong triều?",
     dict(bg='lang_song', night=True, cast=[K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='NGƯỜI TRONG QUÂN', b='NGƯỜI TRONG TRIỀU', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Một đạo quân đóng', 'Ngày thứ hai mươi', 'Nhưng bốn mươi ngày', 'Ngày thứ ba mươi lăm', 'Đúng đêm ấy')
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
        end_next='TẬP 28: CÁI HÒM BIẾN MẤT', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t27.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
