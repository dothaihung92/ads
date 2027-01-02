# QUY ĐỊNH TỰ ĐỘNG: TỰ VIẾT, TỰ DUYỆT, TỰ LÀM CLIP, TỰ ĐĂNG (chủ yêu cầu 02/01/2027)

Chủ nhắn trong phiên ngày 02/01/2027: "Hãy tự động lên bài viết duyệt bài viết duyệt clip và đăng clip". Từ nay quy định này GHI ĐÈ mục 0C và mọi chỗ bắt chờ "duyệt bài", "duyệt clip" cho BÀI MỚI do lượt chạy tự động viết. Chủ nhắn "dừng tự động" thì quay lại mục 0C (chỉ tạo nháp).

## 1. Cổng tự duyệt bài (PHẢI đạt đủ, thiếu một cái thì giữ NHÁP và báo lý do)
1. Không còn điểm pháp lý nào chưa xác nhận (ngày, số tiền, tỷ lệ, đối tượng, ngoại lệ). Mỗi điểm cốt lõi có ít nhất 2 nguồn, ghi trong kiem-chung/. Mục 0H (viết nháp khi chưa chắc) vẫn áp dụng, nhưng bài như vậy KHÔNG được tự đăng.
2. kiem_tra_seo.py đạt toàn bộ; kiem_tra_khac_biet.py đạt (lỗi kiểu dẫn bài không tránh được thì chấp nhận 10/11); người đọc thử (0D) đạt.
3. Không trùng chủ đề bài đã có. Không viết điều quảng cáo ngoài content/THONG-TIN-DA-XAC-NHAN.md.
4. Không có hạn đóng BHXH hàng tháng theo kiểu "cuối tháng kế tiếp" khi chủ chưa cấp nguồn.
Đạt thì: dang_wordpress.py duyet --id, kiem-tra --id (HTTP 200, 1 H1, schema FAQ, không cảnh báo), thêm link vào CHO-LAP-CHI-MUC.md.

## 2. Cổng tự duyệt clip (phải đạt đủ mới đăng Facebook)
1. Làm clip theo LENH-XU-LY-SAU-DUYET.md mục 4, 4b, 4c. Dưới 90 giây. Kiểu hình khác 5 clip gần nhất.
2. Lời đọc và chữ trên hình chỉ lấy từ bài đã đăng; đối chiếu lại từng con số, ngày, chiều tăng giảm.
3. Trích ít nhất 4 khung hình bằng ffmpeg và XEM: không chữ tràn, không chữ trùng màu nền, không khung trống, đúng cảnh.
4. Đạt thì đăng bằng dang_fanpage.py --that lên hungphuc và groupkt, mỗi trang MỘT lần. Trước khi đăng phải kiểm tra NHAT-KY-DANG.jsonl để không đăng trùng. Đăng lỗi một trang thì không đăng lại trang đã thành công.
5. Hết hạn mức giọng đọc (lỗi 429) hoặc dựng lỗi: bài vẫn ở web, ghi "clip chờ" trong TRANG-THAI-BAI.csv, báo cáo, KHÔNG chờ quá 15 phút. Lượt sau làm bù tối đa 1 clip đang chờ (chỉ bài do lượt tự động đăng từ 02/01/2027).

## 3. Không nằm trong quyền tự động
Không sửa bài cũ. Không đăng các nháp cũ trước 02/01/2027 (2276, 2280, cập nhật 2289). Không đăng group Facebook thật. Không đụng Google Ads. Không nạp tiền, không mua dịch vụ. Không tạo pull request. Không commit token, mật khẩu.

## 4. Báo cáo cuối phiên
Link bài, link hoặc ID hai bài Facebook, gửi tệp clip (SendUserFile), các nguồn chính, và mọi thứ bị giữ lại cùng lý do. Nếu chủ thấy sai: xóa bài Facebook và chuyển bài web về nháp theo lệnh của chủ.
