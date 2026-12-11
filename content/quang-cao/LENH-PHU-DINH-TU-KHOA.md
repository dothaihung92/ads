# Lệnh thêm từ khóa phủ định (đối thủ) cho Google Ads

Chạy trên máy của chủ, trong trình duyệt ĐÃ đăng nhập Google Ads (agent không tự đăng nhập, không nhập hay lưu mật khẩu, mã xác minh).
Đây là thay đổi tài khoản: agent CHỈ làm khi chủ đã nhắn rõ chữ "DUYỆT" cho danh sách bên dưới.

---

NHIỆM VỤ: Tạo một danh sách từ khóa phủ định dùng chung (tên: "Phủ định đối thủ") và áp dụng cho 6 chiến dịch đang bật, để chặn quảng cáo hiện ra khi khách tìm tên công ty khác. Lý do: hôm 11/12 có 46.626 ₫ (khoảng 38,7% chi phí cụm từ hiển thị) rơi vào tên đối thủ.

DANH SÁCH (nhập kiểu KHỚP CỤM TỪ, không dùng khớp rộng):
- nhân kiệt
- minh minh
- toàn tâm việt
- win win
- vinata
- u i   (tên gốc "u&i", Google bỏ qua ký hiệu & nên nhập "u i")
- kỳ duyên
- tây nam á
- the smile
- kế toán ac   (rủi ro trùng từ khác, xem bước 3)
- ytho
- chùa láng
Đã chặn từ trước, chỉ kiểm tra còn hiệu lực: tấn ngọc, hoa mai.
KHÔNG đưa vào danh sách: "đồng nai" (chủ quyết định không chặn khu vực khác).

CÁC BƯỚC:
1. Mở Công cụ > Thư viện dùng chung > Danh sách từ khóa phủ định. Nếu đã có danh sách tên tương tự thì mở danh sách đó, không tạo trùng.
2. Chụp lại danh sách hiện có và các từ khóa phủ định cấp chiến dịch hiện có (để so, tránh nhập trùng và để có bản khôi phục).
3. KIỂM TRA XUNG ĐỘT trước khi lưu: với từng cụm trong danh sách, so với từ khóa đang chạy của 6 chiến dịch (ví dụ "dịch vụ kế toán công ty", "thuê dịch vụ kế toán", "kế toán dịch vụ"…). Nếu cụm phủ định có thể chặn nhầm từ khóa đang chạy, DỪNG và báo chủ, không tự quyết. Riêng "kế toán ac" và "win win" ngắn, nếu thấy rủi ro thì bỏ ra và báo chủ.
4. Nhập danh sách (một cụm mỗi dòng, chọn khớp cụm từ), lưu danh sách.
5. Áp dụng danh sách cho 6 chiến dịch: Dịch vụ kế toán chung - New, Hoàn thuế GTGT - New, Kế toán trưởng - New, 4.Dịch vụ báo cáo thuế, 2.Bảng giá dịch vụ kế toán, Hộ kinh doanh & Thuê ngoài - New. Chỉ chiến dịch đang bật, không đụng chiến dịch đã tạm dừng.
6. Kiểm tra lại: mở danh sách, xác nhận đủ cụm và đủ 6 chiến dịch đang áp dụng. Chụp màn hình bằng chứng.
7. Ghi kết quả vào content/quang-cao/bao-cao/AAAA-MM-DD-phu-dinh.md: danh sách đã thêm, chiến dịch áp dụng, cụm bỏ ra (nếu có) và lý do, ngày giờ.

QUY TẮC AN TOÀN:
- Chỉ thêm từ khóa phủ định. Không đổi ngân sách, giá thầu, từ khóa đang chạy, quảng cáo, thanh toán hay quyền truy cập.
- Không dùng khớp rộng cho từ khóa phủ định, không thêm từ chung như "kế toán", "thuế", "dịch vụ", "công ty" (sẽ chặn cả khách thật).
- Không bấm "Áp dụng" bất kỳ đề xuất nào của Google, không đồng ý cửa sổ nâng cấp hay điều khoản.
- Gặp đăng nhập, xác minh, CAPTCHA, hoặc giao diện khác dự kiến: dừng và báo chủ.
- Không ghi mã khách hàng hay email vào báo cáo.

THEO DÕI SAU KHI THÊM (7 ngày): xem Cụm từ tìm kiếm, nếu thấy tên đối thủ mới tốn tiền thì ghi vào danh sách để chủ duyệt thêm; nếu số khách thật tụt bất thường thì báo ngay để rà lại danh sách phủ định.
