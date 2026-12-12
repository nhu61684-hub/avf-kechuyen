# THIÊN MỆNH ĐẠI VIỆT – SỔ TẬP (tạo lại 05/12/2026 sau khi mất repo imtunn2001-hash/avf-hoathinh)

Phim dài tập đăng YouTube Shorts Chiến Sử Ký + TikTok @kisuchien, 2 tập/ngày 12:00 và 20:00 VN.
Dàn ý 120 chương / 8 hồi (1075–1085): Claude Doc https://claude.ai/artifact/KUyPykFRhLGjXH9iHTjokK (bản DAN_Y.md cũ đã mất cùng repo cũ – đọc Doc này).

## 1. Luật dạng
- Ngôi thứ nhất (Khải, "tôi"). Giọng EverAI Nhật Khoa qua W87, speed 0.9, comma:false, MỘT tông (không `{cao}` `{hạ}` `{nhấn}`), chỉ `[nghỉ 1.2]` sau câu hỏi người xem.
- ⭐ LUẬT HOOK (chủ chốt 05/12 03:13): câu 1–2 nhắc tiền đề xuyên không (người năm 2026 trượt/chết đuối ở sông Cầu, tỉnh dậy năm 1075) – viết mới mỗi tập; câu 3 tóm tập trước 1 câu; rồi vào tập mới. Hình mở: sông mưa 2026 (bg `song_mua`, nhân vật `khai2026` cầm điện thoại) → bãi sông 1075 (`lang_song`). Hộp chữ to "XUYÊN KHÔNG VỀ NĂM 1075" (hook_box) hiện tới khi có nhãn cảnh đầu tiên. Dòng 1 caption / bìa có "xuyên không" hoặc "2026 → 1075".
- ⭐ BÌA GHI TO SỐ TẬP (chủ chốt 06/12 14:39): hộp hook ở khung đầu có dòng đỏ to "TẬP N" phía trên, dưới là "XUYÊN KHÔNG VỀ NĂM 1075" 1 dòng. Máy dựng tự lấy "TẬP N" từ `ep_label` (hoặc spec `hook_ep`). Lý do: TikTok lấy khung đầu làm bìa, các tập trông giống hệt nhau.
- 🔴🔴 HƯỚNG TRUYỆN MỚI (chủ chốt 09/12 20:49–20:52, ƯU TIÊN CAO NHẤT, thay dàn ý cũ chương 17 trở đi): BỎ kiểu "đong thóc, đếm muối, sổ kho". Mỗi tập Khải đem MỘT kiến thức/phát minh hiện đại (y học, toán, vật lý, hoá, kỹ thuật, văn minh, xe cộ, tổ chức nhà nước…) ra làm, để GIÚP TRIỀU ĐÌNH TRỊ NƯỚC và ĐÁNH GIẶC CỨU NƯỚC (bám mốc thật: Lý đánh Tống cuối 1075 – Ung, Khâm, Liêm; phòng tuyến Như Nguyệt 1077). Truyện là giả tưởng: chi tiết phi lý được phép, MIỄN không bôi xấu tiền nhân (Lý Thường Kiệt, Lý Nhân Tông, Ỷ Lan, Lê Văn Thịnh, Tông Đản…), không xuyên tạc sự kiện có thật. Không thuốc súng/cách làm vũ khí (chỉ là hình). Kế hoạch: t17 dịch tả (nước cháo muối, nước sôi, giếng xa hố xí → lệnh triều đình); t18 ống nhòm (mài pha lê, ống đồng của Thiết, giọt nước có "con vật li ti"); t19 bản đồ có tỉ lệ; t20 tín hiệu cờ/khói có mã giữa đồn biên; t21 trạm quân y; tiếp: số 0 & phép nhân, đo chiều cao bằng bóng, xe cút kít/ròng rọc, xà phòng, la bàn, lọc nước cát–than, in chữ rời, kính lão, tem phiếu lương, trạm thư nhanh, hội nghị "tiên phát chế nhân" (thật)…
- ⭐ MỞ ĐẦU GỌN + NỘI DUNG SÂU (chủ chốt 07/12 13:40): mở đầu CHỈ 2 câu — câu 1 gộp tiền đề xuyên không + mấu chốt tập (vd "Tôi từ năm 2026 rơi về năm 1075, và vừa đếm ra kho muối của triều đình thiếu ba trăm thăng."), câu 2 tóm tập trước (nhãn TẬP TRƯỚC). BỚT câu "ở năm 2026 / thời của tôi": giữa tập tối đa 1 câu nhắc tương lai, không dùng câu kết "Kỹ sư năm 2026 như tôi…". Thay bằng câu có ý: vì sao nhân vật làm thế, cái giá phải trả, ai chịu thiệt (vd "Kẻ trộm khôn không lấy nhiều ở một chỗ, mà lấy ít ở mọi chỗ"; "Một cuốn sổ chỉ có giá khi người giữ sổ không thuộc về ai").
- ⭐ ĐỘ DÀI (chủ chốt 06/12 20:11): mỗi tập ~2:55 (170–185 s) ≈ 60–68 câu, câu 6–18 từ, 1 câu = 1 ý = 1 hình; thứ gì nhắc trong lời phải thấy trên hình. (Trước 06/12: 30–45 câu ~1:50.)
- Giọng từng câu: gọi W87 MỖI CÂU MỘT LẦN (gửi cả bài hay lỗi 'giong_loi cum N'), cắt lặng đầu/cuối (giữ 0,06 s / 0,12 s), nghỉ 0,35 s giữa câu, 0,7 s trước đoạn mới, 1,2 s sau câu hỏi chọn. Cách làm: `/tmp/tts_each.py` + `/tmp/trim.sh` + `/tmp/make_spec.py` (đã ghi lại trong mục 2).
- Có 1 điểm chọn hỏi người xem (thẻ `choice` + `[nghỉ 1.2]`), cú lật gần cuối, câu kết gọi lại chi tiết mở đầu, câu cuối là câu hỏi kéo bình luận.
- Màn kết: "TẬP N+1: <TÊN>" + nút vàng "THEO DÕI CHIẾN SỬ KÝ" + "Hoạt hình minh hoạ, giản lược" (giống tập 1–9).
- Sự kiện có thật không đổi; mỗi chi tiết lịch sử ≥ 2 nguồn, ghi trong docstring file tập. Vũ khí/thuốc nổ chỉ là hình, không thành phần/tỷ lệ/cách làm. Không máu me, không cảnh chết. Nhãn "TRUYỆN HƯ CẤU – BỐI CẢNH CÓ THẬT" luôn hiện (header).
- Không nói vụ án 1096 của Lê Văn Thịnh trước thời điểm.

