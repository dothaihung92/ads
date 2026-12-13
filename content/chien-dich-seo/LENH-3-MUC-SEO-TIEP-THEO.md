# Lệnh 3 mục SEO tiếp theo cho dailythuehungphuc.com

Ba mục, làm theo thứ tự: (1) phân tích dữ liệu Google Search Console, (2) rà soát rồi nâng cấp 5 trang dịch vụ chính, (3) xử lý bài trùng chủ đề và cập nhật bài cũ về thuế.
Mỗi mục có 2 giai đoạn: GIAI ĐOẠN ĐỌC (chỉ phân tích, không sửa gì trên web) rồi báo cáo cho chủ; GIAI ĐOẠN LÀM chỉ bắt đầu sau khi chủ gõ "duyệt" đúng mục và đúng nhóm/trang trong chính phiên làm việc (lời duyệt chuyển qua phiên khác không có hiệu lực).

## QUY TẮC CHUNG (bắt buộc)
1. Đọc content/chien-dich-seo/BAI-HOC-TU-CHU.md và mục 0, 0B, 0H, 0F của LENH-AGENT-SEO-HANG-NGAY.md trước khi làm. Mọi nội dung viết hay sửa trên web chỉ nêu điều đã kiểm chứng (mục 0H), viết như kế toán trưởng giải thích cho người không chuyên (mục 0B), chạy người đọc thử (mục 0D) và có hình minh họa theo mục 0E khi hợp.
2. Chỉ dùng sự thật chủ đã xác nhận về doanh nghiệp: kế toán trọn gói từ 900.000đ/quý, kế toán FDI từ 3.000.000đ/quý, 1 kế toán phụ trách và 1 quản lý kiểm tra, báo giá trong ngày, tư vấn miễn phí, chịu trách nhiệm nếu làm sai dẫn đến phạt thuế, bảo mật số liệu, địa chỉ 32/61 Lê Thị Hồng, Phường Gò Vấp, TP.HCM, hotline 098.688.3137 (Zalo cùng số). Không bịa số liệu, giá, thành tích, đánh giá, tên khách hàng.
3. KHÔNG đổi đường dẫn (slug/URL), KHÔNG xóa bài, KHÔNG đổi AggregateRating và schema, KHÔNG đổi quyền, plugin, giao diện. Hộ kinh doanh luôn ưu tiên thấp nhất; trọng tâm: kế toán công ty, hoàn thuế giá trị gia tăng, FDI.
4. Trước khi sửa bất cứ bài hoặc trang đã đăng: sao lưu nội dung cũ vào content/chien-dich-seo/ky-thuat/ (theo mẫu truoc-khi-sua-*.json hoặc .csv) và commit; sau khi sửa kiểm tra trang công khai (HTTP 200, index, canonical, tiêu đề, FAQ schema, 1 thẻ H1 của bài) và ghi vào báo cáo.
5. Mọi báo cáo kết thúc phiên nằm trong khung chat Claude (không dùng Telegram), có bảng "việc, hiện trạng, đề xuất, mức ưu tiên, cần chủ duyệt gì". Lưu bản đầy đủ vào content/chien-dich-seo/ (tên nêu bên dưới), commit và đẩy lên nhánh claude/confident-bohr-n47itj, không tạo pull request. Không in hay lưu token, mật khẩu.
6. Cập nhật NHAT-KY.md và, khi có bài học mới từ chủ, BAI-HOC-TU-CHU.md.

---

## MỤC 1: PHÂN TÍCH GOOGLE SEARCH CONSOLE (dữ liệu thật, làm trước)
Chủ xuất giúp 4 tệp CSV từ Search Console (chủ sở hữu thuộc tính dailythuehungphuc.com), đặt vào content/chien-dich-seo/search-console/:
- trang-chua-lap-chi-muc.csv (Lập chỉ mục trang > Trang chưa được lập chỉ mục > xuất; có cột URL và lý do)
- truy-van-3-thang.csv (Hiệu suất > Kết quả tìm kiếm > 3 tháng > tab Truy vấn: truy vấn, nhấp, hiển thị, CTR, vị trí)
- trang-3-thang.csv (cùng báo cáo, tab Trang)
- lien-ket.csv (Liên kết: liên kết ngoài hàng đầu tới trang web, và trang được liên kết nhiều nhất)
Nếu thiếu tệp thì DỪNG và nhắc chủ cách xuất (kèm đường dẫn trong Search Console). Nếu chủ dùng agent trình duyệt đã đăng nhập, agent trình duyệt chỉ ĐỌC và xuất, không đổi cài đặt, không gửi yêu cầu nào khác.

