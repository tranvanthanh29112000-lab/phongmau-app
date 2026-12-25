# Luật gợi ý máy của khung chat "Hỏi chọn máy" (achecamera.com)

Chủ shop chốt ngày 25/12/2026. Đọc file này trước khi sửa chat, thêm hàng, hay đổi giá trên web.

## Nguyên tắc chủ shop dặn
1. Chat là để **khách hiểu mình đang chọn gì**, không phải để đọc kho. Gợi ý theo **dòng máy + lens**, không nói tình trạng từng cây (trầy, mốc, tối màn).
2. Khách bấm "Xem bộ này" thì sang `/xem-bo`. Ở đó mới liệt kê từng cây, tình trạng và giá thật để khách tự chọn cây trầy rẻ hơn hay cây đẹp mắc hơn.
3. Trả lời miễn phí theo luật viết sẵn. **Không dùng AI tính tiền, không bịa giá.**
4. Câu lạ, xin giảm giá, trả góp, thu máy cũ, sửa máy: hiện nút **Nhắn Zalo**, bấm là qua thẳng.
5. Máy DSLR bán tại shop **không cần gỡ trên web**. Chỉ cập nhật khi chủ shop kêu. Hết cây nào A Chề tự tư vấn cây tương đương.
6. Xưng "bạn" với khách. Điểm yếu vẫn nói thật nhưng nhẹ nhàng, kèm điểm mạnh.

## Khung chat có gì
- 3 câu có sẵn, chỗ màu đỏ đổi được: số tiền (mũi tên lên xuống, 1 tới 12 triệu), nhu cầu chụp, máy khách đang có.
- Ô cho khách tự gõ.
- Mỗi lần trả lời có **3 bộ**, rồi hỏi tiếp "Bạn tính tầm bao nhiêu triệu?" với các nút 3 tới 10.
- Mỗi bộ: tầm tiền, tên bộ, hình, 3 dòng tư vấn (bộ 2 lens thì 4 dòng), khoảng giá, nút Xem bộ này.

## Cách chọn 3 bộ (assets/goi-y.js)
| Trường hợp | Cách chọn |
|---|---|
| Khách chưa nói tiền | 1 bộ tầm 3 tới 5 triệu, 1 bộ 5 tới 7, 1 bộ 7 tới 10 |
| Khách nói số tiền | 3 bộ có khoảng giá lệch tối đa 500 ngàn. Thiếu thì nới dần và ghi "Hơn tầm một chút" hoặc "Rẻ hơn tầm của bạn" |
| Từ 8 triệu | Được ghép 1 body với 2 lens |
| Dưới 2,8 triệu | Gợi ý máy film kèm lens, bỏ cây có lỗi |
| Khách nêu tên máy | Chỉ ghép quanh máy đó, kèm khoảng giá body |
| Khách có máy rồi, hỏi lens | 3 lens: chân dung, đa dụng, chụp xa. Có nói nhu cầu thì theo nhu cầu |

Khoảng giá = cây rẻ nhất tới cây mắc nhất của dòng đó trên web, cộng body với lens.

**Luật cứng, không được phá:**
- Lens crop (EF-S, Di II, DC) không ghép với 5D, 5D2, 5D3, 6D, 1D4.
- Khách cần quay phim thì loại hẳn máy không quay được (điểm `qp` = 0: 5D, 50D, 40D, 30D, 450D, 400D).
- 3 bộ phải khác nhau, ưu tiên khác body và khác lens.
- Từ tầm 7,3 triệu ưu tiên full-frame, trừ khi khách chụp thể thao, quay phim hoặc mới tập.

**Điểm lens** tính theo tiêu cự thật trên máy (máy crop nhân 1,6): chân dung thích khẩu lớn, phong cảnh thích góc rộng, thể thao thích tiêu cự dài. Lens siêu zoom bị trừ nhẹ ở chân dung, phong cảnh. Dòng lens hay có bệnh (17-85, 24-105, 55-200) bị trừ nhẹ và có ghi chú ở `/xem-bo`.

## Khi cập nhật hàng
1. Sửa `tools/folders.json` (DSLR, lens) hoặc `tools/slr.json` (máy film) như bình thường.
2. Chạy `python3 tools/build.py`. Chat tự cập nhật giá, số cây, hình.
3. Nhìn 2 dòng cuối:
   - `!! CHAT CHƯA BIẾT các món này`: thêm dòng máy đó vào bảng `BODY` trong `tools/goi_y.py` (điểm 0 tới 5 cho 8 nhu cầu, 1 câu điểm mạnh, 1 câu lưu ý, mỗi câu 10 tới 15 chữ). Lens thì sửa tên thư mục cho có tiêu cự, ví dụ "Lens Canon EF 28-105mm f/3.5-4.5".
   - `KHUNG CHAT GỢI Ý SAI`: build dừng, đọc lỗi rồi sửa, **không đẩy lên web**.
4. Thử tay một câu: `node tools/thu_goi_y.js "5 triệu chụp chân dung"`.

## Khi nào nên xem lại luật (nhớ báo chủ shop trước khi đổi)
- Kho thêm nhiều máy trên 10 triệu: nới 3 phân khúc (`TIERS`) và dãy nút tiền (`CHIPS`).
- Có máy mirrorless hay hãng khác: hiện chat mời qua Zalo, cần thêm dòng mới và luật ngàm lens.
- Một dòng máy cứ hiện hoài: xem lại điểm trong `BODY`.
- Khách hay hỏi câu chat không hiểu: thêm từ khóa vào `NEED_RE` rồi thêm câu đó vào `tools/thu_goi_y.js`.
- Chính sách bao test, bảo hành, cọc, địa chỉ thay đổi: sửa cả trong hàm `answer` của `assets/goi-y.js`.
- Mở lại trang Tư vấn (`TUVAN_ON`): cân nhắc cho chat dẫn sang đó.

## File liên quan
- `tools/goi_y.py`: lời tư vấn và điểm từng dòng máy, gom hàng, ghi `assets/gear.json`.
- `assets/goi-y.js`: hiểu câu hỏi và chọn bộ.
- `assets/chat.js`, `assets/chat.css`: giao diện khung chat và trang `/xem-bo`.
- `tools/thu_goi_y.js`: bộ câu thử, build tự chạy.
- `assets/desk.css`: giao diện laptop (từ 1000px). Điện thoại dùng `assets/site.css`.
