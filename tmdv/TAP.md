# THIÊN MỆNH ĐẠI VIỆT – SỔ TẬP (tạo lại 05/12/2026 sau khi mất repo imtunn2001-hash/avf-hoathinh)

Phim dài tập đăng YouTube Shorts Chiến Sử Ký + TikTok @kisuchien, 2 tập/ngày 12:00 và 20:00 VN.
Dàn ý 120 chương / 8 hồi (1075–1085): Claude Doc https://claude.ai/artifact/KUyPykFRhLGjXH9iHTjokK (bản DAN_Y.md cũ đã mất cùng repo cũ – đọc Doc này).

## 1. Luật dạng
- Ngôi thứ nhất (Khải, "tôi"). Giọng EverAI Nhật Khoa qua W87, speed 0.9, comma:false, MỘT tông (không `{cao}` `{hạ}` `{nhấn}`), chỉ `[nghỉ 1.2]` sau câu hỏi người xem.
- ⭐ LUẬT HOOK (chủ chốt 05/12 03:13): câu 1–2 nhắc tiền đề xuyên không (người năm 2026 trượt/chết đuối ở sông Cầu, tỉnh dậy năm 1075) – viết mới mỗi tập; câu 3 tóm tập trước 1 câu; rồi vào tập mới. Hình mở: sông mưa 2026 (bg `song_mua`, nhân vật `khai2026` cầm điện thoại) → bãi sông 1075 (`lang_song`). Hộp chữ to "XUYÊN KHÔNG VỀ NĂM 1075" (hook_box) hiện tới khi có nhãn cảnh đầu tiên. Dòng 1 caption / bìa có "xuyên không" hoặc "2026 → 1075".
- ⭐ BÌA GHI TO SỐ TẬP (chủ chốt 06/12 14:39): hộp hook ở khung đầu có dòng đỏ to "TẬP N" phía trên, dưới là "XUYÊN KHÔNG VỀ NĂM 1075" 1 dòng. Máy dựng tự lấy "TẬP N" từ `ep_label` (hoặc spec `hook_ep`). Lý do: TikTok lấy khung đầu làm bìa, các tập trông giống hệt nhau.
- 30–45 câu, ~1:50–2:20, câu 6–16 từ, 1 câu = 1 ý = 1 hình; thứ gì nhắc trong lời phải thấy trên hình.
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

## 4. Sổ liên tục (sau tập 10)
- Thời gian: tháng 2 năm Ất Mão 1075 (Thái Ninh 4), vài ngày sau khi khoa thi Minh kinh bác học yết bảng; đêm canh ba tới gà gáy.
- Vị trí: Khải vẫn trong buồng giam ở Thăng Long (bị ghi là "gian tế phương bắc" ở tập 8). Ngọc Anh ở kinh, đã đút tiền lính ngục để đưa đề thi vào (tập 9).
- Tập 9: Khải làm bài thi trong ngục bằng mẩu than (ông đồ viết chữ hộ): 1) đấu mẫu đúc bằng đồng giữ ở kinh, 2) sổ kho bốn cột ngày–nhập–xuất–còn, 3) đong mẫu vài thúng; số làng Khải: sổ 300 đấu, thật 270. Lê Văn Thịnh đỗ đầu, vào hầu vua học.
- Tập 10: canh ba Lê Văn Thịnh (tân khoa) vào ngục hỏi ai viết bài; ngồi chiếu rơm tranh luận suốt đêm: đấu đồng ai đúc (mỗi châu 1 cái), ai giữ sổ (làng 1 bản, châu 1 bản, cuối vụ đối chiếu); Thịnh vặn "ngươi coi cả làng như kẻ trộm à" – Khải nhận mình quên con người có danh dự. Ông đồ (hư cấu, chưa đặt tên) nói 30 đấu hụt có phần nhà ông – ông bị giam vì nợ thuế đúng phần đấu hụt ăn mất. Gà gáy Thịnh ra điều kiện: muốn ra khỏi ngục phải đếm cho triều đình một kho thật; dặn quan coi ngục soát lại sổ nợ của ông đồ. Quan coi ngục thôi gọi Khải là gian tế. Khải chưa được thả.
- Ai biết gì: chưa ai biết Khải đến từ tương lai. Thịnh coi Khải là "kẻ lạ biết tính". Cuốn sổ tay của Khải: Ngọc Anh cất giữ từ tập 4 (chưa nhắc lại).
- Người đã gặp: hào trưởng (đấu hụt), ông sư trụ trì, Ngọc Anh, Đinh Văn Hổ (lính thu thuế tập tễnh, giải Khải lên kinh), quan coi ngục, lính ngục, ông đồ, Lê Văn Thịnh.
- Tiếp theo (chương 13 "Thử thách của quan thuế"): Đỗ Minh Túc (quan thuế, hư cấu) ra đề đếm lại kho muối Vĩnh An gửi về kinh trong 3 ngày; Khải chia nhóm, dùng thước chuẩn. Chương 14: phát hiện thiếu 300 thăng, người lấy là người của Túc.
