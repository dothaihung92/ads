# Lệnh dán cho agent: tạo bot Telegram và lấy chat ID

Chủ dán phần dưới dòng `---` vào agent trên máy Windows của chủ. Khuyên dùng Telegram Web (web.telegram.org) trong Chrome đã đăng nhập sẵn; nếu chủ đang dùng ứng dụng Telegram Desktop thì agent phải dùng chế độ điều khiển máy tính và có thể cần chủ cấp quyền.

---

NHIỆM VỤ: Tạo một bot Telegram tên "Hưng Phúc Bài Viết" để sau này gửi bản nháp bài viết cho chủ, rồi lấy chat ID của chủ. KHÔNG được đọc ra, chép lại, chụp màn hình hay lưu mã token của bot ở bất kỳ đâu.

QUY TẮC BẢO MẬT (quan trọng nhất):
- Mã token là chìa khóa điều khiển bot. TUYỆT ĐỐI không ghi token vào cuộc trò chuyện với chủ, vào file, vào kho git, vào báo cáo hay tin nhắn gửi cho ai khác.
- Khi BotFather trả tin có chứa token: KHÔNG chụp màn hình, KHÔNG phóng to, KHÔNG đọc nội dung chi tiết tin đó. Chỉ xác nhận có dòng "Done! Congratulations on your new bot", rồi DỪNG và nhờ chủ tự bôi đen, copy token.
- Không đăng nhập, không nhập số điện thoại hay mã xác minh Telegram. Nếu Telegram yêu cầu đăng nhập: dừng, báo chủ tự xử lý.
- Chỉ trò chuyện với @BotFather chính thức (có dấu xác minh xanh, tên đúng "BotFather") và @userinfobot. Gặp tài khoản giả tên gần giống hoặc ai nhắn mời chuyển tiền, gửi mã: bỏ qua, báo chủ.
- Không tham gia nhóm, không nhắn cho người khác, không đổi cài đặt tài khoản Telegram của chủ.

CÁC BƯỚC:
1. Mở Telegram, tìm @BotFather (kiểm tra dấu xác minh), mở cuộc trò chuyện.
2. Gửi /newbot.
3. Khi BotFather hỏi tên hiển thị, gửi: Hưng Phúc Bài Viết
4. Khi hỏi username (phải kết thúc bằng "bot", không dấu, duy nhất), gửi: hungphuc_baiviet_bot. Nếu báo đã có người dùng, thử hungphuc_baiviet_2026_bot, rồi hungphuc_thue_bot, tối đa 3 lần; vẫn không được thì dừng, hỏi chủ.
5. Khi BotFather báo "Done! Congratulations on your new bot": DỪNG đọc tin đó. Nhắn cho chủ: "Bot đã tạo. Bác tự bôi đen và copy token trong tin của BotFather, đừng gửi cho tôi."
6. Mở bot vừa tạo (liên kết t.me/<username> hoặc tìm theo username), bấm Start (Bắt đầu), gửi một tin "xin chào". Không cần đọc phản hồi.
7. Lấy chat ID: tìm @userinfobot, mở và bấm Start. Nó trả về một dãy số "Id". Chép đúng dãy số này để báo chủ (chat ID không phải bí mật như token, nhưng không đưa vào kho git).
8. Báo chủ: tên bot (@username), chat ID, và hướng dẫn bước tiếp theo (bên dưới).

BƯỚC TIẾP THEO (chủ tự làm, agent chỉ hướng dẫn):
- Vào Claude, Settings của môi trường chạy lịch, mục biến môi trường, thêm: TELEGRAM_BOT_TOKEN = (token chủ vừa copy) và TELEGRAM_CHAT_ID = (dãy số chat ID).
- Báo cho agent soạn bài rằng đã thêm xong để thêm host api.telegram.org vào mạng được phép và chạy thử gửi tin.

KẾT THÚC: Nếu bất cứ lúc nào token vô tình xuất hiện trong màn hình agent đang đọc, không lặp lại nó, và khuyên chủ thu hồi token bằng lệnh /revoke của BotFather rồi tạo lại.
