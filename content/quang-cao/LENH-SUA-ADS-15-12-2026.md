# Lệnh sửa tài khoản Google Ads ngày 15/12/2026 (chủ đã duyệt trong phiên)

Chạy trên máy của chủ, trong trình duyệt ĐÃ đăng nhập Google Ads (agent không tự đăng nhập, không nhập hay lưu mật khẩu, mã xác minh).
Đây là thay đổi tài khoản. Chủ đã duyệt ba việc A, B, C bên dưới trong phiên ngày 15/12/2026. Agent KHÔNG làm thêm việc nào ngoài ba việc này.

---

LÝ DO: Báo cáo ngày 15/12/2026 cho thấy mất lượt hiển thị do xếp hạng 70,72% (do ngân sách chỉ 12,51%); các từ khóa lõi điểm chất lượng 3, độ liên quan quảng cáo "Dưới trung bình"; 17,4% tổng chi phí rơi vào tên đối thủ; nhóm "Tìm hiểu hoàn thuế GTGT - New" đốt 90.746 đ, 4 nhấp, 0 chuyển đổi.

## BƯỚC 0: CHỤP HIỆN TRẠNG (làm trước mọi thay đổi)
1. Chụp màn hình danh sách từ khóa phủ định dùng chung "Phủ định đối thủ" (nếu có) và từ khóa phủ định cấp chiến dịch của 6 chiến dịch đang bật.
2. Chụp màn hình trạng thái các nhóm quảng cáo của chiến dịch "Hoàn thuế GTGT - New" và nội dung quảng cáo hiện có của các nhóm chứa từ khóa ở việc C.
3. Dán danh sách chữ của các mục trên vào báo cáo cuối (để có bản khôi phục).

## VIỆC A: THÊM TỪ KHÓA PHỦ ĐỐI THỦ VÀ CỤM SAI Ý ĐỊNH
Nhập vào danh sách dùng chung "Phủ định đối thủ" (nếu chưa có thì tạo, áp dụng cho 6 chiến dịch đang bật). KHỚP CỤM TỪ. Một cụm mỗi dòng. Bỏ qua cụm đã có (đừng nhập trùng).

Tên đối thủ rõ ràng:
- vha
- kế toán az
- gloria
- htas
- trọng tín
- katitax
- keytas
- seou
- kế toán vlc
- kế toán mkt
- es việt nam

Tên đối thủ chặn kèm chữ "kế toán" (vì là chữ thông dụng, KHÔNG nhập riêng chữ gốc):
- kế toán hưng thịnh
- kế toán đồng hưng
- kế toán tâm an
- kế toán cát tường
- kế toán sao việt
- kế toán thiên ân
- kế toán bắc đẩu
- kế toán hải đăng
- kế toán tri thức việt
- kế toán nguyên thảo
- kế toán đông nghi

Cụm sai ý định (khách không thuê dịch vụ):
- người nước ngoài
- cấm xuất cảnh
- 679
- hạch toán chi phí thuê dịch vụ kế toán

TUYỆT ĐỐI KHÔNG nhập:
- "now" riêng, và "kế toán now" (chủ chưa quyết định vì có 1 khách Zalo hôm 15/12 đến từ truy vấn này; chờ chủ báo).
- "an phú" (tên phường ở TP.HCM, sẽ chặn nhầm khách), "hạch toán" riêng, và các chữ gốc "hưng thịnh", "đồng hưng", "tâm an", "cát tường", "sao việt", "thiên ân", "bắc đẩu" nhập riêng.
- Từ chung như "kế toán", "thuế", "dịch vụ", "công ty", khớp rộng.

Kiểm tra xung đột (như lệnh LENH-PHU-DINH-TU-KHOA.md bước 3): nếu cụm nào xuất hiện trong từ khóa đang chạy của 6 chiến dịch thì KHÔNG nhập cụm đó và ghi vào báo cáo.

## VIỆC B: TẠM DỪNG THỬ MỘT NHÓM
Trong chiến dịch "Hoàn thuế GTGT - New", TẠM DỪNG nhóm quảng cáo "Tìm hiểu hoàn thuế GTGT - New" (chỉ tạm dừng, không xóa). Lý do: hôm 15/12 đốt 90.746 đ, 4 nhấp, 0 chuyển đổi, từ khóa điểm chất lượng 3 đến 5. Chỉ là thử, chủ sẽ xem lại sau 7 ngày.
Không tạm dừng nhóm nào khác.

