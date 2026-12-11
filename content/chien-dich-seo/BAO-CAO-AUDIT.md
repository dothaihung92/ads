# BÁO CÁO KIỂM TOÁN SEO: dailythuehungphuc.com (Giai đoạn 0, 11/12/2026)

Phạm vi: dữ liệu công khai của site (sitemap, từng trang trong sitemap, liên kết nội bộ, mã nguồn, schema), kết quả tìm kiếm tham khảo. Hồ sơ Google Maps bỏ qua theo yêu cầu chủ sở hữu.

## Giới hạn của lần kiểm toán này (cần chủ bổ sung)
| Thiếu | Hậu quả | Cần |
|---|---|---|
| Dữ liệu Search Console | Không biết 521 URL chưa lập chỉ mục là gì, không biết từ khóa và vị trí hiện tại | Xuất CSV: Trang chưa lập chỉ mục, Truy vấn, Trang (3 tháng) |
| Trang của đối thủ (ketoananpha.vn, accgroup.vn, aztax.com.vn…) bị chặn trên máy này | Chưa đo độ dài, bảng giá, schema, backlink của top 3 | Dùng agent trình duyệt của chủ (như Lệnh 105) |
| Công cụ tìm kiếm trên máy này chỉ cho kết quả kiểu Hoa Kỳ | Không phải bảng xếp hạng thực tại Việt Nam | Search Console là nguồn đúng |
| Chưa đo tốc độ (PageSpeed bị chặn) | Chưa biết Core Web Vitals | Chủ chạy pagespeed.web.dev cho 5 trang chính |

## A. Kết quả kỹ thuật
Đã kiểm tra 64 URL trong sitemap (57 bài, 6 trang, trang chủ).
| # | Phát hiện | Mức | Ghi chú |
|---|---|---|---|
| A1 | 64/64 URL trả 200, không noindex, canonical khớp, không chuyển hướng lạ | Tốt | Các URL trong sitemap đều sạch |
| A2 | `/sitemap.xml` và `/wp-sitemap.xml` trả về HTML trang chủ với mã 200 (không phải sitemap) | Cao | Chỉ `/sitemap_index.xml` đúng. Nếu từng nộp `sitemap.xml` trong Search Console sẽ báo lỗi. Nên chuyển hướng 301 về `sitemap_index.xml` |
| A3 | `robots.txt` không có dòng `Sitemap:` và chỉ chặn `/wp-admin/` | Trung bình | Thêm dòng Sitemap, cân nhắc chặn `/feed/`, `/comments/feed/`, `xmlrpc.php` |
| A4 | Sitemap chứa `/blocks/sidebar/` (khối dùng lại) và `locations.kml`; `/chuyen-huong/` (5 từ) trong sitemap trang | Trung bình | Trang vô giá trị không nên lập chỉ mục; tắt trong Rank Math (Sitemap) và noindex |
| A5 | Có 3 khối schema bài viết cho mỗi bài: Article, BlogPosting, NewsArticle (trùng) | Trung bình | Chỉ giữ một loại |
| A6 | Mọi bài (57) kèm `AggregateRating` 5.0 với 5 đánh giá, gắn vào "CreativeWorkSeries" là cả website, không phải nội dung bài | Cao (rủi ro) | Google không cho dùng đánh giá tự gắn không phản ánh nội dung bài; có nguy cơ bị phạt dữ liệu có cấu trúc. Đề xuất gỡ khỏi bài viết (chủ quyết định) |
| A7 | 41/64 trang có 3 thẻ H1; trang chủ 7 H1 (tên công ty ở chân trang và các tiêu đề khối đều là H1) | Trung bình | Mỗi trang chỉ nên có 1 H1; đổi H1 ở chân trang và các khối trang chủ thành H2 hoặc div |
| A8 | 39/64 trang có title > 60 ký tự. Bài mới dùng mẫu "tiêu đề + tên site dài" tới 120 ký tự (vd. bài cho thuê BĐS 120 ký tự) | Cao | Bị cắt trên Google; đặt title Rank Math riêng ≤ 60 ký tự và rút gọn tên site trong mẫu title |
| A9 | Mô tả meta: 2 trang thiếu, 5 trang > 160 ký tự, có cặp trùng | Thấp | Sửa theo bảng kiểm kê |
| A10 | 233/1006 ảnh (23%) không có alt | Trung bình | Bổ sung alt có nghĩa |
| A11 | `/thanh-lap-cty-tnhh/` và `/thanh-lap-cty-co-phan/` chuyển hướng 2 bước tới URL đích | Thấp | Chuyển hướng thẳng 1 bước |
| A12 | `/tag/ke-toan/` chuyển về trang chủ (giống lỗi mềm); `/category/khong-phan-loai/` và các trang `/page/2/` cho phép lập chỉ mục | Trung bình | Noindex chuyên mục "Không phân loại" và trang phân trang; kiểm tra `/page/2/` có trùng trang chủ không |
| A13 | `?s=` và `?replytocom=` đã noindex đúng; `http→https` đúng | Tốt | |
| A14 | RSS `/feed/` của từng bài đều truy cập được | Thấp | Thường là nhóm "đã thu thập chưa lập chỉ mục" trong Search Console |

