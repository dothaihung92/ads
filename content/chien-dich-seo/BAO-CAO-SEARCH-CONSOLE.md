# Báo cáo phân tích Google Search Console (giai đoạn đọc), 13/12/2026

Dữ liệu: thuộc tính https://dailythuehungphuc.com/ (tiền tố URL), 3 tháng 12/09 đến 11/12/2026: **36 lượt nhấp, 4.443 lượt hiển thị, CTR 0,8%, vị trí trung bình 21,7**. 4 tệp trong content/chien-dich-seo/search-console/. Giai đoạn đọc: chưa sửa gì trên web.

## 1. 521 trang chưa lập chỉ mục: gần như TOÀN BỘ là rác do lỗ hổng chuyển hướng, không phải nội dung thật
| Lý do | Số URL | Là gì |
|---|---|---|
| Bị loại trừ bởi noindex | 508 | **507 là `/chuyen-huong/?url=<trang web lạ>`**, 1 là kết quả tìm kiếm nội bộ (?s=) |
| Đã thu thập, chưa lập chỉ mục | 15 | 4 là tệp /feed/ (bình thường), **11 là bài thật** (bảng dưới) |
| Trang có lệnh chuyển hướng | 1 | /huong-dan-thanh-lap-ho-kinh-doanh-cho-nguoi-moi-bat-dau/ (đã chuyển hướng, bình thường) |

### 1a. LỖ HỔNG CẦN ĐÓNG NGAY: /chuyen-huong/ là "chuyển hướng mở" (open redirect)
- Trang /chuyen-huong/ (trang ID 1859, dùng mẫu giao diện `page–redirect-link.php`, nội dung trống) chuyển trình duyệt đến BẤT KỲ địa chỉ nào truyền vào qua `?url=` (thẻ meta refresh sau 10 giây và mã JavaScript). Đã thử: `/chuyen-huong/?url=https://example.com/` trả 200 và có `<meta refresh content="10;url=https://example.com/">`.
- Kẻ xấu lợi dụng từ 24/07/2026 đến 06/12/2026 với **213 tên miền** khác nhau (nhiều tên miền .ru và .click như dezujai9.click, yakkabog-chaihona.ru, spec-znak.ru...), tạo 507 URL được Google thu thập. Rủi ro: dùng web của anh để rửa liên kết spam, có thể bị Google đánh dấu vi phạm chính sách, hại uy tín tên miền.
- Không có trang nào trên web đang trỏ tới /chuyen-huong/ (đã quét 65 trang), nên đóng lại không làm hỏng chức năng nào của web.
- Đã noindex nhờ thẻ robots (nên không vào chỉ mục), nhưng lỗ hổng vẫn mở.
- ĐỀ XUẤT (cần chủ duyệt): đổi mẫu của trang 1859 về mẫu mặc định (trang trống, không còn chuyển hướng), giữ noindex; sao lưu mẫu cũ. Phương án mạnh hơn: đặt trang về nháp (trả 404). Có thể bổ sung chặn tham số ?url= trong robots.txt.

### 1b. 11 bài thật "đã thu thập, chưa lập chỉ mục"
| Bài | Nhóm | Nhận xét và đề xuất |
|---|---|---|
| cap-nhat-muc-dong-bhxh-thang-7-2026 | BHXH | Nội dung đã cũ (mức từ 7/2026), nay có bài mức đóng BHXH 2027. Cân nhắc cập nhật hoặc gộp về bài chính |
| hkd-khong-dong-bhxh-co-bi-phat-khong, ke-khai-bhxh-qua-mang, chuyen-bhxh-sang-quan-khac, thu-tuc-bao-giam-va-chot-so-bhxh | BHXH (4 bài gần nghĩa) | Google coi trùng hoặc ít giá trị; gộp theo cụm BHXH, liên kết về một bài chính |
| huong-dan-thanh-lap-ho-kinh-doanh, dang-ky-ho-kinh-doanh, thue-ho-kinh-doanh-2026-cam-nang-nguoi-moi, thong-bao-mau-dau-online | Hộ kinh doanh (ưu tiên thấp) | Gần nghĩa nhau, chưa lập chỉ mục; xét gộp, không đầu tư thêm |
| chi-phi-bi-khong-che, ke-khai-dieu-chinh-gtgt | Thuế TNDN, hóa đơn | Chi phí bị khống chế nên gộp với "chi phí được trừ"; kê khai điều chỉnh GTGT thuộc cụm hóa đơn điều chỉnh |
Các URL /feed/ (4 URL): bình thường; có thể tắt feed bài viết trong Rank Math/WordPress nếu muốn gọn.