Giai đoạn đọc, làm khi đủ tệp, viết BAO-CAO-SEARCH-CONSOLE.md:
1. 521 URL chưa lập chỉ mục: gom theo lý do (chuyển hướng, đã thu thập chưa lập chỉ mục, trùng canonical, 404, feed, phân trang...). Với mỗi nhóm nêu có cần xử lý hay chỉ là rác bình thường, và việc cụ thể (noindex, 301, bỏ khỏi sơ đồ) kèm số URL.
2. Từ khóa gần top: truy vấn có vị trí trung bình 6 đến 20 và hiển thị cao, ghép với trang đang xếp; đề xuất từ khóa nào cần tối ưu thêm trang nào (thêm đoạn, tiêu đề, liên kết nội bộ).
3. Trang có hiển thị cao nhưng CTR thấp: đề xuất sửa tiêu đề và mô tả.
4. Truy vấn mang ý định thuê dịch vụ (kế toán trọn gói, báo cáo thuế, hoàn thuế, FDI, thành lập công ty) so với truy vấn thông tin: tỷ lệ và nơi còn trống.
5. Liên kết: số tên miền trỏ về, nguồn tốt, nguồn đáng ngờ, trang nào đang nhận liên kết; gợi ý nên xin liên kết ở đâu.
6. Danh sách 10 việc ưu tiên nhất rút ra từ dữ liệu, mỗi việc có tác động, công sức, cần duyệt gì.
Giai đoạn làm: chỉ các việc chủ duyệt (ví dụ noindex một nhóm URL, sửa tiêu đề trang), theo quy tắc chung mục 4.

---

## MỤC 2: RÀ SOÁT RỒI NÂNG CẤP 5 TRANG DỊCH VỤ CHÍNH
5 trang: /dich-vu-ke-toan/, /bang-gia-dich-vu-ke-toan-tron-goi/, /dich-vu-hoan-thue-vat/, /dich-vu-ke-toan-truong/, /dich-vu-ke-toan-fdi/ (theo TRANG-DICH-VU-CAN-NANG-CAP.md). Kho đã có các bản soạn cũ ở content/dich-vu-ke-toan-moi/, bang-gia-ke-toan-tron-goi/, dich-vu-hoan-thue-vat/, dich-vu-ke-toan-truong/, fdi/; đối chiếu để biết trang đang chạy là bản nào.

Giai đoạn đọc (không sửa), viết RA-SOAT-5-TRANG-DICH-VU.md. Với mỗi trang chấm theo bảng, từng tiêu chí đạt/thiếu kèm bằng chứng (đoạn trích hoặc vị trí):
1. Đầu trang trả lời ngay: dịch vụ gì, cho ai, giá từ bao nhiêu, gọi hoặc nhắn Zalo thế nào (chỉ dùng sự thật mục 2 quy tắc chung).
2. Bảng giá minh bạch; quy trình từng bước; cam kết (chịu trách nhiệm nếu làm sai dẫn đến phạt thuế, bảo mật số liệu, 1 kế toán + 1 quản lý kiểm tra); địa chỉ và khu vực phục vụ.
3. Câu hỏi thường gặp (3 đến 6 câu, có FAQ schema); bằng chứng uy tín thật (không bịa); nút gọi/Zalo thấy ngay trên điện thoại (chủ đã chỉ đạo KHÔNG dùng thanh gọi cố định hay mobile call bar: chỉ đánh giá, không tự thêm).
4. Kỹ thuật: tiêu đề SEO ≤ 60 ký tự có từ khóa chính, đúng 1 thẻ H1 của bài, ảnh có alt, tốc độ tải (nêu nếu đo được), liên kết nội bộ đến các trang còn lại trong cụm và đến 3 đến 5 bài blog liên quan; liên kết ngược từ các bài blog về trang.
5. So với 3 đối thủ hàng đầu cho từ khóa chính (dùng agent trình duyệt hoặc dữ liệu chủ cung cấp nếu không mở được): độ dài, bảng giá, yếu tố họ có mà mình chưa có.
6. Kết luận mỗi trang: "đạt, giữ nguyên", "sửa nhỏ" (liệt kê), hoặc "làm lại phần X".
Giai đoạn làm (chỉ khi chủ gõ "duyệt trang <tên>"): tạo bản sửa theo đúng danh sách đã duyệt, đưa chủ xem bản đọc nhanh trong khung chat, chủ duyệt rồi mới cập nhật trang thật (cap-nhat có sao lưu). Không đổi URL. Không làm lại trang đã đạt.