**Về 521 URL chưa lập chỉ mục:** không nằm trong sitemap (sitemap chỉ có 64 URL). Dựa trên dữ liệu thu thập, các nguồn có khả năng nhất là: feed của từng bài, trang chuyên mục và phân trang, URL cũ chuyển hướng nhiều bước, `xmlrpc.php`, URL cũ đã xóa. Đây là suy đoán, chỉ xác nhận được khi có báo cáo Search Console.
(Lưu ý: nút chia sẻ mạng xã hội tạo các liên kết lỗi dạng `dailythuehungphuc.com//www.facebook.com/...` nếu đọc sai; đã kiểm tra, đó là liên kết giao thức tương đối đúng, không phải URL của site.)

## B. Nội dung (xem KIEM-KE-64-TRANG.csv)
- 57 bài, trung bình 1.691 từ (độ dài tốt). 
- Nhiều bài chưa cập nhật từ 2020 đến 2021 (khoảng 30 bài), nằm trong lĩnh vực YMYL (thuế). Ví dụ `chi-phi-bi-loai` (9.371 từ, 2020), `muc-phat-cham-nop-to-khai-thue` (2020), `so-dien-thoai-chi-cuc-thue`. Cần rà soát pháp lý theo quy định hiện hành trước khi đẩy mạnh.
- **Nhóm bài trùng chủ đề (tự cạnh tranh):**
  1. FDI: `dich-vu-ke-toan-fdi`, `dich-vu-ke-toan-cho-cong-ty-co-von-nuoc-ngoai`, `ke-toan-fdi-khac-gi-...` (3 bài gần nghĩa).
  2. Đổi địa chỉ: `thay-doi-dia-chi-cong-ty`, `...-cung-quan`, `...-khac-quan`.
  3. Mức phạt: `muc-phat-cham-nop-to-khai-thue`, `muc-phat-cham-nop-tien-thue`, `muc-xu-phat-ke-khai-thue-sai`, `hach-toan-tien-phat-cham-nop-thue`.
  4. Hóa đơn điều chỉnh: `hoa-don-dieu-chinh-gtgt`, `mau-bien-ban-dieu-chinh-hoa-don`, `bien-ban-thu-hoi-hoa-don`, `ke-khai-dieu-chinh-gtgt`.
  5. Thành lập công ty: `thanh-lap-cty`, `thanh-lap-cong-ty-tnhh`, `thanh-lap-cong-ty-co-phan`, `cac-dich-vu-thanh-lap-cong-ty`.
  6. Vốn điều lệ, miễn thuế TNDN, BHXH (nhiều bài gần nhau).
