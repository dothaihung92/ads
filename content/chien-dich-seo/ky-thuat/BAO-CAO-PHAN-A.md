# Báo cáo Phần A (tiêu đề SEO, mô tả ảnh) và B3, sửa nền kỹ thuật dailythuehungphuc.com, 12/12/2026

Ngoại lệ chủ chốt được giữ: KHÔNG đổi AggregateRating và schema. Không đổi mô tả meta, tiêu đề bài, đường dẫn. Mọi giá trị cũ đã sao lưu cùng thư mục.

| Hạng mục | Trước | Sau | Kiểm tra | Sao lưu |
|---|---|---|---|---|
| A1: tiêu đề SEO 36 trang (quá 60 ký tự) | 62 đến 123 ký tự | 40 đến 58 ký tự, chứa từ khóa chính | 36/36 ĐẠT: đọc lại thẻ <title> trên trang công khai | truoc-khi-sua-title.csv (cột title_cu_tren_trang) |
| B3: tiêu đề SEO trang chủ | "Dịch vụ Kế Toán \| Dịch vụ Báo Cáo Thuế \| Dịch vụ Thành Lập Cty" (62) | "Dịch Vụ Kế Toán Trọn Gói TPHCM \| Đại Lý Thuế Hưng Phúc" (54) | ĐẠT | cùng tệp (dòng trang chủ) |
| A2: mô tả ảnh (alt) trong thư viện cho 23 ảnh đang dùng trên trang | rỗng | đã đặt 23/23 | đọc lại qua REST | truoc-khi-sua-alt.csv |
| A2: mô tả ảnh trên 2 widget chân trang (logo Bộ Công Thương, hiện trên toàn site) | không có alt | có alt | trang chủ hiện alt mới | truoc-khi-sua-widget-footer.json |

## Việc chưa làm được
1. Bộ ảnh "20 ảnh từ khách hàng" (quyết định hoàn thuế) trên /dich-vu-hoan-thue-vat/ (bài ID 543): thẻ <img class="img-item lazy"> không nằm trong nội dung bài mà do mã giao diện hoặc plugin sinh ra; alt đã có trong thư viện nhưng thẻ img trên trang chưa dùng. Cần agent trình duyệt tìm nơi sinh (Flatsome UX Builder, mẫu giao diện hoặc plugin thư viện ảnh).
2. 1 ảnh banner "Bạn lo lắng vấn đề kế toán?" (media 1679) nhúng với alt="" cứng trong nội dung nhiều trang (khối "Phần mềm hỗ trợ"): cần sửa trong khối/widget chứa nó.
3. Ảnh biểu tượng của plugin nút gọi Zalo (phone-ring.png) thiếu alt: do plugin sinh ra.
4. robots.txt: bị khóa bởi tệp vật lý (từ báo cáo Phần B), chủ thêm dòng Sitemap qua hosting.
5. Còn khoảng 220 ảnh trong thư viện thiếu alt nhưng không hiện trên trang công khai nào đang được quét: không sửa (không có lợi ích SEO).

## Cách khôi phục
- Tiêu đề: đọc truoc-khi-sua-title.csv, POST rankmath/v1/updateMeta (rank_math_title) với title_cu_tren_trang (lưu ý tiêu đề cũ là tiêu đề hiển thị cuối cùng trên trang, gồm cả phần tên site tự nối).
- Alt: PATCH wp/v2/media/{id} alt_text rỗng theo truoc-khi-sua-alt.csv.
- Widget chân trang: POST wp/v2/widgets/custom_html-2 và custom_html-4 với nội dung trong truoc-khi-sua-widget-footer.json.

## Cập nhật 13/12/2026: sửa địa chỉ trụ sở theo chủ xác nhận
Chủ xác nhận: trụ sở 32/61 Lê Thị Hồng, Phường Gò Vấp, TP.HCM; chi nhánh Bình Thạnh 174/21 Điện Biên Phủ còn nguyên (không đổi); giữ nguyên hai mức giá 10.000.000đ/hồ sơ (hoàn thuế) và 5.000.000đ/tháng (kế toán trưởng).
Đã đổi "32/70 Lê Thị Hồng, Phường 17, Quận Gò Vấp" thành "32/61 Lê Thị Hồng, Phường Gò Vấp, TP.HCM" ở: widget chân trang custom_html-2 (hiện trên toàn site), nội dung các trang bang-gia-dich-vu-ke-toan-tron-goi (ID 2097), dich-vu-hoan-thue-vat (543), dich-vu-ke-toan-truong (530), gioi-thieu (20), chinh-sach-bao-mat. Quét 65 trang công khai: không còn trang nào nhắc 32/70, schema không chứa địa chỉ cũ.
Sao lưu: truoc-khi-sua-widget-footer.json (khóa custom_html-2_dia_chi), truoc-khi-sua-dia-chi-trang.json (nội dung gốc từng trang).
Báo cáo rà soát 5 trang dịch vụ của agent trình duyệt có 1 báo động giả: "danh sách rỗng" thực ra là menu đầu trang và khung đánh giá của giao diện, nội dung quy trình vẫn hiển thị đủ.

