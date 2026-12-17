#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 29: Đường về không có Google Maps (KỊCH BẢN CHỦ 16/12, KHỔ DÀI ~6 phút).
(TITLE trên băng hình rút gọn "Đường về không có bản đồ" cho vừa khung; caption giữ tên chủ đặt.)

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: lệnh rút quân; phân loại thương binh (Cò + túi lá cây); bản đồ trên tấm da;
bài toán lương; Hổ dẫn đường lạc vào làng lạ; dấu vết đội thuyền (người buộc dây vòng kép).

CÓ THẬT (≥ 2 nguồn):
- Sau khi hạ Khâm, Liêm, Ung (đầu 1076), quân Lý kéo về nước, quân Tống không dám đuổi theo.
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập" (dẫn lời bàn "khi kéo quân về địch không dám đuổi theo"); en.wikipedia "Military history of the Song dynasty" / "Lý–Song War".
- KHOA HỌC: phân loại thương binh theo mức cần chăm sóc; cố định chỗ đau bằng nẹp tre, giữ ấm; tính lương = số người × số ngày × khẩu phần; chia tải theo sức.
HƯ CẤU: mọi lời thoại, thằng Cò theo đoàn tiếp tế, tấm bản đồ da, làng lạ, người lính buộc dây vòng kép.
Không máu me: chỉ nói "bị thương nhẹ/nặng", "chân sưng", không hình vết thương.
"""
import json, sys

EP = 29
JOB = 'tmdv-t29'
TITLE = 'Đường về không có bản đồ'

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

LAG = lambda **kw: dict(id='linh', name='LÍNH ÁP GIẢI', s=.9, **kw)
PX = lambda **kw: dict(id='tu', name='PHU XE', **kw)
LINH = lambda x, **kw: dict(id='linh', x=x, s=.85, **kw)
def sh(*cast, bg='kho', **kw):
    return dict(bg=bg, cast=list(cast), **kw)
def ban(t, fs=40): return dict(type='banner', text=t, fs=fs, y=566)
def pap(*lines, fs=36): return dict(type='paper', lines=list(lines), fs=fs, y=560)

CO = lambda **kw: dict(id='tu', name='THẰNG CÒ', s=.7, **kw)
QY = lambda **kw: dict(id='ongdo', name='THẦY THUỐC QUÂN', **kw)

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay tôi mới hiểu, ở thời này muốn về nhà mà không lạc, phải tự vẽ lấy bản đồ trong đầu.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', label='ĐẦU NĂM 1076'), 'cang'),
    ("Tập trước, thành Ung được hạ, tôi lần theo một nút dây vòng kép kiểu đội thuyền kinh thành, và biết Thái úy đã giữ lại bản sao mọi chứng cứ.",
     sh(K(x=330, pose='cui', expr='gian'), LTK(x=740, pose='dung', expr='gian', flip=True), label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – LỆNH RÚT QUÂN
    ("Lệnh rút quân về nước truyền xuống từ lều Thái úy.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), card=ban('LỆNH RÚT QUÂN VỀ NƯỚC', 40)), 'cang'),
    ("Sử sách sau này chép, khi quân ta kéo về, quân Tống không dám đuổi theo.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song'), 'ket'),
    ("Nhưng cái khó của một đạo quân đi về, không nằm ở kẻ đuổi theo, mà nằm ngay trong hàng ngũ của mình.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Người tháo lều, người khuân hòm, người khiêng thương binh lên cáng, tất cả cùng đổ ra một con đường.",
     sh(PHU(330), LINH(540, pose='cam', expr='so'), PHU(760), bg='lang_song'), 'cang'),
    ("Người khỏe vác ba bao, người yếu cũng vác ba bao, xe lương chen với cáng thương.",
     sh(PHU(400), PHU(680), bg='lang_song'), 'cang'),
    ("Tôi thở dài, cứ đi thế này, chưa về đến nơi chúng ta đã mất hết lương thực.",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='lang_song'), 'buon'),
    ("Ông Hổ ưỡn ngực, ta có thể đi trước tìm đường.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Ông nhớ đường không.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='lang_song'), 'lang'),
    ("Không.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'lang'),
    ("Vậy đi theo tôi.",
     sh(K(x=540, pose='di', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    # CẢNH 2 – THƯƠNG BINH
    ("Việc đầu tiên tôi làm, là đến lều thương binh.",
     sh(K(x=540, pose='di', expr='gian', focus=True)), 'lang'),
    ("Thầy thuốc quân đang chạy từ cáng này sang cáng khác, ai rên to thì chữa trước.",
     sh(QY(x=540, pose='di', expr='so', focus=True), LINH(820, pose='ngoi', expr='buon', flip=True)), 'cang'),
    ("Người rên to nhất hôm ấy là một anh lính trật cổ chân, còn người nằm im nhất lại là người sốt mê man từ đêm qua.",
     sh(LINH(330, pose='ngoi', expr='so'), LINH(760, pose='ngoi', expr='buon', flip=True)), 'buon'),
    ("Tôi cắm ba cọc tre, buộc ba mảnh vải ba màu.",
     sh(K(x=540, pose='cam', expr='gian', focus=True)), 'lang'),
    ("Vải xanh, ai còn tự đi được, vải vàng, ai cần người dìu, vải đỏ, ai phải nằm cáng và cần chăm trước.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), card=pap('XANH: TỰ ĐI ĐƯỢC', 'VÀNG: CẦN NGƯỜI DÌU', 'ĐỎ: NẰM CÁNG – CHĂM TRƯỚC', fs=34)), 'lang'),
    ("Thầy thuốc nhíu mày, người kêu đau mà bắt chờ sao.",
     sh(QY(x=540, pose='dung', expr='gian', talk=True, focus=True)), 'cang'),
    ("Người kêu to còn đủ sức kêu, người nằm im mới là người sắp không chờ được nữa.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), QY(x=740, pose='dung', expr='gian', flip=True)), 'ket'),
    ("Anh lính trật chân được nẹp hai thanh tre, buộc vải, đeo vải xanh, chống gậy tự đi.",
     sh(LINH(540, pose='di', expr='cuoi', focus=True), card=ban('NẸP TRE + VẢI: VẢI XANH', 38)), 'lang'),
    ("Người sốt được đắp chăn, kê cáng giữa đoàn, mỗi canh giờ có người cho uống nước cháo muối.",
     sh(LINH(540, pose='ngoi', expr='buon', focus=True), card=ban('GIỮ ẤM + NƯỚC CHÁO MUỐI', 38)), 'lang'),
    ("Đúng lúc ấy, thằng Cò lẽo đẽo theo đoàn tiếp tế của Ngọc Anh, ôm một túi vải to hơn cả người nó, chạy vào.",
     sh(CO(x=540, pose='di', expr='cuoi', focus=True)), 'lang'),
    ("Ta mang thuốc đến.",
     sh(CO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), cam=[[1.15, 540, 1000]]), 'lang'),
    ("Tốt, nhưng thuốc nào dùng cho việc gì.",
     sh(K(x=330, pose='dung', expr='thuong', talk=True), CO(x=740, pose='dung', expr='cuoi', flip=True)), 'lang'),
    ("Cò mở túi ra, bên trong là đủ thứ lá cây trộn lẫn vào nhau, không một cái nhãn.",
     sh(CO(x=540, pose='cam', expr='ngac', focus=True)), 'lang'),
    ("Thằng bé ngước lên, ta cũng đang muốn hỏi ngươi.",
     sh(CO(x=540, pose='cam', expr='so', talk=True, focus=True)), 'ket'),
    ("Đây là chỗ tôi bất lực.",
     sh(K(x=540, pose='dung', expr='buon', focus=True)), 'buon'),
    ("Tôi biết thời của mình có những viên thuốc chữa được sốt, nhưng ở đây tôi không làm ra được một viên nào.",
     sh(K(x=540, pose='dung', expr='buon', focus=True), cam=[[1.1, 540, 1000]]), 'buon'),
    ("Thứ tôi làm được chỉ là giữ cho sạch, giữ cho ấm, và đừng để người cần chữa trước phải đợi người kêu to hơn.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True)), 'lang'),
    ("Còn đống lá ấy, tôi giao lại cho thầy thuốc quân, người biết lá hơn tôi, và dặn Cò buộc nhãn từng loại.",
     sh(QY(x=330, pose='cam', expr='cuoi'), CO(x=740, pose='cam', expr='cuoi', flip=True)), 'ket'),
    # CẢNH 3 – BẢN ĐỒ
    ("Tối hôm ấy, tôi xin một tấm da dê và một thanh than.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), night=True, lantern=(540, 960)), 'lang'),
    ("Tôi vẽ lại con đường lúc đi, theo những gì tôi đã ghi trong sổ.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), night=True, lantern=(540, 960)), 'lang'),
    ("Sông, đường núi, làng, chỗ nghỉ chân, và nguồn nước.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), night=True, lantern=(540, 960), card=pap('SÔNG', 'ĐƯỜNG NÚI', 'LÀNG', 'CHỖ NGHỈ', 'NGUỒN NƯỚC', fs=32)), 'lang'),
    ("Ngọc Anh ngồi xuống, ngươi làm sao biết đường nào ngắn nhất.",
     sh(NA(x=330, pose='ngoi', expr='gian', talk=True), K(x=740, pose='ngoi_giay', expr='thuong', flip=True), night=True, lantern=(540, 960)), 'lang'),
    ("Không phải cứ ngắn nhất là tốt nhất, phải tính cả dốc, cả suối, cả sức người và sức xe.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), night=True, lantern=(540, 960)), 'lang'),
    ("Đường qua đèo ngắn hơn nửa ngày, nhưng cáng thương binh không qua được đèo dốc.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), night=True, card=pap('QUA ĐÈO: NGẮN, CÁNG KHÔNG QUA', 'VÒNG CHÂN NÚI: XA, CẢ ĐOÀN QUA', fs=30)), 'lang'),
    ("Ông Hổ ghé đầu vào nhìn, ngón tay to tướng di dọc một đường kẻ dài.",
     sh(HO(x=540, pose='chi', expr='gian', focus=True), night=True, lantern=(540, 960)), 'lang'),
    ("Ta thấy đường này thẳng nhất.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), night=True), 'lang'),
    ("Đó là dòng sông.",
     sh(K(x=540, pose='ngoi_giay', expr='buon', talk=True, focus=True), night=True), 'lang'),
    ("Thì đi thuyền.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), night=True, cam=[[1.15, 540, 1000]]), 'ket'),
    ("Cả lều cười ồ, nhưng tôi khựng lại, vì ông Hổ nói đúng một nửa.",
     sh(K(x=330, pose='ngoi_giay', expr='ngac'), NA(x=740, pose='ngoi', expr='cuoi', flip=True), night=True), 'ket'),
    ("Thương binh nặng và lương nặng có thể xuống thuyền nhỏ, xuôi theo dòng, người khỏe thì đi bộ dọc bờ.",
     sh(K(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song', baskets=[THUYEN(540, 180, '')]), 'ket'),
    ("Có điều, đêm đó trời đổ mưa, nước dột xuống tấm da, những nét than nhòe thành một vệt đen.",
     sh(K(x=540, pose='ngoi_giay', expr='buon', focus=True), night=True, rain=True), 'buon'),
    ("Sáng ra tôi phải vẽ lại từ đầu, lần này khắc bằng mũi dao lên mấy thanh tre, mưa không xóa được.",
     sh(K(x=540, pose='ngoi', expr='gian', focus=True), card=ban('KHẮC LÊN THANH TRE', 40)), 'lang'),
    # CẢNH 4 – LƯƠNG
    ("Trước khi nhổ trại, tôi tính lương cho cả đoàn.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), baskets=[GAO(300), GAO(780)]), 'lang'),
    ("Số người, nhân với số ngày đường, nhân với mỗi người một bát gạo một bữa, cộng thêm mấy ngày dự phòng nếu mưa lũ.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), card=pap('SỐ NGƯỜI × SỐ NGÀY', '× KHẨU PHẦN', '+ NGÀY DỰ PHÒNG', fs=36)), 'lang'),
    ("Mỗi nhóm mười người có một người giữ gạo, nhận theo ngày, phát theo bữa.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True)), 'lang'),
    ("Ông Hổ giơ tay xin giữ gạo nhóm mình.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True)), 'lang'),
    ("Mỗi người một phần.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), HO(x=740, pose='dung', expr='gian', flip=True)), 'lang'),
    ("Nếu người đó đói.",
     sh(HO(x=540, pose='dung', expr='gian', talk=True, focus=True)), 'lang'),
    ("Có thể xin thêm theo quy định.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True)), 'lang'),
    ("Nếu ta đói.",
     sh(HO(x=540, pose='dung', expr='so', talk=True, focus=True), cam=[[1.15, 540, 1000]]), 'lang'),
    ("Ông đã có phần.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True)), 'lang'),
    ("Ta hỏi thay mọi người thôi.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True)), 'ket'),
    ("Tôi cũng chia tải theo sức, người khỏe vác hai bao, người vừa ốm dậy vác một bao, xe chở phần còn lại.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), card=pap('KHỎE: 2 BAO', 'VỪA ỐM DẬY: 1 BAO', 'CÒN LẠI: LÊN XE', fs=36)), 'lang'),
    ("Ông Hổ nhìn hai bao gạo trên vai mình, rồi nhìn người bên cạnh chỉ vác một bao.",
     sh(HO(x=330, pose='dung', expr='gian'), LINH(760, pose='dung', expr='thuong', flip=True)), 'lang'),
    ("Sao ta phải vác hai bao.",
     sh(HO(x=540, pose='dung', expr='so', talk=True, focus=True)), 'lang'),
    ("Vì hôm qua ông vừa ăn hết một bao.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), card=ban('VÌ ÔNG VỪA ĂN HẾT 1 BAO', 38)), 'ket'),
    ("Nếu là bạn, bạn đưa thương binh xuôi sông bằng thuyền nhỏ, hay giữ họ đi cùng đoàn trên bộ cho dễ chăm?",
     sh(K(x=330, pose='dung', expr='gian'), QY(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', card=dict(type='choice', a='XUÔI THUYỀN', b='ĐI CÙNG ĐOÀN', fs=38, y=580)), 'cang'),
    ("Thái úy chọn cả hai, người nặng xuống thuyền có thầy thuốc theo, người nhẹ đi bộ cùng đoàn, cứ nửa ngày hai bên lại gặp nhau ở một bến.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    # CẢNH 5 – HỔ DẪN ĐƯỜNG
    ("Ngày thứ ba, đoàn đi bộ chia làm mấy nhóm nhỏ, ông Hổ được dẫn một nhóm.",
     sh(HO(x=540, pose='di', expr='cuoi', focus=True), bg='lang_song', label='NGÀY THỨ BA'), 'lang'),
    ("Tôi trao cho ông một thanh tre khắc bản đồ, và dặn cứ đi men theo dòng sông.",
     sh(K(x=330, pose='cam', expr='gian', talk=True), HO(x=740, pose='cam', expr='cuoi', flip=True), bg='lang_song'), 'lang'),
    ("Ông Hổ đi đầu, rất tự tin, cứ một lúc lại chỉ tay về phía trước, hô lối này.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Tôi đi cuối nhóm, đếm người, nhìn người ốm, mải mê đến nỗi không để ý con sông đã biến mất sau lưng từ bao giờ.",
     sh(K(x=540, pose='di', expr='gian', focus=True)), 'lang'),
    ("Đến xế chiều, cả nhóm dừng lại trước một ngôi làng lạ, không có trên bất kỳ thanh tre nào.",
     sh(K(x=330, pose='dung', expr='ngac'), HO(x=740, pose='dung', expr='ngac', flip=True), label='LÀNG LẠ'), 'cang'),
    ("Đây là đâu.",
     sh(K(x=540, pose='dung', expr='so', talk=True, focus=True)), 'cang'),
    ("Ta không biết.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True)), 'lang'),
    ("Sao ông lại dẫn chúng ta đến đây.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True)), 'lang'),
    ("Ta tưởng ngươi biết đường.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True)), 'lang'),
    ("Tôi đi sau ông mà.",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), cam=[[1.15, 540, 1000]]), 'ket'),
    ("Thì ra thanh tre bản đồ, ông Hổ cầm ngược từ sáng.",
     sh(HO(x=540, pose='cam', expr='ngac', focus=True), card=ban('CẦM NGƯỢC BẢN ĐỒ TỪ SÁNG', 36)), 'ket'),
    ("Một tấm bản đồ chỉ có ích, khi người cầm nó biết đâu là phía bắc.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True)), 'lang'),
    ("Tôi lấy hòn đá nam châm lão hoa tiêu tặng, treo một cây kim lên sợi chỉ, đợi kim đứng yên, rồi xoay thanh tre cho đúng chiều.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), card=pap('KIM TREO SỢI CHỈ', 'ĐẦU KIM CHỈ NAM', 'XOAY BẢN ĐỒ THEO KIM', fs=34)), 'lang'),
    ("Một cụ già trong làng mời cả nhóm ăn bát cháo, rồi chỉ một lối mòn tắt ra bờ sông, gần hơn cả đường trên bản đồ của tôi.",
     sh(dict(id='tu', name='CỤ GIÀ TRONG LÀNG', x=540, pose='chi', expr='cuoi', talk=True, focus=True)), 'ket'),
    ("Bản đồ của tôi vẽ được con sông, nhưng không vẽ được những lối mòn chỉ người ở đó mới biết.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True)), 'lang'),
    # CẢNH 6 – DẤU VẾT ĐỘI THUYỀN
    ("Tối hôm ấy, cả đoàn nghỉ chân ở bến sông, chỗ thuyền thương binh cập vào.",
     sh(K(x=540, pose='ngoi', expr='thuong', focus=True), bg='lang_song', night=True, baskets=[THUYEN(540, 200, '')]), 'lang'),
    ("Ông Hổ đi lấy nước, rồi chạy về, thở không ra hơi.",
     sh(HO(x=540, pose='di', expr='so', focus=True), bg='lang_song', night=True), 'cang'),
    ("Ta tìm được rồi.",
     sh(HO(x=540, pose='chi', expr='so', talk=True, focus=True), bg='lang_song', night=True), 'cang'),
    ("Tìm được cái gì.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song', night=True), 'lang'),
    ("Người buộc dây.",
     sh(HO(x=540, pose='chi', expr='so', talk=True, focus=True), bg='lang_song', night=True, cam=[[1.15, 540, 1000]]), 'cang'),
    ("Ông kéo tôi ra mép bến, chỉ vào một người đang cúi buộc mấy bao hàng xuống thuyền.",
     sh(K(x=330, pose='dung', expr='gian'), HO(x=740, pose='chi', expr='so', flip=True), bg='lang_song', night=True), 'cang'),
    ("Vòng kép, đầu dây giắt ngược vào trong, nhanh và thạo như người đã buộc cả đời.",
     sh(LAG(x=540, pose='cui', expr='gian', focus=True), bg='lang_song', night=True, lantern=(540, 960), card=pap('VÒNG KÉP', 'ĐẦU DÂY GIẮT NGƯỢC', fs=38)), 'cang'),
    ("Người ấy ngẩng lên, và tôi nhận ra khuôn mặt quen.",
     sh(LAG(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True, cam=[[1.2, 540, 1000]]), 'cang'),
    ("Chính là người lính áp giải từng nói mình ốm, mỗi lần hỏi lại khai một cái lều khác.",
     sh(LAG(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True, card=ban('LÍNH ÁP GIẢI "BỊ ỐM"', 40)), 'cang'),
    ("Lúc trói, kẻ chặn đường đã buộc anh ta bằng chính kiểu nút mà anh ta quen tay buộc nhất.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', night=True), 'cang'),
    ("Nghĩa là chính anh ta đã tự buộc mình, hoặc có người cùng đội thuyền buộc giúp.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', night=True), 'cang'),
    ("Chiếc hòm không đơn giản là bị cướp giữa đường, nó đã được trao tay, và người trao tay đang đi cùng đoàn quân về kinh.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', night=True, card=ban('HÒM ĐƯỢC TRAO TAY, KHÔNG BỊ CƯỚP', 34)), 'buon'),
    ("Người lính buộc nốt nút cuối, đẩy thuyền ra giữa dòng, xuôi về phía kinh thành.",
     sh(LAG(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', night=True, baskets=[THUYEN(540, 200, '')]), 'cang'),
    ("Còn bạn, bạn có cho đuổi theo chiếc thuyền ấy ngay đêm nay, hay để nó dẫn đường về tận kinh thành?",
     sh(K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='so', flip=True), bg='lang_song', night=True, card=dict(type='choice', a='ĐUỔI NGAY', b='ĐỂ NÓ DẪN ĐƯỜNG', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Lệnh rút quân về nước', 'Việc đầu tiên tôi làm', 'Tối hôm ấy, tôi xin', 'Trước khi nhổ trại', 'Ngày thứ ba, đoàn', 'Tối hôm ấy, cả đoàn')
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
        end_next='TẬP 30: NGƯỜI TRONG TRIỀU', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
