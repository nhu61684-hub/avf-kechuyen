#!/usr/bin/env python3
"""CCK – KẺ TRỘM ĐÊM Ở HỒNG CHÂU (vụ Đinh Công Tráng, TP Hưng Yên, 17/8/2018). 3 phần.

BẢN ÁN HIỆU LỰC: sơ thẩm TAND tỉnh Hưng Yên 14/8/2019 (tử hình tội Giết người + 4 năm tù Trộm cắp tài sản,
tổng hợp tử hình; bồi thường 423 triệu; cấp dưỡng 2 con đến 18 tuổi); phúc thẩm TAND cấp cao tại Hà Nội
17/12/2019 tại trụ sở TAND tỉnh Hưng Yên: giữ nguyên.

NGUỒN (chỉ để viết, KHÔNG đọc ra):
 [CA]  Công an tỉnh Hưng Yên – "Hành trình đưa tội ác ra ánh sáng" + bài phúc thẩm 17/12/2019
 [CAND] cand.vn – Xét xử phúc thẩm vụ án Đinh Công Tráng (18/12/2019)
 [TT]  tuoitre.vn – Tuyên án tử hình hung thủ giết 2 vợ chồng ở TP Hưng Yên (14/8/2019)
 [VTC] vtcnews.vn – 26/8/2018 (rà soát hơn 1.000 người); 4/9/2018 (dao có ADN chị Hoa và Tráng);
       25/1/2025 (trinh sát kể lại: gần 1.000 người, Tráng chỉ nhận trộm, nhận tội 3/9/2018)
 [BNA] baonghean.vn – 17 ngày đêm truy bắt (cửa chính khoá, cửa hông không then; mô tả nghi phạm;
       khám xét thu dao, quần áo, giày; ADN chị Hoa + Tráng; 3 ngày đấu tranh, nhận tội sáng 3/9)
 [SGGP] sggp.org.vn – Khởi tố (nhà số 6, khu phố Nam Tiến; anh Trường, chị Hoa)
 [BPL] baophapluat.vn – Tráng tốt nghiệp ĐH Luật, từng ~2 năm cán bộ tư pháp phường An Tảo
CHI TIẾT → NGUỒN
 - ~0h 17/8/2018, nhà số 6 Linh Đài, KP Nam Tiến, P. Hồng Châu: [CA][CAND][TT][SGGP]
 - cửa chính khoá, cửa hông không then: [BNA]; "vào nhà có cửa không khoá": [VTC 2025]
 - con trai ở phòng khách nghe động, thấy người lạ, hô; hung thủ chạy, xô ngã người ông: [CA][BNA]
 - hai vợ chồng được đưa cấp cứu, đều tử vong: [TT][CA]
 - mô tả: nam 20–35 tuổi, cao ~1m65–1m70 (BNA: 1m73), mũ lưỡi trai, đồ tối màu: [CA][VTC][BNA]
 - bỏ lại đôi giày ở hiện trường: [CA][BNA]
 - giả thuyết đột nhập trộm, bị phát hiện thì gây án: [CA][BNA]
 - rà soát khoảng 1.000 người (VTC 2018 "hơn", 2025 "gần") → nói "khoảng một nghìn": [VTC]
 - ~2h 18/8 trộm túi xách người nhà bệnh nhân, khoa Sản BVĐK tỉnh, hơn 130 triệu: [TT][CAND]
 - 27/7/2018 trộm điện thoại 6,2 triệu ở An Tảo: [TT][CAND]; cách vào: đêm, chủ ngủ, không khoá cửa: [CA]
 - từ vụ trộm 27/7 xác định Tráng: [CA][BNA]; dáng người khớp mô tả: [BNA]
 - Tráng SN 1977 (41 tuổi), An Tảo; cử nhân luật, từng cán bộ tư pháp phường; nghiện ma tuý: [CA][BPL][VTC]
 - ban đầu chỉ nhận trộm, chối giết người: [VTC][BNA][CA]
 - khám xét: dao, quần áo, giày: [BNA][CA]; ADN chị Hoa trên dao: [CA][VTC][BNA]; ADN Tráng: [VTC][BNA]
 - 3 ngày đối chất, 3/9/2018 nhận tội: [CA][VTC][BNA]
 - lời khai: vào lấy điện thoại ở đầu giường, chị Hoa tỉnh giấc, anh Trường lao vào: [CA][VTC 2025]
 - 17 ngày đêm, qua 2 kỳ nghỉ lễ: [CA][BNA]
 - án sơ thẩm/phúc thẩm, bồi thường, cấp dưỡng: [CA][CAND][TT]
ĐÃ BỎ (một nguồn hoặc các nguồn lệch): dấu vân tay mờ (chỉ VTC); mưa lớn đêm án mạng; bí số chuyên án;
  khoảng cách 6 km (chỉ VOV) → nói "vài cây số"; số mũi trinh sát; chuỗi người nhận đổi điện thoại (chỉ VTC);
  Tráng đi Hà Nội/Hải Dương sau án (chỉ BNA); lời ngoại phạm "đi bộ nhanh" (chỉ VTC); bệnh viện mất
  "2 điện thoại + 80 triệu" (CA, lệch với cáo trạng) → theo cáo trạng; tiền án cũ của Tráng (không cần).

Chạy: python3 cck/kichban/ketrom_hy.py <thư mục> → p1.json, p2.json, p3.json (chưa có voice_urls)
"""
import json, os, re, sys

