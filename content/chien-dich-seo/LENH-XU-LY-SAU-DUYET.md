# Lệnh xử lý sau khi chủ duyệt (Bước B và C của mục 0C)

Dán vào phiên agent bất kỳ có kho dothaihung92/ads (nhánh claude/confident-bohr-n47itj) và biến WP, FB, GEMINI, TELEGRAM. Chủ ghi rõ bài nào và duyệt gì.

---

Đọc content/chien-dich-seo/TRANG-THAI-BAI.csv và mục 0C trong LENH-AGENT-SEO-HANG-NGAY.md. Làm theo chữ chủ vừa nhắn:

## Nếu chủ nhắn "DUYỆT BÀI" (kèm bài hoặc ID)
1. Kiểm tra bài đang ở trạng thái nháp đúng bài chủ nói. Nếu chủ kèm chỉnh sửa thì sửa rồi gửi lại nháp, không đăng.
2. Công khai: python3 tools/dang-web/dang_wordpress.py duyet --id <ID>. Kiểm tra sau đăng (HTTP 200, index, canonical, title, mô tả, FAQ schema). Báo link.
3. Thêm link vào content/chien-dich-seo/CHO-LAP-CHI-MUC.md (⏳ chờ gửi).
4. Làm clip bằng skill motion-studio: 9:16, 45 đến 90 giây, mỗi bài một phong cách khác bài trước, nội dung bám sát bài đã duyệt (đúng chiều tăng/giảm, đúng số), lời đọc đơn giản như kế toán trưởng nói chuyện, ảnh lấy từ bài viết của Hưng Phúc, đoạn kết cố định (hotline 098.688.3137). Bỏ câu "Thông tin theo bài viết, vui lòng đối chiếu văn bản gốc".
5. Gửi clip cho chủ qua Telegram bằng tools/thong-bao/gui_telegram.py --tep (nén dưới 45MB nếu cần) kèm nội dung bài Facebook soạn sẵn (ngắn, có link bài, kêu gọi bấm xem). Cập nhật TRANG-THAI-BAI.csv: "chờ duyệt clip". Commit nội dung content/ lên nhánh, đẩy, không tạo pull request.
6. KHÔNG đăng Facebook ở bước này.

## Nếu chủ nhắn "DUYỆT CLIP"
1. Đăng clip kèm mô tả ngắn và link bài lên fanpage Hưng Phúc và fanpage Group Kế Toán HCM bằng tools/dang-fanpage/dang_fanpage.py --that (mỗi trang một lần, kiểm tra ID video trả về).
2. Ghi NHAT-KY.md và NHAT-KY-DANG.jsonl, cập nhật TRANG-THAI-BAI.csv "đã đăng Facebook". Báo link hai bài đăng.

## Nếu chủ nhắn sửa clip hoặc không duyệt
Sửa đúng ý chủ rồi gửi lại clip, không đăng.

Không bao giờ in hay lưu token, mật khẩu. Không đăng lên group Facebook thật.
