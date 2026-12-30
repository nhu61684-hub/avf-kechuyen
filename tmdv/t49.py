#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 49: Người bán giấy (MỞ HỒI 3 "NGƯỜI THỨ BA", dàn ý Claude đề xuất 28/12; chủ 30/12 18:56 "sao h k lên… tự động nữa à" = cứ tự làm tiếp).

Người thứ ba: LAM (HƯ CẤU, ~25 tuổi, năm 2026 chụp ảnh lũ trên sông vùng núi phía bắc, tỉnh dậy hè 1077 phía bên kia biên giới; bán giấy bút ở chợ biên).
Kiến thức: tấm pin mặt trời gập (callback Hổ "phơi nắng cho máy khỏe" t41); điện thoại kết nối trực tiếp với nhau trong vài chục bước, không cần cột sóng
→ giải thích mọi tin nhắn/vạch sóng trước đây (Lam luôn ở gần); bẫy chỉ nối chuông.
THẤT BẠI: bảng hai cột không thuyết phục được Lam ("anh chưa từng mất ai"); canh cửa nhưng Lam rạch mui thuyền lấy CUỐN SÁCH.
Có thật: chỉ nhắc đàm phán 1084 ở trại Vĩnh Bình (đã kiểm ≥2 nguồn ở t44, t48); không nêu tên, không nói nội dung đàm phán.
"""
import json, sys

EP = 49
JOB = 'tmdv-t49'
TITLE = 'Người bán giấy'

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

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, ở một khu chợ biên năm 1084, tôi ngồi đối diện người thứ ba đến từ thời của mình.",
     sh(K(x=330, pose='ngoi', expr='gian'), LA(x=740, pose='ngoi', expr='cuoi', flip=True), bg='3d:trai_tong_ngay', label='CHỢ BIÊN – NĂM 1084'), 'cang'),
    ("Tập trước, sau bảy năm chờ đợi, người bán giấy viết chữ in hoa ngẩng lên và nói: chào anh Khải, tôi chờ anh bảy năm rồi.",
     sh(LA(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:trai_tong_ngay', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – LAM
    ("Người ấy tên Lam, chừng hai mươi lăm tuổi, nói tiếng Việt của năm 2026 nhanh và gọn, như người quen nói chuyện qua điện thoại.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay', card=ban('LAM', 50)), 'cang'),
    ("Lam kể, năm 2026 Lam đi chụp ảnh lũ trên một con sông ở vùng núi phía bắc, trượt chân, và tỉnh dậy vào mùa hè năm 1077, ngay sau khi quân Tống rút.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'buon'),
    ("Lam rơi xuống phía bên kia biên giới, sống bảy năm giữa những người nói tiếng Hán, học viết, học buôn, học cách không để ai biết mình là ai.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Lam bảo, bảy năm ấy Lam chỉ có một người để nói chuyện bằng tiếng mẹ đẻ, là chính mình, mỗi đêm, trước khi ngủ.",
     sh(LA(x=540, pose='ngoi', expr='buon', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'buon'),
    ("Phong hỏi câu mà cả ba chúng tôi đều muốn hỏi: vậy những tin nhắn ấy, làm sao bạn gửi được, khi ở đây không có một cột sóng nào?",
     sh(PH(x=380, pose='dung', expr='gian', talk=True), LA(x=740, pose='ngoi', expr='cuoi', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Lam mở một cái túi vải, lấy ra một tấm mỏng màu đen, gập làm tư, bóng như mặt nước.",
     sh(LA(x=540, pose='cam', expr='gian', focus=True), bg='3d:trai_tong_ngay', card=ban('TẤM PIN MẶT TRỜI GẬP', 40)), 'cang'),
    ("Một tấm pin mặt trời gập, loại người ta mang đi cắm trại, trải ra phơi nắng là sạc được điện thoại.",
     sh(LA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Ông Hổ trố mắt, rồi quay sang tôi, giọng đầy tự hào: thấy chưa, ta đã bảo phơi nắng cho máy khỏe mà.",
     sh(HO(x=380, pose='chi', expr='cuoi', talk=True), K(x=740, pose='dung', expr='so', flip=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Bảy năm trước ông nói câu ấy, tôi đã suýt cười, giờ thì tôi phải cúi đầu nhận thua.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    # CẢNH 2 – BÍ MẬT TIN NHẮN
    ("Lam cười lần đầu tiên, bảo ở bên kia biên giới cũng có một ông lão nói y như thế, và ông ấy cũng phơi điện thoại cạnh nong lúa.",
     sh(LA(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    ("Còn chuyện tin nhắn, Lam bảo, không cần cột sóng nếu hai chiếc điện thoại ở đủ gần nhau.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'lang'),
    ("Điện thoại có thể nói chuyện thẳng với nhau, như hai người gọi nhau qua bờ ao, nhưng chỉ trong vài chục bước chân, xa hơn là không nghe thấy.",
     sh(LA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay', card=pap('KHÔNG CẦN CỘT SÓNG', 'MÁY NÓI THẲNG VỚI MÁY', 'CHỈ VÀI CHỤC BƯỚC', fs=36)), 'lang'),
    ("Tôi nghe xong, lạnh cả gáy.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Vạch sóng ở bến Đông, dòng chữ thiết bị ở gần dưới năm mươi mét, tin nhắn trên đê, tin nhắn sau con đê làng.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:trai_tong_ngay', card=pap('BẾN ĐÔNG: < 50 MÉT', 'TRÊN ĐÊ: TIN NHẮN', 'ĐÊ LÀNG: TIN NHẮN', fs=36)), 'cang'),
    ("Mỗi lần như thế, Lam đều đứng cách chúng tôi chưa đầy trăm bước.",
     sh(K(x=330, pose='dung', expr='so'), LA(x=740, pose='ngoi', expr='cuoi', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Người huýt sáo trên chiếc thuyền không đèn năm 1077 là Lam, người viết thư cho Ngọc Anh là Lam, người lục phòng tôi đêm rằm cũng là Lam.",
     sh(LA(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Lam không chối điều nào, chỉ nói: tôi cần biết anh là người thế nào, trước khi nhờ anh một việc.",
     sh(LA(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Lam bảo đã đọc hết những gì tôi viết trong sổ đêm hôm ấy, rồi trả lại nguyên chỗ cũ, chỉ không ngờ cuốn sổ thật lại nằm trong tráp của Ngọc Anh.",
     sh(LA(x=380, pose='ngoi', expr='cuoi', talk=True), NA(x=740, pose='ngoi', expr='gian', flip=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ngọc Anh siết chặt cái tráp sổ trong lòng, nhìn Lam như nhìn kẻ đã vào nhà mình bằng cửa sau.",
     sh(NA(x=540, pose='ngoi', prop='so', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Ông Hổ thì thầm hỏi tôi, cái tấm phơi nắng kia có bán không, ông muốn mua một tấm về phơi cho cái nồi cơm.",
     sh(HO(x=540, pose='ngoi', expr='gian', talk=True, focus=True), bg='3d:trai_tong_ngay'), 'ket'),
    # CẢNH 3 – YÊU CẦU CỦA LAM
    ("Tối hôm ấy, Lam mời chúng tôi vào căn lều sau sạp giấy, thắp một ngọn đèn dầu, và nói ra điều mình muốn.",
     sh(LA(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong', label='TỐI – LỀU CỦA LAM'), 'cang'),
    ("Lam muốn cuộc đàm phán ở trại Vĩnh Bình mùa hè này thất bại.",
     sh(LA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong', card=ban('“TÔI MUỐN ĐÀM PHÁN THẤT BẠI”', 38)), 'cang'),
    ("Cả lều im phăng phắc, chỉ còn tiếng côn trùng ngoài kia.",
     sh(K(x=300, pose='dung', expr='so'), NA(x=540, pose='dung', expr='so'), PH(x=800, pose='dung', expr='so', flip=True), bg='3d:trai_tong'), 'cang'),
    ("Lam kể, năm 2026, ở đúng con sông vùng biên ấy, có một người Lam thương đã mất trong trận lũ, ở một chỗ mà ranh giới được vạch ra từ những cuộc bàn bạc rất xa xưa.",
     sh(LA(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:trai_tong'), 'buon'),
    ("Lam tin rằng nếu ranh giới năm 1084 bị vạch khác đi, con đường, cây cầu, ngôi làng nghìn năm sau cũng sẽ khác, và người ấy sẽ không đứng ở chỗ đó vào ngày hôm ấy.",
     sh(LA(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:trai_tong'), 'buon'),
    ("Tôi hiểu nỗi đau ấy, nhưng tôi không hiểu được phép tính ấy.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong'), 'buon'),
    ("Tôi nói: một cuộc đàm phán thất bại không chỉ đổi một con đường, nó có thể đổi số phận của cả một vùng đất, của hàng nghìn người đang sống ngay lúc này.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:trai_tong'), 'cang'),
    ("Và không ai biết chắc người mình thương có được cứu hay không, chỉ biết chắc là sẽ có những người khác mất đi thứ họ đang có.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong'), 'cang'),
    ("Phong, người từng muốn đặt cược theo sử, nói thêm, giọng rất nhỏ: tôi đã thử đổi một thứ bé hơn nhiều, một con đê làng, và suýt làm vỡ nó.",
     sh(PH(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:trai_tong'), 'buon'),
    ("Lam nhìn hai chúng tôi rất lâu, rồi hỏi: vậy các anh định đứng nhìn, khi biết trước mọi chuyện sao?",
     sh(LA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong'), 'cang'),
    ("Ngọc Anh trả lời thay tôi: người ở thời này không biết trước gì cả, mà họ vẫn sống, vẫn đắp đê, vẫn đi đàm phán, sao các người lại sợ không biết trước?",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong'), 'lang'),
    ("Nếu là bạn, biết trước một chuyện buồn sẽ xảy ra nghìn năm sau, bạn có đổi quá khứ không?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong', card=dict(type='choice', a='CÓ, ĐỔI', b='KHÔNG ĐỔI')), 'lang'),
    # CẢNH 4 – THẤT BẠI THUYẾT PHỤC
    ("Tôi đã nghĩ mình có thể thuyết phục Lam, như đã từng thuyết phục các tướng bằng một cái bảng hai cột.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:trai_tong'), 'lang'),
    ("Tôi kẻ bảng: những gì có thể được, và những gì chắc chắn mất, nếu cuộc đàm phán thất bại.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:trai_tong', card=dict(type='table', cols=['', 'CÓ THỂ ĐƯỢC', 'CHẮC MẤT'], rows=[['LAM', '1 NGƯỜI?', '–'], ['VÙNG BIÊN', '?', 'ĐẤT, YÊN ỔN'], ['DÂN', '?', 'NHIỀU']], hl=1)), 'lang'),
    ("Lam đọc xong, gấp tờ giấy lại, và nói một câu khiến cái bảng của tôi trở nên vô dụng.",
     sh(LA(x=540, pose='cam', prop='giay', expr='buon', focus=True), bg='3d:trai_tong'), 'buon'),
    ("Anh tính đúng, nhưng anh chưa từng mất ai.",
     sh(LA(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:trai_tong', card=ban('“ANH CHƯA TỪNG MẤT AI.”', 42)), 'buon'),
    ("Tôi nhớ đến bố mẹ tôi ở năm 2026, những người có lẽ đã chờ tôi suốt chín năm nay, và tôi không chắc Lam nói đúng hay sai.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong'), 'buon'),
    ("Tôi không đáp được.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong'), 'buon'),
    ("Có những thứ không nằm trong bảng nào, và người đang đau thì không đọc bảng.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:trai_tong'), 'buon'),
    ("Lam đứng dậy, nói rằng sẽ không làm hại ai trong chúng tôi, nhưng cũng sẽ không dừng lại.",
     sh(LA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:trai_tong'), 'cang'),
    ("Rồi Lam thổi tắt đèn, và khi chúng tôi bước ra ngoài, Lam đã không còn ở đó.",
     sh(K(x=330, pose='dung', expr='so'), NA(x=740, pose='dung', expr='so', flip=True), bg='3d:trai_tong'), 'cang'),
    ("Ông Hổ đi một vòng quanh lều, không thấy người đâu, chỉ thấy một cái bánh nếp Lam để lại trên bàn, và ông ăn luôn, bảo là để giữ vật chứng.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:trai_tong'), 'ket'),
    # CẢNH 5 – CANH THUYỀN
    ("Đêm ấy, Phong không ngủ.",
     sh(PH(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:de_song_dem', label='ĐÊM – THUYỀN CỦA PHONG'), 'cang'),
    ("Cuốn sách lịch sử vẫn nằm dưới khoang thuyền của anh, cuốn sách chép rõ cuộc đàm phán năm nay sẽ diễn ra thế nào, ai nói gì, kết quả ra sao.",
     sh(PH(x=540, pose='ngoi', expr='so', focus=True), bg='3d:de_song_dem', card=ban('CUỐN SÁCH – DƯỚI KHOANG THUYỀN', 36)), 'cang'),
    ("Nếu Lam muốn phá cuộc đàm phán, thứ Lam cần nhất chính là nó.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Chúng tôi chia nhau canh, mỗi người một canh giờ, ông Hổ xin canh đầu tiên vì canh đầu thì chưa buồn ngủ.",
     sh(HO(x=380, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='gian', flip=True), bg='3d:de_song_dem'), 'ket'),
    ("Tôi đề nghị buộc một sợi chỉ mảnh ngang lối xuống khoang, đầu chỉ nối với cái chuông đồng nhỏ của Phong, ai bước qua là chuông kêu.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song_dem', card=pap('SỢI CHỈ NGANG LỐI', 'NỐI CHUÔNG ĐỒNG', '→ AI QUA LÀ KÊU', fs=36)), 'lang'),
    ("Đến canh hai, chuông kêu một tiếng.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:de_song_dem'), 'cang'),
    ("Chúng tôi lao xuống, thì thấy ông Hổ đang ngồi giữa lối, tay cầm sợi chỉ, mồm nhai bánh, ông bảo ông đi kiếm cái gì ăn đêm.",
     sh(HO(x=540, pose='ngoi', expr='so', talk=True, focus=True), bg='3d:de_song_dem'), 'ket'),
    ("Phong thở phào, buộc lại sợi chỉ, cả thuyền cười, rồi lại im.",
     sh(PH(x=380, pose='cui', expr='cuoi'), HO(x=740, pose='ngoi', expr='cuoi', flip=True), bg='3d:de_song_dem'), 'ket'),
    ("Ngọc Anh bắt ông hứa từ giờ đến sáng không ăn gì nữa, ông hứa, và ông giữ lời được gần một canh giờ.",
     sh(NA(x=380, pose='dung', expr='cuoi', talk=True), HO(x=740, pose='ngoi', expr='buon', flip=True), bg='3d:de_song_dem'), 'ket'),
    ("Đến canh tư, chuông không kêu, không có tiếng động nào, chỉ có tiếng nước vỗ mạn thuyền.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), bg='3d:de_song_dem'), 'cang'),
    # CẢNH 6 – CUỐN SÁCH BIẾN MẤT
    ("Sáng ra, Phong mở khoang.",
     sh(PH(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song', label='SÁNG'), 'cang'),
    ("Sợi chỉ vẫn còn nguyên, cái chuông vẫn đứng yên.",
     sh(K(x=540, pose='cui', expr='gian', focus=True), bg='3d:de_song'), 'cang'),
    ("Nhưng cái hộp gỗ đựng cuốn sách thì trống rỗng.",
     sh(PH(x=540, pose='cam', expr='so', focus=True), bg='3d:de_song', card=ban('HỘP GỖ TRỐNG RỖNG', 44)), 'cang'),
    ("Kẻ trộm không đi qua lối xuống khoang, mà rạch một khe nhỏ trên mái mui thuyền, ngay phía trên cái hộp, khe vừa một bàn tay.",
     sh(K(x=540, pose='chi', expr='so', focus=True), bg='3d:de_song'), 'cang'),
    ("Chúng tôi canh cửa, còn Lam thì lấy từ trên mái, như đêm rằm bảy năm trước, khi Lam vào phòng tôi bằng cửa sau.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:de_song'), 'buon'),
    ("Trong hộp, thay cho cuốn sách, là một mảnh giấy chữ in hoa.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:de_song'), 'cang'),
    ("Tôi xin lỗi, tôi không làm hại ai, tôi chỉ muốn đọc lại chương năm nay một lần nữa.",
     sh(K(x=540, pose='cam', prop='giay', expr='so', focus=True), bg='3d:de_song', card=ban('“TÔI CHỈ MUỐN ĐỌC LẠI CHƯƠNG NĂM NAY.”', 32)), 'cang'),
    ("Phong đứng lặng, tay nắm chặt cái hộp rỗng: tôi giữ nó bảy năm, chưa dám đốt, và đó là lỗi của tôi.",
     sh(PH(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:de_song'), 'buon'),
    ("Phía xa, cờ trại Vĩnh Bình vẫn bay, cuộc đàm phán chưa bắt đầu, và giờ Lam đã cầm trong tay bản đồ của mọi chuyện sắp xảy ra.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'cang'),
    ("Theo bạn, Lam sẽ dùng cuốn sách để làm gì, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:trai_tong_ngay'), 'ket'),
]

PARA_STARTS = ('Người ấy tên Lam', 'Còn chuyện tin nhắn, Lam bảo', 'Tối hôm ấy, Lam mời', 'Tôi đã nghĩ mình có thể thuyết phục', 'Đêm ấy, Phong không ngủ', 'Sáng ra, Phong mở khoang')
CHOICE_STARTS = ('Nếu là bạn, biết trước',)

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
        end_next='TẬP 50: CHƯƠNG NĂM 1084', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
