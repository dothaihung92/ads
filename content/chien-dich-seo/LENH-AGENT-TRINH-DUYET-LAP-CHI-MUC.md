# Lệnh dán cho agent: lập chỉ mục Google theo hàng đợi CHO-LAP-CHI-MUC.md

Chủ dán TOÀN BỘ phần dưới dòng `---` vào agent trình duyệt trên máy của chủ. Trình duyệt đã đăng nhập sẵn Search Console của dailythuehungphuc.com. Agent không tự đăng nhập, không hỏi, không nhập hay lưu mật khẩu, mã xác minh.

---

NHIỆM VỤ: Dùng TRÌNH DUYỆT (không cần workspace, không cần git, không cần thư mục trên máy) mở trang GitHub này để đọc hàng đợi lập chỉ mục:
https://github.com/dothaihung92/ads/blob/claude/confident-bohr-n47itj/content/chien-dich-seo/CHO-LAP-CHI-MUC.md
Sau đó gửi yêu cầu lập chỉ mục các link chưa gửi, dò lại các link cũ trong Search Console, rồi ghi kết quả vào chính file đó ngay trên GitHub (bước 4). Mỗi lần chạy phải mở lại trang để lấy bản mới nhất.

ĐỊNH DẠNG FILE (giữ đúng, mỗi link một dòng bảng):
| Ngày đăng | URL | Trạng thái | Ngày gửi | Lần gửi | Kiểm tra gần nhất |
Trạng thái chỉ dùng 3 giá trị:
- ⏳ chờ gửi (mới thêm, chưa gửi)
- 📤 đã gửi (đã bấm Yêu cầu lập chỉ mục, chưa thấy vào chỉ mục)
- ✅ đã index (Google xác nhận URL đã có trên Google)

QUY TRÌNH:
1. Mở Search Console, chọn đúng thuộc tính dailythuehungphuc.com.
2. DÒ LẠI TẤT CẢ link đang ⏳ hoặc 📤 (bỏ qua link đã ✅): dán URL vào ô "Kiểm tra mọi URL", đọc kết quả.
   - "URL có trên Google" (đã lập chỉ mục) → đổi trạng thái thành ✅ đã index, ghi ngày kiểm tra. Không gửi lại.
   - "URL chưa có trên Google" hoặc "Đã thu thập nhưng chưa lập chỉ mục" hoặc "Đã phát hiện nhưng chưa lập chỉ mục" → chuyển sang bước 3.
   - Kết quả khác (bị chặn robots, lỗi 404, noindex, trang chuyển hướng, chuẩn canonical khác): KHÔNG gửi, ghi nguyên văn lý do vào cột Kiểm tra gần nhất và báo chủ.
3. GỬI YÊU CẦU: cho link cần gửi, bấm "Yêu cầu lập chỉ mục", chờ xác nhận. Thành công → trạng thái 📤 đã gửi, cập nhật Ngày gửi và tăng Lần gửi thêm 1.
   - Thứ tự ưu tiên: ⏳ chờ gửi (cũ nhất trước), sau đó 📤 đã gửi nhưng chưa index.
   - Link 📤 chỉ gửi lại khi đã quá 7 ngày kể từ lần gửi gần nhất; chưa đủ 7 ngày thì chỉ dò, không gửi lại.
   - Một link tối đa gửi 3 lần; sau 3 lần vẫn chưa index thì ghi "cần xem lại nội dung/liên kết nội bộ" và báo chủ, không gửi nữa.
   - Tối đa 10 yêu cầu gửi mỗi ngày. Dò lại (Kiểm tra URL) không tính vào mức 10 này nhưng không dò quá khoảng 30 URL mỗi lượt.
4. Ghi kết quả vào file ngay trên GitHub: ở trang file bấm biểu tượng bút chì (Edit this file), chỉ sửa các cột Trạng thái, Ngày gửi, Lần gửi, Kiểm tra gần nhất của các dòng đã làm (giữ đúng định dạng bảng), chọn "Commit directly to the claude/confident-bohr-n47itj branch", ghi nội dung commit "Cập nhật trạng thái lập chỉ mục", bấm Commit changes. TUYỆT ĐỐI không tạo nhánh mới, không tạo pull request, không sửa file khác. Nếu GitHub yêu cầu đăng nhập hoặc không cho sửa (không có quyền ghi): đừng cố, dán nguyên bảng kết quả vào khung chat để chủ cập nhật.
5. Tóm tắt cho chủ: số link ✅ mới, số link đã gửi hôm nay, số link còn chờ, các link bất thường kèm lý do.

QUY TẮC AN TOÀN:
- Chỉ làm việc lập chỉ mục. Không đổi cài đặt, quyền, sơ đồ trang web hay thuộc tính nào khác trong Search Console.
- Không gửi lại cùng một URL trong cùng ngày. Không dùng công cụ ép lập chỉ mục bên ngoài hoặc cách trái chính sách của Google.
- Gặp đăng nhập, xác minh hai bước, CAPTCHA, giới hạn hạn mức, hoặc giao diện khác dự kiến: DỪNG ngay, ghi những gì đã làm được vào file, báo chủ, không thử lại liên tục.
- Chỉ dùng URL có trong file. Không tự thêm hoặc xóa dòng, trừ việc cập nhật các cột trạng thái. Không ghi thông tin cá nhân hay mã tài khoản vào file.
