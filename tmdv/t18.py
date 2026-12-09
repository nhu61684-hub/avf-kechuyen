#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 18: Ống nhòm (HƯỚNG MỚI 09/12: kiến thức hiện đại giúp triều đình trị nước, đánh giặc; chủ cho phép chi tiết phi lý miễn không bôi xấu tiền nhân, không xuyên tạc lịch sử).

Nối tập 17: dập dịch tả ở xóm bến; Lý Thường Kiệt hỏi "giữ quân khỏi chết vì bệnh được không?", trên án có bản đồ biên giới.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 18" to. Luật 07/12: mở đầu 2 câu, bớt câu năm 2026, nội dung sâu (06/12).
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
HƯ CẤU: Khải mài thấu kính từ pha lê, Thiết làm ống đồng, ống nhòm, kính phóng giọt nước, thử ống nhòm trên tháp canh; mọi lời thoại. Không có vũ khí.
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 18
JOB = 'tmdv-t18'
TITLE = 'Ống nhòm'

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
    ("Tôi từ năm 2026 rơi về năm 1075, và đêm nay tôi định làm ra một thứ cho người ta nhìn xa gấp mười lần.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    ("Tôi vừa dập xong dịch tả ở xóm bến, thì Thái úy đặt trước mặt tôi tấm bản đồ biên giới.",
     dict(bg='cung', label='TẬP TRƯỚC', mat=True, cast=[LTK(x=540, pose='ngoi', expr='gian', focus=True)],
          card=dict(type='paper', title='BẢN ĐỒ BIÊN GIỚI', lines=['NÚI · SÔNG · ĐỒN'], fs=40, y=590)), 'cang'),
    # --- vấn đề trinh sát
    ("Ông chỉ vào một đồn canh trên núi, nói lính trinh sát của ông chết nhiều vì phải bò sát đến gần mới thấy giặc.",
     dict(bg='cung', mat=True, cast=[LTK(x=540, pose='chi', expr='buon', talk=True, focus=True)]), 'buon'),
    ("Nhìn được xa hơn một dặm, là bớt được bao nhiêu người phải bỏ mạng.",
     dict(bg='lang_song', cast=[dict(id='linh', x=540, s=.85, pose='cui', prop='giao', expr='so', focus=True)],
          card=dict(type='banner', text='NHÌN XA HƠN = BỚT NGƯỜI BỎ MẠNG', fs=32, y=566)), 'buon'),
    ("Tôi nghĩ ngay đến một thứ rất quen với mình: cái ống nhòm.",
     dict(bg='cung', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='ỐNG NHÒM', fs=50, y=566)), 'cang'),
    ("Chỉ cần hai miếng kính cong và một cái ống.",
     dict(bg='cung', cast=[K(x=860, pose='chi', expr='thuong', talk=True, flip=True)],
          card=dict(type='paper', lines=['KÍNH CONG LỚN (ĐẦU XA)', 'KÍNH CONG NHỎ (SÁT MẮT)', '+ MỘT CÁI ỐNG'], fs=34, y=560, stagger=0.5)), 'lang'),
    # --- tìm kính
    ("Cái khó là ở đây chưa ai làm ra kính trong.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)]), 'cang'),
    ("Tôi lục khắp chợ, cuối cùng tìm được mấy viên pha lê trong vắt của một thương nhân đường biển.",
     dict(bg='lang_song', label='CHỢ VEN SÔNG', baskets=[[540, 120, 'PHA LÊ', .9]], cast=[dict(id='tu', name='THƯƠNG NHÂN', x=300, pose='chi', expr='cuoi', talk=True), K(x=780, pose='cam', expr='ngac', flip=True)]), 'lang'),
    ("Giá của nó bằng nửa con trâu.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)],
          card=dict(type='paper', lines=['PHA LÊ', '= ½ CON TRÂU'], fs=46, y=590)), 'cang'),
    ("Ông Hổ trợn mắt, còn Ngọc Anh thì lặng lẽ tháo đôi khuyên bạc của mình ra.",
     dict(bg='lang_song', cast=[HO(x=330, pose='dung', prop='giao', expr='ngac'), NA(x=720, pose='cam', expr='thuong', flip=True, focus=True)]), 'buon'),
    ("Cô nói, nếu thứ này giữ được một người lính trở về, thì đôi khuyên ấy đáng.",
     dict(bg='lang_song', cast=[NA(x=540, pose='dung', expr='thuong', talk=True, focus=True)]), 'buon'),
    # --- mài kính
    ("Ba đêm liền, tôi ngồi mài pha lê bằng cát mịn và nước.",
     dict(bg='kho', label='BA ĐÊM', lantern=(540, 960), cast=[K(x=540, pose='ngoi_than', expr='gian', focus=True)]), 'lang'),
    ("Một miếng mài cho phồng ở giữa, một miếng mài nhỏ hơn, cong hơn.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=860, pose='ngoi_than', expr='thuong', flip=True)],
          card=dict(type='paper', lines=['MIẾNG LỚN: PHỒNG NHẸ', 'MIẾNG NHỎ: CONG HƠN'], fs=36, y=580)), 'lang'),
    ("Ánh sáng đi qua mặt cong sẽ bị bẻ hướng, gom lại ở một điểm.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='chi', expr='thuong', talk=True, focus=True)],
          card=dict(type='paper', lines=['ÁNH SÁNG → MẶT CONG', '→ BẺ HƯỚNG → GOM 1 ĐIỂM'], fs=34, y=580)), 'lang'),
    ("Ở thời của tôi, đứa trẻ lớp bảy nào cũng học điều này trong một buổi chiều.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='ngoi_than', expr='cuoi', focus=True)]), 'lang'),
    ("Ở đây, nó tốn của tôi ba đêm trắng, hai bàn tay rớm máu, và nửa con trâu.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='ngoi_than', expr='buon', focus=True)], cam=[[1.16, 540, 1060]]), 'buon'),
    # --- ống đồng của Thiết
    ("Cái ống phải kéo dài ra thu ngắn vào được, để chỉnh cho rõ.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='thuong', talk=True, focus=True)]), 'lang'),
    ("Tôi mang bản vẽ đến lò rèn ven sông Tô.",
     dict(bg='lang_song', label='LÒ RÈN VEN SÔNG TÔ', fire=[[820, 1000, .5]], cast=[K(x=330, pose='di', prop='so', expr='thuong'), TT(x=640, pose='cam', expr='gian', flip=True)]), 'lang'),
    ("Ông Thiết lần này không dội nước, chỉ cầm bản vẽ lật đi lật lại.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='cam', expr='ngac', focus=True)]), 'lang'),
    ("Hai cái ống đồng lồng vào nhau, trơn như mỡ, ông làm xong trong một ngày.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='cam', expr='cuoi', focus=True)],
          card=dict(type='paper', lines=['2 ỐNG ĐỒNG', 'LỒNG VÀO NHAU'], fs=42, y=590)), 'lang'),
    # --- thử
    ("Tôi lắp hai miếng kính vào, đưa lên mắt.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.0, 540, 960], [1.14, 540, 1040]]), 'cang'),
    ("Lần đầu, mọi thứ lộn ngược và nhoè nhoẹt.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='so', focus=True)],
          card=dict(type='banner', text='LỘN NGƯỢC · NHOÈ', fs=44, y=566)), 'buon'),
    ("Ông Thiết bật cười, bảo đồ của người cầm sổ chỉ đến thế.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='chi', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Tôi đổi miếng kính nhỏ sang mặt lõm, kéo ống ra từng chút một.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['KÍNH NHỎ: LỒI → LÕM', 'KÉO ỐNG TỪNG CHÚT'], fs=36, y=580)), 'cang'),
    ("Rồi đột nhiên, con thuyền ở tận bờ bên kia hiện rõ đến từng sợi dây buộc.",
     dict(bg='lang_song', cast=[], baskets=[[540, 260, 'THUYỀN BỜ BÊN KIA · RÕ TỪNG SỢI DÂY', .7]], cam=[[1.0, 540, 960], [1.4, 540, 900]]), 'ket'),
    ("Ông Thiết giằng lấy, nhìn một lúc lâu, rồi buông ra một câu chửi thề vì sung sướng.",
     dict(bg='lang_song', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='cam', expr='ngac', talk=True, focus=True)]), 'lang'),
    # --- giọt nước
    ("Đêm ấy, tôi thử thêm một trò khác với miếng kính nhỏ.",
     dict(bg='kho', label='ĐÊM', lantern=(540, 960), cast=[K(x=540, pose='ngoi', expr='gian', focus=True)]), 'cang'),
    ("Tôi nhỏ một giọt nước giếng bẩn lên mảnh pha lê, soi dưới ngọn đèn.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.18, 540, 1040]]), 'cang'),
    ("Trong giọt nước, có những thứ li ti đang bơi.",
     dict(bg='kho', lantern=(540, 960), cast=[],
          card=dict(type='banner', text='NHỮNG THỨ LI TI ĐANG BƠI', fs=40, y=566)), 'cang'),
    ("Tôi gọi thầy lang hôm trước đến xem.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=330, pose='chi', expr='thuong', talk=True), TL(x=740, pose='di', expr='gian', flip=True)]), 'cang'),
    ("Ông nhìn xong, mặt tái đi, rồi lặng lẽ cúi chào tôi.",
     dict(bg='kho', lantern=(540, 960), cast=[TL(x=540, pose='cui', expr='so', focus=True)]), 'buon'),
    ("Có những người cãi không phải vì xấu, mà vì chưa từng được nhìn thấy.",
     dict(bg='kho', lantern=(540, 960), cast=[K(x=540, pose='dung', expr='thuong', focus=True)],
          card=dict(type='banner', text='CHƯA TỪNG ĐƯỢC NHÌN THẤY', fs=38, y=566)), 'buon'),
    # --- tháp canh
    ("Ba ngày sau, Thái úy đích thân trèo lên vọng lâu cao nhất phía bắc kinh thành.",
     dict(bg='cung', label='VỌNG LÂU PHÍA BẮC', cast=[LTK(x=540, pose='di', expr='thuong', focus=True), HO(x=820, pose='dung', prop='giao', expr='thuong', flip=True)]), 'cang'),
    ("Tôi trao cái ống đồng cho ông, chỉ cách kéo cho rõ.",
     dict(bg='cung', cast=[K(x=330, pose='cam', expr='thuong', talk=True), LTK(x=740, pose='cam', expr='thuong', flip=True)]), 'cang'),
    ("Ông đưa lên mắt, đứng im rất lâu.",
     dict(bg='cung', cast=[LTK(x=540, pose='cam', expr='thuong', focus=True)], cam=[[1.0, 540, 960], [1.18, 540, 1040]]), 'cang'),
    ("Bên kia cánh đồng, một đoàn người ngựa đang đi, nhỏ như kiến khi nhìn bằng mắt thường.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.45, pose='di'), dict(id='linh', x=380, s=.45, pose='di'), dict(id='linh', x=460, s=.45, pose='di'), dict(id='linh', x=540, s=.45, pose='di')]), 'cang'),
    ("Qua ống nhòm, ông đếm được từng lá cờ, từng xe lương.",
     dict(bg='lang_song', cast=[dict(id='linh', x=300, s=.9, pose='di', prop='giao'), dict(id='linh', x=620, s=.9, pose='di', prop='giao')], cam=[[1.0, 540, 960], [1.3, 460, 1000]],
          card=dict(type='paper', lines=['ĐẾM ĐƯỢC TỪNG LÁ CỜ', 'TỪNG XE LƯƠNG'], fs=38, y=580)), 'cang'),
    ("Ông hạ ống xuống, hỏi tôi làm được bao nhiêu cái.",
     dict(bg='cung', cast=[K(x=330, pose='dung', expr='ngac'), LTK(x=740, pose='chi', expr='gian', talk=True, flip=True, focus=True)]), 'cang'),
    ("Tôi thưa, mỗi cái tốn nửa con trâu tiền pha lê, ba đêm mài, và một người thợ như ông Thiết.",
     dict(bg='cung', cast=[K(x=540, pose='chi', expr='thuong', talk=True, focus=True)],
          card=dict(type='table', cols=['1 ỐNG NHÒM', 'CẦN'], rows=[['Pha lê', '½ con trâu'], ['Mài', '3 đêm'], ['Ống đồng', 'thợ Thiết']], cw=[260, 260], y=570)), 'lang'),
    ("Ông bảo, mười con trâu đổi được mười đồn canh khỏi bị đánh úp, ta trả.",
     dict(bg='cung', cast=[LTK(x=540, pose='chi', expr='cuoi', talk=True, focus=True)],
          card=dict(type='banner', text='10 CON TRÂU = 10 ĐỒN CANH', fs=40, y=566)), 'ket'),
    ("Lần đầu tiên, tôi thấy vị Thái úy nghiêm khắc ấy mỉm cười.",
     dict(bg='cung', cast=[LTK(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.18, 540, 1040]]), 'ket'),
    # --- móc
    ("Nhưng trên đường xuống vọng lâu, ông Hổ kéo tay áo tôi.",
     dict(bg='cung', cast=[HO(x=330, pose='chi', prop='giao', expr='so', talk=True), K(x=700, pose='di', expr='ngac')]), 'cang'),
    ("Ông bảo, đoàn người ngựa lúc nãy không phải quân ta.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='KHÔNG PHẢI QUÂN TA', fs=44, y=566)), 'cang'),
    ("Cờ của họ có viền đỏ, kiểu cờ của đoàn buôn từ phương bắc xuống.",
     dict(bg='lang_song', cast=[dict(id='linh', x=540, s=.9, pose='di', expr='gian', focus=True)],
          card=dict(type='paper', lines=['CỜ VIỀN ĐỎ', 'ĐOÀN BUÔN PHƯƠNG BẮC'], fs=40, y=580)), 'cang'),
    ("Một đoàn buôn mà đi cả trăm ngựa, lại đúng con đường vào kho lương của ta.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.0, 540, 960], [1.16, 540, 1060]]), 'ket'),
    ("Bạn nghĩ đoàn người ngựa kia là lái buôn thật, hay là tai mắt của giặc?",
     dict(bg='lang_song', cast=[K(x=330, pose='cam', expr='thuong'), HO(x=740, pose='dung', prop='giao', expr='gian', flip=True)],
          card=dict(type='choice', a='LÁI BUÔN THẬT', b='TAI MẮT CỦA GIẶC', fs=36, y=580)), 'ket'),
]

PARA_STARTS = ('Tôi vừa dập xong', 'Ông chỉ vào một đồn', 'Cái khó là', 'Ba đêm liền', 'Cái ống phải', 'Tôi lắp hai miếng', 'Đêm ấy, tôi thử', 'Ba ngày sau', 'Nhưng trên đường xuống')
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
        end_next='TẬP 19: BẢN ĐỒ CÓ TỈ LỆ', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t18.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
