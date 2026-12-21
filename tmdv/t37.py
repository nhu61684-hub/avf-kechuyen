#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 37: Bài thơ trong đền (KỊCH BẢN CHỦ 16/12, KHỔ DÀI).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: ngôi đền bên sông; tiếng vang (Hổ hét, tưởng có người mắng mình); âm học; truyền thuyết Nam quốc sơn hà
(NÓI RÕ LÀ TRUYỀN THUYẾT); bắt kẻ chỉ điểm ("ta đứng đây từ nãy giờ"); lời khai về Túc.

CÓ THẬT / TRUYỀN THUYẾT (≥ 2 nguồn):
- Bài thơ Nam quốc sơn hà gắn với kháng chiến chống Tống 1077; sách Thiền uyển tập anh (thế kỷ 14) chép Lý Thường Kiệt dùng bài thơ khích lệ quân sĩ trước trận phản công cuối tháng 2/1077; dân gian kể bài thơ vang lên từ đền thờ bên sông. Tác giả và hoàn cảnh còn nhiều ý kiến → trong phim chỉ nói "dân gian kể", "sách xưa chép", không khẳng định.
  Nguồn: en.wikipedia "Battle of Như Nguyệt River (1077)"; en.wikipedia "Lý Thường Kiệt" (mục bài thơ); vi.wikiwand "Trận Như Nguyệt".
  Câu thơ đầu "Nam quốc sơn hà Nam đế cư" là văn bản cổ (thế kỷ 11–14), không còn bản quyền.
