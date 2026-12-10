# LỆNH 110: CHIẾN DỊCH SEO HÀNG NGÀY (dành cho agent)

Mục tiêu: mỗi ngày 1 bài viết chuẩn SEO (tối đa 2 bài, xem mục 3) bám tin chính sách thuế mới, ghép với một TỪ KHÓA DÀI về dịch vụ kế toán, kèm 1 clip, đăng lên web và fanpage.
Website: https://dailythuehungphuc.com (Đại Lý Thuế Hưng Phúc, TP.HCM). Mảng chính: kế toán cho công ty, hoàn thuế GTGT, FDI. Hộ kinh doanh là ưu tiên thấp.

## 0. NGUYÊN TẮC BẮT BUỘC
1. SỰ THẬT: chỉ dùng thông tin chủ sở hữu đã xác nhận: giá kế toán trọn gói từ 900.000đ/quý; kế toán FDI từ 3.000.000đ/quý; mỗi hồ sơ có 1 kế toán phụ trách và 1 quản lý kiểm tra; tư vấn miễn phí, báo giá trong ngày; chịu trách nhiệm nếu làm sai dẫn đến phạt thuế; bảo mật số liệu; hotline 098.688.3137 (đọc: không chín tám sáu, tám tám ba, một ba bảy); địa chỉ 32/61 Lê Thị Hồng, Phường Gò Vấp, TP.HCM. Không bịa khách hàng, đánh giá, số liệu, giải thưởng, cam kết.
2. PHÁP LÝ (YMYL): mỗi ngày tháng, con số, điều khoản, mẫu biểu phải có nguồn chính thống (gdt.gov.vn, mof.gov.vn, chinhphu.vn, thuvienphapluat.vn, vbpl.vn, báo chính thống). Ghi nguồn vào NHAT-KY.md. Không chắc hoặc các nguồn mâu thuẫn thì KHÔNG khẳng định: viết thận trọng ("theo bản tin ngày …") hoặc bỏ nội dung đó, và báo chủ sở hữu.
3. KHÔNG SAO CHÉP: diễn đạt lại bằng lời mới, thêm góc nhìn dịch vụ, ví dụ số (ghi rõ "ví dụ minh họa"), bảng, danh sách việc cần làm. Không dán lại đoạn dài của báo. Nội dung phải có giá trị thật cho người đọc, không viết hàng loạt để lấp chỗ (Google phạt nội dung tạo hàng loạt kém chất lượng).
4. Không spam: tối đa 2 bài/ngày, bài thứ 2 chỉ khi có tin quan trọng thật sự khác chủ đề. Không đăng tự động lên group Facebook (vi phạm điều khoản). Không dùng ảnh có bản quyền: chỉ ảnh của chính website, ảnh minh họa tự vẽ, hoặc kho ảnh miễn phí bản quyền (Pexels), ghi nguồn trong NHAT-KY.
5. Thiếu quyền truy cập (WordPress, token Facebook, key giọng đọc, công cụ dựng video) thì DỪNG, báo chủ sở hữu cần gì. Không tự tìm đường vòng. Không lưu token, mật khẩu, API key vào file hay repo.

## 1. TRƯỚC KHI BẮT ĐẦU MỖI NGÀY
- Đọc content/chien-dich-seo/NHAT-KY.md (bài đã viết) và TU-KHOA-DAI.csv (hàng đợi từ khóa, cột trang_thai).
- Kiểm tra quyền truy cập: WordPress REST (Application Password), token Facebook hai trang (hungphuc, groupkt), key giọng đọc Gemini, HyperFrames (chạy lại bước cài đặt skill motion-studio trong container mới). Thiếu gì thì ghi vào báo cáo.

