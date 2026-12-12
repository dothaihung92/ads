# Báo Cáo Sửa Nền Kỹ Thuật (`dailythuehungphuc.com`) — Mục 1

- **Ngày thực hiện**: `12/12/2026` (~23:26 – 00:02 GMT+7 rạng sáng `13/12/2026`)
- **Ngoại lệ bắt buộc được giữ nguyên**: **100% `AggregateRating` (đánh giá sao) và toàn bộ dữ liệu schema (`Article`, `BlogPosting`, `NewsArticle`,...) KHÔNG bị sửa hay gỡ**. Không đổi slug/URL, không xóa nội dung, không đổi mô tả meta, không đổi tiêu đề WordPress của bài viết, không lưu mật khẩu/token.
- **Tệp sao lưu & khôi phục**:
  - `truoc-khi-sua-robots.txt`, `truoc-khi-sua-h1.json`, `truoc-khi-sua-title-trang-chu.json`
  - Hướng dẫn khôi phục chi tiết: [`KHOI-PHUC.md`](./KHOI-PHUC.md)

---

## 1. BẢNG TỔNG HỢP: VIỆC – TRƯỚC – SAU – KẾT QUẢ KIỂM TRA

| Hạng mục | Trước khi sửa | Sau khi sửa | Kết quả kiểm tra |
| :--- | :--- | :--- | :--- |
| **B1.1: Chuyển hướng 301 `/sitemap.xml` & `/wp-sitemap.xml`** | Chưa có rule (`0` kết quả tìm `sitemap` trong Redirections; `/wp-sitemap.xml` báo 404/fallback về trang chủ) | Đã thêm **2 rule `301 Permanent Move`** (khớp chính xác) về `https://dailythuehungphuc.com/sitemap_index.xml` | **ĐẠT** — `sitemap_index.xml` trả `HTTP 200` XML; Rank Math Redirection Debugger xác nhận 2 rule chuyển hướng `301` hoạt động. *(Lưu ý: `curl` nội bộ bị chặn mạng trong sandbox nên kiểm tra trực tiếp qua trình duyệt.)* |
| **B1.2: `robots.txt`** | `User-agent: *` / `Disallow: /wp-admin/` / `Allow: /wp-admin/admin-ajax.php` | **Giữ nguyên (chưa sửa)** | **CHƯA LÀM ĐƯỢC** — Giao diện Rank Math khóa chỉnh sửa với thông báo: `"Contents are locked because a robots.txt file is present in the root folder."` (cần sửa file `robots.txt` vật lý qua hosting/FTP). |
| **B1.3a: Noindex & tắt sitemap cho `blocks`** | `blocks` đang đặt `Index` và bật `Include in Sitemap` (`/blocks-sitemap.xml`) | Đặt **`No Index`** (bỏ `Index`) trong Tiêu đề & Meta và tắt `Include in Sitemap` | **ĐẠT** — `blocks-sitemap.xml` không còn trong `sitemap_index.xml`. |
| **B1.3b: Tắt `locations.kml` (`Local Sitemap`)** | `Include KML File in the Sitemap` đang **BẬT** | Đã **TẮT** (`false`) trong Cài đặt sơ đồ trang | **ĐẠT** — `locations.kml` không còn trong `sitemap_index.xml`. |
| **B1.3c: Đặt `noindex` cho `/chuyen-huong/` (`Post 1859`)** | Đang đặt `Index`, có trong sitemap | Đã đặt **`No Index`** (bỏ `Index`) và cập nhật | **ĐẠT** — `https://dailythuehungphuc.com/chuyen-huong/` trả `HTTP 200`, `<meta name="robots">` có `noindex`, và đã biến mất khỏi `page-sitemap.xml`. |
| **B2: Thẻ `<h1>` thừa ở Chân trang (`Footer 1` > `custom_html-6`)** | `<h1>CÔNG TY TNHH TƯ VẤN VÀ DỊCH VỤ KẾ TOÁN HƯNG PHÚC</h1>` (khiến mọi trang có thêm 1 H1) | Đổi thành `<h2 style="font-size: 1.7em;">...</h2>` và Publish | **ĐẠT** — Chân trang hiển thị y hệt bản gốc (ảnh sau: `final_step_83.png`), không còn `<h1>` ở chân trang trên toàn bộ website. |
| **B2: Thẻ `<h1>` thừa trên Trang chủ (`Post 13`)** | **`7` thẻ `<h1>`** (`6` trong khối Classic + `1` ở chân trang) | Giữ **`1` `<h1>`** chính (`DỊCH VỤ KẾ TOÁN - TƯ VẤN QUẢN LÝ DOANH NGHIỆP`); đổi `5` thẻ còn lại sang `<h2 style="text-align: center; font-size: 1.7em;">` | **ĐẠT** — Trang chủ (`https://dailythuehungphuc.com/`) còn **đúng `1` thẻ `<h1>`** (`HTTP 200`), giao diện giữ nguyên. |
| **WP Rocket: Xóa bộ nhớ đệm** | Cache cũ | Đã bấm `Clear cache` & `Preload` | **ĐẠT** — Xác nhận các thay đổi hiển thị ngay trên trang công khai. |

