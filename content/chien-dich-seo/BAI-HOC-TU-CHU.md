# Bài học từ những lần chủ sửa bài (agent PHẢI đọc đầu mỗi lượt và tuân theo)

Mỗi lần chủ sửa, chê hoặc chỉnh một bài (web, clip, Facebook, quảng cáo), ghi một dòng vào bảng dưới đây ngay trong cùng phiên, trước khi gửi lại bản sửa. Đọc hết bảng trước khi viết bài mới. Trước khi gửi nháp, tự đối chiếu bài với từng dòng "Áp dụng cho" phù hợp và sửa nếu vi phạm.

| Ngày | Chủ đã sửa hoặc nói gì | Quy tắc rút ra (làm gì để không lặp lại) | Áp dụng cho |
|---|---|---|---|
| 11/12/2026 | Các bài nhìn giống một kiểu, bố cục như nhau | Mỗi bài một bố cục khác nhau theo nội dung, không lặp trong 5 bài gần nhất (mục 4b). | Mọi bài |
| 11/12/2026 | Bài NĐ 424 "đọc không hiểu gì hết", viết thành "tăng" trong khi chính sách là GIẢM | Phải nêu rõ chiều thay đổi (tăng, giảm, giữ nguyên), mức cũ, mức mới và bên nào đóng ngay câu đầu. Chưa chắc thì hỏi chủ, không viết trung lập né điểm chưa chắc. | Bài chính sách |
| 11/12/2026 | Bài vẫn sai và khó hiểu, "hãy xem mình là kế toán trưởng chuyên nghiệp" | Viết như kế toán trưởng giải thích cho người không chuyên: lời thường, câu ngắn, thuật ngữ giải thích ngay, mỗi con số kèm ví dụ bằng tiền (mục 0B). | Mọi bài |
| 11/12/2026 | Chủ chỉ ra cần nêu bức tranh tổng (tổng đóng BHXH 32% rồi 31,8%) chứ không chỉ một quỹ thành phần | Trả lời câu hỏi người đọc thật sự hỏi ("tổng phải đóng bao nhiêu"), không chỉ nhắc điểm nhỏ trong tin. Hỏi thêm bằng tìm kiếm AI cho đến khi thấy cả bức tranh. | Bài chính sách |
| 11/12/2026 | Agent không hiểu chỗ nào thì phải tìm hiểu lại | Điểm nào chưa rõ thì đặt câu hỏi đầy đủ, hỏi lại, đối chiếu 2 nguồn rồi mới viết (mục 0B, 1b). | Mọi bài |
| 11/12/2026 | Bài có câu "đã được Hưng Phúc xác nhận" gây khó hiểu | Không viết câu tự xác nhận. Chỉ dẫn nguồn đã đọc và ghi rõ "chưa đối chiếu toàn văn" khi đúng như vậy. | Bài chính sách |
| 11/12/2026 | Quy trình duyệt: gửi nháp, chủ duyệt bài rồi mới đăng web và làm clip, chủ xem clip và duyệt rồi mới đăng Facebook | Theo mục 0C ba bước. Không làm clip hay đăng gì trước khi chủ duyệt đúng bước. | Mọi bài |
| 11/12/2026 | Cần agent đọc thử như người xem rồi sửa chỗ khó hiểu | Chạy vòng người đọc thử (mục 0D) trước khi gửi nháp. | Mọi bài và kịch bản clip |
| 12/12/2026 | Cần hình minh họa cho dễ hiểu | Mỗi bài có ít nhất 2 hình (mục 0E), số liệu trong hình khớp bài, có alt. | Mọi bài |
| 12/12/2026 | Không có tin mới thì xem lại chính sách vừa ban hành và viết bài hướng dẫn dễ hiểu | Theo mục 3C, không bỏ trống lượt khi còn chính sách chưa có bài. | Lượt tin chính sách |
| 12/12/2026 | Biểu đồ thanh xếp chồng: phần màu vàng quá mỏng, không phân biệt được là gì | Mọi phần của biểu đồ phải đọc được ngay: phần nhỏ (mỏng) phải có đường chỉ và nhãn ghi rõ tên cùng số, hiện số tổng ở cuối thanh, chú thích dưới hình giải thích từng màu. Bộ dựng gen_bai_v2.py đã tự gắn nhãn cho phần mỏng (cần truyền "name" cho segment). Không dùng hình mà người đọc phải đoán màu nghĩa là gì. | Hình minh họa |
| 12/12/2026 | Lời đọc clip: chữ viết tắt phải đọc đầy đủ: GTGT và VAT đều đọc là "giá trị gia tăng", BHXH đọc là "bảo hiểm xã hội" | Trước khi gửi lời đọc cho giọng đọc (TTS), thay mọi chữ viết tắt bằng cách đọc đầy đủ theo bảng ở LENH-XU-LY-SAU-DUYET.md mục "Cách đọc viết tắt"; không để giọng đọc đánh vần từng chữ cái. Soát lại bản âm thanh/lời đọc trước khi dựng. | Clip |
| 12/12/2026 | Chủ gõ "Duyệt" trên Telegram nhưng không thấy phản hồi, không biết đã đăng chưa | Sau mỗi bước hoàn tất (đăng web, làm clip, đăng Facebook, hoặc lỗi) phải báo lại chủ qua Telegram kèm link. Khi xin duyệt, nói rõ cách duyệt hiện có (gõ trong Claude), vì bot chưa nhận được tin gõ trên Telegram. | Mọi bước duyệt |
| 12/12/2026 | Chủ bỏ Telegram: "tất cả qua Claude, không cần báo qua Telegram nữa" | Không gửi Telegram. Nháp, clip, câu hỏi và kết quả đăng đều đưa vào báo cáo cuối phiên trong Claude kèm link; lời duyệt gõ trong chính phiên (mục 0G). | Mọi bước |
| 12/12/2026 | Clip: chuyển cảnh chưa mượt, giọng đọc chưa mượt | Chuyển cảnh bằng mờ dần (cảnh cũ mờ trước, cảnh mới hiện sau một nhịp), không dùng màn quét màu; hình xuất hiện sớm hơn tiếng khoảng 0,3 giây. Giọng đọc: chạy tools/clip/chuan_hoa_giong.py (nén quãng lặng trong câu còn khoảng 0,26 giây, nghỉ giữa cảnh 0,3 giây, chuẩn hóa âm lượng -16 LUFS); không để khoảng lặng cứng giữa các cảnh. Soát JS của bản dựng (không viết cú pháp Python vào JS) và xem khung hình tại điểm chuyển cảnh trước khi gửi. | Clip |
| (cũ) | Clip đọc sai số điện thoại | Đọc "không chín tám sáu, tám tám ba, một ba bảy"; trên màn hình ghi 098.688.3137. | Clip |
| (cũ) | Bỏ câu "Thông tin theo bài viết, vui lòng đối chiếu văn bản gốc" khỏi clip | Không đưa câu đó vào clip. Đoạn kết cố định: gọi hoặc nhắn Zalo, tư vấn miễn phí, Like và Follow. | Clip |
| (cũ) | Ảnh lấy từ bài viết của chủ, không lấy từ Google Images | Chỉ dùng ảnh của Hưng Phúc, ảnh tự vẽ hoặc ảnh kho cho phép dùng thương mại. | Clip, bài |
| (cũ) | Mỗi clip một phong cách khác nhau | Chọn phong cách mới khác các clip trước. | Clip |
| (cũ) | Đăng Facebook: clip kèm mô tả ngắn và link bài kêu gọi bấm xem | Đúng định dạng đó. Không tự động đăng lên group Facebook thật. | Facebook |
| (cũ) | Bài cũ bỏ qua, chỉ xử lý bài mới; hộ kinh doanh ưu tiên thấp nhất | Không sửa bài cũ khi chưa được duyệt; ưu tiên kế toán công ty, hoàn thuế VAT, FDI. | Mọi bài |
