// Dán cấu hình Firebase của A Chề Camera vào đây (Firebase Console > Project settings > Your apps > Web app > Config).
// Các mã này là mã công khai của web app, không phải mật khẩu. Bảo mật nằm ở luật Firestore (tools/firestore.rules).
// Để trống (null) thì Thư viện hiện chữ "sắp mở".
window.ACHE_FIREBASE = null;
// Ví dụ:
// window.ACHE_FIREBASE = {
//   apiKey: "AIza...", authDomain: "ache-camera.firebaseapp.com", projectId: "ache-camera",
//   appId: "1:123:web:abc"
// };
// Email Google của A Chề: được xoá ảnh / bình luận của bất kỳ ai.
window.ACHE_ADMIN_EMAIL = "achephoto00@gmail.com";
