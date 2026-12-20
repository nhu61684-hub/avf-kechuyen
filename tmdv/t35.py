#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 35: Muỗi ở bờ sông (KỊCH BẢN CHỦ 16/12, KHỔ DÀI).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: doanh trại bị sốt (Hổ gãi); tìm nguyên nhân; vệ sinh doanh trại; Hổ trùm màn như cái kén;
Cò thành quân y nhí (sợ máu – không hình máu); nguồn nước bị phá.

CÓ THẬT (≥ 2 nguồn): quân Lý đóng giữ phòng tuyến bờ nam sông Như Nguyệt nhiều tuần đầu năm 1077.
  Nguồn: vi.wikiwand "Trận Như Nguyệt"; en.wikipedia "Battle of Như Nguyệt River (1077)".
KHOA HỌC: muỗi đẻ trứng ở nước đọng, bọ gậy sống trong nước; một số loài muỗi truyền bệnh sốt rét; màn ngủ, phát quang, lấp vũng, đun sôi nước.
HƯ CẤU: mọi lời thoại, số người sốt, màn vải thiếu, khói lá xông, thùng nước bị làm bẩn.
Không máu me: vết thương nhẹ chỉ nói "trầy", không hình. Không nêu thuốc/liều chữa bệnh.
"""
import json, sys

EP = 35
JOB = 'tmdv-t35'
TITLE = 'Muỗi ở bờ sông'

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

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, kẻ thù đánh quân ta ngã nhiều nhất bên bờ Như Nguyệt lại nhỏ hơn hạt gạo.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', label='PHÒNG TUYẾN NHƯ NGUYỆT'), 'cang'),
    ("Tập trước, tôi làm bảng mã cờ đổi theo ngày, ông Hổ lỡ dùng mã cũ, và Túc ra giữa sông dưới cờ trắng, gieo vào lòng tôi một hạt nghi ngờ.",
     sh(TC(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song', baskets=[THUYEN(540, 200, '')], label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1
    ("Quân ta đóng bên bờ sông đã nhiều tuần.",
     sh(LINH(330, pose='ngoi', expr='buon'), LINH(760, pose='ngoi', expr='buon', flip=True), bg='lang_song'), 'lang'),
    ("Chưa đánh trận nào lớn, mà lều thương binh đã kín người.",
     sh(LINH(540, pose='ngoi', expr='buon', focus=True), bg='lang_song'), 'buon'),
    ("Họ sốt từng cơn, cơn rét run cầm cập dù trời không lạnh, cơn nóng hầm hập, rồi lả đi.",
     sh(LINH(330, pose='ngoi', expr='so'), LINH(760, pose='ngoi', expr='buon', flip=True), bg='lang_song', card=pap('RÉT RUN', 'SỐT NÓNG', 'LẢ ĐI', 'LẶP LẠI THEO CƠN', fs=34)), 'buon'),
    ("Thầy thuốc quân bảo đây là sốt rét rừng, năm nào quân đóng lâu bên sông cũng có.",
     sh(QY(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='lang_song'), 'buon'),
    ("Người ta tin rằng sốt rét là do hơi độc bốc lên từ đầm lầy, nên chỉ biết tránh đi đêm và đóng kín lều.",
     sh(QY(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Đóng kín lều thì muỗi đã ở sẵn trong lều, nên càng kín lại càng bị đốt nhiều.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Ông Hổ ngồi ngoài cửa lều, gãi tay, gãi cổ, gãi chân, gãi đến đỏ cả da.",
     sh(HO(x=540, pose='ngoi', expr='so', focus=True), bg='lang_song'), 'lang'),
    ("Ông bị làm sao thế.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Có hàng trăm kẻ địch nhỏ đang tấn công ta, đêm nào cũng đánh, mà ta không thấy mặt đứa nào.",
     sh(HO(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Tôi cầm cánh tay ông lên, chi chít những nốt đỏ.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'lang'),
    ("Đấy là muỗi.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('ĐẤY LÀ MUỖI', 44)), 'ket'),
    ("Ông Hổ chép miệng, muỗi thì ai chẳng bị, có phải giặc đâu.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Nhưng ở thời tôi, người ta biết rằng chính những con muỗi ấy mang cơn sốt rét từ người này sang người khác.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song'), 'lang'),
    # CẢNH 2
    ("Chiều hôm ấy, tôi đi một vòng quanh doanh trại, cùng Ngọc Anh.",
     sh(K(x=330, pose='di', expr='gian'), NA(x=740, pose='di', expr='gian', flip=True), bg='lang_song'), 'lang'),
    ("Vũng nước mưa trong hố đất, nước đọng trong những ống tre chặt dở, chum nước để hở nắp, bụi cây um tùm sát chỗ ngủ.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='lang_song', card=pap('VŨNG NƯỚC MƯA', 'ỐNG TRE ĐỌNG NƯỚC', 'CHUM HỞ NẮP', 'BỤI RẬM SÁT LỀU', fs=32)), 'lang'),
    ("Tôi múc một bát nước ở vũng gần lều, đưa cho Ngọc Anh xem.",
     sh(K(x=330, pose='cam', expr='gian'), NA(x=740, pose='dung', expr='gian', flip=True), bg='lang_song'), 'lang'),
    ("Trong bát lúc nhúc những con bọ gậy nhỏ xíu, uốn mình lên xuống.",
     sh(NA(x=540, pose='cam', expr='so', focus=True), bg='lang_song', cam=[[1.2, 540, 1050]]), 'cang'),
    ("Ông Hổ ghé vào nhìn, bảo con này ông biết, ao làng ông đầy, cá ăn béo lắm.",
     sh(HO(x=540, pose='cui', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Đúng, ao có cá thì cá ăn bọ gậy, còn vũng nước mưa trong trại thì chẳng có con cá nào giúp ta.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Đó là muỗi con, chỉ vài ngày nữa là bay, và mỗi vũng nước này nuôi được hàng nghìn con.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ngọc Anh nhìn bát nước, rồi nhìn ra cả doanh trại, vậy chúng ta phải làm gì.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Đừng đợi bị đốt mới tìm cách xử lý.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('ĐỪNG ĐỢI BỊ ĐỐT MỚI LO', 40)), 'ket'),
    ("Tôi trình lên các tướng, một vị tướng cười phá lên, chẳng lẽ quân ta phải đánh nhau với cả muỗi.",
     sh(TUONG(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='cung'), 'lang'),
    ("Không cần đánh, chỉ cần đừng cho chúng có chỗ sinh con.",
     sh(K(x=330, pose='dung', expr='cuoi', talk=True), TUONG(x=740, pose='dung', expr='gian', flip=True), bg='cung', card=ban('ĐỪNG CHO CHÚNG CHỖ SINH CON', 36)), 'ket'),
    ("Thái úy nghe xong, chỉ hỏi một câu, bao nhiêu người đang nằm lều sốt.",
     sh(LTK(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='cung'), 'cang'),
    ("Bảy mươi tư người, gần bằng một đội giữ một bến sông.",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='cung', card=ban('74 NGƯỜI = 1 ĐỘI GIỮ BẾN', 38)), 'buon'),
    ("Thái úy gật đầu, cho tôi mượn người ba ngày.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'ket'),
    # CẢNH 3
    ("Ba ngày ấy, cả doanh trại đánh một trận không có tiếng trống.",
     sh(PHU(330), PHU(560), PHU(790), bg='lang_song', label='BA NGÀY'), 'lang'),
    ("Lấp hết vũng nước không cần thiết, chẻ dọc những ống tre đọng nước, úp ngược chum vại, chum nào cần dùng thì đậy nắp.",
     sh(PHU(400), PHU(680), bg='lang_song', card=pap('LẤP VŨNG', 'CHẺ ỐNG TRE', 'ÚP / ĐẬY CHUM', fs=36)), 'lang'),
    ("Phát quang bụi rậm quanh chỗ ngủ ba mươi bước, vì muỗi ban ngày nấp trong bụi, chiều tối mới bay ra.",
     sh(PHU(540), bg='lang_song'), 'lang'),
    ("Ông Hổ phát hăng quá, phát luôn cả bụi tre mà Thái úy để lại làm chỗ nấp cho chòi canh, bị gọi lên nghe mắng cả buổi.",
     sh(HO(x=540, pose='cam', expr='so', focus=True), bg='lang_song'), 'ket'),
    ("Nước uống phải đun sôi, chỗ ngủ phải quét sạch, rác và phân đem chôn xa, cuối dòng.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', fire=[[820, 1000, .45]]), 'lang'),
    ("Và mỗi người phải ngủ trong màn.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', card=ban('NGỦ TRONG MÀN', 42)), 'lang'),
    ("Chỉ có điều, cả doanh trại không có đủ vải.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song'), 'buon'),
    ("Màn vải thưa gom được từ các làng ven sông chỉ đủ cho người đang sốt và lính gác đêm.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song'), 'buon'),
    ("Những người còn lại, tôi đành cho đốt lá ngải và vỏ bưởi khô xông khói quanh lều lúc chập tối, khói làm muỗi tránh xa, nhưng cũng làm người ho sặc sụa.",
     sh(LINH(330, pose='ngoi', expr='so'), LINH(760, pose='ngoi', expr='so', flip=True), bg='lang_song', night=True, fire=[[540, 1000, .4]]), 'buon'),
    ("Có những việc kiến thức biết là đúng, nhưng tay không có vải thì cũng đành làm một nửa.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song', night=True), 'lang'),
    # CẢNH 4 – HỔ VÀ MÀN
    ("Ông Hổ được giao đi phát màn.",
     sh(HO(x=540, pose='cam', expr='cuoi', focus=True), bg='lang_song'), 'lang'),
    ("Phát xong, ông giữ lại một chiếc màn to nhất cho mình.",
     sh(HO(x=540, pose='cam', expr='cuoi', focus=True), bg='lang_song'), 'ket'),
    ("Tối ấy tôi đi kiểm lều, thấy ông nằm giữa sân, trùm kín màn từ đầu đến chân, buộc túm hai đầu, nằm im như một cái kén tằm khổng lồ.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='lang_song', night=True, card=ban('CÁI KÉN TẰM KHỔNG LỒ', 40)), 'ket'),
    ("Ông làm gì thế.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', night=True), 'lang'),
    ("Ta đã nhốt được tất cả kẻ địch, từ nay muỗi nào muốn cắn ta thì phải xin phép.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='lang_song', night=True), 'lang'),
    ("Ông cũng tự nhốt mình luôn rồi đấy, mà trong màn còn ba con muỗi ông buộc chung vào.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song', night=True), 'ket'),
    ("Cả đêm ấy, từ trong cái kén vọng ra tiếng ông Hổ vỗ đen đét, và tiếng chửi ba con muỗi không chịu xin phép.",
     sh(HO(x=540, pose='ngoi', expr='so', focus=True), bg='lang_song', night=True), 'ket'),
    ("Màn chỉ có ích khi mắc đúng cách, bốn góc căng, mép dắt dưới chiếu, chui vào rồi mới đuổi hết muỗi bên trong.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', night=True, card=pap('4 GÓC CĂNG', 'MÉP DẮT DƯỚI CHIẾU', 'ĐUỔI MUỖI TRONG MÀN', fs=36)), 'lang'),
    ("Sáng hôm sau, ông Hổ đi khắp trại dạy người khác mắc màn, câu nào cũng mở đầu bằng, ta đã thử rồi, đừng làm như ta.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    # CẢNH 5 – CÒ
    ("Thằng Cò được giao làm phụ tá cho thầy thuốc quân.",
     sh(CO(x=330, pose='dung', expr='cuoi'), QY(x=760, pose='dung', expr='thuong', flip=True), bg='lang_song'), 'lang'),
    ("Nó đi từng lều, nhắc người ta úp chum, mắc màn, uống nước đã đun, nhớ tên từng người sốt và giờ lên cơn của họ.",
     sh(CO(x=540, pose='di', expr='cuoi', focus=True), bg='lang_song'), 'lang'),
    ("Thằng bé thông minh lắm, chỉ có một tật, cứ thấy ai bị trầy xước là mặt tái mét, chạy đi tìm tôi.",
     sh(CO(x=540, pose='di', expr='so', focus=True), bg='lang_song'), 'ket'),
    ("Một hôm, một anh lính bị cành tre cứa trầy tay, Cò chạy được ba bước, rồi dừng lại.",
     sh(CO(x=330, pose='dung', expr='so'), LINH(760, pose='ngoi', expr='so', flip=True), bg='lang_song'), 'cang'),
    ("Nó quay lại, nhắm một mắt, rửa vết trầy bằng nước đã đun, băng lại bằng mảnh vải sạch, đúng như thầy thuốc dạy.",
     sh(CO(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', card=pap('RỬA BẰNG NƯỚC ĐÃ ĐUN', 'BĂNG VẢI SẠCH', fs=36)), 'lang'),
    ("Rồi mới chạy đi tìm tôi, khoe, lần này ta làm xong rồi mới chạy.",
     sh(CO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Giỏi lắm, nhưng nhớ, việc gì không biết thì phải hỏi người có chuyên môn.",
     sh(K(x=330, pose='dung', expr='cuoi', talk=True), CO(x=740, pose='dung', expr='cuoi', flip=True), bg='lang_song'), 'lang'),
    ("Thằng Cò gật đầu, rồi chỉ sang thầy thuốc quân, vậy ta hỏi ông ấy, còn ông ấy hỏi ai.",
     sh(CO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Thầy thuốc bật cười, bảo hỏi người bệnh, vì người bệnh biết mình đau ở đâu.",
     sh(QY(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Thuốc chữa sốt rét thì tôi không có, thứ thuốc ấy ở thời tôi phải mất hàng trăm năm người ta mới tìm ra.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song'), 'buon'),
    ("Người sốt vẫn phải trông vào thuốc của thầy thuốc quân, còn việc của tôi chỉ là làm sao cho ít người phải lên cơn sốt hơn.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song'), 'lang'),
    ("Nếu là bạn, chỉ có đủ màn cho một nửa doanh trại, bạn sẽ phát cho ai trước?",
     sh(K(x=330, pose='dung', expr='gian'), CO(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', card=dict(type='choice', a='NGƯỜI ĐANG SỐT', b='LÍNH GÁC ĐÊM', fs=36, y=580)), 'cang'),
    ("Tôi chia cho cả hai, vì người đang sốt bị muỗi đốt thì muỗi lại mang bệnh sang người khỏe, còn lính gác thì không được ốm.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'ket'),
    ("Mười ngày sau, số người lên cơn sốt mới mỗi ngày giảm dần, từ chín người, còn bốn, rồi còn một.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song', label='MƯỜI NGÀY SAU', card=dict(type='table', cols=['NGÀY', 'NGƯỜI SỐT MỚI'], rows=[['1', '9'], ['5', '4'], ['10', '1']], fs=34, y=560)), 'ket'),
    ("Vị tướng từng cười tôi đánh nhau với muỗi, giờ là người đầu tiên bắt lính của mình chẻ ống tre.",
     sh(TUONG(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    # CẢNH 6 – NƯỚC
    ("Nhưng sáng ngày thứ mười một, Cò chạy đến, mặt tái hơn cả lúc thấy vết trầy.",
     sh(CO(x=540, pose='di', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Sáu người ở trại gần bến thứ tư cùng đau bụng, cùng uống nước từ một thùng.",
     sh(CO(x=540, pose='chi', expr='so', talk=True, focus=True), bg='lang_song', card=ban('6 NGƯỜI – CÙNG 1 THÙNG NƯỚC', 36)), 'cang'),
    ("Tôi ra xem thùng nước, nắp vẫn đậy, nhưng mép nắp có vết cạy, dưới đáy lắng một lớp bùn đen, mùi hôi tanh.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='lang_song', cam=[[1.15, 540, 1050]]), 'cang'),
    ("Thùng nước ấy được múc từ giếng, đã đun sôi, đậy kín từ hôm qua.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='lang_song'), 'cang'),
    ("Người gác thùng nước đêm qua khai, nửa đêm có một người mặc áo lính, mang theo đèn, bảo được lệnh đến kiểm thùng.",
     sh(LINH(540, pose='dung', expr='so', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Anh ta không nhớ mặt, chỉ nhớ người ấy xách đèn bằng tay trái, và đi về phía bờ sông chứ không về phía trại.",
     sh(LINH(540, pose='dung', expr='buon', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Tôi cho cách ly ngay thùng nước, không ai được uống, đổ đi phải đào hố xa rồi lấp, cả trại chuyển sang lấy nước giếng khác, đun sôi lại từ đầu.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('CÁCH LY THÙNG NƯỚC', 'ĐỔ XA – LẤP KÍN', 'ĐỔI GIẾNG – ĐUN LẠI', fs=34)), 'lang'),
    ("Sáu người đau bụng được Cò cho uống nước cháo muối, đến chiều đã ngồi dậy được.",
     sh(CO(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'ket'),
    ("Ngọc Anh hỏi khẽ, có người muốn khiến quân ta suy yếu.",
     sh(NA(x=540, pose='dung', expr='so', talk=True, focus=True), bg='lang_song'), 'cang'),
    ("Ta chưa biết, nhưng đây không thể là chuyện tình cờ.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', card=ban('KHÔNG THỂ LÀ TÌNH CỜ', 40)), 'cang'),
    ("Lại là bến thứ tư, cái lũy bị đào rỗng ở bến thứ tư, giờ đến thùng nước ở bến thứ tư.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Kẻ phá hoại không cần đánh thắng chúng tôi, hắn chỉ cần làm cho bến thứ tư yếu đi, đúng vào lúc quân Tống cần nó yếu.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'buon'),
    ("Còn bạn, bạn nghĩ vì sao kẻ phá hoại cứ nhắm vào bến thứ tư?",
     sh(K(x=330, pose='dung', expr='gian'), NA(x=740, pose='dung', expr='so', flip=True), bg='lang_song', card=dict(type='choice', a='BẾN NÔNG NHẤT', b='CÓ NỘI GIÁN', fs=38, y=580)), 'cang'),
]

PARA_STARTS = ('Quân ta đóng bên bờ', 'Chiều hôm ấy, tôi đi một vòng', 'Ba ngày ấy, cả doanh trại', 'Ông Hổ được giao đi phát màn', 'Thằng Cò được giao', 'Nhưng sáng ngày thứ mười một')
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
        end_next='TẬP 36: TẦM ĐÁ BAY', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