- Trang mỏng: `/chuyen-huong/` (5 từ), `/tin-tuc/` (219 từ).
- Bài mới của chiến dịch (cho thuê BĐS, giảm 30%, hộ kinh doanh 2027, FDI) đều hợp lý; riêng nhóm FDI cần gộp hoặc phân ý định rõ.

## C. Đối thủ (từ kết quả tìm kiếm tham khảo, chưa phải thứ hạng thực)
- Thường xuất hiện: accgroup.vn, aztax.com.vn, ttax, Song Kim, Savitax, Trương Gia, cùng các danh bạ (yellowpages.vn, trangvangvietnam.com).
- Chiến thuật quan sát được: trang dịch vụ theo địa phương ("dịch vụ kế toán quận 1" của AZTAX), bài "Top 20 công ty dịch vụ kế toán" trên chính tên miền, trang dịch vụ có bảng giá theo số hóa đơn, nhân viên đến lấy chứng từ.
- Giá tự công bố: AZTAX từ 400.000đ; Song Kim từ 500.000đ/tháng; ACC khoảng 2,1 triệu/quý (dưới 10 hóa đơn). Hưng Phúc 900.000đ/quý ở mức cạnh tranh, minh bạch bảng giá là điểm mạnh nếu trình bày tốt.
- Cần đo thêm bằng agent trình duyệt: độ dài trang, số backlink ước tính, schema, đánh giá.
- Điều chỉnh khuyến nghị: trang theo địa phương của đối thủ có tác dụng; có thể làm tối đa 2 trang địa phương mạnh nơi Hưng Phúc có mặt thật (Gò Vấp trụ sở, Bình Thạnh chi nhánh) với nội dung riêng thật, không nhân bản.

## D. Danh sách việc ưu tiên
| Ưu tiên | Việc | Tác động | Công sức | Cần duyệt |
|---|---|---|---|---|
| P0 | Sửa sitemap: chuyển hướng `/sitemap.xml`; thêm dòng Sitemap trong robots; bỏ blocks/local/chuyen-huong khỏi sitemap | Cao | Thấp | Có |
| P0 | Gỡ AggregateRating tự gắn; giữ 1 loại schema Article | Cao (rủi ro) | Thấp | Có |
| P0 | Sửa H1 chân trang và trang chủ | Trung bình | Thấp | Có |
| P0 | Chuẩn hóa title ≤ 60 ký tự (rút gọn tên site trong mẫu; sửa 39 trang) | Cao | Trung bình | Có |
| P0 | Lấy báo cáo Search Console để xác định 521 URL | Cao | Thấp (chủ xuất) | Không |
| P1 | Nâng cấp 6 trang dịch vụ chính (xem TRANG-DICH-VU-CAN-NANG-CAP.md) | Rất cao | Cao | Có |
| P1 | Gộp hoặc chuyển hướng 301 các nhóm bài trùng (mục B) | Cao | Trung bình | Có (từng nhóm) |
| P1 | Rà soát pháp lý và cập nhật bài cũ có nhiều truy cập | Cao | Cao | Có |
| P2 | Bổ sung alt cho 233 ảnh; sửa mô tả meta | Trung bình | Thấp | Có |
| P2 | Chuyển hướng 1 bước cho URL cũ; noindex chuyên mục "Không phân loại", phân trang | Thấp | Thấp | Có |
| P2 | Sơ đồ cụm chủ đề và liên kết nội bộ | Cao | Trung bình | Không |

## E. Việc agent làm tiếp (chờ duyệt)
1. Soạn danh sách thay đổi cụ thể cho P0 (mã/cài đặt Rank Math, nội dung robots.txt, quy tắc chuyển hướng) để chủ áp dụng hoặc cấp quyền.
2. Lập đề xuất title và meta mới cho 39 trang (bảng CSV) để chủ duyệt hàng loạt.
3. Soạn bản nâng cấp trang `/dich-vu-ke-toan/` làm trang mẫu.
4. Sau khi có Search Console: xác nhận nguồn 521 URL, chọn từ khóa mục tiêu theo dữ liệu thật.