## 2. Hiệu suất tìm kiếm: khách đến từ bài thông tin, gần như không từ trang dịch vụ
- **Nhóm trang dịch vụ** (kế toán, hoàn thuế, kế toán trưởng, kê khai ban đầu, quyết toán, thành lập, đổi tên, thêm ngành nghề, tạm ngưng...): 654 lượt hiển thị (14%), **0 lượt nhấp**. Vị trí trung bình rất xa: /dich-vu-ke-toan/ vị trí 31 (390 hiển thị), /dich-vu-ke-toan-truong/ 36, /dich-vu-ke-khai-thue-ban-dau/ 49, /dich-vu-hoan-thue-vat/ 62.
- **Bài thông tin kéo khách:** /so-dien-thoai-chi-cuc-thue/ (14 nhấp, 883 hiển thị), /hach-toan-tien-mua-xe/ (8, 825), /bang-ke-khong-co-hoa-don/ (7, 690), /hoa-don-dieu-chinh-gtgt/ (2 nhấp, 647 hiển thị, vị trí 22, CTR 0,31%). 4 bài này chiếm khoảng 3/4 lượt nhấp.
- **Theo ý định của 399 truy vấn (2.336 hiển thị):** mẫu biểu và hóa đơn điều chỉnh 939 (112 truy vấn); thuê dịch vụ 532 (58 truy vấn, 0 nhấp); hạch toán và phạt 317; tra cứu chi cục thuế, tiểu mục 317 (95 truy vấn); tra cứu ngành nghề 119.
- Kết luận: web đang được Google biết đến nhờ nội dung kế toán thuế dạng tra cứu. Khách thuê dịch vụ chưa tìm thấy trang dịch vụ vì vị trí còn rất thấp.

## 3. Cơ hội theo dữ liệu (truy vấn đã có vị trí tốt nhưng CTR thấp)
| Truy vấn | Hiển thị | Vị trí | Nhấp | Việc |
|---|---|---|---|---|
| khấu hao xe ô tô trên 1.6 tỷ (3 biến thể) | 50, 46, 15 | 3,1 đến 5,5 | 1 | Bài hach-toan-tien-mua-xe đã top 3 mà CTR rất thấp: viết lại tiêu đề và mô tả theo mẫu "Khấu hao xe ô tô trên 1,6 tỷ: cách tính và hạch toán", kiểm tra nội dung còn đúng quy định |
| mẫu 01/tndn, mẫu 01/tndn bảng kê... (8 biến thể) | 73 + 30 + 14... | 7,9 đến 9,8 | 0 | Bài bang-ke-khong-co-hoa-don đã sửa tiêu đề 12/12; đo lại sau 2 đến 4 tuần |
| hoá đơn điều chỉnh, cách viết hóa đơn điều chỉnh giảm (hơn 25 biến thể) | 647 trang | 10 đến 40 | 2 | Nhu cầu lớn nhất; cần một bài chính mạnh (xem file gộp bài) |
| chi cục thuế <quận/huyện> (khoảng 40 truy vấn) | 317 | 10 đến 26 | 0 | Bài so-dien-thoai-chi-cuc-thue: cân nhắc thêm theo khu vực, thêm liên kết đến dịch vụ (nội dung cần kiểm chứng vì cơ quan thuế đã tổ chức lại) |
| thành lập công ty giá rẻ tphcm (pos 4,3), kế toán trọn gói (4,7), dịch vụ kế toán uy tín (7) | 3 hiển thị mỗi truy vấn | 4 đến 7 | 0 | Hiển thị còn rất ít; bám theo khi trang dịch vụ mạnh lên |
Truy vấn rác trong tệp (mã tiểu mục "1701", "1001", "4927" có ngoặc kép) là tìm kiếm của người dùng cho tra cứu mã, không phải lỗi.

