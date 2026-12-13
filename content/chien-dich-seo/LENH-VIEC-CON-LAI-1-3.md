# Lệnh làm 3 việc còn lại, theo thứ tự 1, 2, 3 (dailythuehungphuc.com)

Dán PHẦN 1 và PHẦN 2 cho agent trình duyệt trên máy của chủ (trình duyệt đã đăng nhập sẵn Google Search Console và trang quản trị hosting; agent không tự đăng nhập, không hỏi, không nhập, không lưu mật khẩu hay mã xác minh; gặp CAPTCHA, xác minh hai bước hoặc cảnh báo bảo mật thì DỪNG và báo chủ). PHẦN 3 dán cho một phiên Claude có kho dothaihung92/ads (phiên đám mây), sau khi 4 tệp ở Phần 1 đã nằm trong kho.
Quy tắc an toàn: chỉ làm đúng các việc dưới đây; không đổi cài đặt, quyền, người dùng hay thuộc tính trong Search Console; không bấm "Yêu cầu lập chỉ mục", "Xác thực bản sửa" hay bất kỳ nút nào làm thay đổi dữ liệu; không in hay lưu mật khẩu, token vào kho.

---

## PHẦN 1. XUẤT 4 TỆP TỪ GOOGLE SEARCH CONSOLE (chỉ đọc và tải xuống)
Mở https://search.google.com/search-console, chọn đúng thuộc tính dailythuehungphuc.com (nếu có cả bản "Tên miền" và bản "Tiền tố URL https://dailythuehungphuc.com/" thì dùng bản Tên miền; nếu không có thì dùng bản có sẵn). Tải 4 tệp, đặt tên và lưu vào thư mục content/chien-dich-seo/search-console/ của kho (nếu máy chưa có kho thì lưu vào một thư mục tên search-console trên máy và báo chủ đưa 4 tệp vào chat Claude):
1. **trang-chua-lap-chi-muc.csv**: Lập chỉ mục trang (Pages) > Trang chưa được lập chỉ mục (Why pages aren't indexed). Với MỖI lý do trong bảng (chuyển hướng, đã thu thập chưa lập chỉ mục, đã phát hiện chưa lập chỉ mục, trùng canonical, 404, bị noindex, bị chặn robots, lỗi máy chủ...): mở lý do đó, bấm Xuất (Export) > Tải CSV hoặc Google Trang tính, rồi gộp tất cả vào một tệp (thêm cột "ly_do"). Nếu chỉ xuất được tổng thể, tải tệp tổng thể "Tệp tải xuống" của báo cáo Lập chỉ mục trang (gồm các sheet Biểu đồ, Bảng, Chi tiết) và đặt tên trang-chua-lap-chi-muc-tong-the.xlsx hoặc .csv.
2. **truy-van-3-thang.csv**: Hiệu suất (Performance) > Kết quả tìm kiếm trên Google, bộ lọc ngày "3 tháng qua", bật cả 4 chỉ số (Tổng số lượt nhấp, Tổng số lượt hiển thị, CTR trung bình, Vị trí trung bình), tab "Truy vấn" > Xuất > CSV. Nếu thấy có hơn 1.000 dòng thì xuất bản đầy đủ (Google Trang tính hoặc CSV); ghi lại số dòng.
3. **trang-3-thang.csv**: cùng báo cáo, 3 tháng, tab "Trang" > Xuất > CSV.
4. **lien-ket.csv**: Liên kết (Links): tải 3 bảng "Các trang web liên kết hàng đầu" (Top linking sites), "Các trang được liên kết nhiều nhất từ bên ngoài" (Top linked pages - externally) và "Các trang được liên kết nhiều nhất từ nội bộ" (internal); xuất từng bảng (Xuất > CSV) rồi gộp thành lien-ket.csv (thêm cột "bang") hoặc lưu 3 tệp lien-ket-1.csv, lien-ket-2.csv, lien-ket-3.csv.
Ghi thêm vào tệp content/chien-dich-seo/search-console/GHI-CHU-XUAT.md: ngày xuất, thuộc tính đã chọn, khoảng thời gian, số dòng từng tệp, báo cáo nào không có dữ liệu hoặc không xuất được và lý do. Nếu máy có git và đã đăng nhập: commit "Dữ liệu Search Console 13/12/2026" và đẩy lên nhánh claude/confident-bohr-n47itj (không tạo pull request); nếu không thì báo chủ đưa tệp vào chat Claude.
Việc kiểm tra: mở lại từng tệp xem có dữ liệu thật (không rỗng, không chỉ tiêu đề). KHÔNG sửa số liệu trong tệp.

---

## PHẦN 2. THÊM DÒNG SITEMAP VÀO robots.txt TRÊN HOSTING
Bối cảnh: Rank Math không cho sửa robots.txt vì có tệp vật lý `robots.txt` ở thư mục gốc hosting (public_html hoặc thư mục gốc của dailythuehungphuc.com). Nội dung hiện tại (đã sao lưu ở content/chien-dich-seo/ky-thuat/truoc-khi-sua-robots.txt trong báo cáo cũ, và có thể xem lại ở https://dailythuehungphuc.com/robots.txt):
```
User-agent: *
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php
```
Việc cần làm: mở trang quản trị hosting đã đăng nhập (cPanel, DirectAdmin, aaPanel... File Manager), mở tệp robots.txt ở thư mục gốc:
1. Trước khi sửa: tải bản sao lưu về hoặc sao chép tệp thành robots.txt.bak-13122026 trong cùng thư mục (không xóa tệp gốc).
2. CHỈ THÊM một dòng ở cuối tệp (xuống dòng mới), giữ nguyên mọi dòng cũ:
   `Sitemap: https://dailythuehungphuc.com/sitemap_index.xml`
3. Lưu. Kiểm tra bằng cách mở https://dailythuehungphuc.com/robots.txt (thêm ?kt=1 để tránh bộ nhớ đệm): phải thấy 3 dòng cũ cộng dòng Sitemap, không có ký tự lạ, tệp vẫn là văn bản thuần (UTF-8, không BOM).
4. Nếu có bộ nhớ đệm hoặc CDN (WP Rocket, Cloudflare): xóa bộ nhớ đệm rồi kiểm tra lại.
Nếu agent KHÔNG có quyền vào hosting, hoặc tệp bị khóa/chỉ đọc, hoặc không thấy robots.txt vật lý: DỪNG, không dùng cách khác (không tạo robots.txt qua plugin ghi đè), và báo chủ đúng một câu để chủ nhờ người quản hosting: "Thêm vào cuối robots.txt dòng: Sitemap: https://dailythuehungphuc.com/sitemap_index.xml".
Báo cáo: dòng trước và sau, kết quả kiểm tra, vị trí tệp sao lưu. Ghi vào content/chien-dich-seo/ky-thuat/BAO-CAO-ROBOTS.md và NHAT-KY.md nếu có kho.

---

## PHẦN 3. PHÂN TÍCH DỮ LIỆU VÀ GỘP BÀI TRÙNG (dán cho phiên Claude có kho, SAU khi có 4 tệp)
Dán nguyên văn đoạn sau vào phiên Claude có kho dothaihung92/ads (nhánh claude/confident-bohr-n47itj):

> Làm theo content/chien-dich-seo/LENH-3-MUC-SEO-TIEP-THEO.md, MỤC 1 giai đoạn đọc rồi MỤC 3 giai đoạn đọc, dùng 4 tệp trong content/chien-dich-seo/search-console/ (đọc GHI-CHU-XUAT.md trước). Tuân thủ BAI-HOC-TU-CHU.md và mục 0H. Giai đoạn đọc chỉ phân tích, không sửa gì trên web. Viết BAO-CAO-SEARCH-CONSOLE.md và GOP-BAI-TRUNG-VA-BAI-CU.md, báo cáo ngắn trong khung chat, kết thúc bằng danh sách việc chờ duyệt (10 việc ưu tiên từ dữ liệu, phương án từng nhóm bài trùng) và hỏi chủ duyệt việc nào.

Phần 3 chạy ở GIAI ĐOẠN ĐỌC. Mọi bước LÀM (noindex, sửa tiêu đề, gộp bài, chuyển hướng 301, cập nhật bài cũ) chỉ chạy khi chủ gõ "duyệt" từng việc, từng nhóm, trong chính phiên làm việc, theo LENH-3-MUC-SEO-TIEP-THEO.md.

---

## KẾT THÚC (cho mọi phần)
Báo cáo ngắn cho chủ: đã làm, kết quả kiểm tra, việc chưa làm được và vì sao, việc tiếp theo chờ chủ. Không in hay lưu mật khẩu, token.
