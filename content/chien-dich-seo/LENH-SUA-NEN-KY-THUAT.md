# Lệnh sửa nền kỹ thuật cho dailythuehungphuc.com (mục 1 của kế hoạch tăng sức mạnh web)

Chủ đã DUYỆT mục này ngày 12/12/2026, với một ngoại lệ do chủ chốt: **GIỮ NGUYÊN phần đánh giá sao (AggregateRating) và toàn bộ dữ liệu schema, KHÔNG đổi, KHÔNG gỡ, KHÔNG sửa schema Article/BlogPosting/NewsArticle.**
Lưu ý an toàn của hệ thống: lời duyệt chỉ có hiệu lực khi chủ gõ "duyệt" trong chính phiên chạy lệnh này. Agent đọc lệnh này, tóm tắt kế hoạch và hỏi chủ gõ "duyệt" trong phiên trước khi sửa web thật.

Chia 2 phần: PHẦN A chạy trong phiên đám mây (qua WordPress REST, biến WP_APP_USER và WP_APP_PASS, đã có). PHẦN B cần giao diện quản trị WordPress nên giao cho agent trình duyệt trên máy chủ (đã đăng nhập wp-admin; agent không tự đăng nhập, không hỏi hay lưu mật khẩu).

---

## NGUYÊN TẮC CHUNG (áp dụng cả hai phần)
1. Sao lưu trước khi sửa: với mỗi thứ sắp đổi, ghi giá trị CŨ vào content/chien-dich-seo/ky-thuat/ (CSV hoặc JSON, ví dụ truoc-khi-sua-title.csv, truoc-khi-sua-alt.csv, truoc-khi-sua-robots.txt) và commit trước khi đổi. Có file khôi phục (ky-thuat/KHOI-PHUC.md) ghi cách trả lại từng thứ.
2. Làm theo lô nhỏ (tối đa 10 mục mỗi lô), sau mỗi lô kiểm tra trang thật (HTTP 200, title/alt/H1 đúng) rồi mới làm lô sau. Gặp lỗi hoặc kết quả lạ thì DỪNG và báo chủ, không thử lại liên tục.
3. KHÔNG đổi đường dẫn (slug/URL) của bất kỳ trang nào, KHÔNG xóa nội dung, KHÔNG sửa nội dung bài ngoài các việc nêu dưới đây, KHÔNG đổi quyền người dùng, plugin, giao diện hay thanh toán.
4. KHÔNG đụng vào: schema, AggregateRating, thẻ Article/BlogPosting/NewsArticle, mô tả meta (description), tiêu đề bài (title của WordPress, tức H1 của bài). Chỉ đổi "tiêu đề SEO" (rank_math_title).
5. Không ghi mật khẩu/token vào kho. Chỉ commit tệp trong content/ và tools/.
6. Sau khi xong, xóa bộ nhớ đệm (WP Rocket: Purge Cache) nếu có quyền, rồi kiểm tra lại từ bên ngoài (curl) như người lạ chưa đăng nhập.
7. Báo cáo cuối: bảng "việc, trước, sau, kết quả kiểm tra", việc nào chưa làm được và vì sao.

---

## PHẦN A: LÀM QUA REST TRONG PHIÊN ĐÁM MÂY

### A1. Tiêu đề SEO ≤ 60 ký tự (39 trang quá dài)
- Nguồn: content/chien-dich-seo/audit/TITLE-META-MOI-43-TRANG.csv (cột url, title_hien_tai, dai_hien_tai, title_moi, dai_title_moi). Chỉ áp dụng cho dòng có dai_hien_tai > 60 (và title_moi ≤ 60). Chỉ đổi tiêu đề SEO, KHÔNG đổi mô tả.
- Mỗi URL: tìm bài/trang qua REST theo slug (wp/v2/posts?slug=..., wp/v2/pages?slug=...), đọc tiêu đề SEO hiện tại, ghi vào tệp sao lưu, rồi POST rankmath/v1/updateMeta với meta chỉ gồm rank_math_title (như tools/dang-web/dang_wordpress.py). Bỏ qua trang chủ (làm ở Phần B) và các bài mới của chiến dịch đã đúng.
- Kiểm tra: tải trang công khai, đọc thẻ <title> trong HTML, phải đúng title_moi và ≤ 60 ký tự. Tiêu đề phải chứa từ khóa chính của trang (cột tu_khoa_chinh_de_xuat), không nhồi từ khóa, đọc tự nhiên.