## 2. CHỌN TIN VÀ TỪ KHÓA (30 phút)
- Quét tin 24 đến 48 giờ qua: gdt.gov.vn, mof.gov.vn, chinhphu.vn, thuvienphapluat.vn, báo kinh tế chính thống. Chọn tối đa 3 tin ảnh hưởng đến công ty, hóa đơn, báo cáo thuế, hoàn thuế, FDI.
- Chọn 1 tin tốt nhất. Ghép với MỘT từ khóa dài chưa viết trong TU-KHOA-DAI.csv sao cho tự nhiên (tin thay đổi gì, người làm kế toán cần làm gì, dịch vụ nào giúp được). Ưu tiên nhóm "Công ty mới", "Báo cáo thuế", "Quyết toán", "Hoàn thuế", "FDI", "Giá", "Địa phương".
- Chống trùng: nếu đã có bài cùng từ khóa chính thì CẬP NHẬT bài cũ (ghi ngày cập nhật) thay vì viết bài mới. Thêm tin mới thuộc từ khóa mới vào CSV khi cần.

## 3. VIẾT BÀI (chuẩn Rank Math)
Dùng công cụ tools/bai-viet/gen_article.py: tạo tệp JSON trong tools/bai-viet/mau/ và chạy trình sinh, xoay vòng 4 khuôn mẫu (cam-nang, hoi-dap, so-sanh, quy-trinh) và các khối nội dung khác nhau để các bài không giống nhau. Đây là bài đăng (Post): tiêu đề WordPress là H1, KHÔNG thêm H1 trong nội dung (hero_h1 = false), không dùng thanh gọi cố định.
Yêu cầu:
- Độ dài 1.200 đến 1.800 từ, đoạn ngắn, trả lời câu hỏi chính ngay trong 100 từ đầu.
- Từ khóa chính: có trong tiêu đề SEO (đứng đầu, tối đa 60 ký tự), URL ngắn 3 đến 5 từ không dấu chứa từ khóa, 10% đầu bài, ít nhất 1 H2, mô tả meta (140 đến 160 ký tự, có từ khóa và lời kêu gọi), alt ảnh. Mật độ khoảng 1%, không nhồi. Dùng 3 đến 5 từ khóa phụ, biến thể tự nhiên.
- Cấu trúc: tóm tắt trả lời nhanh, các H2 đúng ý định tìm kiếm, bảng hoặc danh sách, ví dụ số (nếu có, ghi rõ minh họa), phần "Hưng Phúc có thể giúp gì" (dùng đúng sự thật ở mục 0), FAQ 4 đến 5 câu (đủ để Rank Math nhận FAQ schema), ngày cập nhật.
- Liên kết: tối thiểu 3 liên kết nội bộ (trang dịch vụ đích trong CSV + 2 bài liên quan) và 1 đến 2 liên kết ngoài tới nguồn chính thống.
- Hình: ảnh đại diện + 2 đến 3 ảnh, tên tệp chứa từ khóa, alt mô tả, kích thước nhẹ.
- Rank Math: sau khi dán vào WordPress, mở bài, đảm bảo điểm SEO từ 85 trở lên (xanh), không có lỗi đỏ. Nếu điểm thấp vì "0 từ", nguyên nhân thường là khối HTML dán sai cấu trúc: dán lại bằng trình soạn mã, dùng khối `<!-- wp:html -->` từ tệp .wp-blocks.txt. Điểm số không thay thế chất lượng: ưu tiên nội dung đúng và hữu ích.
- Trước khi sang bước sau: tự kiểm tra lần cuối mọi con số, ngày, tên văn bản so với nguồn đã ghi.

