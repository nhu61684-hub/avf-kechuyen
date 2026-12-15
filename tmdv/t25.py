#!/usr/bin/env python3
"""THIÊN MỆNH ĐẠI VIỆT – Tập 25: Dấu lò của thợ rèn (HƯỚNG MỚI 09/12).

Nối tập 24: trong kho lương Khâm châu có mấy chục thỏi sắt khắc dấu mũi tên chĩa xuống (dấu lò Phạm Văn Thiết, tập 16).
Luật: mở đầu 2 câu, bìa "TẬP 25" to, ~2:55. KHÔNG cảnh giao chiến, không máu me, không cách làm binh khí.

CÓ THẬT (≥ 2 nguồn):
- Sau Khâm châu, quân Lý đánh lấy Liêm châu (cuối 1075); Khâm, Liêm là căn cứ lương thảo của Tống.
  Nguồn: en.wikipedia "Timeline of the Lý dynasty"; en.wikipedia "Lý Nhân Tông"; Đại Đoàn Kết "Tông Đản – danh tướng phạt Tống"; SGGP (bài trên).
- KHOA HỌC: mỗi dụng cụ để lại vết riêng (giám định dấu vết công cụ); dây dọi bôi mỡ ở đáy để đo sâu và lấy mẫu đáy biển (cát/bùn) khi chọn chỗ neo.
HƯ CẤU: thỏi sắt giả dấu, vết nứt trên con dấu thật của Thiết, mảnh giấy gói hàng của hiệu buôn, người đeo chuỗi hạt trên thuyền buôn ở Liêm châu, mọi lời thoại.
"""
import json, sys