SERIES = 'Kẻ trộm đêm ở Hồng Châu'
KEYS = ['đôi giày', 'cửa hông', 'chiếc túi xách', 'túi xách', 'điện thoại', 'ADN', 'tử hình', 'Đinh Công Tráng',
        'không then', 'một nghìn', '27 tháng 7', 'luật', 'con dao', '3 tháng 9']

DT = {'who': 'dieutra', 'tag': 'ĐIỀU TRA VIÊN'}
TS = {'who': 'trinhsat', 'tag': 'TRINH SÁT'}
KL = {'who': 'nghipham', 'tag': 'KẺ LẠ'}
TR = {'who': 'trang', 'tag': 'ĐINH CÔNG TRÁNG'}


def c(base, **kw):
    d = dict(base); d.update(kw); return d


def X(who, **kw):
    d = {'who': who}; d.update(kw); return d


# ------------------------------------------------------------------ PHẦN 1
P1 = [
    ("Hai vợ chồng tử vong ngay trong nhà mình lúc nửa đêm, và kẻ gây án lọt vào qua một cánh cửa không có then cài.",
     dict(bg='nha_ngoai', cast=[c(KL, x=780, act='sneak>look', **{'from': 260})], mood='mo', cam='wide')),
    ("Mở hồ sơ ra, mình làm thám tử với các bạn.",
     dict(type='insert', prop='ho_so', ev='HỒ SƠ VỤ ÁN', tag1='HƯNG YÊN • 2018', mood='mo')),
    ("Thành phố Hưng Yên, khoảng 0 giờ, rạng sáng ngày 17 tháng 8 năm 2018.",
     dict(bg='pho_dem', extras=[X('nguoidan', x=880, act='walk', **{'from': 1100})], cast=[c(KL, x=430, act='sneak>look', **{'from': -120})],
          label='0H • 17/8/2018', mood='dieu_tra')),
    ("Ngôi nhà số 6 đường Linh Đài, phường Hồng Châu, đã tắt đèn đi ngủ.",
     dict(bg='nha_ngoai', cast=[c(KL, x=560, act='sneak>look', **{'from': 200})], label='SỐ 6 LINH ĐÀI • HỒNG CHÂU', cam='mid:600')),
    ("Cửa chính khóa, nhưng cánh cửa hông thì không có then cài.",
     dict(type='insert', prop='cua', ev='CỬA HÔNG', tag1='KHÔNG THEN CÀI', cards=[{'t': 'Cửa chính: khóa'}, {'t': 'Cửa hông: không then', 'red': True}])),
    ("Ghi chú thứ nhất: kẻ lạ vào nhà không cần phá khóa.",
     dict(bg='office', cast=[c(DT, x=420, act='write'), c(TS, x=720, act='nod', face='l')], cards=[{'t': 'Ghi chú 1: không phá khóa'}], cam='two')),
    ("Người con trai ở phòng khách bỗng nghe tiếng động lạ từ phòng ngủ của bố mẹ.",
     dict(bg='phong_khach', cards=[{'t': 'Tiếng động lạ'}], cam='mid:700', label='PHÒNG KHÁCH • TẦNG 1')),
    ("Cậu chạy tới, thấy một người lạ trong phòng, và hô hoán.",
     dict(bg='phong_ngu', shake=1, cards=[{'t': 'Hô hoán', 'red': True}], cam='wide')),
    ("Kẻ đó lao ra ngoài, xô ngã người ông trong nhà, rồi biến mất vào bóng tối.",
     dict(bg='phong_khach', cast=[c(KL, x=880, act='flee', to_x=1350), X('ongcu', x=420, act='shock', tag='NGƯỜI ÔNG')], shake=1, mood='cang')),
    ("Anh Trường và chị Hoa được đưa đi cấp cứu, nhưng cả hai không qua khỏi.",
     dict(bg='benh_vien', extras=[X('bacsi', x=300, act='walk', **{'from': 80}), X('bacsi', x=760, act='sad')], cards=[{'t': 'Hai nạn nhân tử vong', 'red': True}], mood='buon')),
    ("Thử đặt mình vào vị trí điều tra viên tới hiện trường đêm ấy.",
     dict(bg='nha_ngoai', cast=[c(DT, x=400, act='walk>look', **{'from': -100}), c(TS, x=700, act='search')], extras=[X('canhsat', x=900, act='wait')], mood='dieu_tra', label='KHÁM NGHIỆM HIỆN TRƯỜNG')),
    ("Mình có gì trong tay?",
     dict(bg='office', cast=[c(DT, x=540, act='turn>talk')], cam='mid:540')),
    ("Một lời tả rất mơ hồ: đàn ông, khoảng 20 đến 35 tuổi, cao chừng một mét sáu lăm đến một mét bảy.",
     dict(bg='office', cast=[c(KL, x=540, act='stand')], cards=[{'t': 'Nam • 20–35 tuổi'}, {'t': 'Cao khoảng 1m65 – 1m70'}], label='NHÂN CHỨNG', cam='mid:540')),
    ("Đội mũ lưỡi trai, mặc đồ tối màu.",
     dict(type='insert', prop='mu', ev='LỜI TẢ', tag1='MŨ LƯỠI TRAI', tag2='ĐỒ TỐI MÀU')),
    ("Và đôi giày hắn bỏ lại khi tháo chạy.",
     dict(type='insert', prop='giay', ev='VẬT CHỨNG 01', tag1='BỎ LẠI HIỆN TRƯỜNG', stamp='VẬT CHỨNG')),
    ("Một ban chuyên án được lập ngay.",
     dict(bg='office', cast=[c(DT, x=380, act='point'), c(TS, x=700, act='nod', face='l')], extras=[X('canhsat', x=560, act='write')], cards=[{'t': 'Lập ban chuyên án'}])),
    ("Giả thuyết đầu tiên: một kẻ đột nhập để trộm, bị phát hiện thì gây án.",
     dict(type='board', board={'cards': ['Đột nhập|ban đêm', '!Bị phát hiện', 'Gây án|rồi bỏ chạy'], 'pos': [[300, 560], [770, 700], [420, 960]], 'links': [[0, 1], [1, 2]], 'at': [0, 0.8, 1.6]}, mood='dieu_tra')),
    ("Nhưng khoan, nếu chỉ là trộm vặt, vì sao kẻ đó lại mang theo hung khí?",
     dict(bg='office', cast=[c(DT, x=540, act='shake_head')], cards=[{'t': 'Vì sao mang hung khí?', 'red': True}], cam='close:540,1090')),
    ("Trinh sát bắt đầu rà soát từng người khả nghi quanh vùng.",
     dict(bg='pho_dem', cast=[c(TS, x=420, act='walk>knock', **{'from': -80})], extras=[X('nguoidan', x=760, act='talk', face='l'), X('trinhsat', x=900, act='read')], label='RÀ SOÁT')),
    ("Rồi con số lên tới khoảng một nghìn người.",
     dict(type='insert', prop='ho_so', ev='DANH SÁCH RÀ SOÁT', cards=[{'t': 'Khoảng 1.000 người'}], tag1='CHƯA CÓ MANH MỐI')),
    ("Vẫn chưa có một cái tên.",
     dict(bg='office', cast=[c(DT, x=420, act='sad'), c(TS, x=700, act='shake_head', face='l')], cam='two', mood='cang')),
    ("Trong khi ấy, ngay đêm hôm sau, khoảng 2 giờ sáng, ở khoa sản bệnh viện đa khoa tỉnh.",
     dict(bg='benh_vien', cast=[c(KL, x=560, act='sneak', **{'from': 1250})], extras=[X('phunu', x=250, act='sad')], label='2H • 18/8/2018', mood='soc')),
    ("Một chiếc túi xách của người nhà bệnh nhân biến mất.",
     dict(type='insert', prop='tui_xach', ev='VỤ TRỘM 18/8', tag1='KHOA SẢN', stamp='MẤT TRỘM')),
    ("Trong túi có tiền và giấy tờ, trị giá hơn một trăm ba mươi triệu đồng.",
     dict(type='insert', prop='tien', ev='VỤ TRỘM 18/8', cards=[{'t': 'Hơn 130 triệu đồng'}])),
    ("Một vụ án mạng trong đêm, một vụ trộm giữa bệnh viện.",
     dict(type='board', board={'cards': ['!Án mạng|0h 17/8', 'Túi xách|2h 18/8'], 'pos': [[310, 700], [770, 700]], 'links': [], 'at': [0, 0.6]})),
    ("Thử nghĩ xem: [nghỉ 0.6] hai vụ này, có phải cùng một bàn tay?",
     dict(type='board', cont=True, board={'cards': ['!Án mạng|0h 17/8', 'Túi xách|2h 18/8', '?'], 'pos': [[310, 700], [770, 700], [540, 980]], 'links': [[0, 2], [1, 2]], 'at': [0, 0, 0.8]}, cards=[{'t': 'Cùng một bàn tay?', 'red': True}])),
]

