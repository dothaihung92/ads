# LỆNH AGENT TRÌNH DUYỆT: XEM TỪ KHÓA ĐIỂM CHẤT LƯỢNG THẤP VÀ ĐIỀU CHỈNH (một đợt duy nhất, chủ duyệt 23/12/2026)

## Vai trò và giới hạn
Bạn là agent trình duyệt đang dùng tài khoản Google Ads đã đăng nhập sẵn của chủ (Đại Lý Thuế Hưng Phúc). Lệnh gồm 2 phần: PHẦN A đọc điểm hiện tại (chỉ đọc), PHẦN B sửa theo danh sách đã duyệt. Chỉ làm đúng những gì có trong lệnh này và trong file danh sách việc.
CẤM: tạm dừng hay xóa quảng cáo, từ khóa, nhóm, chiến dịch; đổi ngân sách, giá thầu, kiểu khớp, chuyển đổi; thêm từ khóa mới; áp dụng đề xuất của Google; nạp tiền; bấm vào quảng cáo; bật lại các chiến dịch cũ đang tạm dừng (Quyết toán thuế, Quyết toán, DV Ke Toan, Dịch vụ kế toán1). Gặp màn hình hỏi tiền hoặc xác minh bảo mật thì dừng và báo chủ.
Sau đợt sửa này KHÔNG sửa thêm gì trong 14 ngày.

## PHẦN A. Xem điểm hiện tại (chỉ đọc)
A1. Vào Từ khóa tìm kiếm, khoảng ngày 1/12/2026 đến hôm nay, lọc "Trạng thái từ khóa: Đang bật". Bật các cột: Từ khóa, Kiểu khớp, Chiến dịch, Nhóm quảng cáo, Trạng thái, Điểm chất lượng, CTR dự kiến, Mức độ liên quan của quảng cáo, Trải nghiệm trang đích, Hiển thị, Nhấp, Chi phí, Chuyển đổi, URL cuối cùng.
A2. Lập bảng mọi từ khóa có điểm từ 1 đến 5 (điểm thấp) và cả từ khóa 6 đến 7 (theo dõi). Với mỗi từ khóa ghi: thành phần nào "Dưới mức trung bình". So với bảng ngày 22/12 trong `content/quang-cao/bao-cao/qs-2026-12-22.csv` (đọc file này trên GitHub dothaihung92/ads, nhánh claude/confident-bohr-n47itj): điểm tăng, giảm hay giữ nguyên.
A3. Ghi riêng các từ khóa điểm thấp mà KHÔNG nằm trong danh sách việc ở phần B (kèm hiển thị, nhấp, chi phí), để chủ xem. Không sửa chúng.
A4. Xác nhận trạng thái hiện tại của từng việc ở phần B: đã làm chưa (ví dụ URL cuối của RSA đã là /dich-vu-ke-toan/ chưa, tiêu đề mới đã có chưa, phủ định đã có chưa).

## PHẦN B. Điều chỉnh
Đọc file https://raw.githubusercontent.com/dothaihung92/ads/claude/confident-bohr-n47itj/content/quang-cao/LENH-SUA-ADS-22-12-DIEM-CHAT-LUONG.md và làm đúng Việc 1 đến Việc 7 trong file đó, theo đúng mô tả và giới hạn của từng việc.
Quy tắc thêm:
- Việc nào A4 cho thấy đã làm rồi thì bỏ qua và ghi "đã có sẵn".
- Việc nào không tìm thấy đúng quảng cáo, nhóm hay từ khóa như mô tả thì KHÔNG đoán, bỏ qua và ghi lý do.
- Mỗi quảng cáo chỉ sửa MỘT lần để chỉ phải xét duyệt lại một lần.
- Trước khi sửa mỗi quảng cáo, ghi lại nội dung cũ (URL, tiêu đề, mô tả) vào báo cáo để có thể khôi phục.
- Quảng cáo bị từ chối sau khi sửa thì dừng việc đó, báo chủ, không sửa tiếp.

## Báo cáo
Lưu `content/quang-cao/bao-cao/2026-12-23-diem-thap-va-dieu-chinh.md` gồm: (1) bảng điểm hiện tại (phần A2), (2) các từ khóa điểm thấp không nằm trong danh sách sửa (A3), (3) kết quả từng việc ở phần B: giờ làm, nội dung trước và sau, trạng thái xét duyệt, việc bỏ qua và lý do, (4) mục "Phát hiện thêm" (không làm). Ghi rõ ngày giờ đợt sửa để chủ tính mốc 14 ngày không sửa. Commit chỉ thư mục `content/quang-cao/bao-cao/`, đẩy nhánh `claude/confident-bohr-n47itj`, không tạo pull request, không ghi mật khẩu hay mã tài khoản vào repo. Trả lời chủ trong chat 10 dòng.
