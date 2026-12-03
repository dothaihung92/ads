# Bộ khuôn mẫu bài viết (gen_article.py)

Mỗi bài là một tệp JSON (xem `mau/hkd.json`), chọn một trong 4 khuôn mẫu. Trình sinh xuất ra 1 khối HTML cho WordPress (kèm dữ liệu FAQ) và bản `.wp-blocks.txt` để dán vào "Trình soạn thảo mã".

| Khuôn mẫu | Hợp với | Giao diện |
|---|---|---|
| `cam-nang` | Hướng dẫn, giải thích tổng quan | Xanh đậm và vàng, đầu bài chia đôi có hình, tiêu đề có nhãn nhỏ |
| `hoi-dap` | Bài trả lời câu hỏi, FAQ | Xanh lá, đầu bài một câu hỏi lớn ở giữa, mục đánh số 01 02 03, thẻ có vạch bên trái |
| `so-sanh` | So sánh, bảng tra cứu, mức phí, thời hạn | Nền trắng đen cam, khung viền dày, số liệu lớn ở đầu bài, thẻ viền nổi |
| `quy-trinh` | Quy trình, các bước, thủ tục | Tím và hồng, thanh các bước ở đầu bài, mục dạng "Bước n", thẻ vạch trên |

Khối nội dung dùng được: `cards`, `table`, `steps`, `checklist`, `two`, `stats`, `callout`, `text`. Mỗi bài chọn khối khác nhau tùy chủ đề để cấu trúc không lặp lại.

Dùng: `python3 gen_article.py mau/hkd.json --template hoi-dap --out ../../content/mau-bai-viet`
Trình sinh in ra báo cáo nhanh: số từ, mật độ từ khóa, từ khóa có ở đầu bài và trong tiêu đề mục không, số liên kết, ảnh có alt.
