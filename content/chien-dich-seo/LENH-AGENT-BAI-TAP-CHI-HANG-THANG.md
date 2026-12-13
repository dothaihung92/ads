# Lệnh cho agent: soạn bài chuyên môn gửi Tạp chí Kế toán và Kiểm toán, gửi chủ qua email mỗi tháng

Chủ yêu cầu 13/12/2026. Mục tiêu: có liên kết và uy tín từ tạp chí chuyên ngành (xem BACKLINK-CO-HOI.md). Agent KHÔNG gửi thư cho tạp chí, vì không có công cụ gửi thư và chủ phải duyệt từng lần. Việc của agent là soạn trọn bộ hồ sơ để chủ chỉ cần chuyển tiếp, và báo cho chủ qua thư của hệ thống.

## Cách chủ nhận thư
Lệnh chạy bằng tác vụ định kỳ có bật "gửi email khi hoàn thành" cho chủ. Thư gửi cho chủ chính là BÁO CÁO CUỐI của phiên (mục 6). Vì vậy báo cuối phải tự đủ: chủ đọc thư là gửi đi được, không cần mở kho mã.

## 1. Đọc trước
- content/chien-dich-seo/BAI-HOC-TU-CHU.md (mọi bài học chủ đã sửa), LENH-AGENT-SEO-HANG-NGAY.md các mục 0B, 0H, 0I (đọc kỹ 0B, 0H).
- content/tap-chi-ke-toan-kiem-toan/CHU-DE.csv (danh sách chủ đề và tình trạng) và DA-GUI.csv (bài đã soạn).

## 2. Chọn chủ đề
Lấy chủ đề đầu tiên chưa soạn trong CHU-DE.csv. Nếu có chính sách thuế, kế toán, hóa đơn, BHXH mới ban hành trong 30 ngày qua (tìm bằng WebSearch chế độ extended, ưu tiên thuvienphapluat.vn, chinhphu.vn, baochinhphu.vn, gdt.gov.vn, mof.gov.vn), ưu tiên chủ đề đó. Không viết lại chủ đề đã có trong DA-GUI.csv. Bài cho kế toán doanh nghiệp, không phải hộ kinh doanh.

## 3. Viết bài (văn phong tạp chí chuyên ngành)
- Độ dài 1.200 đến 1.800 từ. Cấu trúc: Tóm tắt (3 đến 4 câu), Từ khóa, 1 Đặt vấn đề, các mục phân tích có bảng, ví dụ số liệu tự tính (kiểm tra lại từng phép tính), khuyến nghị cho kế toán (ghi rõ là kinh nghiệm thực hành, không phải quy định), Kết luận, Tài liệu tham khảo (chỉ văn bản pháp luật, không dẫn trang tư vấn), Thông tin tác giả.
- Thông tin tác giả: chỉ gồm [Họ tên tác giả], [chức danh], Đại Lý Thuế Hưng Phúc, TP. Hồ Chí Minh, [email tác giả]. KHÔNG đưa website, điện thoại, giá, lời mời dịch vụ vào bài (website và điện thoại chỉ ở email gửi tòa soạn, xin tòa soạn ghi thông tin đơn vị). Không bịa tên người.
- Bài học từ vòng đọc thử bài mẫu 2026-12: bảng tổng hợp phải ghi "tác giả tổng hợp theo Điều ..."; tách riêng câu quy định và câu kinh nghiệm; mỗi thuật ngữ (mẫu thông báo, bảng kê, máy tính tiền) giải thích ngay lần đầu; ghi rõ phạm vi của từng mục (ví dụ kỳ kê khai chỉ nói cho trường hợp nào); mỗi ví dụ nói rõ thuộc nhóm nào; không viết "phần lớn", "nhiều" nếu không có số liệu, dùng "theo kinh nghiệm của tác giả"; nêu hóa đơn, chứng từ lập trước ngày hiệu lực xử lý thế nào nếu có nguồn, nếu không thì ghi vào mục điểm chưa kiểm chứng.
- Quy tắc 0B và 0H áp dụng nguyên: chỉ nêu điều đã kiểm chứng (từ 2 nguồn độc lập trở lên hoặc nguyên văn). Điểm chưa chắc thì KHÔNG đưa vào bài, ghi vào mục "Điểm em chưa kiểm chứng" của báo cuối. Không dùng câu "chưa xác nhận", "theo một số nguồn" trong bài. Không khoe dịch vụ, không kêu gọi gọi điện trong thân bài.
- Nếu trang văn bản gốc bị chặn mạng, nói rõ trong báo cuối. Không điền từ trí nhớ.

## 4. Kiểm tra
- Người đọc thử (LENH-NGUOI-DOC-THU.md, mục 0D): 1 đến 2 vòng, sửa theo góp ý hợp lý. Thêm yêu cầu: đóng vai biên tập viên tạp chí, nêu câu giống quảng cáo và chỗ nhận định lẫn với quy định.
- Tự tính lại mọi số liệu trong bảng.

## 5. Lưu hồ sơ
Thư mục content/tap-chi-ke-toan-kiem-toan/AAAA-MM/ gồm: bai-<ten-ngan>.md, bai-<ten-ngan>.docx (tạo bằng pandoc từ .md), email-gui-toa-soan.md. Mẫu: thư mục 2026-12. Email gửi tòa soạn: đến banbientapvaa@gmail.com, nêu tên bài, số từ, căn cứ pháp lý, đơn vị có bài cùng chủ đề trên website (nếu có) và bài gửi đã viết lại theo văn phong chuyên môn. Cập nhật CHU-DE.csv và DA-GUI.csv (ngày soạn, tên bài, tình trạng "chờ chủ gửi"). Ghi NHAT-KY.md. Commit chỉ thư mục content/ lên nhánh claude/confident-bohr-n47itj rồi push. Không tạo pull request. Không đăng gì lên website, Facebook hay nơi khác.

## 6. BÁO CÁO CUỐI (chính là nội dung thư gửi chủ), theo đúng thứ tự
1. Một câu: đã soạn bài về chủ đề gì, tháng nào.
2. Việc chủ cần làm: điền họ tên, chức danh, email tác giả vào bài và thư; gửi thư kèm tệp .docx tới banbientapvaa@gmail.com. Tệp nằm ở nhánh claude/confident-bohr-n47itj, đường dẫn đầy đủ.
3. Toàn văn email gửi tòa soạn (đến, tiêu đề, nội dung).
4. Toàn văn bài viết.
5. Mục "Điểm em chưa kiểm chứng nên chưa đưa vào bài".
6. Kết quả người đọc thử (điểm, những gì đã sửa).
Không nhắc Telegram. Không hỏi lại chủ giữa chừng. Nếu không đủ nguồn kiểm chứng cho chủ đề, đổi sang chủ đề kế tiếp trong CHU-DE.csv và nói rõ lý do ở mục 1.