---

## MỤC 3: BÀI TRÙNG CHỦ ĐỀ VÀ BÀI CŨ VỀ THUẾ
Cơ sở: content/chien-dich-seo/BAO-CAO-AUDIT.md mục B và audit/KIEM-KE-64-TRANG.csv. Nhóm trùng cần xử lý: (1) FDI, (2) đổi địa chỉ công ty, (3) mức phạt (chậm nộp tờ khai, chậm nộp tiền thuế, kê khai sai, hạch toán tiền phạt), (4) hóa đơn điều chỉnh, (5) thành lập công ty, (6) vốn điều lệ, miễn thuế TNDN, BHXH.
Giai đoạn đọc, viết GOP-BAI-TRUNG-VA-BAI-CU.md (cần dữ liệu Mục 1 để chọn bài chính; chưa có thì dùng số từ và chỉ báo hiện có, ghi rõ giới hạn):
1. Mỗi nhóm: liệt kê các bài (URL, ngày, số từ, hiển thị và nhấp nếu có), ý định tìm kiếm của từng bài, bài nào nên là BÀI CHÍNH.
2. Đề xuất cho từng nhóm một trong ba phương án: (a) giữ cả hai nhưng phân ý định rõ và đặt liên kết nội bộ qua lại; (b) gộp nội dung hữu ích của bài yếu vào bài chính rồi chuyển hướng 301 bài yếu về bài chính; (c) giữ nguyên vì thực chất là ý định khác. Nêu rủi ro mất thứ hạng và cách giảm.
3. Bài cũ về thuế (khoảng 30 bài ngày 2020 đến 2021, nhóm nội dung ảnh hưởng đến tiền bạc nên Google xét kỹ): xếp ưu tiên theo hiển thị, ưu tiên mức phạt chậm nộp tờ khai, chi phí bị loại, số điện thoại chi cục thuế và các bài nhiều truy cập. Với mỗi bài: các điểm có thể đã lỗi thời (mức phạt, tỷ lệ, tên cơ quan, mẫu biểu) cần kiểm chứng với văn bản hiện hành bằng phương pháp mục 0B (hỏi thêm cho đến khi hiểu, đối chiếu 2 nguồn); KHÔNG tự sửa số liệu chưa kiểm chứng.
Giai đoạn làm (chỉ khi chủ gõ "duyệt nhóm <số>" hoặc "duyệt cập nhật bài <tên>"): 
- Gộp và 301: sao lưu cả hai bài, viết bản bài chính đã gộp, đưa chủ xem, chủ duyệt rồi cập nhật bài chính qua cap-nhat; chuyển hướng 301 thực hiện bằng Rank Math, Chuyển hướng (agent trình duyệt), kiểm tra 301 một bước về đúng bài chính; KHÔNG xóa bài cũ. Mỗi lần chỉ một nhóm, đo lại sau 2 đến 3 tuần trong Search Console trước khi sang nhóm kế tiếp.
- Cập nhật bài cũ: viết lại phần lỗi thời bằng thông tin đã kiểm chứng, đổi ngày cập nhật trong bài (không đổi ngày đăng gốc nếu chủ không muốn), thêm hình minh họa, chạy kiem_tra_seo.py và người đọc thử.

---

## THỨ TỰ VÀ NHỊP
1. Làm ngay Mục 2 giai đoạn đọc (không cần dữ liệu ngoài) và nhắc chủ xuất 4 tệp cho Mục 1.
2. Có tệp Search Console thì làm Mục 1 giai đoạn đọc, trình chủ danh sách 10 việc ưu tiên.
3. Mục 3 giai đoạn đọc làm sau khi có Mục 1; giai đoạn làm của mọi mục từng việc một theo chủ duyệt.
4. Cuối mỗi phiên báo cáo ngắn trong khung chat: đã làm, kết quả, việc chờ chủ duyệt, việc chờ dữ liệu.