## 4. LÀM CLIP
- Skill motion-studio (HyperFrames): 9:16, 45 đến 60 giây (tối đa 90), chữ tiếng Việt. Mỗi bài dùng PHONG CÁCH KHÁC (xoay vòng các phong cách có sẵn, xem styles.mjs gallery) và hình minh họa vẽ động theo nội dung bài, không dùng khung giống nhau.
- Giọng đọc tiếng Việt (Gemini, giọng nữ), viết lời đọc bằng chữ (không dùng ký hiệu viết tắt khó đọc), số điện thoại đọc rõ từng cụm. Đoạn kết cố định: "Anh chị cần hỗ trợ … gọi hoặc nhắn Zalo cho Đại Lý Thuế Hưng Phúc, số không chín tám sáu, tám tám ba, một ba bảy. Tư vấn miễn phí. Like và Follow kênh để nhận thêm thông tin hữu ích về chính sách thuế."
- Ảnh trong clip: ảnh của website hoặc ảnh bài viết. Không để lộ thông tin khách hàng.
- Kiểm tra: hiển thị đúng dấu tiếng Việt, số liệu khớp bài viết, có dòng "ví dụ minh họa" nếu là số tự tính. Lưu clip vào content/clip-<ten-bai>/.

## 5. ĐĂNG BÀI
a) WEB: tạo bài ở trạng thái NHÁP trên dailythuehungphuc.com (WordPress REST nếu có quyền; nếu chưa có thì xuất tệp dán và lệnh cho chủ sở hữu). Hoàn thiện Rank Math, ảnh, chuyên mục, thẻ. Chỉ chuyển sang "Đăng" khi chủ sở hữu bật chế độ tự đăng (giai đoạn thử: chủ duyệt). Sau khi đăng: yêu cầu lập chỉ mục trong Search Console (chủ làm hoặc agent trình duyệt có quyền).
b) FANPAGE: dùng tools/dang-fanpage/dang_fanpage.py, lệnh `video`, đăng lên cả hai trang (`--trang hungphuc` và `--trang groupkt`): clip + mô tả ngắn có LINK bài viết kêu gọi bấm xem đầy đủ + hotline. Chỉ đăng sau khi bài web đã công khai và link mở được. Mỗi trang không quá 2 bài/ngày. Nhật ký chống đăng trùng: nhat-ky-dang.jsonl.
c) GROUP FACEBOOK: KHÔNG đăng tự động. Soạn sẵn bài ngắn (đoạn mở, 3 ý chính, link) vào content/chien-dich-seo/GROUP-hom-nay.txt để chủ sở hữu đăng tay.

## 6. GHI NHẬT KÝ VÀ BÁO CÁO CUỐI NGÀY
- Cập nhật NHAT-KY.md (ngày, từ khóa chính, tiêu đề, URL, nguồn pháp lý đã dùng, điểm Rank Math, phong cách clip, link bài FB) và cột trang_thai trong TU-KHOA-DAI.csv.
- Báo cáo 10 dòng cho chủ sở hữu: 1) tin đã chọn và lý do, 2) từ khóa, 3) link bài (nháp hay đã đăng), 4) điểm Rank Math, 5) link clip và bài Facebook, 6) các điểm pháp lý cần chủ xem lại, 7) việc agent không làm được và cần quyền gì, 8) từ khóa gợi ý cho ngày mai.
- Commit tệp mới lên nhánh claude/... (không bao giờ commit token hoặc key).

## 7. GIAI ĐOẠN
- 14 ngày đầu: chế độ DUYỆT. Web để nháp, Facebook chỉ đăng khi chủ nhắn "duyệt". Mỗi ngày chủ xem báo cáo và sửa.
- Sau 14 ngày nếu chất lượng ổn và chủ bật "tự đăng": web đăng ngay sau khi qua kiểm tra mục 3, Facebook đăng ngay sau đó. Mỗi tuần agent báo cáo tổng hợp: số bài, các từ khóa đã dùng, thứ hạng (nếu có dữ liệu Search Console).

## 8. ĐIỀU CẤM
Bịa số liệu hoặc điều luật; sao chép nguyên văn báo; nhồi từ khóa; đăng tự động lên group; đăng thông tin cá nhân khách; lưu token vào repo; tự đổi cài đặt bảo mật, môi trường hoặc quyền; đăng bài khi chưa xác minh nguồn pháp lý.