EP = 25
JOB = 'tmdv-t25'
TITLE = 'Dấu lò của thợ rèn'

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
    ("Tôi từ năm 2026 rơi về năm 1075, và hôm nay, một vết búa nhỏ bằng hạt gạo sẽ quyết định một người thợ vô tội có mất đầu hay không.",
     dict(bg='kho', cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.15, 540, 1050]]), 'cang'),
    ("Tập trước, quân ta vào được Khâm châu, nhưng trong kho lương của Tống, tôi thấy mấy chục thỏi sắt mang dấu lò của Phạm Văn Thiết.",
     dict(bg='kho', label='TẬP TRƯỚC', cast=[K(x=540, pose='dung', expr='so', focus=True)],
          card=dict(type='banner', text='DẤU ↓ CỦA LÒ THIẾT', fs=40, y=566)), 'lang'),
    ("Đêm ấy tôi không ngủ.",
     dict(bg='kho', night=True, cast=[K(x=540, pose='ngoi', expr='buon', focus=True)]), 'buon'),
    ("Nếu tôi trình ngay lên Thái úy, Thiết sẽ bị bắt ngay khi quân về kinh.",
     dict(bg='kho', night=True, cast=[K(x=540, pose='ngoi', expr='buon', focus=True)]), 'buon'),
    ("Nếu tôi giấu đi, tôi phản lại chính người đã tin tôi.",
     dict(bg='kho', night=True, cast=[K(x=540, pose='ngoi', expr='buon', focus=True)], cam=[[1.1, 540, 1000]]), 'buon'),
    ("Nếu là bạn, bạn trình ngay lên Thái úy, hay tự mình kiểm cho ra lẽ trước đã?",
     dict(bg='kho', night=True, cast=[K(x=330, pose='ngoi', expr='gian'), LTK(x=740, pose='dung', expr='gian', flip=True)],
          card=dict(type='choice', a='TRÌNH NGAY', b='KIỂM TRƯỚC', fs=40, y=580)), 'cang'),
    ("Tôi chọn làm cả hai, trình ngay, và xin Thái úy cho tôi một đêm để chứng minh.",
     dict(bg='cung', cast=[K(x=330, pose='dung', expr='gian', talk=True), LTK(x=740, pose='dung', expr='gian', flip=True)]), 'lang'),
    ("Thái úy chỉ nói một câu, sắt không biết nói dối, ngươi cứ hỏi nó.",
     dict(bg='cung', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='banner', text='SẮT KHÔNG BIẾT NÓI DỐI', fs=40, y=566)), 'ket'),
    # --- giám định
    ("Ở thời của tôi, có một nghề chuyên đọc dấu vết mà dụng cụ để lại.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    ("Không có hai chiếc búa, hai con dấu nào giống hệt nhau, mỗi cái đều có vết sứt, vết mòn riêng, như dấu vân tay.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='dung', expr='thuong', focus=True)],
          card=dict(type='banner', text='MỖI DỤNG CỤ = 1 DẤU VÂN TAY', fs=36, y=566)), 'lang'),
    ("Tôi giở cuốn sổ ra, trang tôi chép dấu lò của Thiết hôm ở bên sông Tô.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)]), 'lang'),
    ("Hôm ấy tôi vẽ rất kỹ, vì thấy ở đầu mũi tên có một vết nứt nhỏ, chẻ làm đôi.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', lines=['DẤU THẬT: ĐẦU MŨI TÊN', 'CÓ VẾT NỨT CHẺ ĐÔI'], fs=38, y=570)), 'lang'),
    ("Con dấu của Thiết đã nứt từ mấy năm, ông lười làm cái mới.",
     dict(bg='lang_song', label='LÒ RÈN SÔNG TÔ (NHỚ LẠI)', fire=[[820, 1000, .5]], cast=[TT(x=540, pose='cam', expr='cuoi', focus=True)]), 'lang'),
    ("Tôi đưa đèn soi từng thỏi sắt trong kho.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.15, 540, 1050]]), 'cang'),
    ("Ba mươi tám thỏi, không thỏi nào có vết nứt.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='cuoi', focus=True)],
          card=dict(type='banner', text='38 THỎI – 0 VẾT NỨT', fs=42, y=566)), 'ket'),
    ("Ông Hổ cầm đèn soi lại lần nữa, rồi khẽ thở phào, như vừa được tha tội thay cho bạn mình.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[HO(x=540, pose='dung', expr='cuoi', focus=True)]), 'ket'),
    ("Thứ hai, dấu của Thiết là đóng bằng búa, tay phải, nên bao giờ cũng lún sâu bên trái, nông bên phải.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)],
          card=dict(type='paper', lines=['DẤU THẬT: LÚN LỆCH', 'TRÁI SÂU – PHẢI NÔNG'], fs=38, y=570)), 'lang'),
    ("Còn dấu trên mấy thỏi này thì phẳng lì, đều tăm tắp, như in từ một cái khuôn.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)]), 'lang'),
    ("Thứ ba, tôi nhờ ông Hổ chặt đôi một thỏi.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[HO(x=540, pose='cam', expr='gian', focus=True)]), 'cang'),
    ("Sắt Thiết làm là sắt rèn, đập đi đập lại, mặt gãy có thớ như thớ gỗ.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)]), 'lang'),
    ("Còn mặt gãy của thỏi này lỗ chỗ như bọt, đó là sắt nấu chảy rồi đổ khuôn, một kiểu làm khác hẳn.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['SẮT RÈN: CÓ THỚ', 'SẮT NÀY: LỖ BỌT'], fs=40, y=570)), 'ket'),
    ("Ba bằng chứng, một kết luận, có kẻ đã làm giả dấu lò của Thiết.",
     dict(bg='kho', night=True, lantern=(540, 960), cast=[K(x=540, pose='dung', expr='cuoi', focus=True)],
          card=dict(type='banner', text='DẤU GIẢ – THIẾT VÔ TỘI', fs=40, y=566)), 'ket'),
    ("Kẻ ấy muốn hai điều, bán sắt cho giặc, và nếu lộ thì đổ tội cho một người thợ chẳng có ai che chở.",
     dict(bg='kho', night=True, cast=[K(x=540, pose='dung', expr='buon', focus=True)]), 'buon'),
    ("Một người thợ nghèo, không họ hàng làm quan, là người dễ bị đổ tội nhất trên đời.",
     dict(bg='kho', night=True, cast=[K(x=540, pose='dung', expr='buon', focus=True)], cam=[[1.1, 540, 1000]]), 'buon'),
    ("Sáng ra, Thái úy nghe xong, cho ghi cả ba bằng chứng vào sổ, rồi niêm phong một thỏi để mang về kinh.",
     dict(bg='cung', cast=[LTK(x=540, pose='dung', expr='gian', focus=True)],
          card=dict(type='banner', text='NIÊM PHONG 1 THỎI LÀM CHỨNG', fs=36, y=566)), 'ket'),
    ("Ông bảo, phạt sai một người ngay, còn tệ hơn tha một kẻ gian.",
     dict(bg='cung', cast=[LTK(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Tôi ghi thêm vào sổ một dòng, phải tìm cho ra kẻ đã làm cái khuôn có con dấu giả.",
     dict(bg='cung', cast=[K(x=540, pose='ngoi_giay', expr='gian', focus=True)],
          card=dict(type='paper', lines=['AI LÀM KHUÔN DẤU GIẢ?'], fs=40, y=580)), 'cang'),
    # --- Liêm châu
    ("Mấy hôm sau, đoàn thuyền tiến về Liêm châu, căn cứ thứ hai của nhà Tống trên bờ biển này.",
     dict(bg='lang_song', label='HƯỚNG LIÊM CHÂU', baskets=[THUYEN(360, 200, ''), THUYEN(760, 170, '')], cast=[]), 'cang'),
    ("Vùng biển này nhiều bãi ngầm, lão hoa tiêu cũng chưa từng vào.",
     dict(bg='lang_song', cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='dung', expr='so', focus=True)]), 'cang'),
    ("Tôi buộc một cục chì vào đầu dây có thắt nút, đáy cục chì trét một lớp mỡ.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['DÂY THẮT NÚT', '+ CỤC CHÌ', '+ MỠ Ở ĐÁY'], fs=40, y=570)), 'lang'),
    ("Thả xuống, đếm nút là biết nước sâu bao nhiêu, kéo lên, mỡ dính cát hay dính bùn là biết đáy biển ra sao.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)],
          card=dict(type='paper', lines=['ĐẾM NÚT = ĐỘ SÂU', 'MỠ DÍNH CÁT/BÙN = ĐÁY'], fs=38, y=570)), 'lang'),
    ("Đáy cát thì neo bám chắc, đáy bùn thì neo trôi, thuyền có thể mắc cạn lúc nước ròng.",
     dict(bg='lang_song', cast=[K(x=540, pose='chi', expr='gian', talk=True, focus=True)]), 'lang'),
    ("Những tấm hải đồ đầu tiên của các đội thuyền lớn đời sau cũng bắt đầu từ đúng những sợi dây dọi như thế này.",
     dict(bg='lang_song', cast=[K(x=540, pose='dung', expr='thuong', focus=True)]), 'lang'),
    ("Thuyền nhỏ đi trước dò đường, cứ mỗi trăm bước lại thả dây một lần, tôi ghi từng con số lên bản đồ.",
     dict(bg='lang_song', baskets=[THUYEN(540, 160, '')], cast=[K(x=860, pose='ngoi_giay', expr='gian', flip=True)]), 'lang'),
    ("Đến chiều, bản đồ đã có một đường luồng sâu chạy ngoằn ngoèo giữa các bãi ngầm, như một con rắn.",
     dict(bg='lang_song', cast=[K(x=540, pose='ngoi_giay', expr='cuoi', focus=True)],
          card=dict(type='paper', lines=['~ ĐƯỜNG LUỒNG SÂU ~', 'TRÁNH BÃI NGẦM'], fs=40, y=570)), 'ket'),
    ("Lão hoa tiêu bảo, có tấm bản đồ này, sau này con cháu ông đi biển cũng không sợ mắc cạn ở đây nữa.",
     dict(bg='lang_song', cast=[dict(id='quan', name='HOA TIÊU GIÀ', x=540, pose='chi', expr='cuoi', talk=True, focus=True)]), 'ket'),
    ("Theo đường luồng ấy, cả đoàn thuyền vào được Liêm châu mà không một chiếc nào mắc cạn.",
     dict(bg='lang_song', label='LIÊM CHÂU', baskets=[THUYEN(300, 200, ''), THUYEN(560, 220, ''), THUYEN(820, 170, '')], cast=[]), 'ket'),
    ("Rồi Liêm châu cũng vào tay quân Đại Việt, như sử sách đã chép.",
     dict(bg='kho', label='THÀNH LIÊM CHÂU', cast=[]), 'ket'),
    # --- móc
    ("Nhưng ở bến Liêm châu, giữa đám thuyền buôn bỏ lại, có một chiếc vẫn còn người.",
     dict(bg='lang_song', baskets=[THUYEN(540, 220, '')], cast=[]), 'cang'),
    ("Tôi giương ống nhòm.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='gian', focus=True)], cam=[[1.15, 540, 1000]]), 'cang'),
    ("Đó chính là chiếc thuyền của tay thương nhân đã bán cho tôi miếng pha lê làm ống nhòm, ở bến sông Thăng Long.",
     dict(bg='lang_song', cast=[K(x=540, pose='cam', expr='so', focus=True)]), 'cang'),
    ("Và đứng trên mũi thuyền, tay lần một chuỗi hạt, là một người đàn ông béo trắng, mặt luôn tươi cười.",
     dict(bg='lang_song', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)], cam=[[1.12, 540, 1000]]), 'cang'),
    ("Đỗ Minh Túc, quan coi thuế muối của kinh thành, lẽ ra đang ở Thăng Long, thì lại đứng ở bến cảng của giặc.",
     dict(bg='lang_song', cast=[TC(x=540, pose='dung', expr='cuoi', focus=True)],
          card=dict(type='banner', text='ĐỖ MINH TÚC Ở LIÊM CHÂU?', fs=38, y=566)), 'cang'),
    ("Bạn nghĩ xem, vì sao một ông quan Đại Việt lại có mặt ở đây, đúng lúc quân ta kéo đến?",
     dict(bg='lang_song', cast=[K(x=330, pose='cam', expr='gian'), TC(x=740, pose='dung', expr='cuoi', flip=True)],
          card=dict(type='choice', a='CHẠY TRỐN', b='ĐI GẶP AI ĐÓ', fs=40, y=580)), 'cang'),
]

PARA_STARTS = ('Đêm ấy tôi không ngủ', 'Ở thời của tôi', 'Thứ hai, dấu của Thiết', 'Sáng ra, Thái úy', 'Mấy hôm sau, đoàn thuyền', 'Nhưng ở bến Liêm châu')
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
        end_next='TẬP 26: NGƯỜI ĐEO CHUỖI HẠT', end_follow='THEO DÕI CHIẾN SỬ KÝ',
        end_note='Hoạt hình minh hoạ, giản lược',
        sents=[s for s, _, _ in S], shots=[sh for _, sh, _ in S], mood=[m for _, _, m in S])
    if voice:
        sp.update(voice)
    return sp


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tts':
        print(tts_text())
    else:
        json.dump(spec(), open(sys.argv[1] if len(sys.argv) > 1 else 'spec_t25.json', 'w'), ensure_ascii=False)
        print(len(S), 'cau')
