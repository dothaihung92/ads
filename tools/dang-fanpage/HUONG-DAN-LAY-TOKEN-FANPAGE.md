# Lấy token đăng fanpage (làm một lần)

Fanpage: https://www.facebook.com/profile.php?id=100063908236574 (ID trang đăng bài: Hưng Phúc 106287300871462, Group Kế Toán HCM 378290912976923)

Bạn phải là **quản trị viên có toàn quyền** của trang. Làm trên máy tính, đăng nhập đúng tài khoản quản trị trang.

1. Vào https://developers.facebook.com → **My Apps** → **Create App**. Chọn loại **Business** (hoặc "Other" rồi "Business"), đặt tên ví dụ "Hưng Phúc đăng bài". Gắn vào Business Portfolio của trang nếu được hỏi.
2. Mở **Graph API Explorer** (menu Tools). Chọn app vừa tạo. Ở "User or Page" chọn **Get User Access Token**.
3. Tích các quyền: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`. Bấm **Generate Access Token**, cho phép và chọn đúng trang Hưng Phúc.
4. Đổi sang token dài hạn: trong Explorer, gọi
   `GET /oauth/access_token?grant_type=fb_exchange_token&client_id=<APP_ID>&client_secret=<APP_SECRET>&fb_exchange_token=<token ở bước 3>`
   (APP_ID và APP_SECRET ở App settings → Basic).
5. Dùng token dài hạn đó gọi `GET /me/accounts`. Trong kết quả, mục của trang Hưng Phúc có `access_token`: **đây là Page token không hết hạn**. Đó là thứ cần đưa vào form bảo mật.

Nếu giao diện Meta khác với mô tả, chụp màn hình gửi lại, mình chỉnh hướng dẫn.

## Không bao giờ
- Dán token vào chat, email hay file trong repo.
- Chia sẻ App Secret.
Nếu lỡ lộ token: vào Meta for Developers đổi App Secret hoặc thu hồi token.

## Dùng thử
```bash
python3 tools/dang-fanpage/dang_fanpage.py kiem-tra
python3 tools/dang-fanpage/dang_fanpage.py van-ban --noi-dung "Nội dung..." --link https://dailythuehungphuc.com/...
python3 tools/dang-fanpage/dang_fanpage.py van-ban --noi-dung "..." --that   # đăng thật
```
Mặc định chỉ chạy thử. Lệnh `video` đăng clip MP4 trong thư mục `content/`.
