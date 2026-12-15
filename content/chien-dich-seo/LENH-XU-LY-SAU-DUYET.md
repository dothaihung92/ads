# Lệnh xử lý sau khi chủ duyệt (Bước B và C của mục 0C)

Dán vào phiên agent bất kỳ có kho dothaihung92/ads (nhánh claude/confident-bohr-n47itj) và biến WP, FB, GEMINI, TELEGRAM. Chủ ghi rõ bài nào và duyệt gì.

---

Đọc content/chien-dich-seo/TRANG-THAI-BAI.csv và mục 0C trong LENH-AGENT-SEO-HANG-NGAY.md. Làm theo chữ chủ vừa nhắn:

## Nếu chủ nhắn "DUYỆT BÀI" (kèm bài hoặc ID)
1. Kiểm tra bài đang ở trạng thái nháp đúng bài chủ nói. Nếu chủ kèm chỉnh sửa thì sửa rồi gửi lại nháp, không đăng.
2. Công khai: python3 tools/dang-web/dang_wordpress.py duyet --id <ID>. Kiểm tra sau đăng (HTTP 200, index, canonical, title, mô tả, FAQ schema). Báo link.
3. Thêm link vào content/chien-dich-seo/CHO-LAP-CHI-MUC.md (⏳ chờ gửi).
4. Làm clip bằng skill motion-studio: 9:16, 45 đến 90 giây, mỗi bài một phong cách khác bài trước, nội dung bám sát bài đã duyệt (đúng chiều tăng/giảm, đúng số), lời đọc đơn giản như kế toán trưởng nói chuyện, ảnh lấy từ bài viết của Hưng Phúc, đoạn kết cố định (hotline 098.688.3137). Bỏ câu "Thông tin theo bài viết, vui lòng đối chiếu văn bản gốc".
4b. CÁCH ĐỌC VIẾT TẮT trong lời đọc (TTS), bắt buộc (chủ chốt 12/12/2026). Viết lời đọc bằng chữ đầy đủ, không để chữ viết tắt cho giọng đọc tự đọc. Bảng: GTGT, VAT -> "giá trị gia tăng"; BHXH -> "bảo hiểm xã hội"; BHYT -> "bảo hiểm y tế"; BHTN -> "bảo hiểm thất nghiệp"; TNLĐ -> "tai nạn lao động"; BNN -> "bệnh nghề nghiệp"; TNCN -> "thu nhập cá nhân"; TNDN -> "thu nhập doanh nghiệp"; NLĐ -> "người lao động"; DN -> "doanh nghiệp"; NĐ -> "nghị định"; NĐ-CP -> "nghị định của Chính phủ"; QH -> "Quốc hội"; TT -> "thông tư"; HKD -> "hộ kinh doanh". Số hiệu văn bản đọc theo cách người nói tự nhiên, ví dụ "Nghị định số bốn trăm hai mươi tư năm hai nghìn không trăm hai mươi sáu của Chính phủ"; phần trăm đọc "không phẩy ba phần trăm", "ba mươi mốt phẩy tám phần trăm". Chữ trên màn hình có thể ghi viết tắt nếu thiếu chỗ, nhưng ưu tiên ghi đầy đủ ở chỗ quan trọng. Chữ viết tắt khác chưa có trong bảng thì đọc đầy đủ theo nghĩa tiếng Việt, không chắc thì hỏi chủ. Sau khi tạo giọng đọc, nghe hoặc soát lại bản chép lời để chắc không còn chữ viết tắt bị đọc sai; thêm dòng mới vào bảng này khi chủ nêu thêm.
4c. ĐỌC SỐ ĐIỆN THOẠI NHANH VÀ TỰ NHIÊN (chủ yêu cầu 15/12/2026, bắt buộc). Trong lời đọc đoạn kết (CTA), đặt số điện thoại trong dấu [[ ]], ví dụ: "gọi hoặc nhắn Zalo cho Đại Lý Thuế Hưng Phúc, số [[không chín tám sáu, tám tám ba, một ba bảy]]. Tư vấn miễn phí...". tools/clip/gemini_tts.py tự đọc riêng phần số, bỏ khoảng lặng thừa, tăng tốc để cả chuỗi dài khoảng 3 giây (không chậm hơn 1,1 lần, không quá 1,6 lần), rồi ghép liền với câu trước và sau. Không viết số điện thoại bằng chữ số trong lời đọc. Nghe lại hoặc kiểm tra độ dài trước khi dựng clip.
5. Gửi clip cho chủ xem trong phiên (SendUserFile nếu có, nếu không thì đường dẫn tệp đã commit) kèm nội dung bài Facebook soạn sẵn (ngắn, có link bài, kêu gọi bấm xem). KHÔNG dùng Telegram (mục 0G). Cập nhật TRANG-THAI-BAI.csv: "chờ duyệt clip". Commit nội dung content/ lên nhánh, đẩy, không tạo pull request.
6. KHÔNG đăng Facebook ở bước này.

## Nếu chủ nhắn "DUYỆT CLIP"
1. Đăng clip kèm mô tả ngắn và link bài lên fanpage Hưng Phúc và fanpage Group Kế Toán HCM bằng tools/dang-fanpage/dang_fanpage.py --that (mỗi trang một lần, kiểm tra ID video trả về).
2. Ghi NHAT-KY.md và NHAT-KY-DANG.jsonl, cập nhật TRANG-THAI-BAI.csv "đã đăng Facebook". Báo link hai bài đăng.

## Nếu chủ nhắn sửa clip hoặc không duyệt
Sửa đúng ý chủ rồi gửi lại clip, không đăng.

Không bao giờ in hay lưu token, mật khẩu. Không đăng lên group Facebook thật.