KHOA HỌC: âm thanh dội lại từ tường/mái (tiếng vang); tường cong gom tiếng nói nhỏ từ góc này sang góc kia; tiếng mưa che lấp tiếng nói.
HƯ CẤU: ngôi đền cụ thể, ông từ giữ đền, thư lại Phùng, người lái đò bờ bắc, mọi lời thoại. Không bắt bớ bạo lực.
"""
import json, sys

EP = 37
JOB = 'tmdv-t37'
TITLE = 'Bài thơ trong đền'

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




LAG = lambda **kw: dict(id='linh', name='LÍNH ÁP GIẢI', s=.9, **kw)
PX = lambda **kw: dict(id='tu', name='PHU XE', **kw)
LINH = lambda x, **kw: dict(id='linh', x=x, s=.85, **kw)
def sh(*cast, bg='kho', **kw):
    return dict(bg=bg, cast=list(cast), **kw)
def ban(t, fs=40): return dict(type='banner', text=t, fs=fs, y=566)
def pap(*lines, fs=36): return dict(type='paper', lines=list(lines), fs=fs, y=560)

CO = lambda **kw: dict(id='tu', name='THẰNG CÒ', s=.62, **kw)
QY = lambda **kw: dict(id='ongdo', name='THẦY THUỐC QUÂN', **kw)
TUONG = lambda **kw: dict(id='quan', name='MỘT VỊ TƯỚNG', **kw)

PHUNG = lambda **kw: dict(id='quan', name='THƯ LẠI PHÙNG', **kw)
TU = lambda **kw: dict(id='ongdo', name='ÔNG TỪ GIỮ ĐỀN', **kw)
LD = lambda **kw: dict(id='tu', name='NGƯỜI LÁI ĐÒ', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay tôi định bắt một kẻ chỉ điểm, chỉ bằng cách hiểu tiếng vang trong một ngôi đền cổ.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', label='NGÔI ĐỀN BÊN SÔNG NHƯ NGUYỆT'), 'cang'),
    ("Tập trước, đá bay qua sông rơi trúng kho lương cũ đã bỏ trống, và những dòng chữ nhòe của một người viết tay trái dẫn tôi đến thư lại Phùng.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', night=True, lantern=(540, 960), label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1
    ("Sáng hôm ấy, tôi rủ Ngọc Anh ra ngôi đền nhỏ bên bờ sông, nơi tối nào thư lại Phùng cũng xin ra thắp hương.",
     sh(K(x=330, pose='di', expr='gian'), NA(x=740, pose='di', expr='gian', flip=True), bg='cung'), 'lang'),
    ("Đền nhỏ, xây bằng gạch, tường hậu cong như lòng một cái chảo úp, mái thấp, tối và mát.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', card=pap('TƯỜNG HẬU CONG', 'MÁI THẤP', 'TỐI VÀ MÁT', fs=36)), 'lang'),
    ("Ông từ giữ đền đã già, thấy có người lạ liền kể chuyện, như kể cho bất kỳ ai ghé qua.",
     sh(TU(x=540, pose='dung', expr='thuong', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ông Hổ thì đi một vòng quanh đền, gõ gõ vào cột, rồi hỏi ông từ đền này có cúng xôi gà không.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='cung'), 'ket'),
    ("Ông bảo, dân quanh đây đồn rằng có những đêm, từ trong đền này vang lên một bài thơ, giọng như của thần, nghe rõ đến tận bờ bên kia.",
     sh(TU(x=540, pose='chi', expr='thuong', talk=True, focus=True), bg='cung', night=True, lantern=(540, 960)), 'lang'),
    ("Ngọc Anh quay sang tôi, ngươi tin chuyện này sao.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ta muốn tìm hiểu.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Một câu chuyện được kể đi kể lại, có thể không đúng từng chữ, nhưng thường có một hạt sự thật nằm bên trong.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='cung'), 'lang'),
    # CẢNH 2
    ("Tôi bước vào giữa đền, đọc khẽ một câu, giọng tôi nghe to hơn hẳn ngoài sân, như có ai đọc theo.",
     sh(K(x=540, pose='dung', expr='ngac', talk=True, focus=True), bg='cung', card=ban('GIỌNG TO HƠN – NHƯ CÓ AI ĐỌC THEO', 32)), 'lang'),
    ("Tôi đứng lùi vào góc trái, đọc lại, rồi sang góc phải, rồi đứng sát tường hậu.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Mỗi chỗ một tiếng khác, có chỗ tiếng dội lại rõ mồn một, có chỗ tiếng tan biến như rơi xuống nước.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Ông Hổ đứng xem một lúc, rồi bước ra giữa đền, hít một hơi thật sâu, và hét.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'cang'),
    ("Ê.",
     sh(HO(x=540, pose='chi', expr='so', talk=True, focus=True), bg='cung', cam=[[1.2, 540, 1000]], card=ban('Ê … Ê … Ê …', 46)), 'cang'),
    ("Tiếng hét đập vào tường hậu, dội ngược lại, ông Hổ giật thót, quay ngoắt người, có người trong đền.",
     sh(HO(x=540, pose='dung', expr='so', talk=True, focus=True), bg='cung'), 'cang'),
    ("Đó là tiếng của ông.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'ket'),
    ("Ông Hổ không tin, hét thêm một câu nữa, ai đó, tiếng vang cũng hỏi lại ông, ai đó.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'ket'),
    ("Ngọc Anh bảo ông thử nói câu gì tử tế, ông Hổ hét, ta đẹp trai, tiếng vang đáp lại, ta đẹp trai, ông gật gù, câu này thì nó nói đúng.",
     sh(NA(x=330, pose='dung', expr='cuoi'), HO(x=760, pose='dung', expr='cuoi', talk=True, flip=True), bg='cung'), 'ket'),
    ("Ông đỏ mặt, bảo nó còn bắt chước giọng ta, hỗn thật.",
     sh(HO(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='cung'), 'ket'),
    # CẢNH 3
    ("Tôi nhặt một viên sỏi nhỏ, gõ nhẹ vào mép tường cong ở góc trái.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Rồi bảo Ngọc Anh ra đứng ở góc phải, xa nhất, áp tai vào tường.",
     sh(K(x=330, pose='chi', expr='gian', talk=True), NA(x=740, pose='dung', expr='gian', flip=True), bg='cung'), 'lang'),
    ("Tiếng gõ khẽ đến mức ông Hổ đứng ngay cạnh tôi cũng không nghe, nhưng Ngọc Anh ở góc kia giật mình quay lại.",
     sh(NA(x=540, pose='dung', expr='ngac', focus=True), bg='cung'), 'cang'),
    ("Tôi thì thầm vào tường, ngươi nghe thấy không.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ở góc xa, Ngọc Anh thì thầm đáp lại, nghe rõ như ngươi đứng cạnh ta.",
     sh(NA(x=540, pose='dung', expr='ngac', talk=True, focus=True), bg='cung', card=ban('THÌ THẦM GÓC NÀY – NGHE RÕ GÓC KIA', 32)), 'ket'),
    ("Tường cong như một cái chảo, gom tiếng nói nhỏ ở góc này, chạy men theo vòng tường, rồi đổ ra ở góc đối diện.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=pap('TƯỜNG CONG', 'GOM TIẾNG NHỎ', 'DẪN SANG GÓC ĐỐI DIỆN', fs=36)), 'lang'),
    ("Đó không phải phép thuật, mà là cách tiếng động dội lại từ những bức tường.",
     sh(K(x=540, pose='dung', expr='thuong', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ngọc Anh hỏi, ngươi định dùng thơ để đánh giặc sao.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Không, nhưng nếu đọc đúng chỗ, người ở xa cũng có thể nghe thấy, và nếu nghe đúng chỗ, ta cũng nghe được người khác nói thầm.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'ket'),
    ("Ông từ nghe hết, chỉ cười, bảo mấy chục năm quét đền, ông vẫn tưởng đó là thần linh trêu mình.",
     sh(TU(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'ket'),
    ("Hai bên tường thẳng thì tiếng dội ngược về người nói, còn bức tường cong ở đền này thì dẫn tiếng sang một chỗ khác, cái chỗ mà kẻ nói thầm không ngờ có người nghe.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    # CẢNH 4 – TRUYỀN THUYẾT
    ("Trước khi chúng tôi về, ông từ thắp một nén hương, kể nốt câu chuyện.",
     sh(TU(x=540, pose='cam', expr='thuong', focus=True), bg='cung', night=True, lantern=(540, 960)), 'lang'),
    ("Dân gian kể rằng, trong những đêm hai bên giằng co bên sông này, từ ngôi đền vang lên bốn câu thơ.",
     sh(TU(x=540, pose='dung', expr='thuong', talk=True, focus=True), bg='cung', night=True, lantern=(540, 960), label='TRUYỀN THUYẾT DÂN GIAN'), 'lang'),
    ("Câu đầu là, Nam quốc sơn hà Nam đế cư, sông núi nước Nam, vua Nam ở.",
     sh(bg='cung', night=True, lantern=(540, 960), card=ban('NAM QUỐC SƠN HÀ NAM ĐẾ CƯ', 38)), 'cang'),
    ("Có sách xưa chép rằng chính Thái úy đã dùng bài thơ ấy để khích lệ quân sĩ, cũng có người bảo đó là lời thần, cho đến tận đời sau người ta vẫn còn bàn.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='cung', night=True, card=pap('TRUYỀN THUYẾT', 'SÁCH XƯA CÓ CHÉP', 'ĐỜI SAU CÒN BÀN', fs=36)), 'lang'),
    ("Cái gì là sự thật đã được xác nhận, cái gì là lời kể truyền miệng, tôi tách ra cho rõ trong đầu mình.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='cung', night=True), 'lang'),
    ("Nhưng có một điều tôi chắc chắn, đứng trong ngôi đền này, một giọng đọc vang lên sẽ đi rất xa trên mặt nước đêm.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True), 'lang'),
    ("Và một giọng thì thầm, cũng thế.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True, cam=[[1.15, 540, 1000]]), 'cang'),
    # CẢNH 5 – BẮT KẺ CHỈ ĐIỂM
    ("Tối hôm ấy, tôi nấp sẵn ở góc phải của đền, sau tấm rèm thờ, áp tai vào tường cong.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='cung', night=True), 'cang'),
    ("Ngọc Anh ngồi chờ ngoài sân, giả làm người đến thắp hương, còn ông Hổ được dặn nấp ngoài cổng sau, không được động đậy.",
     sh(NA(x=330, pose='ngoi', expr='gian'), HO(x=760, pose='ngoi', expr='gian', flip=True), bg='cung', night=True), 'lang'),
    ("Đêm đầu tiên, trời đổ mưa, tiếng mưa rào rào trên mái át hết mọi thứ, tôi chỉ nghe thấy tiếng nước nhỏ giọt và tiếng ông Hổ hắt hơi ngoài cổng.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='cung', night=True, rain=True, card=ban('ĐÊM 1: MƯA – KHÔNG NGHE GÌ', 38)), 'buon'),
    ("Thư lại Phùng đến, thắp hương, đứng một lúc ở góc trái rồi về, tôi không nghe được một chữ.",
     sh(PHUNG(x=540, pose='cam', expr='thuong', focus=True), bg='cung', night=True, rain=True), 'buon'),
    ("Ông Hổ ngoài cổng thì bị muỗi đốt kín mặt, sáng ra phải nhờ thằng Cò bôi lá cho đỡ ngứa.",
     sh(HO(x=540, pose='ngoi', expr='buon', focus=True), bg='cung'), 'ket'),
    ("Tiếng vang giúp được người nghe, nhưng trời mưa thì chính tiếng vang của mưa che mất tất cả.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='cung', night=True, rain=True), 'buon'),
    ("Đêm thứ hai, trời quang.",
     sh(bg='cung', night=True, lantern=(540, 960), label='ĐÊM THỨ HAI'), 'cang'),
    ("Thư lại Phùng lại đến, lại đứng đúng ở góc trái, sát tường cong, và lần này có thêm một người đàn ông chân đất, áo ướt đẫm như vừa bơi qua sông.",
     sh(PHUNG(x=330, pose='dung', expr='gian'), LD(x=760, pose='dung', expr='gian', flip=True), bg='cung', night=True, lantern=(540, 960)), 'cang'),
    ("Họ nói thầm với nhau, nhỏ đến mức đứng cách ba bước cũng không nghe được.",
     sh(PHUNG(x=330, pose='dung', expr='gian', talk=True), LD(x=760, pose='dung', expr='gian', flip=True), bg='cung', night=True), 'cang'),
    ("Nhưng ở góc phải, sau tấm rèm, tôi nghe rõ từng chữ.",
     sh(K(x=540, pose='ngoi', expr='so', focus=True), bg='cung', night=True, cam=[[1.2, 540, 1000]]), 'cang'),
    ("Năm kho mới, kho số hai sau rặng tre, kho số bốn cạnh bếp, bảo bên ấy bắn vào đêm mai.",
     sh(PHUNG(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung', night=True, card=ban('"KHO SỐ 2 – KHO SỐ 4 – ĐÊM MAI"', 34)), 'cang'),
    ("Hắn đã biết kho mới, chắc nhờ hỏi dò mấy người khuân vác, và nhờ ông Hổ khoe khắp nơi kho nào gần bếp nhất.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='cung', night=True), 'cang'),
    ("Người lái đò cầm một ống tre nhỏ, quay người đi ra cửa sau.",
     sh(LD(x=540, pose='di', expr='gian', focus=True), bg='cung', night=True), 'cang'),
    ("Thư lại Phùng cũng quay đi, bước nhanh về phía cổng sau.",
     sh(PHUNG(x=540, pose='di', expr='gian', focus=True), bg='cung', night=True), 'cang'),
    ("Đến cổng, hắn khựng lại.",
     sh(PHUNG(x=540, pose='dung', expr='so', focus=True), bg='cung', night=True), 'cang'),
    ("Ông Hổ đứng sừng sững giữa cổng, hai tay chống nạnh, ngươi định đi đâu.",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung', night=True, lantern=(540, 960)), 'cang'),
    ("Thư lại Phùng giật bắn người, ông Hổ còn nói thêm, ta đứng đây từ nãy giờ.",
     sh(PHUNG(x=330, pose='dung', expr='so'), HO(x=760, pose='dung', expr='cuoi', talk=True, flip=True), bg='cung', night=True, card=ban('"TA ĐỨNG ĐÂY TỪ NÃY GIỜ!"', 38)), 'ket'),
    ("Người lái đò cũng bị lính chặn lại ở bờ sông, trong ống tre là bản vẽ năm kho mới, nét chữ nhòe về phía bên trái.",
     sh(LD(x=330, pose='dung', expr='so'), LINH(760, pose='dung', expr='gian', flip=True), bg='lang_song', night=True), 'ket'),
    ("Tôi bước ra từ sau tấm rèm, lần này ông làm tốt đấy.",
     sh(K(x=330, pose='dung', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='cung', night=True), 'ket'),
    ("Ông Hổ ưỡn ngực, bảo đêm qua ông hắt hơi là để thử xem có ai nghe thấy không.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='cung', night=True), 'ket'),
    ("Nếu là bạn, bạn có cho xét hỏi thư lại Phùng ngay trong đêm, hay giải hắn lên Thái úy rồi mới hỏi?",
     sh(K(x=330, pose='dung', expr='gian'), PHUNG(x=740, pose='dung', expr='so', flip=True), bg='cung', night=True, card=dict(type='choice', a='HỎI NGAY', b='GIẢI LÊN THÁI ÚY', fs=36, y=580)), 'cang'),
    # CẢNH 6 – LỜI KHAI
    ("Chúng tôi giải hắn lên Thái úy ngay đêm ấy, có Ngọc Anh ghi lời khai, có người làm chứng, không ai đụng đến hắn một ngón tay.",
     sh(LTK(x=540, pose='ngoi', expr='gian', focus=True), bg='cung', night=True), 'lang'),
    ("Thư lại Phùng khai, hắn chép lại sổ mã cũ từ phòng chép sổ ở phủ, đưa nút dây cho người đội thuyền buộc hòm, đổ bẩn thùng nước ở bến thứ tư, tất cả đều theo lệnh truyền qua người lái đò.",
     sh(PHUNG(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='cung', night=True, card=pap('SỔ MÃ CŨ', 'NÚT DÂY HÒM', 'THÙNG NƯỚC BẾN 4', 'BẢNG KÊ KHO', fs=34)), 'cang'),
    ("Ngọc Anh nghe đến sổ mã, khẽ thở ra, cô không nói gì, nhưng tôi biết cô vừa đặt xuống một gánh nặng.",
     sh(NA(x=540, pose='ngoi_giay', expr='thuong', focus=True), bg='cung', night=True), 'ket'),
    ("Lệnh ấy đến từ đâu, Thái úy hỏi.",
     sh(LTK(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung', night=True), 'cang'),
    ("Thư lại Phùng run run, từ Túc, mà Túc đang ở trong doanh trại Tống bên kia sông, có một toán người lạ canh giữ ngày đêm, không cho ai đến gần.",
     sh(PHUNG(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='cung', night=True, card=ban('TÚC Ở TRONG DOANH TRẠI TỐNG', 38)), 'cang'),
    ("Tôi hỏi hắn vì sao lại làm vậy, hắn chỉ nói một câu, người ta trả gấp mười năm tiền chép sổ, mà bảo chỉ cần chép thêm vài tờ.",
     sh(PHUNG(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='cung', night=True), 'buon'),
    ("Nhưng Túc cũng không tự ra lệnh, mỗi lệnh đều có một dấu triện nhỏ, hình con thuyền, mà hắn chưa từng thấy người đóng dấu.",
     sh(PHUNG(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='cung', night=True), 'cang'),
    ("Túc không hành động một mình, có một người đứng sau điều khiển cả mạng lưới, từ bến Đông đến bờ bắc sông Như Nguyệt.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung', night=True, card=ban('MỘT NGƯỜI ĐỨNG SAU CẢ MẠNG LƯỚI', 34)), 'cang'),
    ("Tôi bước ra bờ sông, nhìn sang những đốm lửa của doanh trại Tống bên kia.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', night=True, fire=[[300, 820, .3], [560, 820, .3], [820, 820, .3]]), 'buon'),
    ("Muốn tìm ra kẻ đứng sau, tôi phải đối mặt với Túc một lần nữa, mà lần này, Túc ở bên kia sông, giữa quân giặc.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song', night=True), 'buon'),
    ("Còn bạn, bạn nghĩ dấu triện hình con thuyền là của ai?",
     sh(K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', night=True, card=dict(type='choice', a='MỘT QUAN TRONG TRIỀU', b='MỘT THƯƠNG NHÂN', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Sáng hôm ấy, tôi rủ', 'Tôi bước vào giữa đền', 'Tôi nhặt một viên sỏi', 'Trước khi chúng tôi về', 'Tối hôm ấy, tôi nấp sẵn', 'Chúng tôi giải hắn lên')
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
        end_next='TẬP 38: ĐÊM VƯỢT SÔNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
