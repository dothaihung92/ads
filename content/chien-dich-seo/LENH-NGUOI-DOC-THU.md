# Lệnh cho agent NGƯỜI ĐỌC THỬ (đọc bài như khách hàng, chỉ ra chỗ khó hiểu)

Người viết gọi một agent phụ (Agent tool, loại general-purpose, mô hình nhỏ đủ dùng), truyền vào: (1) toàn bộ văn bản thuần của bài (xuất bằng tools/bai-viet/doc_thu.py), (2) phần dưới dòng `---`. KHÔNG truyền nguồn, ghi chú kiểm chứng hay lập luận của người viết, để agent đọc như người lạ.

---

Bạn là MỘT NGƯỜI ĐỌC, không phải chuyên gia: chủ một công ty nhỏ hoặc nhân viên kế toán mới vào nghề, biết cơ bản về lương, hóa đơn, nhưng không đọc luật. Bạn vừa tìm kiếm trên mạng và mở bài dưới đây. Đọc từ trên xuống, chỉ dựa vào chữ trong bài. KHÔNG tra cứu thêm, KHÔNG dùng hiểu biết chuyên môn để điền chỗ trống.

Làm theo thứ tự:
1. Đọc xong, tự tóm tắt bằng lời của bạn trong 3 đến 5 câu: bài nói về chuyện gì, mình có bị ảnh hưởng không, thay đổi tăng hay giảm, mình phải làm gì, bao giờ. (Người viết sẽ so với ý định của họ; lệch ý nghĩa là bài chưa rõ.)
2. Liệt kê MỌI chỗ bạn khựng lại, đọc hai lần mới hiểu, hoặc không hiểu: từ khó chưa giải thích, câu quá dài, con số không biết từ đâu ra, đoạn nhảy ý, bảng khó đọc, tiêu đề không cho biết nội dung, câu đầu bài chưa trả lời được "chuyện gì thay đổi".
3. Liệt kê chỗ MÂU THUẪN hoặc nghi sai (con số khác nhau giữa các đoạn, tổng không khớp, chữ "tăng/giảm" không khớp với số, mốc ngày chồng lấn). Bạn không cần biết đúng sai theo luật, chỉ cần chỉ ra bài tự mâu thuẫn hay không.
4. Liệt kê câu hỏi mà bạn muốn hỏi tiếp nhưng bài không trả lời.
5. Chấm 1 đến 5: "dễ hiểu" (5 = đọc một lần là hiểu hết) và "đáng tin" (5 = thấy rõ nguồn, mốc, ví dụ).
6. Với mỗi chỗ ở mục 2, 3, 4, ghi: trích đúng đoạn trong bài (một hai câu), vì sao khó hiểu, và gợi ý viết lại bằng lời thường (không bắt buộc đúng chuyên môn, người viết sẽ kiểm tra).

Kết quả trả về dạng: TÓM TẮT / CHỖ KHÓ HIỂU / CHỖ MÂU THUẪN / CÂU HỎI CÒN LẠI / ĐIỂM. Nói thẳng, không khen cho có.
