# Liên Thiên – máy dựng xuyên không (lt/)

- `lt/lt.py`: Pillow + numpy vẽ từng khung 1080x1920, pipe rawvideo vào ffmpeg. Làng quê vẽ phẳng, nhân vật chibi có bảng tên, cảnh vũ trụ tím (thời hiện đại), giấy chữ đánh máy, mưa/bão, phụ đề trắng viền, màn CÒN TIẾP.
- Kịch bản: `lt/kb/tNN.json` (mỗi shot = 1 câu đọc; `bg`: nha | lang | vuon | duong | vutru | giay; `o`: dem, u, gio, mua 1–3, chop, nuoc, ranh, coc, rom, chuoi, bep, giuong, flip, chieu; `cast`: who lao|giao|binh|con|dan|vang, act stand|walk|run|talk|point|wave|cheer|dig|pull|carry|tie|sit|jump|ganh|nam, e thuong|vui|ngac|so|lo|buon|gian|quyet, do ro|thu|tien|ong|coc|day|cuoc|am|ganh, x, to, y, s, tag; `cam`: [z0, z1, [cx0,cy0], [cx1,cy1]]; `paper`: lines [[chữ, den|do|xanh]], marks, icons).
- Giọng: W87 (EverAI Nhật Khoa 0.9) – mỗi cụm 1 file; truyền qua input `voice_json`, KHÔNG ghi vào repo.
- Soát khung không cần giọng: `DRY=1 FRAMES_AT="0.5,10,30" KB=lt/kb/t07.json python3 lt/lt.py`.
- Workflow `.github/workflows/lt.yml` → release `ent-<job>` (out.mp4, qc.jpg, qc.json).
