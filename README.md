# A Chề Camera · web

Web của A Chề Camera (máy ảnh Canon cũ, 65/12 Trần Văn Dư, Tân Bình). Trang tĩnh, đăng trên Vercel.

- `/` trang chủ · `/hang-con` hàng còn · `/san-pham/...` từng món · `/chinh-mau` app chỉnh màu · `/thu-vien` thư viện ảnh (sắp mở) · `/tu-van` để lại thông tin · `/lien-he` giới thiệu, liên hệ · `/chinh-sach` chính sách.
- Cập nhật hàng: làm mới `tools/folders.json` (danh sách thư mục ảnh trong Drive, mỗi thư mục đặt tên "Tên máy - tình trạng - giá") rồi chạy `python3 tools/build.py`.
- Ảnh hàng lấy thẳng từ Drive (thư mục để chế độ ai có link cũng xem được).
- Form tư vấn gửi về Telegram qua `api/lead.js`: đặt biến môi trường `TELEGRAM_BOT_TOKEN` và `TELEGRAM_CHAT_ID` trên Vercel.
- Đếm lượt truy cập: bật Web Analytics trong dự án trên Vercel.
