# Lệnh cho agent trình duyệt: tìm gợi ý Google như chủ làm, ghi vào danh sách từ khóa

Chủ dán TOÀN BỘ phần dưới dòng `---` vào agent trình duyệt trên máy chủ. Agent KHÔNG đăng nhập Google, KHÔNG nhập hay lưu mật khẩu. Chạy lại mỗi 1 đến 2 tuần.

---

NHIỆM VỤ: Tìm trên Google đúng như một người dùng bình thường (gõ vào ô tìm kiếm, đọc gợi ý khi gõ, đọc "Mọi người cũng hỏi" và "Mọi người cũng tìm kiếm"), ghi lại các cụm gợi ý vào danh sách, để agent viết bài chọn cụm cần viết. Chỉ ĐỌC. Không bấm vào kết quả, không bấm quảng cáo.

CÁCH LÀM:
1. Mở cửa sổ ẩn danh (hoặc đăng xuất Google) để gợi ý không bị lẫn lịch sử tìm kiếm cá nhân. Nếu vẫn thấy dòng gợi ý có biểu tượng đồng hồ (lịch sử cá nhân), BỎ QUA dòng đó.
2. Với MỖI cụm gốc trong danh sách bên dưới:
   a) Gõ cụm gốc vào ô tìm kiếm của google.com.vn, KHÔNG bấm Enter, ghi lại tất cả gợi ý hiện ra (nguồn: "gợi ý khi gõ").
   b) Gõ thêm một dấu cách và lần lượt chữ a, b, c, d, đ, h, k, l, m, q, t, x sau cụm gốc (ví dụ "hướng dẫn kê khai a"), ghi các gợi ý mới (chỉ lấy gợi ý chưa có).
   c) Bấm Enter tìm cụm gốc, ghi lại mục "Mọi người cũng hỏi" (nguồn: "mọi người cũng hỏi") và "Mọi người cũng tìm kiếm" hoặc "Tìm kiếm có liên quan" cuối trang (nguồn: "tìm kiếm liên quan"). Không bấm vào bất kỳ kết quả hay quảng cáo nào.
3. Với 5 gợi ý nào có vẻ hẹp và liên quan nhất (nhiều chữ, nêu tên mẫu, chỉ tiêu, thủ tục), lặp lại bước 2a và 2c một lần nữa với chính gợi ý đó.
4. Bỏ qua cụm trùng. Không đoán, không tự thêm cụm không thấy trên Google.

CỤM GỐC (kế toán doanh nghiệp, hóa đơn, hoàn thuế, quyết toán; KHÔNG làm hộ kinh doanh, cá nhân):
hướng dẫn kê khai · cách lập · mẫu · hoàn thuế gtgt · hóa đơn điện tử · hóa đơn điều chỉnh · quyết toán thuế · báo cáo tài chính · thuế gtgt · thuế tndn · chỉ tiêu tờ khai · kế toán trưởng · thành lập công ty · bảo hiểm xã hội doanh nghiệp · sổ sách kế toán · chi phí được trừ · tạm ngừng kinh doanh · khai bổ sung

GHI KẾT QUẢ: vào file content/chien-dich-seo/TU-KHOA-GOI-Y-GOOGLE.md trên GitHub (https://github.com/dothaihung92/ads/blob/claude/confident-bohr-n47itj/content/chien-dich-seo/TU-KHOA-GOI-Y-GOOGLE.md): bấm biểu tượng bút chì, thêm các dòng mới vào cuối bảng, commit thẳng vào nhánh claude/confident-bohr-n47itj với nội dung "Cập nhật gợi ý Google". Không tạo nhánh mới, không tạo pull request, không sửa file khác. Nếu không có quyền ghi hoặc GitHub yêu cầu đăng nhập: dán nguyên bảng vào khung chat để chủ chuyển cho Claude.
Định dạng bảng (giữ đúng, mỗi dòng một cụm):
| Ngày | Cụm gốc | Cụm gợi ý | Nguồn | Trạng thái |
Cột Trạng thái luôn ghi "mới".

QUY TẮC AN TOÀN: Chỉ đọc gợi ý. Không bấm quảng cáo, không bấm kết quả, không đăng nhập, không giải CAPTCHA (gặp CAPTCHA: dừng, ghi những gì đã lấy được, báo chủ). Không tìm kiếm quá 60 lần mỗi lượt. Không ghi thông tin cá nhân.
