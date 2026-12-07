#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 13: Lời từ chối (dàn ý chương 15).

Nối tập 12: thủ kho lấy muối, thẻ gỗ khắc chữ Đỗ; ông Túc mời Khải về dưới trướng, hạn sáng mai trả lời.
Luật hook 05/12: câu 1–2 nhắc tiền đề xuyên không, câu 3 tóm tập trước. Bìa: "TẬP 13" to (06/12).
Chủ chốt 06/12 20:11: tập dài khoảng 2 phút 55 (≈ 60 câu).

CÓ THẬT (mỗi ý ≥ 2 nguồn, đã kiểm ở tập 10):
- Năm 1075 nhà Lý mở khoa thi Nho học đầu tiên, Lê Văn Thịnh đỗ đầu.
  Nguồn: vi/en.wikipedia "Lê Văn Thịnh"; VTC News 21/11/2024; hcmussh.edu.vn/static/document/12938.pdf.
- Kinh đô nhà Lý là Thăng Long; vua năm 1075 là Lý Nhân Tông (sinh 1066).
  Nguồn: en.wikipedia "Lý Nhân Tông"; nguoiquansat.vn.
- Năm 1075 Lý Thường Kiệt giữ chức Thái úy (Đôn quốc thái úy sau khi Lý Nhân Tông lên ngôi).
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; en.wikipedia "Lý Thường Kiệt" (bia "Cồ Việt quốc Thái úy Lý công thạch bi").
- Phòng tuyến sông Như Nguyệt (sông Cầu) năm 1077 do Lý Thường Kiệt chỉ huy (Khải chỉ NHỚ, chưa xảy ra).
  Nguồn: en.wikipedia "Battle of Như Nguyệt River (1077)"; SGGP (bài trên).
