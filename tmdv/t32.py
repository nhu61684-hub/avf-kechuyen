#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 32: Con sông làm tường thành (KỊCH BẢN CHỦ 16/12, KHỔ DÀI).

6 cảnh theo tmdv/DAN_Y_HOI_1077.md: khảo sát sông; đo độ sâu; đo dòng chảy (Hổ đuổi khúc gỗ); vẽ bản đồ; Hổ rơi xuống sông; ký ức 2026.

CÓ THẬT (≥ 2 nguồn):
- Sông Như Nguyệt là một đoạn sông Cầu; Lý Thường Kiệt chọn đoạn sông này lập phòng tuyến chặn quân Tống (1076–1077).
  Nguồn: vi.wikiwand "Trận Như Nguyệt"; quanlynhanuoc.vn "Hệ thống di tích phòng tuyến sông Như Nguyệt…" (13/10/2026).
- Đoạn sông được chọn rộng hơn 100 mét, có núi ở hai bên bờ, vắt ngang con đường dễ vượt sông Cầu nhất.
  Nguồn: vi.wikiwand "Trận Như Nguyệt"; quanlynhanuoc.vn (lòng sông rộng, nhiều khúc uốn, bãi bồi, gò cao ven sông).
- KHOA HỌC: đo sâu bằng dây dọi có nút; tốc độ dòng = quãng đường / thời gian vật nổi trôi; dòng giữa sông chảy nhanh hơn sát bờ.
HƯ CẤU: chiếc đồng hồ đeo tay của Khải (đồ từ năm 2026, hết pin – chỉ dùng được kim giây khi lên dây? -> trong truyện: đồng hồ cơ, vẫn chạy), các số đo, mọi lời thoại.
"""
import json, sys

EP = 32
JOB = 'tmdv-t32'
TITLE = 'Con sông làm tường thành'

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

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, tôi đứng trước một dòng sông mà càng nhìn, tôi càng thấy sợ.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', label='SÔNG NHƯ NGUYỆT'), 'cang'),
    ("Tập trước, tôi ước lượng quân Tống bằng bếp lửa, củi, ngựa và vết xe, còn ông Hổ đếm được mười nghìn con đom đóm, và Thái úy quyết định cùng tôi đi xem sông Như Nguyệt.",
     sh(HO(x=330, pose='chi', expr='cuoi'), K(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', night=True, label='TẬP TRƯỚC'), 'lang'),
    # CẢNH 1 – KHẢO SÁT
    ("Sáng hôm ấy, sương còn phủ trắng mặt nước.",
     sh(bg='lang_song', label='BỜ NAM SÔNG NHƯ NGUYỆT'), 'lang'),
    ("Con sông rộng hơn trăm bước chân, hai bên bờ có núi, bãi bồi xen với những lũy tre.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song', cam=[[1.0, 540, 960], [1.1, 540, 900]]), 'lang'),
    ("Các tướng đi cùng Thái úy chỉ trỏ chỗ đặt trại, chỗ dựng cờ, chỗ để thuyền.",
     sh(LTK(x=330, pose='chi', expr='gian', talk=True), dict(id='quan', name='MỘT VỊ TƯỚNG', x=760, pose='chi', expr='gian', flip=True), bg='lang_song'), 'lang'),
    ("Còn tôi chỉ nhìn nước.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Nước ở đâu sâu, ở đâu nông, chảy nhanh hay chậm, bờ chỗ nào lở, chỗ nào người có thể lội qua.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', card=pap('SÂU HAY NÔNG?', 'NHANH HAY CHẬM?', 'BỜ LỞ Ở ĐÂU?', 'LỘI QUA ĐƯỢC CHỖ NÀO?', fs=32)), 'lang'),
    ("Một vị tướng hỏi tôi đứng đực ra đấy làm gì.",
     sh(dict(id='quan', name='MỘT VỊ TƯỚNG', x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Tôi bảo, quân Tống không đến bằng đường các ông đặt trại, họ sẽ đến bằng chỗ nước cho phép họ qua.",
     sh(K(x=330, pose='dung', expr='gian', talk=True), dict(id='quan', name='MỘT VỊ TƯỚNG', x=760, pose='dung', expr='gian', flip=True), bg='lang_song'), 'ket'),
    ("Thái úy không nói gì, chỉ bảo tôi cứ đo, đo xong đem về cho ông xem.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Tôi mang theo đủ đồ nghề, một cuộn dây thắt nút, một cục chì, mấy cọc tre, mấy quả bầu khô làm phao, và Ngọc Anh với cuốn sổ.",
     sh(K(x=330, pose='cam', expr='gian'), NA(x=740, pose='cam', prop='so', expr='gian', flip=True), bg='lang_song', card=pap('DÂY THẮT NÚT + CỤC CHÌ', 'CỌC TRE', 'BẦU KHÔ LÀM PHAO', 'SỔ', fs=32)), 'lang'),
    ("Và ông Hổ, với một nắm xôi to bằng nắm đấm, vì ông bảo đi đo sông thì phải đo lâu.",
     sh(HO(x=540, pose='dung', prop='bat', expr='cuoi', focus=True), bg='lang_song'), 'ket'),
    # CẢNH 2 – ĐO ĐỘ SÂU
    ("Chúng tôi chèo một chiếc thuyền nhỏ ra giữa dòng.",
     sh(bg='lang_song', baskets=[THUYEN(540, 220, '')]), 'lang'),
    ("Tôi thả cục chì xuống, đợi dây chùng, rồi đếm nút.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Sát bờ bắc, bốn nút, ra giữa sông, bảy nút, sát bờ nam, lại ba nút.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', card=dict(type='table', cols=['CHỖ', 'SÂU'], rows=[['SÁT BỜ BẮC', '4 NÚT'], ['GIỮA SÔNG', '7 NÚT'], ['SÁT BỜ NAM', '3 NÚT']], fs=34, y=560)), 'lang'),
    ("Ông Hổ ngồi đầu thuyền, nhai xôi, hỏi, ngươi định đo cả con sông à.",
     sh(HO(x=540, pose='ngoi', prop='bat', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Không, chỉ cần biết những đoạn quan trọng.",
     sh(K(x=540, pose='cam', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Vậy đo đoạn nào dễ nhất.",
     sh(HO(x=540, pose='ngoi', prop='bat', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Đoạn ông không đứng dưới nước.",
     sh(K(x=540, pose='cam', expr='cuoi', talk=True, focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'ket'),
    ("Đoạn quan trọng là những bến, chỗ người xưa nay vẫn qua lại, vì đường bộ của quân Tống sẽ đổ ra đúng những chỗ ấy.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Mỗi bến, tôi đo năm chỗ, cách nhau hai mươi bước, Ngọc Anh ghi lại thành từng hàng.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Đến bến thứ tư, dây vừa thả đã chạm đáy, chỉ hai nút, mặt nước phẳng lặng như không.",
     sh(K(x=540, pose='cam', expr='so', focus=True), bg='lang_song', card=ban('BẾN THỨ TƯ: CHỈ 2 NÚT', 40)), 'cang'),
    ("Một chỗ nông như thế, mùa nước cạn, người có thể lội qua chỉ ướt đến ngực.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Nhìn từ trên bờ, chẳng ai đoán được bến này là chỗ yếu nhất của cả con sông.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    # CẢNH 3 – DÒNG CHẢY
    ("Chiều hôm ấy, tôi đo xem nước chảy nhanh đến đâu.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Tôi cắm hai cọc tre dọc bờ, cách nhau đúng năm mươi bước.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', card=pap('CỌC 1 ←— 50 BƯỚC —→ CỌC 2', fs=34)), 'lang'),
    ("Rồi thả một quả bầu khô xuống ngang cọc thứ nhất, nhìn đồng hồ trên cổ tay.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'lang'),
    ("Đó là chiếc đồng hồ cơ tôi đeo từ năm 2026, vẫn còn chạy, thứ duy nhất ở đây đếm được từng giây.",
     sh(K(x=540, pose='cam', expr='thuong', focus=True), bg='lang_song', card=ban('ĐỒNG HỒ CƠ TỪ NĂM 2026', 40)), 'lang'),
    ("Mấy người lính đứng sau thì thào, anh ta nhìn vào cổ tay mà đếm, chắc đang làm phép.",
     sh(LINH(330, pose='dung', expr='so', talk=True), LINH(760, pose='dung', expr='so', flip=True), bg='lang_song'), 'lang'),
    ("Quả bầu trôi qua cọc thứ hai, ba mươi giây.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Năm mươi bước trong ba mươi giây, nước giữa dòng chảy nhanh hơn một người đi bộ.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', card=pap('50 BƯỚC ÷ 30 GIÂY', '= NHANH HƠN NGƯỜI ĐI BỘ', fs=36)), 'lang'),
    ("Tôi thả thêm một quả sát bờ, nó lừ đừ trôi, gần một trăm giây mới tới cọc.",
     sh(K(x=540, pose='cam', expr='gian', focus=True), bg='lang_song'), 'lang'),
    ("Nước không chảy đều, giữa dòng nhanh, sát bờ chậm, khúc quanh thì xoáy.",
     sh(K(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Thuyền nào muốn vượt sông, ra đến giữa dòng sẽ bị đẩy trôi xuống dưới một quãng, không thể cập đúng chỗ mình muốn.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song', baskets=[THUYEN(540, 220, '')]), 'ket'),
    ("Ngọc Anh ghi chăm chú, rồi ngẩng lên, vậy chỗ thuyền giặc dạt vào bờ, ta có thể đoán trước được.",
     sh(NA(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Ông Hổ thì đã tự lấy một khúc gỗ, ném xuống sông, rồi co cẳng chạy dọc bờ theo nó.",
     sh(HO(x=540, pose='di', expr='cuoi', focus=True), bg='lang_song'), 'lang'),
    ("Một lúc sau, ông hổn hển chạy về, ta đuổi kịp nó rồi.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song', card=ban('"TA ĐUỔI KỊP NÓ RỒI!"', 40)), 'lang'),
    ("Ông đang chạy theo khúc gỗ, không phải đo dòng chảy.",
     sh(K(x=330, pose='dung', expr='buon', talk=True), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='lang_song'), 'ket'),
    ("Ông Hổ cãi, nhưng ít ra ta biết nó chạy chậm hơn ta.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Và cái khổ là, ông nói đúng, khúc gỗ của ông thả sát bờ, chậm hơn người chạy thật.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song'), 'ket'),
    ("Đến lượt quả bầu thứ năm, dây buộc tuột, quả bầu trôi mất, còn chiếc đồng hồ của tôi thì dính nước, kim giây đứng khựng một lúc lâu.",
     sh(K(x=540, pose='cam', expr='buon', focus=True), bg='lang_song', card=ban('ĐỒNG HỒ DÍNH NƯỚC – KIM ĐỨNG', 36)), 'buon'),
    ("Tôi phải lau khô, lắc mãi nó mới chạy lại, và tôi biết một ngày nào đó, nó sẽ dừng hẳn.",
     sh(K(x=540, pose='cam', expr='buon', focus=True), bg='lang_song'), 'buon'),
    ("Từ hôm sau, tôi bắt đầu dạy Ngọc Anh đếm nhịp bằng một sợi dây con lắc, để khi đồng hồ chết, việc đo vẫn không dừng.",
     sh(K(x=330, pose='cam', expr='gian', talk=True), NA(x=740, pose='cam', expr='gian', flip=True), bg='lang_song', card=pap('DÂY CON LẮC', 'MỖI NHỊP ≈ MỘT KHOẢNG ĐỀU', fs=34)), 'lang'),
    # CẢNH 4 – BẢN ĐỒ
    ("Ba ngày sau, tấm bản đồ con sông đã kín những con số.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', label='BA NGÀY SAU'), 'lang'),
    ("Bờ cao tô đậm, bờ thấp gạch chéo, bến nông khoanh đỏ, chỗ nước xoáy vẽ vòng tròn.",
     sh(K(x=540, pose='ngoi_giay', expr='gian', focus=True), bg='cung', card=pap('BỜ CAO: TÔ ĐẬM', 'BỜ THẤP: GẠCH CHÉO', 'BẾN NÔNG: KHOANH ĐỎ', 'NƯỚC XOÁY: VÒNG TRÒN', fs=32)), 'lang'),
    ("Phần lớn bờ nam cao và dốc, chỉ có vài bến là chỗ yếu, nhất là bến thứ tư, nông chỉ hai nút.",
     sh(K(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Ngọc Anh nhìn tấm bản đồ rất lâu, một con sông có thể thay thế tường thành sao.",
     sh(NA(x=540, pose='dung', expr='gian', talk=True, focus=True), bg='cung'), 'lang'),
    ("Nếu biết tận dụng địa hình, nó có thể trở thành một hàng rào tự nhiên rất lớn.",
     sh(K(x=540, pose='dung', expr='thuong', talk=True, focus=True), bg='cung', card=ban('SÔNG = HÀNG RÀO TỰ NHIÊN', 40)), 'ket'),
    ("Bức tường đắp bằng đất thì người ta phá được, còn bức tường bằng nước, quân địch phải trả giá ở từng bước lội.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='cung'), 'lang'),
    ("Nhưng sông chỉ là hàng rào, còn giữ được hay không vẫn là việc của người đứng trên bờ.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='cung'), 'lang'),
    ("Thái úy xem bản đồ, rồi lấy bút son khoanh thêm hai chỗ mà tôi không đánh dấu.",
     sh(LTK(x=540, pose='ngoi', expr='gian', focus=True), bg='cung'), 'cang'),
    ("Đó là hai khúc quanh nơi dân chài vẫn kéo thuyền qua bãi cát lúc nước cạn, điều mà dây dọi của tôi không đo ra được.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung'), 'cang'),
    ("Ông bảo, số đo của ngươi cho ta biết sông sâu bao nhiêu, còn dân ven sông cho ta biết người ta vẫn qua sông thế nào.",
     sh(LTK(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='cung', card=ban('SỐ ĐO + LỜI DÂN VEN SÔNG', 38)), 'ket'),
    ("Nếu là bạn, bạn sẽ dồn quân giữ chặt bến thứ tư, hay cố tình để trống nó làm mồi nhử?",
     sh(K(x=330, pose='dung', expr='gian'), LTK(x=740, pose='dung', expr='gian', flip=True), bg='cung', card=dict(type='choice', a='GIỮ CHẶT', b='ĐỂ TRỐNG NHỬ', fs=38, y=580)), 'cang'),
    ("Thái úy không trả lời tôi, ông chỉ cuộn tấm bản đồ lại, bảo việc ấy để ông tính.",
     sh(LTK(x=540, pose='dung', expr='gian', focus=True), bg='cung'), 'lang'),
    # CẢNH 5 – HỔ RƠI XUỐNG SÔNG
    ("Chiều hôm ấy, tôi với ông Hổ quay ra bến thứ tư để đo lại lần cuối.",
     sh(K(x=330, pose='dung', expr='gian'), HO(x=740, pose='dung', expr='cuoi', flip=True), bg='lang_song'), 'lang'),
    ("Ông Hổ không tin chỗ ấy nông, cứ cãi rằng sông to thế này thì chỗ nào cũng phải sâu.",
     sh(HO(x=540, pose='chi', expr='gian', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Vừa cãi, ông vừa bước lùi, bước lùi, rồi trượt chân trên bờ đất ướt.",
     sh(HO(x=540, pose='di', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Ùm một tiếng, ông rơi xuống sông.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', card=ban('ÙM!', 48)), 'cang'),
    ("Tôi với Ngọc Anh vội vươn cây sào ra, kéo ông lên, nước bùn ướt từ đầu đến chân.",
     sh(K(x=330, pose='cam', expr='so'), NA(x=740, pose='cam', expr='so', flip=True), bg='lang_song'), 'cang'),
    ("Ông Hổ vuốt mặt, câu đầu tiên là, ta vừa khảo sát được độ sâu.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Ông khảo sát bằng chân à.",
     sh(K(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'lang'),
    ("Chân ta rất đáng tin, nước chỉ đến ngực thôi.",
     sh(HO(x=540, pose='dung', expr='cuoi', talk=True, focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'ket'),
    ("Rồi ông còn nói thêm, nước kéo ông trôi đi gần hai chục bước mới đứng vững được, vậy là ông đo luôn được cả dòng chảy.",
     sh(HO(x=540, pose='chi', expr='cuoi', talk=True, focus=True), bg='lang_song'), 'ket'),
    ("Ông vừa phát minh ra phương pháp đo bằng người sống.",
     sh(K(x=540, pose='dung', expr='buon', talk=True, focus=True), bg='lang_song', card=ban('ĐO BẰNG NGƯỜI SỐNG', 42)), 'ket'),
    ("Ngọc Anh vẫn nghiêm mặt ghi vào sổ, bến thứ tư, nước đến ngực ông Hổ, trôi hai chục bước.",
     sh(NA(x=540, pose='ngoi_giay', expr='cuoi', focus=True), bg='lang_song'), 'ket'),
    ("Buồn cười thật, nhưng con số ấy khớp đúng với con số dây dọi của tôi.",
     sh(K(x=540, pose='dung', expr='cuoi', focus=True), bg='lang_song'), 'lang'),
    # CẢNH 6 – KÝ ỨC 2026
    ("Khi mọi người đã về trại, tôi đứng lại một mình ở bờ sông.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song', label='HOÀNG HÔN'), 'buon'),
    ("Mặt trời lặn sau rặng núi, mặt nước đỏ như than hồng.",
     sh(K(x=540, pose='dung', expr='thuong', focus=True), bg='lang_song', cam=[[1.0, 540, 960], [1.1, 540, 920]]), 'buon'),
    ("Tôi nhìn khúc quanh của dòng sông, nhìn hai ngọn núi hai bên, và tim tôi bắt đầu đập mạnh.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Tiếng chim, tiếng gió, tiếng lính gọi nhau từ xa, tất cả nhỏ dần, nhỏ dần.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', cam=[[1.15, 540, 1000]]), 'buon'),
    ("Rồi trong đầu tôi vang lên một tiếng còi xe.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='song_mua', rain=True), 'cang'),
    ("Một buổi chiều mưa, một cây cầu bê tông, màn hình điện thoại sáng lên trong tay tôi, rồi tôi trượt chân.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='song_mua', rain=True, label='NĂM 2026'), 'cang'),
    ("Dòng nước lạnh, đục ngầu, cuốn tôi xuống.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='song_mua', rain=True), 'cang'),
    ("Cũng khúc quanh ấy, cũng hai ngọn núi ấy, chỉ là bờ bên kia khi ấy có nhà cao tầng và cột điện.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song'), 'cang'),
    ("Sông Như Nguyệt, người thời tôi gọi là sông Cầu.",
     sh(K(x=540, pose='dung', expr='so', focus=True), bg='lang_song', card=ban('SÔNG NHƯ NGUYỆT = SÔNG CẦU', 38)), 'cang'),
    ("Không thể nào, đây chính là nơi mình đã rơi xuống.",
     sh(K(x=540, pose='dung', expr='so', talk=True, focus=True), bg='lang_song', cam=[[1.2, 540, 1000]]), 'cang'),
    ("Dòng sông đã đưa tôi đến đây, sắp tới lại là nơi hai đạo quân gặp nhau.",
     sh(K(x=540, pose='dung', expr='gian', focus=True), bg='lang_song'), 'buon'),
    ("Có phải nó cũng là cánh cửa duy nhất để tôi quay về?",
     sh(K(x=540, pose='dung', expr='buon', focus=True), bg='lang_song', night=True), 'buon'),
    ("Phía sau tôi, Ngọc Anh đứng dưới gốc tre từ lúc nào, tôi không biết cô đã nghe thấy câu tôi vừa thì thầm hay chưa.",
     sh(K(x=330, pose='dung', expr='so'), NA(x=760, pose='dung', expr='gian', flip=True), bg='lang_song', night=True), 'cang'),
    ("Còn bạn, nếu dòng sông này là cánh cửa về nhà, bạn có bước qua không, khi trận chiến lớn nhất sắp bắt đầu ngay tại đây?",
     sh(K(x=330, pose='dung', expr='buon'), NA(x=740, pose='dung', expr='gian', flip=True), bg='lang_song', night=True, card=dict(type='choice', a='VỀ NHÀ', b='Ở LẠI', fs=40, y=580)), 'cang'),
]

PARA_STARTS = ('Sáng hôm ấy, sương còn', 'Chúng tôi chèo một chiếc', 'Chiều hôm ấy, tôi đo xem', 'Ba ngày sau, tấm bản đồ', 'Chiều hôm ấy, tôi với ông Hổ', 'Khi mọi người đã về trại')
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
        end_next='TẬP 33: LŨY ĐẤT VÀ CỌC TRE', end_follow='THEO DÕI CHIẾN SỬ KÝ',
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