## 2. Máy dựng (repo công khai nhu61684-hub/avf-kechuyen)
- `tmdv/tmdv.py`: Pillow + numpy vẽ từng khung, pipe rawvideo vào ffmpeg. Diện mạo giữ như tập 1–9: băng tiêu đề trắng y 256–404, nền phẳng sepia, đèn rọi, nhân vật chibi có bảng tên gỗ, bảng biểu, phụ đề Bitter viền đậm đáy 1530, đổi khung ~1 s (mỗi cụm phụ đề tách theo dấu phẩy = 1 khung máy).
- Workflow `.github/workflows/tmdv.yml` inputs {job_id: tmdv-tNN, spec_path: tmdv/spec/tmdv-tNN.json} → release `ent-tmdv-tNN` (out.mp4 + qc.jpg). W73 tự lấy tag `ent-tmdv-*` từ repo này (credential GH TK1).
- Mẫu tập: `tmdv/t10.py` (danh sách S = [(câu, cảnh, nhạc)], PARA_BREAK_BEFORE, CHOICE, spec()). `python3 tmdv/tNN.py tts` in lời đọc gửi W87; `python3 tmdv/tNN.py out.json` ra spec chưa giọng.
- Giọng: W87 trả voice_urls (link R2 có hạn 3 ngày) → tải về, commit `tmdv/voice/tNN/vXX.mp3`, spec `voice_urls` = đường dẫn trong repo (KHÔNG commit link có chữ ký), `pauses` = pauses của W87. Số phần tử W87 phải = số câu.
- Soát không cần giọng: `DRY=1 SHEET=1 SPEC_JSON=spec.json OUT_DIR=o python3 tmdv/tmdv.py` → o/sheet.jpg (1 khung/cụm phụ đề); `DRY=1 FRAMES_AT="1,5,9"` → o/at_*.png. Font: `tmdv/fonts/Bitter.ttf` (tải từ google/fonts, không commit).
- Shot thêm 06/12: `fire` [[x, y_đáy, cỡ], …] lửa nhấp nháy + khói (chỉ là hình); `night` True phủ tối nền.
- Nhân vật thêm 06/12: `tuc` (Đỗ Minh Túc, áo đỏ sẫm, mặt trắng).
- Cảnh (bg): `nguc`, `nguc_dem`, `nguc_sang`, `song_mua`, `lang_song`, `truong_thi`, `truong_thi_dem`, `cung`, `kho`. Thêm cảnh mới: hàm `bg_*` + BG_MAKERS.
- Nhân vật (id): `khai`, `khai2026`, `thinh` (Lê Văn Thịnh, áo xanh khăn đen), `quan` (quan coi ngục), `linh` (lính ngục mũ đỏ), `ongdo` (râu bạc mũ sọc), `tu` (người phụ/tù), `vua` (Lý Nhân Tông nhí áo vàng), `ngocanh`, `haotruong`. Thêm: LOOKS.
- Tư thế (pose): dung, di, ngoi, ngoi_giay, ngoi_than, ngoi_tay, giay, than, gio, chi, cam, cui, chao. Biểu cảm (expr): thuong, cuoi, ngac, so, buon, gian. Đồ (prop): giay, than, den, giao, bat, so, dt. Khoá `talk=True` nhép miệng, `focus=True` máy dí theo, `flip`, `s` (cỡ), `look`.
- Shot: {bg, label (nhãn cảnh 2,6 s), cast, card, baskets [[x,w,nhãn,đầy]], fg_bars [x0,x1], lantern (x,y), rain, cam [[zoom,cx,cy] mỗi cụm]}. Card type: banner, paper (lines, "!" đầu dòng = đỏ), table (cols, rows, hl), choice (a, b), map (pts).
- Nhạc tự tổng hợp (đàn tranh ngũ cung + trầm + trống khi `cang`), mood: mo, lang, cang, buon, ket. Không dùng nhạc bản quyền.