## 4. Liên kết
- **Liên kết ngoài tới web: 12 tên miền.** Danh bạ: nhungtrangvang.com (52 liên kết), yellowpages.vn (25), trangvangvietnam.com (18), niengiamtrangvang.com (11), trangvangdoanhnghiep.vn, infobel.com, jobsgo.vn; mạng xã hội: facebook.com (2), blogspot.com (1).
- **Đáng ngờ:** globaldane.com (12 liên kết từ 12 trang) và x78bhu.top (12 từ 12 trang); sitelike.org (2). Chưa thấy trực tiếp ảnh hưởng xấu; số lượng thấp. Khuyến nghị: theo dõi, cân nhắc tệp từ chối liên kết (disavow) cho 2 tên miền đầu nếu chủ muốn an toàn (cần chủ quyết).
- **Trang được liên kết ngoài nhiều nhất:** trang chủ 114 liên kết từ 10 tên miền; mỗi trang dịch vụ chỉ 2 liên kết từ 2 tên miền (có vẻ chỉ danh bạ). Đây là điểm yếu của trang dịch vụ: gần như không có liên kết chất lượng.
- **Liên kết nội bộ:** trang chủ và các trang menu 41 đến 45 liên kết; /so-dien-thoai-chi-cuc-thue/ 39, /hach-toan-tien-mua-xe/ 21, /hoa-don-dieu-chinh-gtgt/ 14, /bang-ke-khong-co-hoa-don/ 11; /dich-vu-ke-toan/ chỉ 25 (thấp hơn các trang menu khác). Chỗ nên tăng: từ các bài kéo khách về trang dịch vụ.

## 5. 10 VIỆC ƯU TIÊN (rút từ dữ liệu)
| # | Việc | Tác động | Công sức | Cần duyệt |
|---|---|---|---|---|
| 1 | **Đóng chuyển hướng mở /chuyen-huong/** (đổi mẫu trang 1859 về mặc định, giữ noindex) | Cao (bảo mật và uy tín) | Rất thấp | CÓ, nên làm trước |
| 2 | Chờ thêm dòng Sitemap vào robots.txt (chủ nhờ người quản hosting); nộp sitemap_index.xml trong Search Console nếu chưa | Trung bình | Thấp | Chủ làm |
| 3 | Thêm liên kết ngữ cảnh và hộp "cần hỗ trợ?" từ 4 bài kéo khách (chi cục thuế, hạch toán xe ô tô, bảng kê 01/TNDN, hóa đơn điều chỉnh) về trang dịch vụ liên quan | Cao (đưa khách thật và sức mạnh liên kết về trang kiếm tiền) | Thấp | CÓ, từng bài |
| 4 | Viết lại tiêu đề và mô tả của bài hach-toan-tien-mua-xe (đã top 3 nhưng CTR 2%) và đo lại | Trung bình | Thấp | CÓ |
| 5 | Một bài chính mạnh về hóa đơn điều chỉnh (gộp nhóm, xem GOP-BAI-TRUNG-VA-BAI-CU.md) | Cao (647 hiển thị, hơn 25 biến thể truy vấn) | Trung bình | CÓ |
| 6 | Xử lý 11 bài thật chưa lập chỉ mục: gộp nhóm BHXH (5 bài) và hộ kinh doanh (4 bài) | Trung bình | Trung bình | CÓ từng nhóm |
| 7 | Xây liên kết chất lượng về 5 trang dịch vụ (hiện 2 liên kết mỗi trang): danh bạ uy tín, bài chia sẻ chuyên môn, đối tác | Cao dài hạn | Trung bình | Chủ cung cấp thông tin thật |
| 8 | Theo dõi hoặc từ chối liên kết 2 tên miền đáng ngờ (globaldane.com, x78bhu.top) | Thấp đến trung bình | Thấp | CÓ |
| 9 | Đo lại sau 2 đến 4 tuần: 36 tiêu đề SEO đã sửa ngày 12/12, tiêu đề trang chủ, các trang đã thêm nút gọi và liên kết chéo | Đo lường | Thấp | Không |
| 10 | Xuất lại 4 tệp Search Console mỗi tháng để so sánh | Đo lường | Thấp | Chủ/agent trình duyệt |

## 6. Điều chưa biết (không đoán)
- Search Console chỉ cho 3 tháng và 401 truy vấn; không biết thứ hạng thật của từ khóa dịch vụ chính ngoài các truy vấn có hiển thị.
- Chưa đo tốc độ trang (PageSpeed bị chặn trên máy phân tích).
- Chưa so với đối thủ bằng số liệu thật ngoài kết quả tìm kiếm.
