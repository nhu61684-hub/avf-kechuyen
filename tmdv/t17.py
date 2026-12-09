#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 17: Dịch tả ở bến sông (HƯỚNG MỚI 09/12: kiến thức hiện đại giúp triều đình trị nước, đánh giặc).

Nối tập 16: Thiết nhận đúc bộ cân mẫu nhờ lương 3 tháng của Hổ.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 17" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
Chủ chốt 06/12 20:11: tập dài khoảng 2 phút 55 (≈ 60 câu).

CÓ THẬT (mỗi ý ≥ 2 nguồn, đã kiểm ở tập 10):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên, Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; VTC News 21/11/2024; hcmussh.edu.vn/static/document/12938.pdf.
- Kinh đô nhà Lý là Thăng Long; vua năm 1075 là Lý Nhân Tông (sinh 1066).
  Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn.
- Năm 1075 Lý Thường Kiệt giữ chức Thái úy (Đôn quốc thái úy sau khi Lý Nhân Tông lên ngôi).
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; en.wikipedia "Lý Thường Kiệt" (bia "Cồ Việt quốc Thái úy Lý công thạch bi").
- Y HỌC (kiến thức thật, không phải sự kiện lịch sử): bệnh tả gây tiêu chảy như nước vo gạo, mất nước nhanh; nước cháo loãng pha ít muối (ORS gốc gạo) bù nước hiệu quả; chỉ uống nước đun sôi.
  Nguồn: WHO EMRO "Information for the general public on oral rehydration solution"; rehydrate.org "ORS – WHO/UNICEF update" (rice-based ORS); PMC2486731.
- Sông Tô Lịch chảy sát thành Thăng Long, là đường thủy quan trọng của kinh thành.
  Nguồn: VnExpress "Tái sinh dòng Tô Lịch"; Báo Pháp Luật "Sông Tô xưa và nay".
- Phòng tuyến sông Như Nguyệt (sông Cầu) năm 1077 do Lý Thường Kiệt chỉ huy (Khải chỉ NHỚ, chưa xảy ra).
  Nguồn: en.wikipedia "Battle of Như Nguyệt River (1077)"; SGGP (bài trên).
HƯ CẤU: trận dịch ở xóm bến (không có sử liệu), thầy lang, thằng Cò, số người bệnh, lệnh của Thái úy; mọi lời thoại. Không ai chết trên hình.
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 17
JOB = 'tmdv-t17'
TITLE = 'Dịch tả ở bến sông'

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
GAO = lambda x, w=170, lab='BAO GẠO', f=1: [x, w, lab, f]
HO = lambda **kw: dict(id='linh', name='ĐINH VĂN HỔ', **kw)
NA = lambda **kw: dict(id='ngocanh', name='NGỌC ANH', **kw)
TK = lambda **kw: dict(id='tu', name='THỦ KHO', **kw)
PHU = lambda x, **kw: dict(id='tu', x=x, s=.78, pose='di', ganh=True, **kw)

MUOI = lambda x, w=170, lab='BAO MUỐI', f=1: [x, w, lab, f]