# ------------------------------------------------------------------ PHẦN 2
P2 = [
    ("Hai vụ ấy đúng là cùng một bàn tay, nhưng để lần ra bàn tay đó, trinh sát phải quay về một vụ trộm cũ hơn.",
     dict(bg='phong_tro', cast=[c(KL, x=520, act='sneak>search', **{'from': -100})], mood='dieu_tra', label='VỤ TRỘM CŨ')),
    ("Phần trước, mình dừng lại ở cánh cửa hông không then, đôi giày bỏ lại, và chiếc túi xách mất ở khoa sản.",
     dict(type='board', board={'cards': ['Cửa hông|không then', 'Đôi giày', 'Túi xách|khoa sản'], 'pos': [[300, 560], [780, 640], [480, 960]], 'links': [[0, 1], [1, 2]], 'at': [0, 1.2, 2.6]})),
    ("Giờ mở tiếp hồ sơ.",
     dict(type='insert', prop='ho_so', ev='HỒ SƠ VỤ ÁN', tag1='PHẦN 2')),
    ("Gần một tháng trước án mạng, ngày 27 tháng 7, một chiếc điện thoại trị giá hơn sáu triệu đồng bị trộm ở phường An Tảo.",
     dict(type='insert', prop='dien_thoai', ev='VỤ TRỘM 27/7', tag1='HƠN 6 TRIỆU ĐỒNG', label='27/7/2018 • AN TẢO')),
    ("Kiểu gây án rất quen: ban đêm, chủ nhà đang ngủ, cửa không khóa.",
     dict(bg='phong_tro', cast=[c(KL, x=640, act='sneak>search', **{'from': 1250})], cards=[{'t': 'Ban đêm • cửa không khóa'}])),
    ("Ghi chú thứ hai: nghe có giống cánh cửa hông ở Hồng Châu không?",
     dict(bg='office', cast=[c(DT, x=420, act='point'), c(TS, x=720, act='nod', face='l')], cards=[{'t': 'Ghi chú 2: cùng một kiểu'}], cam='two')),
    ("Trinh sát lần theo vụ trộm này.",
     dict(bg='hem', cast=[c(TS, x=520, act='walk>look', **{'from': -100})], extras=[X('trinhsat', x=820, act='phone')], mood='cang')),
    ("Và từ đó, một cái tên hiện ra: Đinh Công Tráng.",
     dict(type='insert', prop='ho_so', ev='ĐỐI TƯỢNG', tag1='ĐINH CÔNG TRÁNG', tag2='SN 1977', stamp='TÌNH NGHI')),
    ("Bốn mươi mốt tuổi, sống ở phường An Tảo, chỉ cách nhà nạn nhân vài cây số.",
     dict(type='insert', prop='ban_do', ev='AN TẢO → HỒNG CHÂU', tag1='VÀI CÂY SỐ')),
    ("Nhưng chi tiết khiến mình phải dừng lại là lý lịch của người này.",
     dict(bg='office', cast=[c(DT, x=540, act='read')], cam='mid:540', mood='dieu_tra')),
    ("Hắn tốt nghiệp đại học luật, từng làm cán bộ tư pháp ở phường.",
     dict(bg='office', cast=[c(TR, x=540, act='stand')], cards=[{'t': 'Cử nhân luật'}, {'t': 'Từng là cán bộ tư pháp'}], label='LÝ LỊCH', cam='mid:540')),
    ("Rồi sa vào ma túy.",
     dict(bg='hem', cast=[c(TR, x=480, act='sad')], cards=[{'t': 'Nghiện ma túy', 'red': True}], cam='mid:480')),
    ("Đối chiếu với lời tả đêm án mạng, dáng người khớp.",
     dict(bg='office', cast=[c(KL, x=330, act='stand', tag='LỜI TẢ'), c(TR, x=750, act='stand')], cards=[{'t': 'Dáng người: khớp'}], cam='two')),
    ("Nhưng khớp dáng người thì chưa phải chứng cứ.",
     dict(bg='office', cast=[c(DT, x=540, act='shake_head')], cam='close:540,1090')),
    ("Tráng bị đưa về trụ sở vì những vụ trộm.",
     dict(bg='pho_dem', cast=[c(TS, x=380, act='walk', **{'from': -60}), c(TR, x=600, act='cuff', **{'from': 160})], extras=[X('canhsat', x=860, act='wait')], label='TRIỆU TẬP')),
    ("Trong phòng hỏi cung, hắn nhận ngay, [nghỉ 0.4] nhận trộm.",
     dict(bg='hoi_cung', cast=[c(TR, x=330, act='nod'), c(DT, x=760, act='write', face='l')], label='PHÒNG HỎI CUNG', cam='two', mood='cang')),
    ("Nhận chiếc điện thoại bị mất hôm 27 tháng 7.",
     dict(bg='hoi_cung', cast=[c(TR, x=330, act='talk'), c(DT, x=760, act='write', face='l')], cards=[{'t': 'Nhận: trộm điện thoại 27/7'}], cam='two')),
    ("Còn đêm 17 tháng 8 ở Hồng Châu, hắn một mực chối.",
     dict(bg='hoi_cung', cast=[c(TR, x=420, act='shake_head')], cards=[{'t': 'Chối: án mạng 17/8', 'red': True}], cam='close:420,1090')),
    ("Thử đặt mình vào vị trí điều tra viên ngồi đối diện.",
     dict(bg='hoi_cung', cast=[c(DT, x=620, act='look', face='l')], cam='close:620,1090')),
    ("Nhận trộm, chối giết, phải chăng một người học luật hiểu quá rõ khoảng cách giữa hai tội danh ấy?",
     dict(bg='hoi_cung', cast=[c(TR, x=330, act='wait'), c(DT, x=760, act='point', face='l')], cards=[{'t': 'Trộm cắp ≠ Giết người'}], cam='two')),
    ("Ghép lại xem mình đang có gì.",
     dict(type='board', board={'cards': ['Cửa hông|không then', 'Đôi giày', 'Lời tả|dáng người', 'Vụ trộm|đã nhận'], 'pos': [[300, 520], [780, 560], [300, 920], [780, 960]], 'links': [], 'at': [0, 0.5, 1.0, 1.5]}, mood='dieu_tra')),
    ("Một cánh cửa không then, một đôi giày, một lời tả dáng người, và vụ trộm hắn đã nhận.",
     dict(type='board', cont=True, board={'cards': ['Cửa hông|không then', 'Đôi giày', 'Lời tả|dáng người', 'Vụ trộm|đã nhận', '!ĐINH CÔNG TRÁNG'], 'pos': [[300, 520], [780, 560], [300, 920], [780, 960], [540, 740]], 'links': [[0, 4], [1, 4], [2, 4], [3, 4]], 'at': [0, 0, 0, 0, 0.6]})),
    ("Tất cả mới chỉ là nghi vấn.",
     dict(type='board', cont=True, cards=[{'t': 'Chỉ là nghi vấn', 'red': True}])),
    ("Đêm ấy, không ai nhìn rõ mặt hắn.",
     dict(bg='phong_khach', cast=[c(KL, x=700, act='flee', to_x=1300)], cam='wide', mood='cang')),
    ("Muốn buộc tội, cần một thứ không biết nói dối.",
     dict(bg='office', cast=[c(DT, x=540, act='talk')], cam='close:540,1090')),
    ("Và thứ đó, [nghỉ 0.6] liệu có còn nằm đâu đó, chờ người tìm ra?",
     dict(type='insert', prop='dao_lab', ev='VẬT CHỨNG ?', cards=[{'t': 'Chứng cứ ở đâu?', 'red': True}], mood='soc')),
]

