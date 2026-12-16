#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 26: Người đeo chuỗi hạt (HƯỚNG MỚI 09/12).

Nối tập 25: ở bến Liêm châu, Khải thấy Đỗ Minh Túc (nhân vật HƯ CẤU) lần chuỗi hạt trên thuyền của tay lái buôn bán pha lê.
Luật: mở đầu 2 câu, bìa "TẬP 26" to, ~2:55. Không cảnh đánh nhau, không máu me.

CÓ THẬT (≥ 2 nguồn):
- Quân Đại Việt lấy Khâm châu (30/12/1075) rồi Liêm châu (2/1/1076); sau đó Lý Thường Kiệt kéo quân lên phía bắc, hội với cánh Tông Đản vây Ung châu, nơi Tô Giám giữ thành.
  Nguồn: SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập"; Đại Đoàn Kết "Tông Đản – danh tướng phạt Tống"; en.wikipedia "Lý–Song War" (Su Jian).
  (Trong truyện chỉ nói "lên phía bắc, về Ung châu", không nêu ngày.)
- KHOA HỌC: chữ viết bằng nước chanh/nước cơm chua khô thì không thấy, hơ nóng sẽ ngả nâu và hiện ra; thuyền đáy sâu mắc cạn khi nước ròng trên bãi ngầm; lấy lời khai từng người riêng rẽ rồi đối chiếu.
HƯ CẤU: Túc, lái buôn, bức thư mật, việc bắt giữ Túc, mọi lời thoại. Không ai bị hành hạ; Túc được giải về kinh để triều đình xét.
"""
import json, sys

EP = 26
JOB = 'tmdv-t26'
TITLE = 'Người đeo chuỗi hạt'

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

S = [
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, kẻ đã đốt nhà tôi, khoan thuyền lương, đổ muối vào nước uống của cả đoàn quân, đang đứng ngay trước mặt tôi.",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='gian'), TC(x=740, pose='dung', expr='cuoi', flip=True)]), 'cang'),
    ("Tập trước, tôi chứng minh dấu lò trên thỏi sắt là giả, đưa cả đoàn thuyền vào Liêm châu, rồi thấy Đỗ Minh Túc đứng trên một chiếc thuyền buôn.",
     dict(bg='lang_song', label='TẬP TRƯỚC', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)]), 'lang'),
    ("Chiếc thuyền ấy đang kéo buồm, định rời bến.",
     dict(bg='lang_song', baskets=[THUYEN(540, 220, '')], cast=[]), 'cang'),
    ("Ông Hổ đòi chèo thuyền nhỏ đuổi theo ngay.",
     dict(bg='lang_song', cast=[HO(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Ông nói, để hắn ra được biển thì có mười chiếc thuyền cũng không đuổi kịp.",
     dict(bg='lang_song', cast=[HO(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'cang'),
    ("Tôi giữ tay ông lại, nhìn mặt nước, rồi nhìn tấm bản đồ luồng sâu tôi vừa vẽ hôm qua.",
     dict(bg='lang_song', cast=[K(x=330, pose='cam', prop='so', expr='gian'), HO(x=740, pose='dung', expr='gian', flip=True)]), 'lang'),
    ("Nước đang ròng, mà đường ra biển của chiếc thuyền ấy phải đi qua một bãi ngầm.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['NƯỚC ĐANG RÒNG', 'PHÍA TRƯỚC: BÃI NGẦM'], fs=38, y=570)), 'lang'),
    ("Thuyền buôn chở nặng, đáy sâu, chỉ chừng nửa canh giờ nữa là sẽ mắc cạn.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Đuổi theo thì người ta biết mình đã bị phát hiện, còn chờ thì con nước sẽ giữ họ lại thay mình.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.1, 540, 1000]]), 'ket'),
    ("Đúng nửa canh giờ sau, chiếc thuyền khựng lại giữa luồng, buồm căng gió mà thân không nhích được một tấc.",
     dict(bg='lang_song', baskets=[THUYEN(540, 220, '')], cast=[],
          card=dict(type='banner', text='MẮC CẠN', fs=46, y=566)), 'ket'),
    ("Thuyền nhỏ của quân ta chỉ việc chèo ra, không một ai phải rút vũ khí.",
     dict(bg='lang_song', baskets=[THUYEN(360, 220, ''), THUYEN(760, 140, '')], cast=[]), 'ket'),
    ("Ông Hổ quay sang nhìn tôi, lắc đầu cười, bảo lần đầu tiên thấy biển đi bắt người giùm.",
     dict(bg='lang_song', cast=[HO(x=330, pose='dung', expr='cuoi', talk=True), K(x=740, pose='dung', expr='cuoi', flip=True)]), 'ket'),
    # --- thẩm vấn
    ("Túc vẫn cười, vẫn lần chuỗi hạt, bảo rằng ông sang đây để đòi một món nợ muối của lái buôn.",
     dict(bg='lang_song', cast=[TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True)]), 'lang'),
    ("Tay lái buôn cũng nói y như thế, từng chữ một.",
     dict(bg='lang_song', cast=[LB(x=540, pose='dung', expr='so', talk=True, focus=True)]), 'lang'),
    ("Giống nhau từng chữ, nghĩa là đã học thuộc từ trước.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='GIỐNG NHAU TỪNG CHỮ = ĐÃ HỌC THUỘC', fs=32, y=566)), 'lang'),
    ("Tôi xin Thái úy cho tách hai người ra hai khoang, hỏi riêng từng người, những câu nhỏ mà không ai kịp thuộc.",
     dict(bg='lang_song', cast=[K(x=330, pose='chi', expr='gian', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='paper', lines=['HỎI RIÊNG TỪNG NGƯỜI', 'CÂU NHỎ, KHÔNG KỊP THUỘC'], fs=36, y=570)), 'lang'),
    ("Ông đến Liêm châu hôm nào, ngủ ở đâu, ăn cơm với gì.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Túc nói đến được ba hôm, lái buôn nói đã mười ngày.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', lines=['TÚC: 3 HÔM', 'LÁI BUÔN: 10 NGÀY'], fs=40, y=570)), 'cang'),
    ("Túc bảo ngủ trên thuyền, lái buôn lại khai ông ngủ ở nhà trọ đầu bến.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', lines=['TÚC: NGỦ TRÊN THUYỀN', 'LÁI BUÔN: NHÀ TRỌ ĐẦU BẾN'], fs=36, y=570)), 'cang'),
    ("Một lời nói dối dễ giữ, nhưng muốn giữ cả trăm chi tiết nhỏ quanh nó thì không ai làm nổi.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    ("Ngày nay người ta vẫn hỏi cung theo đúng cách ấy, tách riêng từng người rồi so từng chi tiết vụn vặt.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    # --- thư mật
    ("Trong hòm của Túc, quân ta tìm thấy một xấp giấy trắng tinh, gấp vuông vức, cất kỹ dưới đáy.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.15, 540, 1050]]), 'cang'),
    ("Không ai cất giấy trắng kỹ như cất vàng.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)]), 'cang'),
    ("Tôi ngửi tờ giấy, có mùi chua nhẹ, mùi nước chanh.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)]), 'lang'),
    ("Tôi hơ tờ giấy trên ngọn đèn dầu, cách một gang tay.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)]), 'cang'),
    ("Nước chanh khô thì vô hình, nhưng gặp nóng sẽ cháy sém trước giấy, ngả màu nâu.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['NƯỚC CHANH KHÔ = VÔ HÌNH', 'HƠ NÓNG → NGẢ NÂU'], fs=36, y=570)), 'lang'),
    ("Từng dòng chữ nâu hiện lên, như có ai đang viết dưới ngọn lửa.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='so', focus=True)], cam=[[1.18, 540, 1050]]), 'cang'),
    ("Ông Hổ lùi lại một bước, lẩm bẩm, ma thuật, rồi tôi phải giải thích mãi ông mới chịu đứng gần.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[HO(x=330, pose='dung', expr='so'), K(x=740, pose='cam', expr='cuoi', flip=True)]), 'ket'),
    ("Đó là danh sách những bến sông nơi thuyền lương Đại Việt hay dừng, số thuyền, và giờ con nước.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='so', focus=True)],
          card=dict(type='banner', text='DANH SÁCH BẾN THUYỀN LƯƠNG', fs=38, y=566)), 'buon'),
    ("Cuối thư là một dòng, sắt đã gửi đủ, chờ bên ấy trả bạc.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='buon', focus=True)]), 'buon'),
    ("Chuỗi hạt, hạt gỗ trong thùng nước, lời thuyền phu, thỏi sắt dấu giả, và giờ là bức thư, năm mảnh ghép khớp vào nhau.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='paper', lines=['1. HẠT GỖ', '2. LỜI THUYỀN PHU', '3. SẮT DẤU GIẢ', '4. THƯ CHỮ ẨN', '5. CHUỖI HẠT'], fs=32, y=560)), 'ket'),
    # --- lựa chọn
    ("Lính trên thuyền ai cũng muốn xử Túc ngay tại bến.",
     dict(bg='lang_song', cast=[dict(id='linh', x=320, s=.85, pose='dung', expr='gian'), HO(x=540, pose='dung', expr='gian'), dict(id='linh', x=760, s=.85, pose='dung', expr='gian', flip=True)]), 'cang'),
    ("Nếu là bạn, bạn xử kẻ phản bội ngay tại chỗ, hay giải hắn về kinh cho triều đình xét?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='gian'), TC(x=740, pose='dung', expr='so', flip=True)],
          card=dict(type='choice', a='XỬ TẠI CHỖ', b='GIẢI VỀ KINH', fs=40, y=580)), 'cang'),
    ("Thái úy cho niêm phong tất cả chứng cứ, ghi lời khai từng người, có điểm chỉ, rồi giải Túc về kinh.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='NIÊM PHONG – GHI LỜI KHAI – GIẢI VỀ KINH', fs=30, y=566)), 'ket'),
    ("Ông nói, giết hắn ở đây thì chỉ là một cơn giận, đưa hắn ra trước triều đình mới là phép nước.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='dung', expr='gian', talk=True, focus=True)], cam=[[1.1, 540, 1000]]), 'ket'),
    ("Tôi chợt hiểu, chứng cứ tôi gom bao lâu nay không phải để trả thù, mà để không ai có thể chối.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    ("Một ông quan có thể mua chuộc người làm chứng, nhưng không mua chuộc được cả năm mảnh ghép cùng lúc.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    ("Lần đầu tiên, Túc ngừng lần chuỗi hạt.",
     dict(bg='lang_song', cast=[TC(x=540, pose='dung', expr='buon', focus=True)], cam=[[1.15, 540, 1000]]), 'buon'),
    ("Ông nhìn tôi, giọng vẫn nhỏ nhẹ, cậu tưởng tôi làm việc này một mình sao?",
     dict(bg='lang_song', cast=[TC(x=540, pose='dung', expr='cuoi', talk=True, focus=True)]), 'cang'),
    ("Rồi ông không nói thêm một lời nào nữa.",
     dict(bg='lang_song', cast=[TC(x=540, pose='dung', expr='thuong', focus=True)]), 'cang'),
    # --- móc
    ("Đêm ấy, tôi đọc lại bức thư dưới đèn, lần này hơ thật lâu ở góc dưới cùng.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)]), 'cang'),
    ("Một dòng chữ nhỏ hơn hiện ra, viết vội.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='so', focus=True)], cam=[[1.18, 540, 1050]]), 'cang'),
    ("Viện binh phương bắc sẽ đến Ung châu trước khi thành ấy cạn lương.",
     dict(bg='lang_song', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='so', focus=True)],
          card=dict(type='banner', text='VIỆN BINH SẼ ĐẾN UNG CHÂU', fs=38, y=566)), 'cang'),
    ("Ở Ung châu, cánh quân của Tông Đản đang vây một tòa thành rất kiên cố.",
     dict(bg='kho', label='UNG CHÂU', cast=[TD(x=540, pose='dung', expr='gian', focus=True)]), 'cang'),
    ("Sáng hôm sau, Thái úy cho cả đạo quân nhổ trại, kéo lên phía bắc, về Ung châu.",
     dict(bg='lang_song', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='LÊN PHÍA BẮC – VỀ UNG CHÂU', fs=38, y=566)), 'ket'),
    ("Còn bạn, bạn nghĩ người đứng sau Túc là ai, một vị quan trong triều, hay một kẻ ở bên kia biên giới?",
     dict(bg='lang_song', cast=[K(x=330, pose='dung', expr='gian'), TC(x=740, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='choice', a='QUAN TRONG TRIỀU', b='BÊN KIA BIÊN GIỚI', fs=36, y=580)), 'cang'),
]

PARA_STARTS = ('Chiếc thuyền ấy đang', 'Túc vẫn cười', 'Trong hòm của Túc', 'Lính trên thuyền', 'Đêm ấy, tôi đọc lại')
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
        end_next='TẬP 27: BỐN MƯƠI NGÀY TRƯỚC THÀNH UNG', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t26.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
