#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 23: Cây kim chỉ hướng (HƯỚNG MỚI 09/12: kiến thức hiện đại giúp triều đình trị nước, đánh giặc).

Nối tập 22: ngày thứ ba trên biển, sương mù trùm đoàn thuyền; Khải chạm cây kim khâu Ngọc Anh gài trong túi thơm.
Luật: mở đầu 2 câu (tiền đề + tóm tập trước), bìa "TẬP 23" to, ~2:55.

CÓ THẬT (≥ 2 nguồn):
- Cuối 1075 Lý Thường Kiệt dẫn thủy quân đi đường biển từ châu Vĩnh An đánh Khâm, Liêm (kế Tiên phát chế nhân).
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; Đại Đoàn Kết "Tông Đản – danh tướng phạt Tống".
- Kim nam châm được Thẩm Quát mô tả lần đầu trong Mộng Khê bút đàm năm 1088 (13 năm sau 1075); sách Bình Châu khả đàm (1111–1119) ghi việc dùng kim chỉ nam đi biển khi trời tối.
  Nguồn: en.wikipedia "Shen Kuo"; en.wikipedia "Zhu Yu (author)"; en.wikipedia "History of the compass"; AAAS "Shen Kuo, the first Renaissance man?".
  (Trong truyện chỉ nói "mười mấy năm nữa, một học giả phương Bắc mới chép lại", không nêu tên.)