# ------------------------------------------------------------------ PHẦN 3
P3 = [
    ("Thứ không biết nói dối ấy, được tìm thấy ngay trong nhà của Tráng.",
     dict(bg='phong_tro', cast=[c(TS, x=420, act='search'), c(DT, x=740, act='crouch', face='l')], extras=[X('canhsat', x=920, act='wait')], label='KHÁM XÉT', mood='dieu_tra')),
    ("Phần trước, mình dừng ở chỗ Tráng nhận trộm nhưng chối giết người, và trong tay chưa có chứng cứ quyết định.",
     dict(bg='hoi_cung', cast=[c(TR, x=420, act='shake_head')], cards=[{'t': 'Nhận trộm • chối giết'}], cam='mid:420')),
    ("Khám xét chỗ ở của Tráng, cơ quan điều tra thu giữ quần áo, giày dép, và một con dao.",
     dict(bg='phong_tro', cast=[c(TS, x=360, act='read'), c(DT, x=720, act='give', face='l')], cards=[{'t': 'Thu giữ: quần áo, giày dép, dao'}])),
    ("Mẫu vật được niêm phong, gửi đi giám định.",
     dict(type='insert', prop='dao_lab', ev='VẬT CHỨNG 03', stamp='NIÊM PHONG')),
    ("Kết quả trả về: trên con dao có ADN của chị Hoa.",
     dict(type='insert', prop='adn', ev='KẾT LUẬN GIÁM ĐỊNH', tag1='ADN CHỊ HOA', stamp='TRÙNG KHỚP', label='GIÁM ĐỊNH', mood='soc')),
    ("Và cả ADN của chính Tráng.",
     dict(type='insert', prop='adn', cont=True, tag2='ADN ĐINH CÔNG TRÁNG')),
    ("Ghi chú thứ ba: đây là mảnh ghép quyết định.",
     dict(bg='lab', cast=[c({'who': 'ky_thuat', 'tag': 'GIÁM ĐỊNH VIÊN'}, x=460, act='read'), c(DT, x=760, act='nod', face='l')], cards=[{'t': 'Mảnh ghép quyết định', 'red': True}])),
    ("Ba ngày liền, điều tra viên đấu tranh, đưa ra từng tài liệu, từng kết luận giám định.",
     dict(bg='hoi_cung', cast=[c(TR, x=330, act='tremble'), c(DT, x=760, act='give', face='l')], label='PHÒNG HỎI CUNG', cam='two', mood='cang')),
    ("Đến ngày 3 tháng 9 năm 2018, Tráng cúi đầu nhận tội.",
     dict(bg='hoi_cung', cast=[c(TR, x=420, act='sad')], cards=[{'t': '3/9/2018: nhận tội', 'red': True}], cam='close:420,1090')),
    ("Theo lời khai của chính hắn, đêm ấy hắn vào nhà qua lối cửa không khóa để trộm.",
     dict(bg='nha_ngoai', cast=[c(KL, x=780, act='sneak', **{'from': 300})], label='THEO LỜI KHAI', mood='dieu_tra')),
    ("Thứ hắn nhắm tới là chiếc điện thoại đang để ở đầu giường.",
     dict(type='insert', prop='dien_thoai', ev='LỜI KHAI', tag1='ĐẦU GIƯỜNG')),
    ("Chị Hoa tỉnh giấc, [nghỉ 0.5] và hắn đã ra tay.",
     dict(bg='phong_ngu', shake=1, cam='wide', mood='soc')),
    ("Anh Trường lao vào ngăn lại, và cũng bị sát hại.",
     dict(bg='phong_ngu', shake=1, cards=[{'t': 'Hai người tử vong', 'red': True}], cam='mid:600')),
    ("Chỉ vì một chiếc điện thoại.",
     dict(type='insert', prop='dien_thoai', cont=False, ev='LỜI KHAI', mood='buon')),
    ("Mười bảy ngày đêm, qua cả hai kỳ nghỉ lễ, chuyên án mới khép lại.",
     dict(type='insert', prop='lich', ev='17 NGÀY ĐÊM', stamp='KẾT THÚC')),
    ("Ngày 14 tháng 8 năm 2019, tòa án nhân dân tỉnh Hưng Yên xét xử sơ thẩm.",
     dict(bg='court', cast=[X('thamphan', x=540, y=760, act='read', scale=0.75, tag='HĐXX'), c(TR, x=540, act='sad')], label='TUYÊN ÁN • 14/8/2019', mood='ket')),
    ("Đinh Công Tráng lĩnh án tử hình về tội giết người, cộng bốn năm tù về tội trộm cắp tài sản, tổng hợp hình phạt là tử hình.",
     dict(bg='court', cast=[X('thamphan', x=540, y=760, act='read', scale=0.75), c(TR, x=540, act='tremble')], cards=[{'t': 'Tử hình', 'red': True}, {'t': '+ 4 năm tù tội trộm cắp'}], cam='wide')),
    ("Hắn còn phải bồi thường cho gia đình nạn nhân, và cấp dưỡng cho hai người con của anh chị đến khi đủ 18 tuổi.",
     dict(type='insert', prop='ho_so', ev='BẢN ÁN SƠ THẨM', tag1='BỒI THƯỜNG', tag2='CẤP DƯỠNG ĐẾN 18 TUỔI')),
    ("Tráng kháng cáo xin giảm án.",
     dict(bg='trai_giam', cast=[c(TR, x=540, act='write')], cards=[{'t': 'Kháng cáo xin giảm án'}], cam='mid:540')),
    ("Ngày 17 tháng 12 năm 2019, tòa án nhân dân cấp cao tại Hà Nội xét xử phúc thẩm, [nghỉ 0.5] giữ nguyên án tử hình.",
     dict(bg='court', cast=[X('thamphan', x=540, y=760, act='read', scale=0.75), c(TR, x=540, act='sad')], cards=[{'t': 'Phúc thẩm: giữ nguyên tử hình', 'red': True}], label='PHÚC THẨM • 17/12/2019')),
    ("Nhìn lại cả hồ sơ, điều gì đã lần ra hắn?",
     dict(type='board', board={'cards': ['Vụ trộm|27/7', 'Túi xách|khoa sản', '!ADN|trên con dao'], 'pos': [[300, 560], [780, 600], [540, 960]], 'links': [[0, 2], [1, 2]], 'at': [0, 0.5, 1.0]}, mood='buon')),
    ("Không phải một nhân chứng nhìn rõ mặt.",
     dict(bg='phong_khach', cam='wide')),
    ("Mà là những vụ trộm tưởng chẳng liên quan, và một dấu vết nhỏ trên vật chứng.",
     dict(type='insert', prop='adn', ev='DẤU VẾT NHỎ', tag1='GIÁM ĐỊNH ADN')),
    ("Một cánh cửa hông không then cài, một chiếc điện thoại ở đầu giường.",
     dict(type='insert', prop='cua', ev='SỐ 6 LINH ĐÀI', mood='ket')),
    ("Cánh cửa ấy không có lỗi, [nghỉ 0.6] kẻ bước qua nó mới là người phải trả giá.",
     dict(bg='nha_ngoai', cam='wide')),
]

