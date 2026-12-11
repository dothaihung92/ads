# Lệnh cho agent trình duyệt: gửi yêu cầu lập chỉ mục Google

Chạy trên máy của chủ, trong trình duyệt đã đăng nhập Search Console của dailythuehungphuc.com (agent không tự đăng nhập, không hỏi hay lưu mật khẩu).

1. Đọc content/chien-dich-seo/CHO-LAP-CHI-MUC.md, lấy tối đa 10 URL có trạng thái "chờ gửi", cũ nhất trước.
2. Với từng URL: mở Search Console, dán URL vào ô "Kiểm tra mọi URL", chờ kết quả.
3. Nếu "URL chưa có trên Google" hoặc "Đã thu thập nhưng chưa lập chỉ mục": bấm "Yêu cầu lập chỉ mục", chờ xác nhận. Nếu đã có trên Google: ghi "đã vào chỉ mục".
4. Nếu Google báo vượt hạn mức hoặc hiện CAPTCHA: dừng ngay, không thử lại, báo chủ.
5. Cập nhật trạng thái và ngày gửi trong hàng đợi. Mỗi URL chỉ gửi một lần, không gửi lại trong cùng ngày.
6. Chỉ làm việc này, không đổi cài đặt hay quyền nào khác của Search Console.
