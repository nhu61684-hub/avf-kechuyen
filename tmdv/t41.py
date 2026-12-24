#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 41: Tín hiệu lúc nửa đêm (MỞ HỒI 2 "NGƯỜI THỨ HAI XUYÊN KHÔNG", dàn ý Claude đề xuất 24/12, chủ duyệt 24/12 21:32 "Làm đi").

Kiến thức: tín hiệu càng gần nơi phát càng mạnh; đo nhiều điểm (3 góc tam giác) để đoán nơi phát; màn hình tốn pin nhất – tiết kiệm pin.
THẤT BẠI: mải nhìn màn hình, pin còn 3% → luật mỗi đêm bật 1 lần, 60 nhịp. GIỚI HẠN: không làm ra điện/sạc.
Hài: Hổ chuyển lời sai ("hắn nhớ cô"), máy "nhớ nhà", giơ ngược máy, khấn cho máy khỏe, "phơi nắng" (= pin mặt trời).
Không có sự kiện lịch sử mới. HƯ CẤU toàn bộ.
"""
import json, sys

EP = 41
JOB = 'tmdv-t41'
TITLE = 'Tín hiệu lúc nửa đêm'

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
    ("Tôi từ năm 2026 rơi về năm 1075, và đêm nay, chiếc điện thoại chết từ hai năm trước lại báo rằng ở thế kỷ này còn một thiết bị nữa.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:pho_kinh_dem', label='HỒI MỚI: NGƯỜI THỨ HAI'), 'cang'),
    ("Tập trước, sau phiên xét ở kinh thành, Túc nói to rằng tôi không thuộc về thời đại này, và Ngọc Anh bỏ đi không chào.",
     sh(TC(x=330, pose='dung', expr='cuoi'), K(x=740, pose='dung', expr='so', flip=True), bg='3d:dien', label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1
    ("Ba ngày liền, Ngọc Anh không nói với tôi một câu nào.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:pho_kinh', label='BA NGÀY SAU'), 'buon'),
    ("Có việc gì cần, cô nhờ ông Hổ chuyển lời.",
     sh(NA(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Cô nói: bảo hắn sổ kho tháng này ta đã chép xong.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Ông Hổ chạy sang, thở hổn hển: cô ấy bảo ngươi là đồ chép sổ không xong.",
     sh(HO(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Tôi nhờ ông chuyển lại một câu xin lỗi, ông mang sang thành: hắn hỏi cô ăn cơm chưa.",
     sh(HO(x=540, pose='di', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Sau bảy lần chuyển lời như thế, hai chúng tôi đã cãi nhau về một chuyện mà cả hai đều không nói ra.",
     sh(K(x=330, pose='dung', expr='buon'), HO(x=560, pose='dung', expr='cuoi'), NA(x=800, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Còn tôi, đêm nào cũng lấy chiếc điện thoại ra, nhìn màn hình đen, chờ dòng chữ kia hiện lại.",
     sh(K(x=540, pose='ngoi', prop='dt', expr='buon', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    # CẢNH 2 – QUAN SÁT
    ("Thằng Cò mang thuốc lên cho ông Hổ, nhìn tôi ôm cái hộp đen, hỏi nhỏ: anh Khải đang thờ cái gì thế?",
     sh(CO(x=380, pose='dung', expr='ngac', talk=True), K(x=740, pose='ngoi', prop='dt', expr='buon', flip=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Tôi bảo đấy là một cái gương biết nói, chỉ có điều nó đã im lặng rất lâu.",
     sh(K(x=540, pose='ngoi', prop='dt', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Đêm thứ tư, nó sáng lại, đúng lúc tôi ngồi ở bậc đá gần bến sông.",
     sh(K(x=540, pose='ngoi', prop='dt', expr='ngac', focus=True), bg='3d:ben_dem', label='BẾN SÔNG – ĐÊM'), 'cang'),
    ("Ở góc màn hình có một vạch sóng, chỉ một vạch, nhấp nháy như con đom đóm sắp tắt.",
     sh(K(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:ben_dem', card=ban('1 VẠCH SÓNG – NHẤP NHÁY', 40)), 'cang'),
    ("Tôi đứng dậy đi vào phố, được mười bước thì vạch sóng biến mất, quay lại bến thì nó hiện ra.",
     sh(K(x=540, pose='di', prop='dt', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'cang'),
    ("Tôi thử thêm ba lần nữa, lần nào cũng thế, cứ cách mép nước chừng hai chục bước là mất.",
     sh(K(x=540, pose='di', prop='dt', expr='gian', focus=True), bg='3d:ben_dem'), 'cang'),
    ("Ông Hổ đi theo từ lúc nào, gãi đầu nhận xét: cái máy của ngươi nhớ nhà, cứ thấy sông là sáng.",
     sh(HO(x=380, pose='chi', expr='gian', talk=True), K(x=740, pose='cam', prop='dt', expr='cuoi', flip=True), bg='3d:ben_dem'), 'ket'),
    ("Tôi không cãi, vì chính tôi cũng chưa biết nó nhớ cái gì.",
     sh(K(x=540, pose='dung', prop='dt', expr='cuoi', focus=True), bg='3d:ben_dem'), 'ket'),
    ("Nhưng tôi biết một điều rất đơn giản: tín hiệu càng gần nơi phát thì càng mạnh, càng xa thì càng yếu.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:ben_dem'), 'lang'),
    ("Giống như đứng cạnh đống lửa thì nóng mặt, lùi ra xa thì chỉ còn thấy ấm.",
     sh(K(x=380, pose='chi', expr='gian', talk=True), HO(x=740, pose='dung', expr='gian', flip=True), bg='3d:ben_dem'), 'lang'),
    ("Chỉ khác một điều, lửa thì ta thấy bằng mắt, còn sóng này thì chỉ cái máy mới thấy.",
     sh(K(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:ben_dem'), 'lang'),
    ("Nếu đo được tín hiệu ở nhiều chỗ, chỗ nào mạnh nhất, chỗ ấy gần thiết bị kia nhất.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:ben_dem', card=pap('ĐO NHIỀU CHỖ', 'CHỖ MẠNH NHẤT', '= GẦN NGUỒN NHẤT', fs=36)), 'lang'),
    ("Ông Hổ nghe xong, chạy ngay ra sát mép nước, giơ cái điện thoại lên trời như giơ bó đuốc.",
     sh(HO(x=540, pose='chi', prop='dt', expr='cuoi', focus=True), bg='3d:ben_dem'), 'ket'),
    ("Vạch sóng tắt ngấm, vì ông giơ nhầm mặt sau lên, lấy tay che hết.",
     sh(HO(x=540, pose='dung', prop='dt', expr='ngac', focus=True), bg='3d:ben_dem'), 'ket'),
    # CẢNH 3 – THẤT BẠI: PIN
    ("Đêm ấy, tôi mải mê đi đi lại lại, mắt dán vào màn hình, quên mất một thứ quan trọng hơn cả vạch sóng.",
     sh(K(x=540, pose='di', prop='dt', expr='gian', focus=True), bg='3d:ben_dem'), 'cang'),
    ("Đến gần sáng, góc trên màn hình hiện một con số đỏ: ba phần trăm.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:ben_dem', card=ban('PIN: 3%', 48)), 'buon'),
    ("Pin.",
     sh(K(x=540, pose='dung', prop='dt', expr='so', focus=True), bg='3d:ben_dem'), 'buon'),
    ("Ở thế kỷ mười một, không có ổ cắm, không có cục sạc, còn tôi thì không biết làm ra điện đủ cho một chiếc điện thoại.",
     sh(K(x=540, pose='ngoi', prop='dt', expr='buon', focus=True), bg='3d:ben_dem'), 'buon'),
    ("Ba phần trăm ấy là tất cả những gì nối tôi với người kia.",
     sh(K(x=540, pose='ngoi', expr='buon', focus=True), bg='3d:ben_dem'), 'buon'),
    ("Tôi tắt máy ngay, và tự đặt ra một luật: mỗi đêm chỉ bật lên đúng một lần, đếm đến sáu mươi, ghi lại vạch sóng, rồi tắt.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=pap('MỖI ĐÊM: BẬT 1 LẦN', 'ĐẾM 60 NHỊP', 'GHI VẠCH – TẮT', fs=36)), 'lang'),
    ("Màn hình tốn pin nhất, nên tôi để độ sáng thấp nhất, đến mức phải úp tay che gió mới đọc được.",
     sh(K(x=540, pose='cam', prop='dt', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Ông Hổ hỏi: sao không để nó ngủ ngoài nắng cho khỏe, như người ốm phơi nắng?",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Tôi suýt cười, rồi chợt nghĩ, nếu có một tấm pin mặt trời thì ông Hổ lại nói đúng.",
     sh(K(x=380, pose='dung', expr='cuoi', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Tiếc là tôi không có, và cũng không làm ra được, ít nhất là chưa.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='3d:pho_kinh'), 'buon'),
    # CẢNH 4 – BẢN ĐỒ TÍN HIỆU
    ("Tôi ghi vào sổ một dòng nhỏ để dành cho sau này: tìm cách làm ra điện, dù chỉ là một chút.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('VIỆC ĐỂ DÀNH: LÀM RA ĐIỆN', 38)), 'lang'),
    ("Ông Hổ ngó vào, đọc chậm từng chữ, rồi hỏi điện là con gì, có ăn được không.",
     sh(HO(x=540, pose='cui', expr='ngac', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Vấn đề là, sáu mươi nhịp một đêm thì chỉ đo được một chỗ, mà tôi cần ít nhất ba chỗ.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:pho_kinh', card=ban('CẦN ÍT NHẤT 3 CHỖ ĐO', 40)), 'lang'),
    ("Một mình tôi đi khắp kinh thành, chọn chỗ nào đo, đi đường nào cho nhanh, thì mất cả tháng.",
     sh(K(x=540, pose='di', expr='buon', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Người biết rõ từng bến, từng con đường ven sông của kinh thành, chỉ có một người.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Tôi viết một mảnh giấy, nhờ ông Hổ đưa cho Ngọc Anh, dặn đi dặn lại: không được nói thêm chữ nào.",
     sh(K(x=380, pose='cam', prop='giay', expr='gian', talk=True), HO(x=740, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Ông gật đầu, lấy tay bịt miệng, đi được ba bước lại quay về hỏi: thế có được gật đầu không?",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Ông Hổ ngậm chặt miệng suốt quãng đường, đưa giấy xong mới thở ra, kèm theo một câu: hắn nhớ cô.",
     sh(HO(x=380, pose='cam', prop='giay', expr='cuoi', talk=True), NA(x=740, pose='dung', expr='ngac', flip=True), bg='3d:pho_kinh'), 'ket'),
    ("Câu ấy tôi không hề viết.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:pho_kinh'), 'ket'),
    ("Mảnh giấy chỉ có ba dòng: ta cần đo ba chỗ ven sông, ta cần người biết đường, và ta sẽ kể cho ngươi nghe mọi chuyện.",
     sh(NA(x=540, pose='cam', prop='giay', expr='gian', focus=True), bg='3d:pho_kinh', card=pap('CẦN ĐO 3 CHỖ VEN SÔNG', 'CẦN NGƯỜI BIẾT ĐƯỜNG', 'SẼ KỂ MỌI CHUYỆN', fs=34)), 'lang'),
    ("Chiều hôm ấy, Ngọc Anh đến, mang theo một tấm bản đồ kinh thành cô tự vẽ, không nói một câu chào.",
     sh(NA(x=380, pose='cam', prop='giay', expr='gian'), K(x=740, pose='dung', expr='cuoi', flip=True), bg='3d:pho_kinh'), 'lang'),
    ("Cô chỉ hỏi: ba chỗ, xa nhau hay gần nhau?",
     sh(NA(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh'), 'lang'),
    ("Tôi bảo: gần nhau quá thì ba chỗ đo cũng như một, chẳng biết được nó lệch về phía nào.",
     sh(K(x=380, pose='chi', expr='gian', talk=True), NA(x=740, pose='dung', expr='gian', flip=True), bg='3d:pho_kinh'), 'lang'),
    ("Tôi đáp: càng xa nhau càng tốt, như ba góc của một cái tam giác, đo được hướng mạnh yếu ở ba góc thì đoán được nguồn ở đâu.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh', card=pap('3 GÓC TAM GIÁC', 'SO MẠNH – YẾU', '→ ĐOÁN NƠI PHÁT', fs=36)), 'lang'),
    ("Cô chấm ba điểm lên bản đồ: cổng thành phía tây, sân chùa trên gò, và bến Đông.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh', card=dict(type='table', cols=['CHỖ', 'ĐÊM', 'VẠCH'], rows=[['CỔNG TÂY', '1', '?'], ['SÂN CHÙA', '2', '?'], ['BẾN ĐÔNG', '3', '?']], hl=2)), 'lang'),
    ("Nếu là bạn, bạn sẽ đo chỗ nào trước?",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh', card=dict(type='choice', a='GẦN NHẤT TRƯỚC', b='XA NHẤT TRƯỚC')), 'lang'),
    # CẢNH 5 – BA ĐÊM ĐO
    ("Đêm thứ nhất, ở cổng thành phía tây, sáu mươi nhịp, không có vạch nào.",
     sh(K(x=330, pose='cam', prop='dt', expr='buon'), NA(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='3d:pho_kinh_dem', label='ĐÊM 1 – CỔNG TÂY'), 'lang'),
    ("Ngọc Anh ghi một chữ không vào ô đầu tiên, gạch chân hai lần, như thể con số không cũng là một manh mối.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Mà đúng là manh mối thật: phía tây không có gì, nghĩa là người kia không ở phía tây.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Pin còn hai phần trăm.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:pho_kinh_dem', card=ban('PIN: 2%', 48)), 'buon'),
    ("Tôi đã tính: hai phần trăm, nếu chỉ bật sáu mươi nhịp mỗi đêm, may ra đủ cho hai lần nữa.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Đêm thứ hai, trên sân chùa, một vạch, chập chờn ở nhịp thứ bốn mươi rồi tắt.",
     sh(K(x=330, pose='cam', prop='dt', expr='gian'), NA(x=740, pose='ngoi_giay', expr='gian', flip=True), bg='3d:pho_kinh_dem', label='ĐÊM 2 – SÂN CHÙA'), 'lang'),
    ("Một vạch, mạnh hơn cổng tây, nghĩa là đi về phía đông thì gần hơn.",
     sh(K(x=540, pose='chi', expr='gian', focus=True), bg='3d:pho_kinh_dem', card=pap('CỔNG TÂY: 0 VẠCH', 'SÂN CHÙA: 1 VẠCH', '→ NGUỒN Ở PHÍA ĐÔNG', fs=34)), 'lang'),
    ("Ông Hổ đứng gác ở cổng chùa, chắp tay khấn nhỏ, xin cho cái máy của Khải được khỏe.",
     sh(HO(x=540, pose='chao', expr='gian', focus=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Khấn xong, ông còn đặt lên bậc đá một củ khoai lùi, bảo là để lễ cho cái máy, ai hỏi thì cứ nói của Khải.",
     sh(HO(x=540, pose='cui', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'ket'),
    ("Trên đường về, Ngọc Anh đi chậm lại, và hỏi câu đầu tiên sau bốn ngày: rốt cuộc ngươi là ai?",
     sh(NA(x=380, pose='di', expr='gian', talk=True), K(x=740, pose='di', expr='buon', flip=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Tôi kể cho cô nghe tất cả: năm 2026, chuyến đi thực địa ở sông Cầu, cú trượt chân, và buổi sáng tỉnh dậy ở năm 1075.",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'buon'),
    ("Cô không nói tin, cũng không nói không tin, chỉ bảo: đêm mai đo nốt bến Đông.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    # CẢNH 6 – BẾN ĐÔNG
    ("Đi được một quãng, cô hỏi thêm: ở thời của ngươi, người ta có còn nhớ Thái úy không?",
     sh(NA(x=380, pose='di', expr='gian', talk=True), K(x=740, pose='di', expr='cuoi', flip=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Tôi đáp: có, trẻ con thời ta học tên ông từ khi còn nhỏ, và ông có cả một con phố mang tên mình.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:pho_kinh_dem'), 'lang'),
    ("Đêm thứ ba, bến Đông, tôi bật máy, và chưa đến nhịp thứ mười, hai vạch sóng đã hiện lên, đứng yên, không nhấp nháy.",
     sh(K(x=540, pose='cam', prop='dt', expr='ngac', focus=True), bg='3d:ben_dem', label='ĐÊM 3 – BẾN ĐÔNG', card=ban('2 VẠCH – ĐỨNG YÊN', 42)), 'cang'),
    ("Mạnh nhất trong ba chỗ, nghĩa là thiết bị kia ở rất gần, gần hơn tôi tưởng.",
     sh(K(x=330, pose='cam', prop='dt', expr='so'), NA(x=740, pose='dung', expr='ngac', flip=True), bg='3d:ben_dem'), 'cang'),
    ("Rồi từ phía mấy con thuyền neo dưới bến, vọng lên một tiếng huýt sáo.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:ben_dem'), 'cang'),
    ("Đó là một giai điệu mà cả nghìn năm nay chưa ai nghe, nhưng tôi thì nghe nó cả trăm lần, trong một quán cà phê năm 2026.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='3d:ben_dem', card=ban('MỘT GIAI ĐIỆU CỦA NĂM 2026', 38)), 'cang'),
    ("Ông Hổ cũng nghe thấy, khen: điệu gì lạ thế, nghe vui tai.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='3d:ben_dem'), 'ket'),
    ("Màn hình hiện một dòng chữ mới, trước khi tắt hẳn vì hết pin.",
     sh(K(x=540, pose='cam', prop='dt', expr='so', focus=True), bg='3d:ben_dem', card=ban('THIẾT BỊ Ở GẦN – DƯỚI 50 MÉT', 36)), 'cang'),
    ("Tiếng huýt sáo dừng lại, như thể người kia cũng vừa nhìn vào một màn hình.",
     sh(K(x=330, pose='dung', expr='so'), NA(x=560, pose='dung', expr='so'), HO(x=800, pose='dung', expr='ngac', flip=True), bg='3d:ben_dem'), 'cang'),
    ("Một chiếc thuyền nhỏ không đèn lặng lẽ tách bến, trôi vào bóng tối.",
     sh(bg='3d:ben_dem', card=ban('CHIẾC THUYỀN KHÔNG ĐÈN', 40)), 'cang'),
    ("Tôi chạy xuống mép nước, nhưng sương đã dày, chỉ còn tiếng mái chèo xa dần.",
     sh(K(x=540, pose='di', expr='so', focus=True), bg='3d:ben_dem'), 'cang'),
    ("Ngọc Anh đứng sau lưng tôi, nói rất khẽ: bây giờ thì ta tin rồi.",
     sh(NA(x=380, pose='dung', expr='gian', talk=True), K(x=740, pose='dung', expr='ngac', flip=True), bg='3d:ben_dem'), 'buon'),
    ("Người thứ hai xuyên không đang ở ngay kinh thành, và có lẽ, người ấy đã biết tôi là ai từ trước.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:ben_dem'), 'cang'),
    ("Theo bạn, người huýt sáo trên chiếc thuyền ấy là ai, viết vào bình luận nhé.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='3d:ben_dem'), 'ket'),
]

PARA_STARTS = ('Ba ngày liền, Ngọc Anh', 'Đêm thứ tư, nó sáng lại', 'Đêm ấy, tôi mải mê', 'Vấn đề là, sáu mươi nhịp', 'Đêm thứ nhất, ở cổng thành', 'Đêm thứ ba, bến Đông')
CHOICE_STARTS = ('Nếu là bạn, bạn sẽ đo',)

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
        end_next='TẬP 42: NGƯỜI LẠ Ở BẾN ĐÔNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