PARTS = [
    dict(part=1, title='Cánh cửa hông không then', hook='KẺ TRỘM ĐÊM|Ở HỒNG CHÂU', cover_sub='Hưng Yên, 2018', end_text='CÒN TIẾP', cliff=True, rows=P1),
    dict(part=2, title='Chiếc điện thoại ngày 27/7', hook='NHẬN TRỘM|CHỐI GIẾT', cover_sub='Hưng Yên, 2018', end_text='CÒN TIẾP', cliff=True, rows=P2),
    dict(part=3, title='Thứ không biết nói dối', hook='DẤU VẾT|TRÊN VẬT CHỨNG', cover_sub='Hưng Yên, 2018 – 2019', end_text='HẾT', cliff=False, rows=P3),
]


def n_sent(s):
    s = re.sub(r'\[ngh[iỉ][^\]]*\]', '', s)
    return len([x for x in re.split(r'(?<=[.!?…])\s+', s.strip()) if x.strip()])


def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    for P in PARTS:
        sents, beats = [], []
        for say, beat in P['rows']:
            assert n_sent(say) == 1, f'P{P["part"]}: 1 dòng phải đúng 1 câu: {say}'
            sents.append(say)
            b = dict(beat)
            b.pop('from_', None)
            beats.append(b)
        spec = dict(series=SERIES, part=P['part'], total=len(PARTS), badge=f"PHẦN {P['part']}/{len(PARTS)}", hook=P['hook'],
                    cover_sub=P['cover_sub'], end_text=P['end_text'], cliff=P['cliff'], tempo=0.9, keys=KEYS,
                    title=P['title'], sents=sents, beats=beats)
        json.dump(spec, open(os.path.join(outdir, f"p{P['part']}.json"), 'w'), ensure_ascii=False)
        print(P['part'], len(sents), 'cau', sum(len(re.sub(r'\[[^\]]*\]', '', s).split()) for s in sents), 'am tiet')


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'out_kb')