# (câu, cảnh, nhạc)
S = [
    # --- MỞ ĐẦU 2 CÂU
    ("Tôi từ năm 2026 rơi về năm 1075, và sáng nay một trận dịch ập xuống ngay bến sông kinh thành.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Thợ rèn Thiết vừa nhận đúc bộ cân mẫu, thì xóm bến bắt đầu có người ngã quỵ.",
     dict(bg='lang_song', label='TẬP TRƯỚC', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='cam', expr='cuoi', focus=True)]), 'cang'),
    # --- dịch
    ("Tiếng khóc vang khắp dãy nhà ven sông.",
     dict(bg='lang_song', label='XÓM BẾN', cast=[ME(x=360, pose='ngoi', expr='buon', talk=True), dict(id='tu', x=760, s=.8, pose='ngoi', expr='buon', flip=True)]), 'buon'),
    ("Người thì nôn, người thì đi ngoài ra toàn nước trắng đục như nước vo gạo.",
     dict(bg='lang_song', cast=[dict(id='tu', x=300, s=.8, pose='cui', expr='so'), dict(id='tu', x=760, s=.8, pose='ngoi', expr='buon', flip=True)],
          card=dict(type='paper', lines=['NÔN', 'ĐI NGOÀI NHƯ NƯỚC VO GẠO'], fs=38, y=580)), 'buon'),
    ("Mắt trũng sâu, môi khô nứt, bắp chân co rút từng cơn.",
     dict(bg='lang_song', cast=[dict(id='tu', x=540, s=.85, pose='ngoi', expr='so', focus=True)], cam=[[1.16, 540, 1060]],
          card=dict(type='paper', lines=['MẮT TRŨNG', 'MÔI KHÔ', 'CHUỘT RÚT'], fs=40, y=570, stagger=0.5)), 'buon'),
    ("Tôi nhận ra ngay, đây là bệnh tả.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)],
          card=dict(type='banner', text='BỆNH TẢ', fs=50, y=566)), 'cang'),
    ("Thứ bệnh có thể vắt kiệt nước trong người một người khoẻ chỉ trong một ngày.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.12, 540, 1040]]), 'cang'),
    # --- thầy lang
    ("Thầy lang trong xóm đã có mặt, đốt hương, dán bùa lên cột nhà.",
     dict(bg='lang_song', lantern=(260, 980), cast=[TL(x=540, pose='cam', expr='gian', focus=True)]), 'cang'),
    ("Ông dặn, người bệnh phải nhịn ăn nhịn uống để ruột được nghỉ.",
     dict(bg='lang_song', cast=[TL(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['THẦY LANG:', '!NHỊN ĂN · NHỊN UỐNG'], fs=40, y=580)), 'cang'),
    ("Tôi nghe mà lạnh người.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.18, 540, 1060]]), 'cang'),
    ("Người bị tả không chết vì ăn, mà chết vì khô kiệt nước.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='CHẾT VÌ KHÔ KIỆT NƯỚC', fs=40, y=566)), 'cang'),
    ("Bắt họ nhịn uống, chẳng khác gì đẩy họ đi nhanh hơn.",
     dict(bg='lang_song', cast=[K(x=330, pose='chi', expr='gian', talk=True), TL(x=740, pose='dung', expr='gian', flip=True)]), 'cang'),
    # --- thằng Cò
    ("Trong góc nhà người lái đò, thằng Cò mới tám tuổi nằm lả, gọi mãi không mở mắt.",
     dict(bg='lang_song', lantern=(540, 980), cast=[ME(x=360, pose='ngoi', expr='buon'), CO(x=640, pose='ngoi', expr='so', focus=True)]), 'buon'),
    ("Tôi xin mẹ nó cho tôi chữa.",
     dict(bg='lang_song', cast=[K(x=330, pose='cui', expr='thuong', talk=True), ME(x=740, pose='ngoi', expr='buon', flip=True)]), 'buon'),
    ("Tôi bảo nấu một nồi cháo thật loãng, pha vào một nhúm muối, để nguội.",
     dict(bg='lang_song', fire=[[540, 1100, .35]], baskets=[[540, 110, 'NỒI CHÁO LOÃNG', .7]], cast=[K(x=820, pose='chi', expr='thuong', talk=True, flip=True)],
          card=dict(type='paper', title='NƯỚC CHÁO MUỐI', lines=['CHÁO THẬT LOÃNG', '+ 1 NHÚM MUỐI', 'ĐỂ NGUỘI'], fs=36, y=560, stagger=0.5)), 'lang'),
    ("Chất bột trong cháo đi cùng muối giúp ruột hút nước vào lại người.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='thuong', talk=True, focus=True)],
          card=dict(type='paper', lines=['BỘT GẠO + MUỐI', '→ RUỘT HÚT NƯỚC LẠI'], fs=38, y=580)), 'lang'),
    ("Uống từng thìa nhỏ, liên tục, nôn ra thì đợi một lát rồi cho uống tiếp.",
     dict(bg='lang_song', lantern=(540, 980), cast=[K(x=420, pose='cui', expr='thuong'), CO(x=680, pose='ngoi', expr='so', flip=True)]), 'lang'),
    ("Thầy lang quát lên: nó đang mất nước mà mày còn đổ nước vào?",
     dict(bg='lang_song', cast=[TL(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='CÒN ĐỔ NƯỚC VÀO?', fs=42, y=566)), 'cang'),
    ("Cả xóm nhìn chúng tôi, không ai dám chọn.",
     dict(bg='lang_song', cast=[dict(id='tu', x=200, s=.75, pose='dung'), ME(x=420, pose='ngoi', expr='so'), dict(id='tu', x=660, s=.75, pose='dung', flip=True), TL(x=880, pose='dung', expr='gian', flip=True)]), 'cang'),
    ("Nếu là mẹ thằng Cò, bạn nghe thầy lang, hay nghe người lạ này?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong'), TL(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='NGHE THẦY LANG', b='NGHE NGƯỜI LẠ', fs=36, y=580)), 'cang'),
    ("Mẹ nó nhìn đứa con, rồi đưa cái thìa cho tôi.",
     dict(bg='lang_song', lantern=(540, 980), cast=[ME(x=420, pose='cam', expr='buon', focus=True), K(x=700, pose='cui', expr='thuong', flip=True)]), 'buon'),
    # --- đêm
    ("Cả đêm ấy, tôi ngồi đút từng thìa nước cháo.",
     dict(bg='lang_song', label='ĐÊM', night=True, lantern=(540, 980), cast=[K(x=420, pose='ngoi', expr='thuong'), CO(x=680, pose='ngoi', expr='so', flip=True)]), 'buon'),
    ("Ngọc Anh đếm từng bát đã uống, ông Hổ ngồi canh nồi nước sôi.",
     dict(bg='lang_song', night=True, fire=[[860, 1060, .35]], lantern=(300, 980), cast=[NA(x=300, pose='ngoi_giay', expr='thuong'), HO(x=640, pose='ngoi', prop='giao', expr='thuong')],
          card=dict(type='table', cols=['GIỜ', 'BÁT ĐÃ UỐNG'], rows=[['Canh 1', '2'], ['Canh 3', '5']], cw=[200, 240], y=580)), 'buon'),
    ("Gần sáng, thằng Cò mở mắt, khàn giọng đòi ăn.",
     dict(bg='lang_song', label='RẠNG SÁNG', cast=[CO(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True)], cam=[[1.0, 540, 960], [1.14, 540, 1060]]), 'ket'),
    ("Mẹ nó ôm chầm lấy con, khóc không thành tiếng.",
     dict(bg='lang_song', cast=[ME(x=480, pose='ngoi', expr='cuoi', focus=True), CO(x=640, pose='ngoi', expr='cuoi')]), 'ket'),
    ("Sáng ấy, người cả xóm kéo đến xin nấu nước cháo muối.",
     dict(bg='lang_song', fire=[[300, 1100, .35], [780, 1100, .35]], cast=[dict(id='tu', x=200, s=.75, pose='di'), ME(x=540, pose='chi', expr='cuoi', talk=True), dict(id='tu', x=880, s=.75, pose='di', flip=True)]), 'lang'),
    # --- nguồn bệnh
    ("Nhưng cứu từng người thì không bao giờ kịp, phải tìm ra bệnh từ đâu tới.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='BỆNH TỪ ĐÂU TỚI?', fs=42, y=566)), 'cang'),
    ("Tôi đi dọc xóm, đánh dấu than lên cửa từng nhà có người bệnh.",
     dict(bg='lang_song', cast=[K(x=420, pose='chi', expr='thuong'), NA(x=700, pose='dung', prop='so', expr='thuong')]), 'cang'),
    ("Những dấu than dồn quanh một cái giếng chung.",
     dict(bg='lang_song', cast=[], baskets=[[540, 160, 'GIẾNG CHUNG', .6]],
          card=dict(type='paper', lines=['X  X  X', 'X  GIẾNG  X', 'X  X  X'], fs=42, y=570)), 'cang'),
    ("Ngay phía trên giếng là dãy hố xí, mưa xuống là nước bẩn chảy tràn vào giếng.",
     dict(bg='lang_song', rain=True, baskets=[[300, 140, 'HỐ XÍ', .5], [720, 160, 'GIẾNG', .6]], cast=[],
          card=dict(type='paper', lines=['HỐ XÍ', '↓', '!GIẾNG NƯỚC'], fs=40, y=570)), 'cang'),
    ("Nhà nào lấy nước giếng ấy mà không đun, nhà ấy có người bệnh.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Bệnh không do ma quỷ, nó đi theo dòng nước.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='BỆNH ĐI THEO DÒNG NƯỚC', fs=40, y=566)), 'cang'),
    # --- 4 điều
    ("Tôi viết bốn điều lên tấm ván, dựng ở đầu xóm.",
     dict(bg='lang_song', cast=[K(x=860, pose='chi', expr='thuong', flip=True)],
          card=dict(type='paper', title='BỐN ĐIỀU', lines=['1. CHỈ UỐNG NƯỚC ĐUN SÔI', '2. RỬA TAY BẰNG TRO TRƯỚC KHI ĂN', '3. HỐ XÍ XA GIẾNG, Ở CHỖ THẤP', '4. NGƯỜI BỆNH NẰM RIÊNG'], fs=30, y=550, stagger=0.6)), 'lang'),
    ("Áo quần người bệnh thì luộc trong nước sôi, rồi mới mang ra sông giặt.",
     dict(bg='lang_song', fire=[[540, 1100, .4]], baskets=[[540, 120, 'LUỘC ÁO', .7]], cast=[]), 'lang'),
    ("Có người càu nhàu, đun nước sôi cả ngày thì củi đâu mà đốt.",
     dict(bg='lang_song', cast=[dict(id='tu', x=540, s=.85, pose='chi', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Có người gật đầu, rồi về nhà lại múc nước giếng uống như cũ.",
     dict(bg='lang_song', baskets=[[540, 160, 'GIẾNG', .6]], cast=[dict(id='tu', x=760, s=.8, pose='cam', expr='thuong', flip=True)]), 'buon'),
    ("Tôi hiểu, một người có thể cứu được một đứa trẻ, nhưng không cứu nổi cả một kinh thành.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='buon', focus=True)], cam=[[1.14, 540, 1060]]), 'buon'),
    ("Muốn dập dịch, phải có lệnh của triều đình.",
     dict(bg='cung', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='PHẢI CÓ LỆNH TRIỀU ĐÌNH', fs=40, y=566)), 'cang'),
    # --- Thái úy
    ("Ông Hổ nhắc tôi một điều đáng sợ hơn.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='so', talk=True, focus=True)]), 'cang'),
    ("Quân đang tụ về kinh thành, đóng trại ngay ven sông này.",
     dict(bg='lang_song', cast=[dict(id='linh', x=200, s=.8, pose='dung', prop='giao'), dict(id='linh', x=420, s=.8, pose='dung', prop='giao'), dict(id='linh', x=660, s=.8, pose='dung', prop='giao', flip=True), dict(id='linh', x=880, s=.8, pose='dung', prop='giao', flip=True)],
          card=dict(type='banner', text='QUÂN ĐÓNG TRẠI VEN SÔNG', fs=40, y=566)), 'cang'),
    ("Dịch mà lan vào trại, chưa thấy giặc đâu, quân đã ngã trước.",
     dict(bg='lang_song', cast=[dict(id='linh', x=360, s=.85, pose='ngoi', expr='buon'), dict(id='linh', x=720, s=.85, pose='ngoi', expr='buon', flip=True)]), 'buon'),
    ("Tôi viết một tờ trình gửi Thái úy Lý Thường Kiệt, chỉ có con số và bốn điều.",
     dict(bg='lang_song', lantern=(540, 980), cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', title='TỜ TRÌNH', lines=['40 NGƯỜI UỐNG NƯỚC CHÁO MUỐI', '35 NGƯỜI ĐÃ ĐỨNG DẬY', '+ BỐN ĐIỀU'], fs=32, y=560)), 'cang'),
    ("Chiều hôm đó, lính của phủ Thái úy kéo xuống xóm bến.",
     dict(bg='lang_song', label='CHIỀU', cast=[dict(id='linh', x=260, s=.85, pose='di', prop='giao'), QH(x=540, pose='di', expr='thuong'), dict(id='linh', x=820, s=.85, pose='di', prop='giao')]), 'cang'),
    ("Giếng bẩn bị lấp, mỗi phường dựng một nồi nước sôi chung, lính đứng canh.",
     dict(bg='lang_song', fire=[[540, 1100, .5]], baskets=[[540, 130, 'NỒI NƯỚC SÔI CHUNG', .8]], cast=[dict(id='linh', x=260, s=.85, pose='dung', prop='giao'), dict(id='linh', x=820, s=.85, pose='dung', prop='giao', flip=True)]), 'lang'),
    ("Lời của một người lạ thì người ta cãi, lệnh của triều đình thì cả phường làm theo.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    ("Mười ngày sau, xóm bến không còn ai mắc mới.",
     dict(bg='lang_song', label='MƯỜI NGÀY SAU', cast=[CO(x=360, pose='di', expr='cuoi'), ME(x=620, pose='dung', expr='cuoi'), dict(id='tu', x=860, s=.75, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='banner', text='KHÔNG CÒN CA MẮC MỚI', fs=40, y=566)), 'ket'),
    # --- móc chiến tranh
    ("Rồi quân hầu lại đến, Thái úy cho gọi tôi lần thứ hai.",
     dict(bg='cung', label='PHỦ THÁI ÚY', cast=[QH(x=330, pose='chi', expr='thuong', talk=True), K(x=740, pose='dung', expr='ngac', flip=True)]), 'cang'),
    ("Ông không hỏi chuyện dịch, chỉ đặt lên án một tấm bản đồ vẽ tay vùng biên giới phía bắc.",
     dict(bg='cung', mat=True, cast=[LTK(x=540, pose='ngoi', expr='gian', focus=True)],
          card=dict(type='paper', title='BẢN ĐỒ BIÊN GIỚI', lines=['NÚI · SÔNG · ĐỒN', '(VẼ TAY)'], fs=38, y=580)), 'cang'),
    ("Ông hỏi: nếu quân ta phải đi xa, ngươi giữ cho chúng khỏi chết vì bệnh được không?",
     dict(bg='cung', cast=[K(x=300, pose='dung', expr='so'), LTK(x=760, pose='chi', expr='gian', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='GIỮ QUÂN KHỎI CHẾT VÌ BỆNH?', fs=34, y=566)), 'cang'),
    ("Tôi biết, cuộc chiến với nhà Tống đã gần lắm rồi.",
     dict(bg='cung', cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1060]]), 'ket'),
    ("Theo bạn, trong một cuộc chiến xưa, lính ngã vì giặc nhiều hơn, hay vì bệnh tật nhiều hơn?",
     dict(bg='cung', cast=[K(x=330, pose='dung', expr='thuong'), LTK(x=760, pose='ngoi', expr='thuong', flip=True)],
          card=dict(type='choice', a='VÌ GIẶC', b='VÌ BỆNH TẬT', fs=40, y=580)), 'ket'),
]

PARA_STARTS = ('Thợ rèn Thiết vừa', 'Tiếng khóc vang', 'Thầy lang trong xóm', 'Trong góc nhà', 'Cả đêm ấy', 'Nhưng cứu từng người', 'Tôi viết bốn điều', 'Ông Hổ nhắc tôi', 'Rồi quân hầu lại đến')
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
        end_next='TẬP 18: ỐNG NHÒM CHO QUÂN TRINH SÁT', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t17.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