## VIỆC C: THÊM MỘT QUẢNG CÁO THÍCH ỨNG MỚI CHO TỪNG NHÓM
Với mỗi nhóm A, B, C, D dưới đây: tìm nhóm quảng cáo đang chứa từ khóa nêu tên (Từ khóa > tìm theo chữ). Trong nhóm đó THÊM MỘT quảng cáo tìm kiếm thích ứng (RSA) mới với nội dung bên dưới. KHÔNG sửa, KHÔNG tạm dừng, KHÔNG xóa quảng cáo cũ (để so sánh).
- Nếu từ khóa của một nhóm nằm trong nhóm quảng cáo đã bị tạm dừng ở việc B ("Tìm hiểu hoàn thuế GTGT - New"), bỏ qua nhóm đó; nhóm D làm cho nhóm "Dịch vụ hoàn thuế GTGT - New".
- URL cuối: giữ nguyên URL của quảng cáo hiện có trong nhóm, TRỪ nhóm C: dùng https://dailythuehungphuc.com/dich-vu-ke-toan/ (chủ vừa bổ sung mục "Dịch vụ báo cáo thuế" trên trang này).
- Không ghim tiêu đề, không dùng dấu chấm than trong tiêu đề, không viết hoa toàn bộ.
- Nếu Google báo lỗi hoặc cảnh báo chính sách ở một quảng cáo, KHÔNG sửa nội dung; chụp màn hình, bỏ qua quảng cáo đó và ghi vào báo cáo.

### NHÓM A: từ khóa "dịch vụ kế toán trọn gói"
Tiêu đề (mỗi dòng một tiêu đề, tối đa 30 ký tự, đã kiểm):
1. Dịch Vụ Kế Toán Trọn Gói
2. Kế Toán Trọn Gói TPHCM
3. Trọn Gói Từ 900.000đ/Quý
4. Từ 900.000đ Mỗi Quý
5. Báo Giá Trong Ngày
6. Tư Vấn Miễn Phí
7. Đại Lý Thuế Hưng Phúc
8. 1 Kế Toán + 1 Quản Lý Kiểm Tra
9. Bảo Mật Số Liệu Khách Hàng
10. Kế Toán Công Ty TPHCM
11. Gọi Hoặc Nhắn Zalo Ngay
12. Kê Khai Thuế, Quyết Toán
13. Hồ Sơ Có Người Kiểm Tra Kép
14. Sai Gây Phạt, Hưng Phúc Chịu
15. Nhận Báo Giá Kế Toán Hôm Nay
Mô tả (tối đa 90 ký tự, đã kiểm):
1. Kế toán trọn gói từ 900.000đ/quý. Mỗi hồ sơ 1 kế toán phụ trách, 1 quản lý kiểm tra.
2. Báo giá trong ngày, tư vấn miễn phí. Gọi hoặc nhắn Zalo 098.688.3137.
3. Bảo mật số liệu. Làm sai dẫn đến phạt thuế, Hưng Phúc chịu trách nhiệm.
4. Đại Lý Thuế Hưng Phúc TPHCM: kê khai thuế, báo cáo tài chính, quyết toán cho công ty.

### NHÓM B: từ khóa "dịch vụ kế toán uy tín"
Tiêu đề (mỗi dòng một tiêu đề, tối đa 30 ký tự, đã kiểm):
1. Dịch Vụ Kế Toán Uy Tín
2. Kế Toán Uy Tín TPHCM
3. Đại Lý Thuế Hưng Phúc
4. Kế Toán Trọn Gói Từ 900.000đ
5. Chịu Trách Nhiệm Hồ Sơ Thuế
6. Sai Gây Phạt, Hưng Phúc Chịu
7. 1 Kế Toán + 1 Quản Lý Kiểm Tra
8. Bảo Mật Số Liệu Khách Hàng
9. Báo Giá Trong Ngày
10. Tư Vấn Miễn Phí
11. Dịch Vụ Kế Toán Công Ty
12. Kê Khai Thuế Đúng Quy Định
13. Gọi Hoặc Nhắn Zalo Ngay
14. Kế Toán Thuế Cho Công Ty
15. Nhận Báo Giá Hôm Nay
Mô tả (tối đa 90 ký tự, đã kiểm):
1. Dịch vụ kế toán uy tín: 1 kế toán phụ trách, 1 quản lý kiểm tra mỗi hồ sơ.
2. Làm sai dẫn đến phạt thuế, Hưng Phúc chịu trách nhiệm. Bảo mật số liệu khách hàng.
3. Kế toán trọn gói từ 900.000đ/quý. Báo giá trong ngày, tư vấn miễn phí.
4. Đại Lý Thuế Hưng Phúc TPHCM. Gọi hoặc nhắn Zalo 098.688.3137 để được báo giá.

