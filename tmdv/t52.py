#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 52: Hộp diêm cuối cùng (HỒI 3, tmdv/DAN_Y_HOI_3.md t53).

Kiến thức qua hành động: diêm để lâu gần nước ngấm ẩm không cháy; an toàn khi đốt: lên bờ, đất trống, nồi đất, xô nước bên cạnh, dội nước khi xong;
giữ lửa qua đêm bằng vùi than hồng dưới tro; ví dụ sợi dây nhiều nút (đổi 1 chỗ trong hệ thống lớn không chọn được cái gì đổi theo).
THẤT BẠI: que diêm 1 tắt, que 2 gãy. Phong đốt sách theo lời Lam; Lam đọc chương 1084 lần cuối (chỉ nói 'hai bên ngồi lại định đường biên' – đã kiểm ≥2 nguồn ở TAP.md).
Không ai bị hại. Mẹ Lam mất trong lũ 2026 (hư cấu).
"""
import json, sys

EP = 52
JOB = 'tmdv-t52'
TITLE = 'Hộp diêm cuối cùng'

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

PH = lambda **kw: dict(id='tu', name='PHONG', **kw)
LA = lambda **kw: dict(dict(id='tongdan', name='LAM'), **kw)
B = '3d:de_song_dem'

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và đêm nay trên một con thuyền nhỏ ở biên giới năm 1084, có hai người muốn làm hai việc ngược nhau với cùng một cuốn sách.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=B, label='ĐÊM – THUYỀN CỦA PHONG'), 'cang'),
    ("Tập trước, chúng tôi chặn được lá thư giả trong bao muối, và Lam tìm đến thuyền, tay vẫn giữ cuốn sách lịch sử.",
     sh(LA(x=540, pose='ngoi', expr='gian', focus=True), bg=B, label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – HỘP DIÊM
    ("Phong mở hộp diêm, bên trong chỉ còn đúng ba que.",
     sh(PH(x=540, pose='cam', expr='gian', focus=True), bg=B, card=ban('HỘP DIÊM – CÒN 3 QUE', 42)), 'cang'),
    ("Chín năm anh giữ nó như giữ một món bảo vật, không dám dùng, vì dùng hết là hết, thời này không ai làm được thứ thứ hai.",
     sh(PH(x=540, pose='cam', expr='buon', talk=True, focus=True), bg=B), 'buon'),
    ("Anh nói với Lam, giọng rất nhỏ: đưa tôi cuốn sách, tôi đốt nó, rồi mọi chuyện kết thúc ở đây.",
     sh(PH(x=380, pose='chi', expr='gian', talk=True), LA(x=740, pose='ngoi', expr='gian', flip=True), bg=B), 'cang'),
    ("Lam ôm cuốn sách vào lòng, không trả lời, chỉ lắc đầu.",
     sh(LA(x=540, pose='ngoi', expr='buon', focus=True), bg=B), 'buon'),
    ("Ngọc Anh ngồi xuống cạnh Lam, không giành lấy, không khuyên nhủ, chỉ rót cho Lam một bát nước ấm.",
     sh(NA(x=380, pose='ngoi', prop='bat', expr='gian'), LA(x=740, pose='ngoi', expr='buon', flip=True), bg=B), 'lang'),
    ("Cô bảo: người ôm chặt một thứ như thế, hẳn phải có lý do, ta nghe lý do trước đã.",
     sh(NA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=B), 'lang'),
    ("Tôi ngồi giữa hai người, và lần đầu tiên tôi không biết mình nên đứng về phía ai.",
     sh(PH(x=280, pose='dung', expr='gian'), K(x=540, pose='ngoi', expr='so'), LA(x=800, pose='ngoi', expr='buon', flip=True), bg=B), 'buon'),
    # CẢNH 2 – LAM KỂ
    ("Ngoài kia, tiếng ếch nhái vang lên từ bãi lau, yên bình đến mức không ai tin rằng trên con thuyền này đang có một cuộc giằng co của nghìn năm.",
     sh(bg=B, card=ban('NĂM 1084 – ĐÊM', 44)), 'lang'),
    ("Lam mở sách, lật đến trang cuối, nơi có kẹp một tấm ảnh nhỏ đã bạc màu.",
     sh(LA(x=540, pose='cam', prop='giay', expr='buon', focus=True), bg=B), 'buon'),
    ("Đó là ảnh một người phụ nữ đứng trước hiên nhà, sau lưng là cánh đồng nước trắng xóa.",
     sh(LA(x=540, pose='cam', prop='giay', expr='buon', focus=True), bg=B, card=ban('TẤM ẢNH CUỐI SÁCH', 42)), 'buon'),
    ("Mẹ tôi, Lam nói, chụp ba ngày trước trận lũ năm 2026.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=B), 'buon'),
    ("Bà không chịu rời nhà vì còn đàn gà, còn bao thóc, còn cái bàn thờ ông ngoại.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=B), 'buon'),
    ("Đến khi nước lên thật, đường ra đã ngập, và tôi thì đang ở thành phố, cách nhà hai trăm cây số.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=B), 'buon'),
    ("Tôi gọi điện cho mẹ mười lần, lần thứ mười một thì máy không còn đổ chuông nữa.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=B), 'buon'),
    ("Tôi lái xe về trong đêm, đến bờ sông thì mất lái, và khi mở mắt ra, tôi đang nằm trên một bãi bồi năm 1077.",
     sh(LA(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg=B), 'cang'),
    ("Không ai nói gì, chỉ có tiếng nước vỗ vào mạn thuyền.",
     sh(K(x=330, pose='ngoi', expr='buon'), NA(x=740, pose='ngoi', expr='buon', flip=True), bg=B), 'buon'),
    ("Ông Hổ, người vẫn hay pha trò nhất, lặng lẽ cởi áo choàng của mình khoác lên vai Lam.",
     sh(HO(x=540, pose='dung', expr='buon', focus=True), bg=B), 'buon'),
    # CẢNH 3 – LÝ LẼ CỦA LAM
    ("Ông không nói câu nào, chỉ ngồi xuống cạnh Lam, như ông vẫn ngồi cạnh những người lính trẻ trong đêm trước trận.",
     sh(HO(x=380, pose='ngoi', expr='buon'), LA(x=740, pose='ngoi', expr='buon', flip=True), bg=B), 'buon'),
    ("Lam bảo: tôi đọc đi đọc lại cuốn sách này bảy năm, và tôi tin rằng nếu một chuyện lớn đổi đi, mọi chuyện sau đó sẽ đổi theo.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=B), 'cang'),
    ("Nếu nghìn năm sau không còn giống cũ, biết đâu trận lũ ấy sẽ không xảy ra, hoặc mẹ tôi sẽ ở một nơi khác.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=B), 'cang'),
    ("Tôi hiểu Lam, vì chín năm nay, chưa đêm nào tôi không nghĩ đến những người tôi bỏ lại.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg=B), 'buon'),
    ("Nhưng chín năm ở thời này dạy tôi một điều: khi ta đổi một thứ trong một hệ thống rất lớn, ta không chọn được cái gì sẽ đổi theo.",
     sh(K(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=B), 'lang'),
    ("Tôi lấy một sợi dây, buộc năm nút, rồi kéo một đầu.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg=B, card=pap('KÉO 1 NÚT', '→ CẢ SỢI DÂY DỊCH CHUYỂN', fs=38)), 'lang'),
    ("Lam muốn kéo một nút để cứu một người, nhưng sợi dây nghìn năm có hàng triệu nút, mỗi nút là một con người.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=B), 'lang'),
    ("Có thể trận lũ không xảy ra, có thể mẹ Lam vẫn ở đó, nhưng cũng có thể chính Lam không bao giờ được sinh ra.",
     sh(K(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=B, card=ban('KHÔNG AI CHỌN ĐƯỢC NÚT NÀO SẼ ĐỔI', 32)), 'cang'),
    ("Phong gật đầu, nói thêm: tôi từng nghĩ giống Lam, năm đầu tiên tôi đã định chép cuốn sách ra để bán cho một vị quan, rồi tôi đốt hết những trang đã chép.",
     sh(PH(x=540, pose='dung', expr='buon', talk=True, focus=True), bg=B), 'buon'),
    ("Vì tôi nhận ra, người ta mà biết trước tương lai, thì sẽ hành động khác đi, và cái tương lai trong sách cũng không còn đúng nữa.",
     sh(PH(x=540, pose='dung', expr='gian', talk=True, focus=True), bg=B, card=pap('BIẾT TRƯỚC → LÀM KHÁC ĐI', '→ SÁCH THÀNH SAI', fs=38)), 'lang'),
    ("Và nếu cuộc bàn bạc năm nay đổ vỡ, thì người chịu trước tiên là những người lính, những người dân ở hai bên biên giới này, những người đang sống thật, ngay bây giờ.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg=B), 'cang'),
    ("Lam im lặng rất lâu.",
     sh(LA(x=540, pose='ngoi', expr='buon', focus=True), bg=B), 'buon'),
    # CẢNH 4 – DIÊM ẨM (THẤT BẠI)
    ("Rồi Lam hỏi: vậy chúng ta ở đây để làm gì, nếu không được đổi bất cứ điều gì?",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg=B), 'buon'),
    ("Ngọc Anh trả lời thay tôi: để sống, như mọi người khác, và làm cho những người quanh mình sống tốt hơn một chút, như cái giếng lọc, như bát cháo trong quân y.",
     sh(NA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg=B), 'lang'),
    ("Phong quẹt que diêm thứ nhất, que diêm xì lên một tiếng rồi tắt ngấm.",
     sh(PH(x=540, pose='cam', expr='so', focus=True), bg=B, card=ban('QUE 1: TẮT', 44)), 'cang'),
    ("Que thứ hai gãy đôi, đầu diêm rơi xuống sông.",
     sh(PH(x=540, pose='cam', expr='so', focus=True), bg=B, card=ban('QUE 2: GÃY', 44)), 'cang'),
    ("Chín năm trên thuyền, gần nước, qua bao mùa nồm, hộp diêm đã ngấm hơi ẩm từ lâu mà anh không biết.",
     sh(PH(x=540, pose='cam', expr='buon', focus=True), bg=B), 'buon'),
    ("Tôi bảo Phong dừng lại: đừng quẹt que cuối trên thuyền, gió sông lớn, mui thuyền làm bằng tre và lá, một đốm lửa bay lên là cả con thuyền cháy theo cuốn sách.",
     sh(K(x=380, pose='chi', expr='so', talk=True), PH(x=740, pose='dung', expr='gian', flip=True), bg=B), 'cang'),
    ("Phong nhìn lên mái thuyền, nơi Lam đã rạch một đường dài mấy hôm trước, lá khô vẫn còn lòi ra, chỉ chờ một tàn lửa.",
     sh(PH(x=540, pose='dung', expr='so', focus=True), bg=B), 'cang'),
    ("Đốt thứ gì cũng phải lên bờ, chọn chỗ đất trống, có nồi đất để đựng, có sẵn xô nước bên cạnh.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg=B, card=pap('LÊN BỜ – ĐẤT TRỐNG', 'NỒI ĐẤT ĐỰNG', 'XÔ NƯỚC BÊN CẠNH', fs=36)), 'lang'),
    ("Ông Hổ nghe thế, lẳng lặng xách nồi cơm lên bờ, đổ cơm ra lá chuối, rồi đưa cái nồi đất cho tôi.",
     sh(HO(x=540, pose='cam', expr='buon', focus=True), bg='3d:ben_dem'), 'ket'),
    ("Ông bảo: nồi này nấu cơm chín năm rồi, hôm nay cho nó làm một việc lớn.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:ben_dem'), 'ket'),
    ("Rồi ông ngồi xuống ăn cơm trên lá chuối, vì ông bảo không thể để cơm nguội trong một đêm lịch sử.",
     sh(HO(x=540, pose='ngoi', expr='cuoi', focus=True), bg='3d:ben_dem'), 'ket'),
    # CẢNH 5 – LỬA TỪ BẾP
    ("Que diêm cuối cùng, Phong không quẹt nữa, anh cất lại vào hộp.",
     sh(PH(x=540, pose='cam', expr='gian', focus=True), bg='3d:ben_dem'), 'lang'),
    ("Lửa thì không thiếu: bếp than của ông Hổ vẫn còn đỏ, người thời này giữ lửa qua đêm bằng cách vùi than hồng dưới tro.",
     sh(HO(x=540, pose='cui', expr='gian', focus=True), bg='3d:ben_dem', card=ban('VÙI THAN HỒNG DƯỚI TRO – GIỮ LỬA QUA ĐÊM', 30)), 'lang'),
    ("Chín năm Phong giữ hộp diêm như giữ một mảnh của năm 2026, và đến lúc cần lửa thật, thứ cứu anh lại là cái bếp của năm 1084.",
     sh(PH(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:ben_dem'), 'lang'),
    ("Ông Hổ thổi than, nói: mấy thứ từ tương lai của các cậu, cứ đến lúc cần là tắt, chỉ có than của tôi là không phụ ai.",
     sh(HO(x=540, pose='cui', expr='cuoi', talk=True, focus=True), bg='3d:ben_dem'), 'ket'),
    ("Phong bật cười, lần đầu tiên trong đêm ấy, và Lam cũng khẽ cười theo.",
     sh(PH(x=380, pose='dung', expr='cuoi'), LA(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:ben_dem'), 'lang'),
    ("Theo bạn, người giữ cuốn sách nên được quyết định số phận của nó, hay tất cả mọi người cùng quyết định?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:ben_dem', card=dict(type='choice', a='LAM QUYẾT', b='CẢ NHÓM QUYẾT')), 'lang'),
    # CẢNH 6 – ĐỌC LẦN CUỐI
    ("Lam đứng trước nồi đất, tay vẫn không buông cuốn sách.",
     sh(LA(x=540, pose='cam', expr='buon', focus=True), bg='3d:ben_dem'), 'buon'),
    ("Rồi Lam nói câu mà tôi đã đọc trên mảnh giấy để lại trong phòng mình từ mấy hôm trước: tôi chỉ muốn đọc lại chương năm nay.",
     sh(LA(x=540, pose='cam', expr='buon', talk=True, focus=True), bg='3d:ben_dem', card=ban('“TÔI CHỈ MUỐN ĐỌC LẠI CHƯƠNG NĂM NAY”', 32)), 'buon'),
    ("Chỉ một lần nữa thôi, rồi tôi sẽ tự tay bỏ nó vào lửa.",
     sh(LA(x=540, pose='cam', expr='buon', talk=True, focus=True), bg='3d:ben_dem'), 'buon'),
    ("Phong nhìn tôi, tôi nhìn Ngọc Anh, và Ngọc Anh khẽ gật đầu.",
     sh(PH(x=280, pose='dung', expr='gian'), K(x=540, pose='dung', expr='gian'), NA(x=800, pose='dung', expr='gian', flip=True), bg='3d:ben_dem'), 'lang'),
    ("Lam ngồi bên bếp lửa, đọc thành tiếng, chậm rãi, từng dòng về cuộc bàn bạc ở trại Vĩnh Bình năm 1084, như đọc một lá thư của người đã khuất.",
     sh(LA(x=540, pose='ngoi', prop='so', expr='buon', talk=True, focus=True), bg='3d:ben_dem'), 'buon'),
    ("Sử chép rằng năm ấy hai bên ngồi lại để định đường biên, và mọi chuyện sẽ diễn ra đúng như thế, không thêm, không bớt.",
     sh(LA(x=540, pose='ngoi', prop='so', expr='buon', focus=True), bg='3d:ben_dem', card=ban('1084 – HAI BÊN NGỒI LẠI ĐỊNH ĐƯỜNG BIÊN', 30)), 'lang'),
    ("Đọc xong, Lam gấp sách lại, đặt tấm ảnh của mẹ vào túi áo, rồi đưa cuốn sách cho Phong.",
     sh(LA(x=380, pose='cam', expr='buon'), PH(x=740, pose='dung', expr='buon', flip=True), bg='3d:ben_dem'), 'buon'),
    ("Anh làm đi, Lam nói, tôi không đủ can đảm.",
     sh(LA(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:ben_dem'), 'buon'),
    ("Phong đặt cuốn sách vào nồi đất, ông Hổ gắp một viên than hồng bỏ lên, và những trang giấy của năm 2026 bắt đầu cong lại.",
     sh(PH(x=380, pose='cui', expr='buon'), HO(x=740, pose='cui', expr='buon', flip=True), bg='3d:ben_dem', card=ban('NỒI ĐẤT – XÔ NƯỚC BÊN CẠNH', 34)), 'buon'),
    ("Chúng tôi đứng quanh nồi lửa rất lâu, không ai nói gì, cho đến khi chỉ còn lại tro.",
     sh(K(x=280, pose='dung', expr='buon'), NA(x=540, pose='dung', expr='buon'), LA(x=800, pose='dung', expr='buon', flip=True), bg='3d:ben_dem'), 'buon'),
    ("Lam không khóc, Lam chỉ đứng thẳng, hai tay nắm chặt, như người đang tiễn một ai đó lên đường.",
     sh(LA(x=540, pose='dung', expr='buon', focus=True), bg='3d:ben_dem'), 'buon'),
    ("Ông Hổ đưa cho Lam nắm cơm cuối cùng trên lá chuối, thứ mà cả đời tôi chưa thấy ông nhường cho ai.",
     sh(HO(x=380, pose='cam', expr='buon'), LA(x=740, pose='dung', expr='buon', flip=True), bg='3d:ben_dem'), 'ket'),
    ("Tôi dội xô nước lên nồi tro, khói trắng bốc lên, tan vào đêm.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='3d:ben_dem'), 'lang'),
    ("Tôi khuấy đống tro bằng một que tre, dội thêm nước lần nữa, đợi đến khi sờ tay vào thành nồi thấy nguội hẳn mới thôi, vì than trong tro có thể âm ỉ đến sáng.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:ben_dem', card=ban('DỘI NƯỚC – KHUẤY – SỜ NGUỘI MỚI ĐI', 32)), 'lang'),
    ("Lúc quay lại thuyền, Lam dừng bước, nhìn xuống mặt sông đen thẫm, rồi hỏi một câu mà cả ba chúng tôi đều giật mình.",
     sh(LA(x=540, pose='dung', expr='gian', focus=True), bg=B), 'cang'),
    ("Các anh có để ý không, cả ba chúng ta đều rơi xuống sông, vào đúng mùa nước lớn?",
     sh(LA(x=540, pose='dung', expr='so', talk=True, focus=True), bg=B, card=ban('CẢ BA ĐỀU RƠI XUỐNG SÔNG MÙA NƯỚC LỚN', 30)), 'cang'),
    ("Theo bạn, điều đó là trùng hợp, hay là một cánh cửa, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg=B), 'ket'),
]

PARA_STARTS = ('Phong mở hộp diêm', 'Lam mở sách, lật đến trang cuối', 'Lam bảo: tôi đọc đi đọc lại', 'Phong quẹt que diêm thứ nhất', 'Que diêm cuối cùng, Phong', 'Lam đứng trước nồi đất')
CHOICE_STARTS = ('Theo bạn, người giữ cuốn sách',)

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
        end_next='TẬP 53: NGÀY HAI BÊN BÀN XONG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
