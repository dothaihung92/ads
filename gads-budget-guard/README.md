# Chốt chặn chi phí tháng cho cả tài khoản Google Ads

Quy tắc tự động của Google Ads xét chi phí **từng chiến dịch**, không xét tổng tài khoản.
Tập lệnh này xét **tổng chi phí cả tài khoản** trong tháng.

## Hành vi
- Từ 6.000.000 VND trở lên: gửi email cảnh báo, mỗi ngày một lần lúc 9 giờ (giờ Việt Nam).
- Từ 7.500.000 VND trở lên: tạm dừng mọi chiến dịch đang bật, gán nhãn `GUARD_PAUSED`, gửi email.
- Tháng mới: chỉ bật lại các chiến dịch có nhãn `GUARD_PAUSED` (do chính tập lệnh đã dừng). Chiến dịch bạn tự tạm dừng không bị đụng.

## Cài đặt
1. Google Ads -> Công cụ -> Hành động hàng loạt -> Tập lệnh -> Tập lệnh mới.
2. Dán toàn bộ `budget-guard.js`. Sửa `EMAIL` thành email của bạn. Giữ `DRY_RUN = true`.
3. Bấm Cấp phép (Authorize), rồi Xem trước / Chạy. Đọc nhật ký: dòng "Chi phí tháng này" phải khớp số trong Google Ads.
4. Đặt lịch chạy **Mỗi giờ**.
5. Sau 1-2 ngày, nếu nhật ký đúng thì đổi `DRY_RUN = false` và lưu.

## Lưu ý
- Tập lệnh kiểm tra theo giờ nên có thể vượt ngưỡng một chút trước khi dừng.
- Chưa chạy thử trên Google Ads thật. Luôn chạy chế độ thử trước.
- Chạy kiểm thử logic: `node test/test.js`.
