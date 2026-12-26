#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 43: Thứ đánh rơi bên sông (HỒI 2, tmdv/DAN_Y_HOI_2.md, chủ duyệt 24/12).

Kiến thức qua hành động: soi giấy niêm (chữ ký vắt qua mép lệch 1 sợi tóc; hồ mới trắng đục vs hồ cũ ngả vàng); sổ giao nhận – dòng viết chen (mực đen hơn, đè vạch kẻ).
THẤT BẠI/GIỚI HẠN: pin dự phòng trong ba lô đã chết (0/4 đèn); cuốn sách lịch sử bị lấy mất.
Hài: Hổ "cái miệng có răng" (khóa kéo) – "nó cắn ta rồi"; mì ăn liền hết hạn = "lương khô của tiên"; đeo ba lô ngược.
Lịch sử chỉ nhắc chung: năm 1084 triều Lý còn đàm phán với Tống về các châu biên giới (sẽ kiểm ≥ 2 nguồn chi tiết trước khi làm tập về 1084).
HƯ CẤU: kho niêm phong, viên quan coi kho, người nón rộng vành, thư, mọi lời thoại.
"""
import json, sys

EP = 43
JOB = 'tmdv-t43'
TITLE = 'Thứ đánh rơi bên sông'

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
def sh(*cast, bg='3d:bo_song', **kw):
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
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, sau hai năm, tôi sắp được chạm lại vào thứ duy nhất tôi mang theo từ thời của mình.",
     sh(K(x=540, pose='di', expr='gian', focus=True), bg='3d:pho_kinh', label='KINH THÀNH'), 'cang'),
    ("Tập trước, người lạ trả lời thư tôi bằng chữ quốc ngữ: tôi biết anh là ai, cái ba lô của anh ở chỗ người đang bị xét.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:pho_kinh_dem', label='TẬP TRƯỚC', card=ban('“TÔI BIẾT ANH LÀ AI, KHẢI.”', 38)), 'lang'),
    # CẢNH 1 – XIN MỞ KHO
    ("Đồ đạc của vị quan bến Đông bị niêm phong trong một kho gỗ sau công đường, không ai được vào nếu không có lệnh.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('KHO NIÊM PHONG', 42)), 'lang'),
    ("Ông Hổ đề nghị một cách nhanh hơn: trèo qua mái, ông trèo giỏi, hồi trẻ trèo cây trộm ổi chưa bị bắt lần nào.",
     sh(HO(x=380, pose='chi', expr='cuoi', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Tôi bảo ông, chúng tôi vừa mất hai năm để bắt một kẻ lén vào kho, giờ mà trèo mái thì chúng tôi thành kẻ ấy.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Tôi không xin vào để lấy đồ của mình, tôi xin vào để kiểm lại vật chứng, vì có người đã biết trong kho có gì.",
     sh(K(x=330, pose='chao', expr='gian', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True), bg='3d:dien', label='PHỦ THÁI ÚY'), 'lang'),
    ("Thái úy nghe xong, chỉ hỏi một câu: ai biết?",
     sh(LTK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:dien'), 'cang'),
    ("Tôi đưa lá thư ra, ông nhìn những nét chữ giun bò rất lâu, rồi đưa lại cho tôi mà không hỏi thêm.",
     sh(LTK(x=380, pose='cam', prop='giay', expr='gian'), K(x=740, pose='dung', expr='so', flip=True), bg='3d:dien'), 'cang'),
    ("Ông cho một viên quan coi kho đi cùng, kèm một lời dặn: mở thế nào, đóng lại thế ấy, có gì ghi hết vào sổ.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:dien'), 'lang'),
    # CẢNH 2 – GIẤY NIÊM
    ("Ngọc Anh mang theo giấy bút, ông Hổ mang theo cây đèn dầu, còn tôi mang theo một nỗi lo không nói ra.",
     sh(K(x=300, pose='di', expr='gian'), NA(x=540, pose='di', prop='so', expr='gian'), HO(x=800, pose='di', expr='cuoi', flip=True), bg='3d:pho_kinh'), 'lang'),
    ("Cửa kho dán hai băng giấy niêm bắt chéo, trên giấy có dấu đỏ của công đường và chữ ký vắt ngang qua mép cửa.",
     sh(QK(x=380, pose='chi', expr='gian'), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:kho_go', label='KHO GỖ SAU CÔNG ĐƯỜNG'), 'cang'),
    ("Viên quan coi kho định xé luôn, tôi xin ông dừng tay.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:kho_go'), 'cang'),
    ("Một băng giấy niêm không chỉ để giữ cửa, mà để kể lại có ai đã mở cửa trước mình hay chưa.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:kho_go'), 'lang'),
    ("Chữ ký vắt qua mép là để nếu ai bóc ra rồi dán lại, nét chữ hai bên sẽ khó khớp nhau.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:kho_go', card=pap('CHỮ KÝ VẮT QUA MÉP', 'BÓC RA – DÁN LẠI', '→ NÉT LỆCH', fs=36)), 'lang'),
    ("Tôi soi đèn sát vào băng giấy thứ nhất: dấu đỏ liền, nét chữ liền, không có gì lạ.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:kho_go'), 'lang'),
    ("Băng thứ hai, nét chữ ký ở hai bên mép lệch nhau đúng bằng một sợi tóc.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='3d:kho_go', card=ban('NÉT CHỮ LỆCH 1 SỢI TÓC', 40)), 'cang'),
    ("Và lớp hồ dưới mép giấy, chỗ ấy màu trắng đục, còn chỗ khác đã ngả vàng.",
     sh(K(x=540, pose='cui', expr='so', focus=True), bg='3d:kho_go'), 'cang'),
    ("Hồ mới và hồ cũ.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:kho_go', card=pap('HỒ CŨ: NGẢ VÀNG', 'HỒ MỚI: TRẮNG ĐỤC', fs=40)), 'cang'),
    ("Đã có người vào kho này trước tôi, rồi dán lại cẩn thận đến mức chỉ còn một sợi tóc làm chứng.",
     sh(K(x=330, pose='dung', expr='so'), QK(x=740, pose='dung', expr='ngac', flip=True), bg='3d:kho_go'), 'cang'),
    # CẢNH 3 – SỔ KHO
    ("Viên quan coi kho cãi rằng giấy niêm để lâu thì tự co lại, lệch một chút cũng là thường.",
     sh(QK(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:kho_go'), 'lang'),
    ("Tôi chỉ vào băng thứ nhất, dán cùng ngày, cùng thứ hồ, cùng một bàn tay, mà nét chữ vẫn liền như mới.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:kho_go'), 'lang'),
    ("Nếu giấy tự co, hai băng phải co như nhau.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:kho_go', card=ban('CÙNG NGÀY, CÙNG HỒ → PHẢI CO NHƯ NHAU', 32)), 'lang'),
    ("Ngọc Anh không nhìn cửa, cô xin xem sổ giao nhận của kho.",
     sh(NA(x=540, pose='cam', prop='so', expr='gian', focus=True), bg='3d:kho_go'), 'lang'),
    ("Mỗi lần mở kho, sổ phải ghi ngày, giờ, người vào, lệnh của ai, và người coi kho ký tên.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:kho_go', card=dict(type='table', cols=['NGÀY', 'NGƯỜI VÀO', 'LỆNH'], rows=[['MÙNG 3', 'NIÊM PHONG', 'CÔNG ĐƯỜNG'], ['NGÀY 13', 'NGƯỜI PHỦ THÁI ÚY', 'PHỦ THÁI ÚY'], ['HÔM NAY', 'KHẢI, NGỌC ANH', 'THÁI ÚY']], hl=1)), 'lang'),
    ("Dòng ngày mười ba ghi: người của phủ Thái úy vào kiểm kê, có lệnh.",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:kho_go'), 'cang'),
    ("Nhưng sáng nay chính Thái úy mới cho phép người đầu tiên vào kho này, đó là chúng tôi.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:kho_go'), 'cang'),
    ("Ngọc Anh nghiêng tờ sổ ra phía ánh đèn: mực dòng ấy đen hơn, nét bút đè lên cả vạch kẻ, như được viết chen vào sau.",
     sh(NA(x=380, pose='cam', prop='so', expr='gian', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:kho_go', card=ban('MỰC ĐEN HƠN – VIẾT CHEN VÀO SAU', 34)), 'cang'),
    ("Viên quan coi kho tái mặt, ông thề rằng ngày ấy ông ốm, giao chìa khóa cho người khác giữ hộ.",
     sh(QK(x=540, pose='dung', expr='so', talk=True, focus=True), bg='3d:kho_go'), 'cang'),
    ("Người giữ hộ là ai, ông không nhớ rõ, chỉ nhớ người ấy đội nón rộng vành và trả tiền thuốc cho ông rất hậu.",
     sh(QK(x=380, pose='dung', expr='buon', talk=True), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:kho_go'), 'cang'),
    # CẢNH 4 – BA LÔ + HỔ
    ("Lại là cái nón rộng vành, người ấy đã vào đây trước tôi, đường hoàng như một người có quyền.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:kho_go'), 'cang'),
    ("Trong góc kho, giữa những hòm sổ sách và tráp gấm, có một vật màu xanh lính, bạc màu, méo mó, phủ bụi.",
     sh(K(x=540, pose='dung', expr='ngac', focus=True), bg='3d:kho_go'), 'cang'),
    ("Cái ba lô của tôi.",
     sh(K(x=540, pose='cam', expr='buon', focus=True), bg='3d:kho_go', card=ban('BA LÔ – NĂM 2026', 44)), 'buon'),
    ("Tôi không ngờ mình lại đứng im lâu đến thế trước một cái túi vải.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:kho_go'), 'buon'),
    ("Ông Hổ thì không đứng im, ông túm lấy cái khóa kéo, nhìn hai hàng răng sắt nhỏ xíu, và kết luận: cái miệng này có răng, phải cẩn thận.",
     sh(HO(x=540, pose='cui', expr='ngac', talk=True, focus=True), bg='3d:kho_go'), 'ket'),
    ("Rồi ông kéo một cái thật mạnh, khóa kẹt giữa chừng, và ông quay sang hỏi tôi bằng giọng rất nghiêm: nó cắn ta rồi.",
     sh(HO(x=380, pose='cam', expr='so', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:kho_go'), 'ket'),
    ("Ngọc Anh phải cầm tay ông gỡ từng nấc, vừa gỡ vừa dặn: răng này chỉ cắn người nóng vội.",
     sh(NA(x=380, pose='cam', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='so', flip=True), bg='3d:kho_go'), 'ket'),
    ("Tôi gỡ khóa, mở ba lô, và bắt đầu đếm, đúng như lời Thái úy dặn: có gì ghi hết vào sổ.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:kho_go'), 'lang'),
    ("Một hộp bút, một cuốn sổ tay ướt rồi khô đến cong vênh, một cái áo mưa mỏng, một cục pin dự phòng.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='3d:kho_go', card=pap('HỘP BÚT', 'SỔ TAY CONG VÊNH', 'ÁO MƯA', 'PIN DỰ PHÒNG', fs=34)), 'lang'),
    ("Pin dự phòng, tim tôi đập mạnh, nếu nó còn điện thì chiếc điện thoại sống lại.",
     sh(K(x=540, pose='cam', expr='ngac', focus=True), bg='3d:kho_go'), 'cang'),
    ("Tôi bấm nút, bốn chấm đèn nhỏ không chấm nào sáng.",
     sh(K(x=540, pose='cam', expr='buon', focus=True), bg='3d:kho_go', card=ban('0 / 4 ĐÈN', 46)), 'buon'),
    ("Hai năm nằm trong kho ẩm, nó cũng đã chết như cái điện thoại.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:kho_go'), 'buon'),
    ("Ở thời của tôi, cắm vào ổ điện nửa tiếng là xong, còn ở đây, cả kinh thành không có một ổ cắm nào.",
     sh(K(x=540, pose='cam', expr='buon', focus=True), bg='3d:kho_go'), 'buon'),
    ("Tôi chợt nhớ đến cái máy phát quay tay trong bản vẽ ở lò rèn, và hiểu vì sao người kia cần nó đến thế.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:kho_go'), 'lang'),
    ("Đúng lúc ấy ông Hổ moi ra từ đáy ba lô một gói giấy bóng sột soạt, mặt in hình một bát canh bốc khói.",
     sh(HO(x=540, pose='cam', prop='giay', expr='ngac', focus=True), bg='3d:kho_go'), 'ket'),
    ("Một gói mì ăn liền, hạn sử dụng đã qua từ thế kỷ nào không biết, à không, từ năm 2026.",
     sh(K(x=380, pose='dung', expr='cuoi'), HO(x=740, pose='cam', prop='giay', expr='cuoi', flip=True), bg='3d:kho_go', card=ban('MÌ ĂN LIỀN – HẾT HẠN', 40)), 'ket'),
    ("Tôi chưa kịp cản, ông đã bóc ra, bẻ một miếng mì khô bỏ vào miệng, nhai rôm rốp.",
     sh(HO(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:kho_go'), 'ket'),
    ("Ông nhắm mắt, nhai rất lâu, rồi tuyên bố đây là lương khô của tiên, ai cấm ông ăn thì ông bỏ quân.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:kho_go'), 'ket'),
    ("Tôi phải giải thích rằng thứ ấy phải nấu với nước sôi, ông nghe xong lắc đầu thương cho người tương lai: ăn có mỗi gói mì cũng phải nấu.",
     sh(K(x=380, pose='dung', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:kho_go'), 'ket'),
    ("Ngọc Anh ghi vào sổ kho: một gói lương khô của tiên, đã bị Đinh Văn Hổ ăn mất một phần ba.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='3d:kho_go', card=pap('LƯƠNG KHÔ CỦA TIÊN: 1 GÓI', 'ĐÃ BỊ ĂN: 1/3', 'NGƯỜI ĂN: ĐINH VĂN HỔ', fs=32)), 'ket'),
    # CẢNH 5 – THIẾU CUỐN SÁCH
    ("Tôi đếm lại lần thứ hai, rồi lần thứ ba, và nhận ra cái ba lô nhẹ hơn tôi nhớ.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:kho_go'), 'cang'),
    ("Thiếu một thứ.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:kho_go'), 'cang'),
    ("Hôm trượt chân xuống sông Cầu, tôi đang đi thực địa cho bài luận về trận Như Nguyệt, và trong ba lô có một cuốn sách lịch sử.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:bo_song_ngay', label='NĂM 2026 – SÔNG CẦU'), 'buon'),
    ("Một cuốn sách dày, chép lại những gì sẽ xảy ra với nước này trong mấy trăm năm tới, năm nào, ai làm gì, ở đâu.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:kho_go', card=ban('CUỐN SÁCH LỊCH SỬ – ĐÃ MẤT', 38)), 'cang'),
    ("Ở thời của tôi, đó chỉ là một cuốn sách để thi.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:kho_go'), 'buon'),
    ("Ở thế kỷ mười một, ai cầm nó, người ấy biết trước tương lai.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:kho_go'), 'cang'),
    ("Ngọc Anh hỏi, giọng rất khẽ: trong sách ấy có viết về ta không?",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='buon', flip=True), bg='3d:kho_go'), 'buon'),
    ("Tôi đáp thật: sách chỉ chép những người làm nên chuyện lớn, những người như cô, như ông Hổ, sách không chép.",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:kho_go'), 'buon'),
    ("Nhưng không có những người sách không chép, thì những người sách chép cũng chẳng làm nên chuyện gì.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:kho_go'), 'buon'),
    ("Ông Hổ nghe vậy thì phẩy tay: sách không chép ta thì ta cũng chẳng chép sách, hòa.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:kho_go'), 'ket'),
    ("Nếu là bạn, bạn sẽ làm gì nếu cầm được một cuốn sách chép trước tương lai?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:kho_go', card=dict(type='choice', a='ĐỌC HẾT', b='ĐỐT ĐI')), 'lang'),
    # CẢNH 6 – THƯ TRONG BA LÔ
    ("Trước khi đóng ba lô, tay tôi chạm vào ngăn nhỏ phía trước, chỗ tôi chưa từng để gì.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:kho_go'), 'cang'),
    ("Trong đó có một mảnh giấy mới tinh, gấp làm tư.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:kho_go'), 'cang'),
    ("Nét chữ nghiêng, đều tăm tắp, nét của người viết bút bi.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:kho_go'), 'cang'),
    ("Sách tôi mượn, tôi sẽ trả, khi nào anh hiểu vì sao tôi cần nó.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:kho_go', card=ban('“SÁCH TÔI MƯỢN. TÔI SẼ TRẢ.”', 38)), 'cang'),
    ("Dòng thứ hai: chương năm 1084 hay lắm, anh đọc chưa?",
     sh(K(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:kho_go', card=ban('“CHƯƠNG NĂM 1084 HAY LẮM.”', 38)), 'cang'),
    ("Tôi biết năm ấy, năm triều đình còn phải ngồi lại với nhà Tống để đòi những châu biên giới.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:kho_go'), 'cang'),
    ("Người kia không chỉ đọc sách, người ấy đang nhắm vào một năm cụ thể.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:kho_go'), 'cang'),
    ("Và những ai biết trước kết quả của một cuộc mặc cả, người ấy có thể đặt cược vào nó.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:kho_go'), 'cang'),
    ("Và dòng cuối cùng: gặp tôi trên đê sông lớn, đêm nước lên, đi một mình.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:kho_go', card=ban('“TRÊN ĐÊ – ĐÊM NƯỚC LÊN – MỘT MÌNH”', 34)), 'cang'),
    ("Ngọc Anh nói ngay: không đời nào.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:kho_go'), 'cang'),
    ("Ông Hổ thì đã đeo cái ba lô lên lưng, ngược mặt ra trước bụng, và bảo: đi một mình nghĩa là có ta đi cùng.",
     sh(HO(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:kho_go'), 'ket'),
    ("Theo bạn, Khải có nên đi gặp người lạ một mình không, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:kho_go'), 'ket'),
]

PARA_STARTS = ('Đồ đạc của vị quan bến Đông', 'Cửa kho dán hai băng giấy niêm', 'Ngọc Anh không nhìn cửa', 'Trong góc kho, giữa những hòm', 'Tôi đếm lại lần thứ hai', 'Trước khi đóng ba lô')
CHOICE_STARTS = ('Nếu là bạn, bạn sẽ làm gì',)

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
        end_next='TẬP 44: HAI NGƯỜI, MỘT TƯƠNG LAI', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