## Cập nhật 13/12/2026: 5 việc rà soát trang dịch vụ (chủ duyệt "1, 2, 3, 4, 5")
1. H1 trùng: đổi H1 trong nội dung thành H2 trên /dich-vu-ke-toan/ và /bang-gia-dich-vu-ke-toan-tron-goi/. Kết quả: mỗi trong 5 trang còn đúng 1 H1 (của giao diện); hình thức tiêu đề hero không đổi.
2. Liên kết chéo: thêm khối "Dịch vụ liên quan của Hưng Phúc" ở cuối cả 5 trang, mỗi trang trỏ tới 4 trang còn lại.
3. Nút Gọi/Zalo trên điện thoại: thêm hàng 2 nút ngay đầu nội dung (class hp-cta-nhanh, chỉ hiện dưới 850px, nằm trong dòng, không cố định). Đo ở 390x844: nút nằm ở y=109 đến 431, trước đây 924 đến 1.259 (dưới nếp gấp).
4. Bình luận spam: 171 bình luận chờ duyệt/spam (casino, cá độ, nội dung người lớn, 0 bình luận thật) đã chuyển vào thùng rác (khôi phục được); danh sách trong binh-luan-spam-da-bo-vao-thung-rac.csv.
5. Hai trang "mỏng" (kế toán trưởng, hoàn thuế): kiểm tra lại, hai trang đủ cấu trúc (22 và 12 đề mục, bảng giá, quy trình, FAQ); số liệu "784/883 từ" của báo cáo trước do lỗi đọc. Không viết lại; xét lại khi có dữ liệu Search Console.
Sao lưu: truoc-khi-sua-5-trang-dich-vu.json (nội dung gốc 5 trang). Khôi phục: POST wp/v2/posts/{id} với content_raw_cu.

## Cập nhật 13/12/2026: chủ duyệt việc 1, 3, 4 từ BAO-CAO-SEARCH-CONSOLE.md
1. **Đóng chuyển hướng mở /chuyen-huong/** (trang ID 1859): mẫu giao diện đổi từ `page–redirect-link.php` về mặc định. Kiểm tra: `/chuyen-huong/?url=https://example.com/` không còn meta refresh hay mã chuyển hướng; vẫn noindex. Sao lưu: truoc-khi-sua-chuyen-huong.json (template_cu). Khôi phục: POST wp/v2/pages/1859 với template = "page–redirect-link.php". Không trang nào trên web trỏ tới trang này.
3. **Khối "Cần hỗ trợ?" ở cuối 4 bài kéo khách** (so-dien-thoai-chi-cuc-thue ID 625, hach-toan-tien-mua-xe 1080, bang-ke-khong-co-hoa-don 1068, hoa-don-dieu-chinh-gtgt 939): mỗi bài một câu dẫn riêng, 2 thẻ liên kết đến trang dịch vụ liên quan (kế toán trọn gói, kê khai thuế ban đầu, quyết toán thuế, kế toán trưởng), nút Gọi và Zalo. Chỉ dùng sự thật chủ xác nhận (từ 900.000đ/quý, 1 kế toán + 1 quản lý kiểm tra, tư vấn miễn phí). Đánh dấu bằng chú thích `hp-cta-bai` để dễ gỡ. Sao lưu: truoc-khi-sua-4-bai-keo-khach.json (content_raw_cu).
4. **Tiêu đề và mô tả bài hach-toan-tien-mua-xe:** tiêu đề SEO "Cách Xử Lý - Hạch toán tiền mua xe giá trị trên 1.6 tỷ" đổi thành "Khấu Hao Xe Ô Tô Trên 1.6 Tỷ: Cách Tính Và Hạch Toán" (52 ký tự); mô tả mới 148 ký tự nêu hồ sơ, hạch toán, kê khai GTGT, xử lý phần vượt. Không đổi nội dung pháp lý của bài; các nguồn tìm được đều ghi giới hạn 1,6 tỷ vẫn áp dụng nhưng dẫn văn bản căn cứ khác nhau (chưa đối chiếu văn bản gốc), nên cần kiểm chứng bài khi chủ duyệt viết lại. Bản cũ của tiêu đề/mô tả lưu trong truoc-khi-sua-4-bai-keo-khach.json (title_cu, mo_ta_cu).
Còn lại (chưa làm, ngoài phạm vi duyệt): 4 bài kéo khách có 2 thẻ H1 (có từ trước); việc 5 trở đi của danh sách ưu tiên.