## 3. Tập đã làm
| Tập | Tên | Chương dàn ý | Job | Đăng |
|---|---|---|---|---|
| 1 | Dòng sông đảo ngược | 1–2 | tmdv-t01 | 01/12 12:00 |
| 2 | Nồi nước sôi | 4 | tmdv-t02 | 01/12 tối |
| 3 | Ba phần trăm cuối | 3, 5 | tmdv-t03 | 02/12 12:00 |
| 4 | Người chép kinh | 6 | tmdv-t04 | 03/12 19:17 |
| 5 | Bài học chữ đầu tiên | 7 | tmdv-t05 | 04/12 12:00 |
| 6 | Người lính tập tễnh | 8 | tmdv-t06 | 04/12 20:00 |
| 7 | Đường lên kinh | 9 | tmdv-t07 | 05/12 12:00 |
| 8 | Thăng Long tháng Hai | 10 | tmdv-t08 | 05/12 20:00 |
| 9 | Khoa thi đầu tiên | 11 | tmdv-t09 | 06/12 12:00 |
| 10 | Lê Văn Thịnh | 12 | tmdv-t10 | 06/12 20:00 (máy dựng mới 05/12) |
| 11 | Thử thách của quan thuế | 13 | tmdv-t11 | 07/12 12:00 (2:57) |
| 12 | Sai lệch 300 thăng | 14 | tmdv-t12 | 07/12 20:00 (sửa 07/12: mở đầu gọn, ~3:00) |
| 13 | Lời từ chối | 15 | tmdv-t13 | 08/12 12:00 (sửa 07/12: mở đầu gọn) |
| 14 | Phủ Thái úy | 16 | tmdv-t14 | 08/12 19:40 (dựng gấp, 2:50) |
| 15 | Bài toán gạo | 17 | tmdv-t15 | 09/12 14:04 (dựng gấp, 2:49) |
| 16 | Lò rèn ven sông Tô | 18–19 | tmdv-t16 | 09/12 20:00 (2:50) |
| 17 | Dịch tả ở bến sông | HƯỚNG MỚI | tmdv-t17 | 10/12 12:00 |
| 18 | Ống nhòm | HƯỚNG MỚI | tmdv-t18 | 10/12 20:00 |
| 19 | Bản đồ có tỉ lệ | HƯỚNG MỚI | tmdv-t19 | 12/12 20:00 (11–12/12 trống vì không ai dựng) |
| 20 | Tin đi nhanh hơn ngựa | HƯỚNG MỚI | tmdv-t20 | 13/12 12:00 |
| 21 | Tiên phát chế nhân | HƯỚNG MỚI · sự kiện thật | tmdv-t21 | 13/12 20:00 |