---

## 2. KIỂM TRA SỐ THẺ `<h1>` TRÊN TRANG CHỦ & 5 TRANG MẪU

| URL kiểm tra (`HTTP 200`) | Trước | Sau | Vị trí thẻ `<h1>` còn lại (nếu `> 1` hoặc `!= 1`) |
| :--- | :-: | :-: | :--- |
| `https://dailythuehungphuc.com/` | `7` | **`1`** | Đạt chuẩn (`DỊCH VỤ KẾ TOÁN - TƯ VẤN QUẢN LÝ DOANH NGHIỆP`). |
| `https://dailythuehungphuc.com/giam-30-thue-thu-nhap-doanh-nghiep-nho-ap/` | `2` | **`1`** | Đạt chuẩn (`Giảm 30% thuế thu nhập doanh nghiệp nhỏ áp dụng từ 2026 đến 2027`). |
| `https://dailythuehungphuc.com/bang-gia-dich-vu-ke-toan-tron-goi/` | `3` | `2` | `1` H1 hiển thị (`Dịch Vụ Kế Toán Trọn Gói Tại TP.HCM`) + `1` H1 rỗng ẩn (`<h1></h1>` trong `.article-inner` của template). |
| `https://dailythuehungphuc.com/mua-hang-khong-co-hoa-don/` | `3` | `2` | `1` H1 hiển thị (`Cách xử lý chi phí mua hàng không có hóa đơn đầu vào`) + `1` H1 rỗng ẩn (`<h1></h1>` trong `.entry-header` của template). |
| `https://dailythuehungphuc.com/dich-vu-hoan-thue-vat/` | `2` | `1` | Còn `1` thẻ `<h1></h1>` rỗng ẩn trong `.article-inner` của template (`0` H1 hiển thị). |
| `https://dailythuehungphuc.com/dich-vu-ke-toan/` | `3` | `2` | `1` H1 của template (`<h1 class="entry-title">`) + `1` H1 hero trong nội dung bài (`Dịch vụ kế toán trọn gói tại TP.HCM`) — chưa đụng do quy tắc không sửa nội dung bài viết. |

---

## 3. VIỆC CHƯA LÀM ĐƯỢC & VÌ SAO
1. **PHẦN A (`A1`: Sửa `39` tiêu đề SEO `<= 60` ký tự; `A2`: Bổ sung alt cho `~233` ảnh) & `B3` (Tiêu đề SEO trang chủ)**:
   - **Lý do**: Máy hiện tại chưa gắn Active Workspace tới kho chứa `content/chien-dich-seo/audit/TITLE-META-MOI-43-TRANG.csv`, `KIEM-KE-64-TRANG.csv` và chưa có biến môi trường REST `WP_APP_USER` / `WP_APP_PASS` (đang nằm trên phiên đám mây Claude). *(Đã sao lưu sẵn tiêu đề SEO & mô tả hiện tại của trang chủ vào `truoc-khi-sua-title-trang-chu.json` để sẵn sàng cập nhật ngay khi có chuỗi `title_moi`.)*
2. **B1.2 (`robots.txt`)**:
   - **Lý do**: Rank Math khóa ô chỉnh sửa vì có file `robots.txt` vật lý ở thư mục gốc hosting (`"Contents are locked because a robots.txt file is present in the root folder."`). Chủ web cần thêm dòng `Sitemap: https://dailythuehungphuc.com/sitemap_index.xml` trực tiếp vào file `robots.txt` trên File Manager / FTP của hosting.

---

## 4. GỢI Ý BƯỚC TIẾP THEO CHO CHỦ *(không tự làm)*
1. Thêm `Sitemap: https://dailythuehungphuc.com/sitemap_index.xml` vào file `robots.txt` trên hosting.
2. Chạy **Phần A (`A1`, `A2`)** và **B3** từ phiên Claude đám mây (nơi có sẵn `TITLE-META-MOI-43-TRANG.csv`, `KIEM-KE-64-TRANG.csv` và `WP_APP_PASS`), hoặc gửi dòng `title_moi` của trang chủ để cập nhật B3.
3. Đặt **`noindex`** cho chuyên mục **`Không phân loại`** và các **trang phân trang** (`/page/2/`,...) trong Rank Math.
4. Thiết lập **chuyển hướng 1 bước** cho các URL cũ (tránh chuyển hướng nhiều chặng).
5. Rà soát & sửa **mô tả meta** còn thiếu/quá dài và lên kế hoạch **gộp các bài viết cũ trùng chủ đề** (khi chủ cho phép xử lý bài cũ).
