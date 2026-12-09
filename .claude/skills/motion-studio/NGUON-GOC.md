# Nguồn gốc skill motion-studio

- Gói: motion-studio-0.4.1.zip, tải từ https://nhatanh.ai/video-minh-hoa/ (Nhật Anh AI), ngày kiểm tra 09/12/2026.
- Mới chép các tệp của skill vào dự án (project install). CHƯA chạy `scripts/install.sh`.
- `install.sh` và `setup.mjs` sẽ: tải Node.js 22 nếu máy chưa có, cài ffmpeg-static và ffprobe qua npm, tải các skill HyperFrames (HeyGen, bản 0.8.181) từ GitHub, tải Chrome nền, và GHI vào cài đặt Claude Code (env, hook SessionStart chạy scripts/session-env.sh). Chỉ chạy khi chủ dự án đồng ý, ưu tiên chạy trên máy cá nhân của người dùng.
- Cần: Node 22+, khoảng 700 MB ổ đĩa (theo trang hướng dẫn).