## 4. Sổ liên tục (sau tập 21)
- Thời gian: cuối tháng 2/1075. Tập 11–12: 3 ngày đếm kho muối ở bến sông Thăng Long; tập 13: hôm sau + đêm cháy + rạng sáng.
- Tập 11: Đỗ Minh Túc (quan coi thuế muối, béo trắng, cười, lần chuỗi hạt) ra đề đếm kho muối "chở từ một châu ven biển phía đông" (KHÔNG nêu tên châu khi chưa đủ 2 nguồn; SGGP có nhắc "châu Vĩnh An (Quảng Ninh)" – mới 1 nguồn chắc + 1 bài vjol). Sổ: 600 bao × 10 thăng = 6.000. Khải chia 60 lô × 10 bao, đong mẫu, gậy thước; Ngọc Anh chép sổ; Hổ canh. Số bao đủ, muối thiếu 300 thăng.
- Tập 12: thủ kho xúc mỗi bao ½ thăng (600 × ½ = 300), giấu muối dưới rơm trên thuyền ở bến; có thẻ gỗ khắc chữ Đỗ (Hổ đọc). Túc nói thủ kho là họ hàng xa, sai lính giải đi; giữ lời cho Khải ra ngục, ở nhà trọ cạnh bến; mời Khải về dưới trướng, hạn sáng mai.
- Tập 13: Khải từ chối, trả thẻ gỗ; sổ đối chiếu Ngọc Anh chép 2 bản, 1 bản gửi Lê Văn Thịnh. Túc doạ khéo "đêm kinh thành tối, nhà tre mái rơm". Đêm: Hổ bị gọi ra bến (thuyền lạ), cửa nhà trọ bị chèn, mái cháy; Khải phá vách thoát, cuốn sổ mới (cách đếm kho) cháy sém 1 góc; không ai bị thương; có bó đuốc cháy dở, không có chứng chỉ về họ Đỗ. Rạng sáng: quân hầu phủ Thái úy (Lý Thường Kiệt) đến gọi Khải. Ngọc Anh dặn "chỉ nói về con số".
- Ai biết gì: chưa ai biết Khải từ tương lai. Túc là kẻ thù ngầm. Cuốn sổ tay gốc (từ 2026) vẫn ở Ngọc Anh.
- Tập 14: phủ Thái úy. Trên án thư: sổ đối chiếu (Ngọc Anh chép, Lê Văn Thịnh chú) + ĐƠN HỌ ĐỖ tố Khải là gián điệp phương bắc. Lý Thường Kiệt hỏi "ngươi là gián điệp của ai?", rồi ra đề: giả sử 10 vạn quân đi xa 1 tháng (1 thăng/người/ngày → 3.000.000 thăng; phu gánh 60 thăng, đi 10 ngày về 10 ngày, ăn 20 → giao 40; 100.000 ÷ 40 = 2.500 lượt phu/ngày). Khải: "học từ những đội quân thua vì đói". LTK: "ta chỉ tin con số"; giao Khải kiểm các kho lương phía bắc, Hổ đi cùng (vừa giữ vừa canh); "sai một lần, ta giao ngươi cho họ Đỗ". Ra cổng gặp Túc cũng được gọi; Túc: "đường lên phía bắc xa lắm đấy" – biết trước việc Khải được giao.
- Tập 15: 3 ngày đường lên phía bắc; Hổ kể cái chân: năm xưa gánh lương qua đèo, đói lả ngã vực, đồng đội ăn củ chuối 10 ngày. Kho 1: đấu kho nhỏ hơn đấu kinh ~1/10 (sổ 1.000 hộc ≈ 900 hộc đấu kinh), thu bằng đấu to, phát bằng đấu nhỏ. Kho 2: quan thật thà nhưng gạo mốc vì kê sát đất (hụt ~1/5) → sàn tre cao 1 gang, sổ thêm cột HAO. Khải viết báo cáo thật "số chưa đáng tin vì thước đo sai". Cần thước/cân/đấu mẫu bằng đồng → Hổ chỉ lò rèn Phạm Văn Thiết ven sông Tô; Thiết quát "lại thêm một thằng cầm sổ".
- Tập 16: Thiết dội gáo nước; Khải hỏi "cân của ai"; phép thử ở chợ ven sông (KHÔNG nêu tên chợ): cùng thỏi sắt, cân hàng muối 5 cân, cân hàng thu sắt 4 cân (lệch 1/5); Thiết bán sắt cho hàng này 10 năm. Khải đề nghị bộ mẫu bằng đồng (quả cân, thước, đấu) đặt ở cửa chợ. Thiết đòi trả trước 1/2; Hổ đưa lương 3 tháng → Khải ghi "Nợ Đinh Văn Hổ: lương 3 tháng". Thiết nhận đúc, "sai thì tự đập". Dấu lò của Thiết khắc trên đe: MŨI TÊN CHĨA XUỐNG – Khải chép vào sổ (cài cho chương 21 sắt bán lậu sang Tống).
- Tập 17: dịch tả ở xóm bến; thầy lang bắt nhịn uống; Khải cứu thằng Cò (8 tuổi, con người lái đò) bằng nước cháo loãng pha muối; tìm ra giếng chung nằm dưới dãy hố xí; bốn điều (nước sôi, rửa tay bằng tro, hố xí xa giếng, người bệnh nằm riêng); tờ trình 40 người uống → 35 đứng dậy; lính phủ Thái úy lấp giếng, mỗi phường một nồi nước sôi chung; 10 ngày hết ca mới. LTK hỏi "giữ quân khỏi chết vì bệnh được không?" – trên án có bản đồ biên giới.
- Tập 18: Khải làm ống nhòm: pha lê mua của thương nhân đường biển (giá nửa con trâu, Ngọc Anh bán đôi khuyên bạc), mài 3 đêm bằng cát; Thiết làm 2 ống đồng lồng nhau; lần đầu ảnh lộn ngược → đổi kính nhỏ sang lõm thì rõ. Soi giọt nước giếng bẩn thấy "thứ li ti đang bơi" → thầy lang cúi chào. LTK thử trên vọng lâu phía bắc, đặt làm thêm ("10 con trâu = 10 đồn canh"), lần đầu mỉm cười. Móc: Hổ thấy đoàn "buôn" cờ viền đỏ từ phương bắc, cả trăm ngựa, đi đúng đường vào kho lương.
- Tập 19: Khải + Hổ bám đoàn "buôn" 2 ngày; Hổ lấy được bản đồ của chúng (đường biên → kinh, chỗ cạn, kho lương đánh dấu chấm đỏ). Khải vẽ bản đồ có tỉ lệ (1 đốt ngón tay = 1 dặm), dây thắt nút 10 trượng/nút, đo bề ngang sông bằng tam giác (2 sào cách 100 bước), lưới ô (Giáp/Ất… × 1–5), ký hiệu. LTK: "kẻ muốn đánh mình đã đo xong đường rồi".
- Tập 20: 30 đài tín hiệu trên đỉnh đồi (cờ, khói, gương đồng do Thiết đúc, lửa đêm), cách ~10 dặm; mã: cột trái 1–5 cờ = hàng, cột phải 1–5 cờ = cột (25 ô), thêm lần kéo cho số quân (1 cờ ~100 … 5 cờ 1.000+). Sổ mã đổi mỗi ngày, 2 bản: Hổ giữ ở đài biên, Ngọc Anh ở phủ. Tin thử của Hổ: "Lính biên cương vẫn còn cơm ăn, nhờ một cái cân đúng". 3 hôm sau tin thật: Ô Giáp Một, 5 cờ, quân Tống tụ bên kia biên giới.
- Tập 21 (sự kiện thật, ≥2 nguồn): đêm bàn ở phủ; Tông Đản (thủ lĩnh Nùng) có mặt; LTK chỉ Ung–Khâm–Liêm (căn cứ lương của Tống), nói ý "ngồi yên chờ giặc không bằng đem quân ra trước chặn thế mạnh" = Tiên phát chế nhân. Khải chỉ xác nhận bằng số: đường biển đỡ hao lương (1 thuyền ≈ 100 phu); QUYẾT ĐỊNH là của LTK. Chia: Tông Đản đường bộ đánh Ung; LTK thủy quân đánh Khâm, Liêm. Khải được giao: chép bản đồ cho các tướng, ống nhòm + người đọc cờ theo các cánh, túi quân y (muối, gạo rang, vải băng luộc, rượu mạnh; nồi riêng mỗi đội 10 người, hố xí xa nguồn nước). Thằng Cò dạy lính nấu nước cháo muối. Hổ theo thủy quân giữ sổ mã; Ngọc Anh ở lại kinh giữ bản 2, tặng Khải túi thơm ("nhớ tính đường về cho mình"). Móc: thuyền lương có 3 lỗ khoan nút sáp ong, dưới mũi thuyền rơi một chuỗi hạt (dấu họ Đỗ/Túc).
- Tiếp theo (gợi ý): t22 thuyền lương ra biển – bắt kẻ phá hoại, ra khơi từ châu Vĩnh An (SGGP: 4 vạn thủy quân + voi chiến đi đường biển từ châu Vĩnh An); các tập sau: la bàn đi biển, đo sâu bằng dây, nước ngọt trên thuyền (chưng cất), quân y trên đường, đánh Khâm–Liêm (không cảnh máu me, chỉ kết quả theo sử), vây Ung (Tông Đản), rút về; rồi chuẩn bị phòng tuyến Như Nguyệt 1077.
- (Dàn ý cũ, chỉ tham khảo nhân vật) chương 19 "Quả cân bằng đồng" phần còn lại (đúc xong, đặt ở cửa chợ, phản ứng của dân/họ Đỗ), rồi chương 20 Kho miền biên – Lạng Châu, Tông Đản.
- Ghi cũ (đã qua chương 16): chương 17 kho lương phía bắc. Ghi cũ: chương 16 "Phủ Thái úy" – Lý Thường Kiệt hỏi "Ngươi là gián điệp của ai?", Khải trả lời bằng bảng tính lương cho mười vạn quân. Chương 17: giao kiểm kho lương phía bắc, Hổ làm người canh.