### A2. Mô tả hình (alt) cho ảnh thiếu alt (khoảng 233 ảnh)
- Liệt kê ảnh thiếu alt: GET wp/v2/media?per_page=100&page=N (alt_text rỗng) hoặc theo bảng content/chien-dich-seo/audit/KIEM-KE-64-TRANG.csv (cột img_noalt) để biết trang nào.
- Với mỗi ảnh: viết alt tiếng Việt MÔ TẢ ĐÚNG NỘI DUNG ẢNH, ngắn (tối đa khoảng 125 ký tự), có ngữ cảnh bài nếu hợp, KHÔNG nhồi từ khóa, KHÔNG viết "hình ảnh của". Dựa vào tên tệp và tiêu đề bài chứa ảnh; nếu tên tệp vô nghĩa (IMG_..., số), mở ảnh (tải từ dailythuehungphuc.com/wp-content/uploads/...) và xem để mô tả đúng. Logo thì ghi "Logo Đại Lý Thuế Hưng Phúc". Ảnh chỉ để trang trí thuần túy (đường kẻ, nền) thì để alt rỗng và ghi vào báo cáo.
- Ghi alt cũ (rỗng) và alt mới vào truoc-khi-sua-alt.csv rồi PATCH wp/v2/media/{id} với alt_text. Làm lô 10 ảnh một lần. Không sửa ảnh đã có alt.
- Kiểm tra: tải 3 trang mẫu mỗi lô, thẻ <img> phải có alt mới.

---

## PHẦN B: GIAO CHO AGENT TRÌNH DUYỆT (wp-admin, đã đăng nhập sẵn)

### B1. Sơ đồ trang web
1. Chuyển hướng 301 cho `/sitemap.xml` về `/sitemap_index.xml`: Rank Math, Chuyển hướng, Thêm mới (nguồn: sitemap.xml, kiểu so khớp: chính xác, đích: https://dailythuehungphuc.com/sitemap_index.xml, loại: 301). Làm tương tự cho `/wp-sitemap.xml` nếu đang trả về trang chủ. Kiểm tra bằng curl -sI: phải 301 rồi 200 và là tệp XML.
2. robots.txt: Rank Math, Cài đặt chung, Chỉnh sửa robots.txt. Lưu bản cũ vào ky-thuat/truoc-khi-sua-robots.txt. CHỈ THÊM một dòng `Sitemap: https://dailythuehungphuc.com/sitemap_index.xml` ở cuối, không xóa hay đổi các dòng hiện có. Kiểm tra bằng curl https://dailythuehungphuc.com/robots.txt.
3. Bỏ khỏi sơ đồ và noindex các trang vô giá trị: loại nội dung "blocks" (khối dùng lại của giao diện, như /blocks/sidebar/) trong Rank Math, Tiêu đề và Meta, đặt không lập chỉ mục và tắt trong sơ đồ trang; trang `/chuyen-huong/` đặt noindex; tắt KML địa phương (locations.kml) trong Rank Math, Sơ đồ trang (nếu không có tùy chọn thì ghi lại, không làm cách khác). Không xóa các trang này. Kiểm tra sitemap_index và các sitemap con không còn các URL đó.

### B2. Thẻ H1 thừa (41/64 trang có 3 thẻ H1, trang chủ 7)
- Mỗi trang chỉ nên có đúng 1 H1 (tiêu đề chính của trang). Tên công ty ở chân trang và tiêu đề các khối trang chủ đang là H1: đổi thành H2 hoặc thẻ không phải tiêu đề, giữ nguyên hình thức hiển thị (cùng cỡ chữ, màu).
- Nơi sửa: Flatsome (giao diện) UX Builder: khối chân trang (Blocks) và các khối trang chủ; hoặc Giao diện, Tùy biến nếu thẻ H1 do phần chân trang sinh ra. Mỗi lần sửa: sao lưu nội dung khối cũ vào ky-thuat/, sửa, bấm lưu/cập nhật, kiểm tra hiển thị không đổi.
- Kiểm tra bằng curl: đếm `<h1` trên trang chủ và 5 trang mẫu (dịch vụ kế toán, bảng giá, hoàn thuế, một bài blog, một bài chiến dịch), mỗi trang đúng 1 thẻ H1, và chụp ảnh màn hình trước/sau để chắc giao diện không vỡ. Trang nào chưa còn đúng 1 H1 sau khi sửa thì ghi vào báo cáo cùng vị trí thẻ H1 còn thừa.

### B3. Tiêu đề SEO trang chủ
- Rank Math, Tiêu đề và Meta, Trang chủ: tiêu đề SEO lấy từ TITLE-META-MOI-43-TRANG.csv dòng đầu (https://dailythuehungphuc.com/), ≤ 60 ký tự. Không đổi mô tả. Sao lưu bản cũ.

---

## KẾT THÚC
- Commit sao lưu, nhật ký và báo cáo vào content/chien-dich-seo/ky-thuat/ (BAO-CAO-SUA-NEN.md): bảng việc, trước, sau, kết quả kiểm tra, việc chưa làm, cách khôi phục.
- Cập nhật content/chien-dich-seo/NHAT-KY.md một dòng tóm tắt.
- Không bao giờ in hay lưu token, mật khẩu.
- Gợi ý bước tiếp theo cho chủ (không tự làm): noindex chuyên mục "Không phân loại" và các trang phân trang, chuyển hướng 1 bước cho URL cũ, sửa mô tả meta, gộp bài trùng chủ đề.