- KHOA HỌC (không phải sự kiện): kim sắt xát một chiều vào đá nam châm sẽ nhiễm từ; kim nổi trên mặt nước quay theo hướng bắc–nam. Chưng cất: nước biển đun sôi, hơi nước gặp nắp lạnh ngưng thành nước ngọt, muối ở lại.
HƯ CẤU: hòn đá nam châm của lão hoa tiêu, thùng nước bị đổ muối, nồi chưng nước, mọi lời thoại. Không cảnh giao chiến, không máu me.
"""
import json, sys

EP = 23
JOB = 'tmdv-t23'
TITLE = 'Cây kim chỉ hướng'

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


S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, giữa biển sương mù, thứ cứu cả đoàn thuyền lương lại là một cây kim khâu.",
     dict(bg='lang_song', night=True, rain=True, cast=[K(x=540, pose='dung', expr='so', focus=True)]), 'cang'),
    ("Tập trước, tôi bắt được kẻ khoan thuyền, đo được tốc độ thuyền bằng dây thắt nút, nhưng sang ngày thứ ba thì sương trắng trùm kín mặt biển.",
     dict(bg='lang_song', label='TẬP TRƯỚC', rain=True, night=True, baskets=[THUYEN(540, 220, '')], cast=[]), 'lang'),
    ("Giữa sương mù, ai cũng nói nhỏ, như sợ tiếng nói sẽ làm lạc đường.",
     dict(bg='lang_song', night=True, cast=[dict(id='linh', x=320, s=.85, pose='dung', expr='so'), dict(id='linh', x=760, s=.85, pose='dung', expr='so', flip=True)]), 'cang'),
    ("Lão hoa tiêu lấy trong ngực áo ra một hòn đá đen bóng, buộc dây đỏ.",
     dict(bg='lang_song', night=True, cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='cam', expr='buon', focus=True)],
          card=dict(type='banner', text='HÒN ĐÁ ĐEN BUỘC DÂY ĐỎ', fs=38, y=566)), 'lang'),
    ("Ông bảo đó là bùa hộ mệnh, đá này hút được cả lưỡi câu.",
     dict(bg='lang_song', night=True, cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=330, pose='chi', expr='thuong', talk=True), K(x=720, pose='dung', expr='so', flip=True)]), 'lang'),
    ("Tôi suýt reo lên, vì đó không phải bùa, đó là đá nam châm.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='cuoi', focus=True)],
          card=dict(type='banner', text='ĐÁ NAM CHÂM', fs=44, y=566)), 'cang'),
    # --- làm la bàn
    ("Tôi rút cây kim khâu Ngọc Anh gài trong túi thơm.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.15, 540, 1000]]), 'lang'),
    ("Xát đầu kim vào hòn đá, chỉ xát một chiều, ba mươi lần, không xát ngược lại.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['XÁT 1 CHIỀU', '× 30 LẦN', 'KIM NHIỄM TỪ'], fs=40, y=570)), 'lang'),
    ("Rồi tôi xin một bát nước, cắt một mẩu lá chuối nhỏ, đặt kim lên lá cho nổi trên mặt nước.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', lines=['BÁT NƯỚC', '+ MẨU LÁ', '+ CÂY KIM'], fs=40, y=570)), 'lang'),
    ("Cả khoang thuyền nín thở.",
     dict(bg='lang_song', night=True, cast=[dict(id='linh', x=300, s=.85, pose='dung', expr='so'), K(x=540, pose='ngoi_giay', expr='gian'), dict(id='quan', name='HOA TIÊU GIÀ', x=790, pose='dung', expr='so', flip=True)]), 'cang'),
    ("Mẩu lá xoay chậm chậm, rồi đứng yên.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='ngoi_giay', expr='cuoi', focus=True)], cam=[[1.18, 540, 1050]]), 'cang'),
    ("Tôi xoay bát đi, mẩu lá lại tự quay về đúng hướng cũ.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='ngoi_giay', expr='cuoi', focus=True)],
          card=dict(type='banner', text='XOAY BÁT, KIM VẪN VỀ HƯỚNG CŨ', fs=36, y=566)), 'ket'),
    ("Đầu kim đã xát vào đầu đá có buộc dây đỏ, luôn chỉ về phương nam.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['ĐẦU KIM ↓ PHƯƠNG NAM', 'ĐUÔI KIM ↑ PHƯƠNG BẮC'], fs=38, y=580)), 'ket'),
    ("Trái đất này giống như một hòn đá nam châm khổng lồ, và cây kim chỉ ngoan ngoãn quay theo nó.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='thuong', focus=True)],
          card=dict(type='banner', text='TRÁI ĐẤT = NAM CHÂM KHỔNG LỒ', fs=36, y=566)), 'lang'),
    ("Phải mười mấy năm nữa, một học giả phương Bắc mới chép lại cây kim chỉ nam vào sách.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    ("Đêm nay, trên chiếc thuyền gỗ này, nó đã có mặt sớm hơn một chút.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.1, 540, 1000]]), 'ket'),
    # --- lựa chọn
    ("Nhưng lão hoa tiêu lắc đầu.",
     dict(bg='lang_song', night=True, cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='dung', expr='buon', focus=True)]), 'cang'),
    ("Ba mươi năm đi biển, ông chỉ tin sao trời, tin màu nước, tin mùi gió.",
     dict(bg='lang_song', night=True, cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['SAO TRỜI', 'MÀU NƯỚC', 'MÙI GIÓ'], fs=40, y=570)), 'cang'),
    ("Mà đêm nay, không có sao, không thấy nước, gió thì đổi chiều liên tục.",
     dict(bg='lang_song', night=True, rain=True, cast=[K(x=540, pose='dung', expr='so', focus=True)]), 'cang'),
    ("Nếu là bạn, bạn tin cây kim nổi trong bát nước, hay tin ba mươi năm kinh nghiệm của lão hoa tiêu?",
     dict(bg='lang_song', night=True, cast=[K(x=330, pose='dung', expr='gian'), dict(id='quan', name='HOA TIÊU GIÀ', x=740, pose='dung', expr='buon', flip=True)],
          card=dict(type='choice', a='CÂY KIM', b='HOA TIÊU', fs=40, y=580)), 'cang'),
    ("Thái úy không chọn bên nào.",
     dict(bg='lang_song', night=True, cast=[LTK(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Ông bảo hoa tiêu giữ lái, còn tôi giữ bát nước, hai người phải cùng gật đầu thì thuyền mới được đổi hướng.",
     dict(bg='lang_song', night=True, cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='HAI NGƯỜI CÙNG GẬT MỚI ĐỔI HƯỚNG', fs=34, y=566)), 'ket'),
    ("Người cầm quân giỏi không bỏ cái cũ để chạy theo cái mới, mà bắt cái cũ và cái mới kiểm tra lẫn nhau.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='thuong', focus=True)], cam=[[1.1, 540, 1000]]), 'lang'),
    ("Thuyền chỉ huy treo đèn lồng ở đuôi, các thuyền sau cứ bám theo ánh đèn, gõ trống ba tiếng mỗi khắc để không lạc nhau.",
     dict(bg='lang_song', night=True, lantern=(540, 960), baskets=[THUYEN(360, 200, ''), THUYEN(760, 170, '')], cast=[]), 'lang'),
    # --- nước ngọt
    ("Đến trưa hôm sau thì có chuyện thứ hai.",
     dict(bg='lang_song', label='TRƯA HÔM SAU', rain=True, cast=[K(x=540, pose='dung', expr='so', focus=True)]), 'cang'),
    ("Lính múc nước uống, nhổ phì ra, nước trong thùng mặn chát.",
     dict(bg='lang_song', rain=True, cast=[dict(id='linh', x=420, s=.85, pose='cui', expr='so'), dict(id='linh', x=720, s=.85, pose='dung', expr='so', flip=True)]), 'cang'),
    ("Ba thùng nước ngọt đã bị ai đó đổ muối vào từ trước khi ra khơi.",
     dict(bg='lang_song', rain=True, cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='3 THÙNG NƯỚC BỊ ĐỔ MUỐI', fs=40, y=566)), 'cang'),
    ("Đáy một thùng còn vướng một hạt gỗ nhỏ, giống hệt hạt trên chuỗi hạt tôi nhặt được dưới mũi thuyền.",
     dict(bg='lang_song', rain=True, cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.18, 540, 1050]]), 'buon'),
    ("Kẻ đứng sau không chỉ muốn đánh chìm lương, mà muốn cả đoàn quân khát giữa biển.",
     dict(bg='lang_song', rain=True, cast=[K(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Xung quanh là cả một biển nước, mà không uống được một ngụm.",
     dict(bg='lang_song', rain=True, baskets=[THUYEN(540, 220, '')], cast=[]), 'cang'),
    ("Tôi xin hai cái nồi đồng lớn, một cái chảo, và mấy khúc tre chẻ đôi.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[K(x=330, pose='dung', expr='gian', talk=True), HO(x=760, pose='dung', expr='thuong', flip=True)]), 'lang'),
    ("Nước biển đổ vào nồi, đun sôi, hơi nước bốc lên gặp đáy chảo lạnh úp phía trên thì đọng lại thành giọt.",
     dict(bg='lang_song', fire=[[540, 1000, .55]], cast=[K(x=330, pose='ngoi', expr='gian')],
          card=dict(type='paper', lines=['NƯỚC BIỂN SÔI → HƠI', 'HƠI GẶP CHẢO LẠNH → GIỌT', 'MUỐI Ở LẠI ĐÁY NỒI'], fs=34, y=570)), 'lang'),
    ("Giọt nước chảy theo máng tre xuống bát, còn muối thì nằm lại dưới đáy nồi.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[K(x=330, pose='ngoi', expr='cuoi'), HO(x=780, pose='dung', expr='so', flip=True)]), 'lang'),
    ("Ông Hổ nếm thử một ngụm, rồi trợn mắt nhìn tôi, nước ngọt.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True)],
          card=dict(type='banner', text='NƯỚC NGỌT TỪ NƯỚC BIỂN', fs=40, y=566)), 'ket'),
    ("Người ta gọi đó là chưng cất, một nồi nước mặn cho ra một bát nước ngọt.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[K(x=540, pose='dung', expr='thuong', focus=True)],
          card=dict(type='banner', text='CHƯNG CẤT', fs=46, y=566)), 'lang'),
    ("Chậm và tốn củi, nhưng đủ cho người ốm và người chèo, những người không được phép khát.",
     dict(bg='lang_song', fire=[[540, 1000, .5]], cast=[dict(id='linh', x=360, s=.85, pose='ngoi', expr='buon'), K(x=720, pose='cam', expr='thuong', flip=True)]), 'lang'),
    ("Thái úy cho cả đoàn uống theo khẩu phần, mỗi người mấy ngụm một canh giờ, quan cũng như lính.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='QUAN CŨNG NHƯ LÍNH', fs=40, y=566)), 'ket'),
    ("Chính ông uống phần của mình sau cùng.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='dung', expr='thuong', focus=True)], cam=[[1.1, 540, 1000]]), 'ket'),
    ("Tôi hiểu vì sao lính theo ông, không phải vì sợ, mà vì ông khát cùng họ.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    # --- móc
    ("Sáng ngày thứ năm, sương tan.",
     dict(bg='lang_song', label='NGÀY THỨ NĂM', baskets=[THUYEN(360, 200, ''), THUYEN(760, 170, '')], cast=[]), 'mo'),
    ("Đường chấm than trên bản đồ, hướng kim trong bát nước, và lời lão hoa tiêu, cả ba cùng chỉ về một chỗ.",
     dict(bg='lang_song', cast=[K(x=330, pose='ngoi_giay', expr='cuoi'), dict(id='quan', name='HOA TIÊU GIÀ', x=760, pose='chi', expr='cuoi', flip=True)],
          card=dict(type='paper', lines=['BẢN ĐỒ', '+ CÂY KIM', '+ HOA TIÊU', '= CÙNG MỘT HƯỚNG'], fs=36, y=560)), 'ket'),
    ("Lão hoa tiêu cười, đưa luôn hòn đá dây đỏ cho tôi giữ.",
     dict(bg='lang_song', cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=330, pose='cam', expr='cuoi'), K(x=720, pose='dung', expr='cuoi', flip=True)]), 'ket'),
    ("Phía trước, một dải bờ xám hiện ra, đó là đất Khâm châu.",
     dict(bg='lang_song', label='BỜ BIỂN KHÂM CHÂU', baskets=[THUYEN(540, 220, '')], cast=[], cam=[[1.0, 540, 960], [1.12, 540, 900]]), 'cang'),
    ("Nhưng trên bờ, không có một bóng quân giữ thành nào, chỉ có một lá cờ trắng cắm trên bãi cát.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)],
          card=dict(type='banner', text='MỘT LÁ CỜ TRẮNG TRÊN BÃI', fs=38, y=566)), 'cang'),
    ("Thái úy nheo mắt nhìn rất lâu, rồi hỏi tôi, đây là đầu hàng, hay là bẫy?",
     dict(bg='lang_song', cast=[LTK(x=540, pose='dung', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Còn bạn, bạn nghĩ lá cờ trắng ấy là thật lòng, hay là một cái bẫy?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='gian'), LTK(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='THẬT LÒNG', b='CÁI BẪY', fs=40, y=580)), 'cang'),
]

PARA_STARTS = ('Giữa sương mù', 'Tôi rút cây kim', 'Nhưng lão hoa tiêu lắc', 'Đến trưa hôm sau', 'Tôi xin hai cái nồi', 'Sáng ngày thứ năm')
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
        end_next='TẬP 24: LÁ CỜ TRẮNG Ở KHÂM CHÂU', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t23.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