HƯ CẤU: vụ cháy nhà trọ (không ai bị thương), lời từ chối, quân hầu phủ Thái úy đến gọi, Đỗ Minh Túc (quan coi thuế, nhân vật hư cấu theo hồ sơ), kho muối, thủ kho, số bao/số thăng,
cách chia nhóm, đong mẫu, gậy thước, mọi lời thoại.
ĐÃ BỎ (chỉ 1 nguồn): "châu Vĩnh An = Móng Cái từ 1023" (chỉ thấy ở 1 bài vjol) → không nêu tên châu, chỉ nói "một châu ven biển phía đông".
Không nói chuyện vụ án 1096. Không có vũ khí, không máu me.
"""
import json, sys

EP = 13
JOB = 'tmdv-t13'
TITLE = 'Lời từ chối'

K = lambda **kw: dict(id='khai', name='KHẢI', **kw)
TH = lambda **kw: dict(id='thinh', name='LÊ VĂN THỊNH', **kw)
TC = lambda **kw: dict(id='tuc', name='ĐỖ MINH TÚC', **kw)
Q = lambda **kw: dict(id='quan', name='QUAN COI NGỤC', **kw)
HO = lambda **kw: dict(id='linh', name='ĐINH VĂN HỔ', **kw)
NA = lambda **kw: dict(id='ngocanh', name='NGỌC ANH', **kw)
TK = lambda **kw: dict(id='tu', name='THỦ KHO', **kw)
PHU = lambda x, **kw: dict(id='tu', x=x, s=.78, pose='di', ganh=True, **kw)

MUOI = lambda x, w=170, lab='BAO MUỐI', f=1: [x, w, lab, f]

TRO = 'kho'   # nhà trọ cạnh bến: dùng nền kho + đèn

# (câu, cảnh, nhạc)
S = [
    # --- HOOK xuyên không
    ("Tôi từ năm 2026 rơi về năm 1075, và sáng nay phải trả lời một ông quan có thể giết mình.",
     dict(bg='song_mua', rain=True, cast=[dict(id='khai2026', name='KHẢI', x=330, pose='gio', prop='dt', ps=1, expr='so', talk=True)],
          cam=[[1.0, 540, 960], [1.1, 420, 1040]]), 'mo'),
    # --- tóm tập trước
    ("Đêm qua, quan thuế Đỗ Minh Túc mời tôi về dưới trướng, đổi lại tôi im lặng về ba trăm thăng muối.",
     dict(bg='kho', label='TẬP TRƯỚC', cast=[K(x=330, pose='dung', expr='so'), TC(x=740, pose='chi', expr='cuoi', talk=True, flip=True, focus=True)],
          card=dict(type='banner', text='HẠN: SÁNG NAY', fs=44, y=566)), 'cang'),
    # --- sáng: trả lời
    ("Sáng hôm sau, tôi đến gặp ông ở nhà khách cạnh kho muối.",
     dict(bg='cung', label='SÁNG HÔM SAU', cast=[K(x=300, pose='di', expr='thuong'), TC(x=760, pose='ngoi', expr='cuoi', flip=True)]), 'lang'),
    ("Ông đã pha sẵn hai chén trà, như biết chắc tôi sẽ ngồi xuống.",
     dict(bg='cung', mat=True, baskets=[[540, 90, 'TRÀ', .8]], cast=[K(x=300, pose='dung', expr='thuong'), TC(x=780, pose='ngoi', expr='cuoi', flip=True, focus=True)]), 'lang'),
    ("Tôi không ngồi.",
     dict(bg='cung', cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.14, 540, 1040]]), 'cang'),
    ("Tôi đặt cái thẻ gỗ lên bàn, trả lại cho ông.",
     dict(bg='cung', mat=True, cast=[K(x=380, pose='cui', expr='gian', focus=True), TC(x=780, pose='ngoi', expr='cuoi', flip=True)],
          card=dict(type='paper', title='THẺ GỖ', lines=['TRẢ LẠI'], fs=50, y=590)), 'cang'),
    ("Tôi nói, tôi đếm cho triều đình, không đếm cho riêng nhà nào.",
     dict(bg='cung', cast=[K(x=380, pose='chi', expr='gian', talk=True, focus=True), TC(x=780, pose='ngoi', expr='cuoi', flip=True)],
          card=dict(type='banner', text='ĐẾM CHO TRIỀU ĐÌNH', fs=40, y=566)), 'cang'),
    ("Một cuốn sổ chỉ có giá khi người giữ sổ không thuộc về ai.",
     dict(bg='cung', cast=[K(x=540, pose='cam', prop='so', expr='gian', focus=True)],
          card=dict(type='banner', text='SỔ KHÔNG THUỘC VỀ AI', fs=40, y=566)), 'cang'),
    ("Sổ đối chiếu kho muối, Ngọc Anh đã chép làm hai bản.",
     dict(bg='kho', cast=[NA(x=540, pose='ngoi_giay', expr='thuong', focus=True)],
          card=dict(type='paper', lines=['SỔ ĐỐI CHIẾU', 'BẢN 1 · BẢN 2'], fs=42, y=590)), 'lang'),
    ("Một bản đã gửi đến chỗ tân khoa Lê Văn Thịnh từ tối qua.",
     dict(bg='truong_thi', cast=[TH(x=540, pose='cam', prop='so', expr='thuong', focus=True)]), 'lang'),
    ("Ông Túc nâng chén trà, uống một ngụm rất chậm.",
     dict(bg='cung', mat=True, cast=[TC(x=540, pose='ngoi', expr='cuoi', focus=True)], cam=[[1.0, 540, 960], [1.18, 540, 1040]]), 'cang'),
    ("Ông vẫn cười, nhưng ngón tay đã ngừng lần chuỗi hạt.",
     dict(bg='cung', cast=[TC(x=540, pose='ngoi', expr='gian', focus=True)], cam=[[1.22, 540, 1080]]), 'cang'),
    ("Ông nói, ngươi còn trẻ, chưa biết kinh thành này đêm xuống tối thế nào.",
     dict(bg='cung', cast=[K(x=330, pose='dung', expr='so'), TC(x=760, pose='ngoi', expr='cuoi', talk=True, flip=True, focus=True)]), 'cang'),
    ("Mùa khô, nhà cửa toàn tre với rơm, một đốm lửa là cháy cả dãy.",
     dict(bg='lang_song', cast=[TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True)],
          card=dict(type='paper', lines=['NHÀ TRE · MÁI RƠM', '!MỘT ĐỐM LỬA'], fs=42, y=580)), 'cang'),
    ("Ngươi giữ mình cho cẩn thận.",
     dict(bg='cung', cast=[TC(x=540, pose='ngoi', expr='cuoi', talk=True, focus=True)], cam=[[1.2, 540, 1060]]), 'cang'),
    ("Câu ấy nghe như lời dặn, mà tôi nghe ra lời doạ.",
     dict(bg='cung', cast=[K(x=540, pose='dung', expr='so', focus=True)], cam=[[1.12, 540, 1060]]), 'cang'),
    # --- Ngọc Anh, Hổ
    ("Ra khỏi cửa, Ngọc Anh chặn tôi lại.",
     dict(bg='lang_song', label='BẾN SÔNG', cast=[K(x=330, pose='di', expr='thuong'), NA(x=740, pose='dung', expr='gian', flip=True)]), 'lang'),
    ("Cô nói, anh vừa từ chối người đưa anh ra khỏi ngục đấy.",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='thuong'), NA(x=740, pose='chi', expr='gian', talk=True, flip=True, focus=True)]), 'lang'),
    ("Tôi hỏi lại, thế cô có muốn tôi nhận lời không?",
     dict(bg='lang_song', cast=[K(x=330, pose='chi', expr='cuoi', talk=True, focus=True), NA(x=740, pose='dung', expr='ngac', flip=True)]), 'lang'),
    ("Cô quay mặt đi, không trả lời, nhưng khoé miệng hơi cười.",
     dict(bg='lang_song', cast=[NA(x=540, pose='dung', expr='cuoi', flip=True, focus=True)]), 'lang'),
    ("Cô lớn lên ở kinh thành, cô biết người ngay thẳng ở đây thường không sống lâu.",
     dict(bg='lang_song', cast=[NA(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Ông Hổ đi sau, nói một câu ngắn.",
     dict(bg='lang_song', cast=[HO(x=540, pose='di', prop='giao', expr='thuong', focus=True)]), 'lang'),
    ("Từ chối người họ Đỗ thì đêm nay đừng ngủ say.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='ĐÊM NAY ĐỪNG NGỦ SAY', fs=40, y=566)), 'cang'),
    # --- tối ở nhà trọ
    ("Tối đó, tôi ngồi trong nhà trọ, chép lại cách đếm kho vào một cuốn sổ mới.",
     dict(bg=TRO, label='NHÀ TRỌ CẠNH BẾN', lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='thuong', focus=True)]), 'lang'),
    ("Chia lô, đong mẫu, gậy thước, sổ bốn cột.",
     dict(bg=TRO, lantern=(540, 960), cast=[K(x=860, pose='ngoi_giay', expr='thuong', flip=True)],
          card=dict(type='paper', title='CÁCH ĐẾM KHO', lines=['1. CHIA LÔ', '2. ĐONG MẪU', '3. GẬY THƯỚC', '4. SỔ BỐN CỘT'], fs=36, y=560, stagger=0.5)), 'lang'),
    ("Nếu tôi có chết ở đây, ít ra cách làm này vẫn còn lại.",
     dict(bg=TRO, lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='buon', focus=True)], cam=[[1.14, 540, 1060]]), 'buon'),
    ("Ông Hổ ngồi gác ngoài hiên, giáo dựng bên cột.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[HO(x=540, pose='ngoi', prop='giao', expr='thuong', focus=True)]), 'lang'),
    ("Gần nửa đêm, ông bị gọi ra bến vì có thuyền lạ cập vào.",
     dict(bg='lang_song', night=True, cast=[HO(x=420, pose='di', prop='giao', expr='gian'), dict(id='linh', x=800, s=.85, pose='chi', flip=True, talk=True)]), 'cang'),
    ("Tôi ngồi một mình, đèn dầu cứ chập chờn.",
     dict(bg=TRO, lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='so', focus=True)]), 'cang'),
    # --- cháy
    ("Rồi tôi ngửi thấy mùi khói.",
     dict(bg=TRO, label='NỬA ĐÊM', lantern=(540, 960), cast=[K(x=540, pose='ngoi', expr='ngac', focus=True)], cam=[[1.16, 540, 1060]]), 'cang'),
    ("Góc mái phía sau đã bén lửa, rơm khô cháy lách tách.",
     dict(bg=TRO, night=True, fire=[[840, 1060, 1.6]], cast=[K(x=360, pose='dung', expr='so')]), 'cang'),
    ("Tôi vơ vội cuốn sổ mới, ôm vào ngực.",
     dict(bg=TRO, night=True, fire=[[850, 1080, 1.7]], cast=[K(x=420, pose='cam', prop='so', expr='so', focus=True)]), 'cang'),
    ("Cửa trước bị ai đó chèn chặt từ bên ngoài.",
     dict(bg=TRO, night=True, fire=[[850, 1080, 1.7]], cast=[K(x=360, pose='chi', expr='so', talk=True)],
          card=dict(type='banner', text='CỬA BỊ CHÈN', fs=44, y=566)), 'cang'),
    ("Tôi phá vách tre bên hông, chui ra bãi cát.",
     dict(bg='lang_song', night=True, fire=[[860, 820, 1.0]], cast=[K(x=380, pose='di', prop='so', expr='so', focus=True)]), 'cang'),
    ("Một góc cuốn sổ đã cháy sém, nhưng chữ vẫn còn đọc được.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=540, pose='cam', prop='so', expr='buon', focus=True)],
          card=dict(type='paper', title='CUỐN SỔ', lines=['CHÁY SÉM 1 GÓC', 'CHỮ CÒN ĐỌC ĐƯỢC'], fs=40, y=580)), 'buon'),
    ("Hàng xóm ùa ra, chuyền nhau từng gàu nước dưới sông lên.",
     dict(bg='lang_song', night=True, fire=[[820, 820, .8]], cast=[PHU(220), PHU(420), PHU(620)]), 'cang'),
    ("Ông Hổ chạy về, dập nốt chỗ lửa cuối cùng.",
     dict(bg='lang_song', night=True, fire=[[760, 840, .4]], cast=[HO(x=480, pose='chi', prop='giao', expr='gian', focus=True)]), 'cang'),
    ("May mà không ai bị thương.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=360, pose='ngoi', expr='buon'), HO(x=740, pose='dung', prop='giao', expr='thuong', flip=True)]), 'buon'),
    # --- dấu vết
    ("Sau hiên nhà, ông Hổ nhặt được một bó đuốc rơm cháy dở.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[HO(x=540, pose='cui', expr='gian', focus=True)],
          card=dict(type='paper', lines=['BÓ ĐUỐC CHÁY DỞ'], fs=44, y=600)), 'cang'),
    ("Chiếc thuyền lạ ngoài bến cũng đã biến mất.",
     dict(bg='lang_song', night=True, cast=[], cam=[[1.0, 540, 960], [1.1, 700, 1000]]), 'cang'),
    ("Có người gọi ông Hổ đi, có người chèn cửa, có người châm lửa.",
     dict(bg='lang_song', night=True, lantern=(540, 980), cast=[K(x=540, pose='dung', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['GỌI HỔ ĐI', 'CHÈN CỬA', '!CHÂM LỬA'], fs=40, y=570, stagger=0.6)), 'cang'),
    ("Đây không phải tai nạn.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='dung', expr='gian', focus=True)], cam=[[1.2, 540, 1060]]), 'cang'),
    ("Lửa không cần bằng chứng, nó chỉ cần một đêm hanh khô và một kẻ biết im lặng.",
     dict(bg='lang_song', night=True, fire=[[760, 860, .3]], cast=[K(x=420, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Nhưng tôi không có một bằng chứng nào chỉ về họ Đỗ.",
     dict(bg='lang_song', night=True, cast=[K(x=540, pose='ngoi', expr='buon', focus=True)]), 'buon'),
    ("Nếu là bạn, bạn đi kiện ông Túc ngay, hay im lặng chờ thời?",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', s=.85)],
          card=dict(type='choice', a='KIỆN NGAY', b='IM LẶNG CHỜ THỜI', fs=36, y=580)), 'cang'),
    ("Ông Hổ bảo, kiện người không có chứng, thì người bị phạt là mình.",
     dict(bg='lang_song', cast=[HO(x=540, pose='dung', prop='giao', expr='thuong', talk=True, focus=True)]), 'lang'),
    ("Tôi quyết định đợi trời sáng, mang sổ đến tìm ông Thịnh.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', prop='so', expr='gian', focus=True)]), 'lang'),
    # --- sáng: quân hầu
    ("Trời vừa hửng, chưa kịp đi, thì có tiếng ngựa dừng trước bãi cát.",
     dict(bg='lang_song', label='RẠNG SÁNG', cast=[K(x=330, pose='dung', expr='ngac'), HO(x=740, pose='dung', prop='giao', expr='ngac', flip=True)]), 'cang'),
    ("Một quân hầu áo nâu, đeo thẻ bài, bước xuống.",
     dict(bg='lang_song', cast=[dict(id='linh', name='QUÂN HẦU', x=540, pose='di', expr='thuong', focus=True)]), 'cang'),
    ("Ông Hổ vừa trông thấy thẻ bài, liền đứng thẳng người.",
     dict(bg='lang_song', cast=[HO(x=360, pose='dung', prop='giao', expr='ngac', focus=True), dict(id='linh', name='QUÂN HẦU', x=760, pose='dung', expr='thuong', flip=True)]), 'cang'),
    ("Quân hầu hỏi, ai là người tên Khải, đếm kho muối mấy hôm nay.",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='so'), dict(id='linh', name='QUÂN HẦU', x=740, pose='chi', expr='thuong', talk=True, flip=True, focus=True)]), 'cang'),
    ("Tôi bước ra, cuốn sổ cháy sém vẫn kẹp dưới nách.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', prop='so', expr='thuong', focus=True)]), 'cang'),
    ("Hắn nói: Thái úy cho gọi.",
     dict(bg='lang_song', cast=[dict(id='linh', name='QUÂN HẦU', x=540, pose='chi', expr='thuong', talk=True, focus=True)],
          card=dict(type='banner', text='THÁI ÚY CHO GỌI', fs=46, y=566)), 'cang'),
    ("Năm 1075, chức Thái úy là của Lý Thường Kiệt.",
     dict(bg='cung', cast=[], card=dict(type='banner', text='THÁI ÚY LÝ THƯỜNG KIỆT', fs=40, y=566)), 'cang'),
    ("Một vị Thái úy cho người đi gọi kẻ đếm muối, chuyện ấy không hề bình thường.",
     dict(bg='cung', cast=[K(x=540, pose='dung', prop='so', expr='so', focus=True)],
          card=dict(type='paper', lines=['THÁI ÚY', '↓', 'KẺ ĐẾM MUỐI?'], fs=40, y=570)), 'cang'),
    ("Giờ người đó cho gọi tôi.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='ngac', focus=True)], cam=[[1.0, 540, 960], [1.2, 540, 1060]]), 'cang'),
    ("Ngọc Anh chạy tới, nhét vào tay tôi nắm xôi còn nóng.",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='cuoi'), NA(x=740, pose='chi', expr='thuong', talk=True, flip=True)]), 'lang'),
    ("Cô dặn, vào đó chỉ nói về con số, đừng nói điều gì khác.",
     dict(bg='lang_song', cast=[NA(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='CHỈ NÓI VỀ CON SỐ', fs=40, y=566)), 'lang'),
    # --- kết
    ("Tôi trèo lên lưng ngựa sau quân hầu, bỏ lại nhà trọ còn bốc khói.",
     dict(bg='lang_song', fire=[[860, 860, .35]], cast=[K(x=380, pose='di', prop='so', expr='thuong'), dict(id='linh', name='QUÂN HẦU', x=600, pose='di', expr='thuong')]), 'ket'),
    ("Tôi vừa nói chữ không với một ông quan, và suýt mất mạng vì chữ ấy.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', prop='so', expr='thuong', focus=True)], cam=[[1.0, 540, 960], [1.15, 540, 1060]]), 'ket'),
    ("Bạn đoán Thái úy gọi tôi đến để thưởng, hay để hỏi tội?",
     dict(bg='cung', cast=[K(x=540, pose='dung', expr='thuong', s=.85)],
          card=dict(type='choice', a='ĐỂ THƯỞNG', b='ĐỂ HỎI TỘI', fs=40, y=580)), 'ket'),
]

PARA_STARTS = ('Đêm qua, quan thuế', 'Sáng hôm sau', 'Ra khỏi cửa', 'Tối đó', 'Rồi tôi ngửi', 'Sau hiên nhà', 'Trời vừa hửng',
               'Tôi trèo lên')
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
        end_next='TẬP 14: PHỦ THÁI ÚY', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t13.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