### NHÓM C: từ khóa "dịch vụ báo cáo thuế"
Tiêu đề (mỗi dòng một tiêu đề, tối đa 30 ký tự, đã kiểm):
1. Dịch Vụ Báo Cáo Thuế
2. Báo Cáo Thuế Trọn Gói TPHCM
3. Dịch Vụ Báo Cáo Thuế Từ 900k
4. Lập Tờ Khai Thuế Cho Công Ty
5. Báo Cáo Tài Chính Cuối Năm
6. Quyết Toán Thuế Công Ty
7. Đại Lý Thuế Hưng Phúc
8. 1 Kế Toán + 1 Quản Lý Kiểm Tra
9. Bảo Mật Số Liệu Khách Hàng
10. Báo Giá Trong Ngày
11. Tư Vấn Miễn Phí
12. Sai Gây Phạt, Hưng Phúc Chịu
13. Gọi Hoặc Nhắn Zalo Ngay
14. Kế Toán Báo Cáo Thuế TPHCM
15. Nhận Báo Giá Hôm Nay
Mô tả (tối đa 90 ký tự, đã kiểm):
1. Dịch vụ báo cáo thuế: lập tờ khai, báo cáo tài chính, quyết toán thuế cho công ty.
2. Mỗi hồ sơ 1 kế toán phụ trách, 1 quản lý kiểm tra. Bảo mật số liệu khách hàng.
3. Kế toán trọn gói từ 900.000đ/quý. Báo giá trong ngày, tư vấn miễn phí.
4. Làm sai dẫn đến phạt thuế, Hưng Phúc chịu trách nhiệm. Gọi Zalo 098.688.3137.

### NHÓM D: từ khóa hoàn thuế VAT / GTGT (nhóm dịch vụ hoàn thuế)
Tiêu đề (mỗi dòng một tiêu đề, tối đa 30 ký tự, đã kiểm):
1. Dịch Vụ Hoàn Thuế VAT
2. Hoàn Thuế GTGT TPHCM
3. Hoàn Thuế Từ 10 Triệu/Hồ Sơ
4. Dịch Vụ Hoàn Thuế GTGT
5. Hoàn Thuế VAT Cho Công Ty
6. Hồ Sơ Hoàn Thuế Trọn Gói
7. Đại Lý Thuế Hưng Phúc
8. 1 Kế Toán + 1 Quản Lý Kiểm Tra
9. Bảo Mật Số Liệu Khách Hàng
10. Báo Giá Trong Ngày
11. Tư Vấn Miễn Phí
12. Sai Gây Phạt, Hưng Phúc Chịu
13. Gọi Hoặc Nhắn Zalo Ngay
14. Hoàn Thuế GTGT Xuất Khẩu
15. Nhận Báo Giá Hôm Nay
Mô tả (tối đa 90 ký tự, đã kiểm):
1. Dịch vụ hoàn thuế VAT, GTGT cho công ty tại TPHCM, từ 10.000.000đ mỗi hồ sơ.
2. Mỗi hồ sơ 1 kế toán phụ trách, 1 quản lý kiểm tra. Bảo mật số liệu khách hàng.
3. Báo giá trong ngày, tư vấn miễn phí. Gọi hoặc nhắn Zalo 098.688.3137.
4. Làm sai dẫn đến phạt thuế, Hưng Phúc chịu trách nhiệm. Đại Lý Thuế Hưng Phúc.

## QUY TẮC AN TOÀN (áp dụng cho cả lệnh)
- Chỉ làm ba việc A, B, C. KHÔNG đổi ngân sách, giá thầu, chiến lược giá thầu, lịch chạy, địa điểm, thanh toán, mục tiêu chuyển đổi (kể cả "Gọi ĐT" và "TawkTo"), từ khóa đang chạy, trang đích của quảng cáo cũ, quyền truy cập. KHÔNG nạp tiền.
- KHÔNG bấm "Áp dụng" hay "Bỏ qua" bất kỳ đề xuất nào của Google, không đồng ý cửa sổ nâng cấp hay điều khoản.
- KHÔNG bật chiến dịch hay nhóm nào đang tạm dừng.
- Gặp đăng nhập, xác minh hai bước, CAPTCHA, hết hạn ngạch, hoặc giao diện khác dự kiến: DỪNG, ghi việc đã làm và việc chưa làm, báo chủ, không thử lại liên tục.
- Không ghi mã khách hàng, email, số thẻ vào báo cáo.

## KẾT QUẢ BÁO CHO CHỦ (trong khung chat, kèm ảnh chụp)
1. Bảng trước và sau: từ khóa phủ định đã thêm (danh sách), cụm đã bỏ qua và lý do, nhóm đã tạm dừng.
2. Danh sách quảng cáo RSA đã tạo (tên nhóm, số tiêu đề, số mô tả, trạng thái duyệt của Google, cảnh báo nếu có).
3. Việc không làm được và vì sao.
4. Nhắc chủ: điểm chất lượng cần 2 đến 4 tuần để cập nhật; sau 7 ngày xem lại nhóm đã tạm dừng và các cụm tìm kiếm mới; chưa nạp tiền thêm trước khi chủ duyệt.
