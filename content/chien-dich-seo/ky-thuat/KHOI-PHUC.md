# Hướng Dẫn Khôi Phục Các Thay Đổi Kỹ Thuật (`dailythuehungphuc.com`)

Nếu cần hoàn tác bất kỳ thay đổi nào ở **Phần B (B1, B2)**, thực hiện theo từng mục dưới đây:

1. **Chuyển hướng 301 `/sitemap.xml` và `/wp-sitemap.xml`**:
   - Vào **Rank Math > Chuyển hướng (Redirections)**.
   - Tìm rule nguồn `sitemap.xml` và `wp-sitemap.xml`, chọn **Xóa** hoặc **Tắt (Deactivate)**.

2. **`robots.txt`**:
   - Vào **Rank Math > Cài đặt chung > Chỉnh sửa robots.txt**.
   - Khôi phục đúng nội dung trong `truoc-khi-sua-robots.txt`:
     ```
     User-agent: *
     Disallow: /wp-admin/
     Allow: /wp-admin/admin-ajax.php
     ```
   - Xóa dòng `Sitemap: https://dailythuehungphuc.com/sitemap_index.xml`.

3. **Noindex & Sitemap cho `blocks`, `/chuyen-huong/`, `locations.kml`**:
   - **Rank Math > Tiêu đề và Meta > `blocks`**: bật lại **Index** (bỏ tích No Index).
   - **Rank Math > Cài đặt sơ đồ trang > `blocks`**: bật lại **Include in Sitemap**.
   - **Rank Math > Cài đặt sơ đồ trang > `Local Sitemap`**: bật lại **Include KML File in the Sitemap**.
   - **Trang `/chuyen-huong/` (Post `1859`)**: mở trình soạn thảo > Rank Math > Nâng cao > chọn lại **Index** (bỏ tích No Index) và bấm Cập nhật.

4. **Thẻ `<h1>` ở Chân trang (`Footer 1` > `custom_html-6`)**:
   - Vào **Giao diện > Tùy biến (Customize) > Widget > Footer 1 > HTML tùy chỉnh (`custom_html-6`)**.
   - Dán lại đúng mã gốc từ `truoc-khi-sua-h1.json`:
     ```html
     <h1>
     	CÔNG TY TNHH TƯ VẤN VÀ DỊCH VỤ KẾ TOÁN HƯNG PHÚC
     </h1>
     <br>
     ```

5. **Thẻ `<h1>` trên Trang chủ (`Post 13`)**:
   - Mở `https://dailythuehungphuc.com/wp-admin/post.php?post=13&action=edit` (hoặc dùng **Revisions** trong WordPress để khôi phục phiên bản trước ngày `12/12/2026`), hoặc đổi 5 thẻ `<h2>` đã sửa về lại `<h1>` theo `truoc-khi-sua-h1.json`.

6. **Sau khi khôi phục**: Vào **WP Rocket > Xóa và tải trước bộ nhớ đệm (Clear and preload cache)**.
