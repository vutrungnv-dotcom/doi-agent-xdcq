---
name: bo-sung-van-ban-thieu
description: Tự động tìm, xác minh và bổ sung vào kho tri thức (skill ho-so-snv-xdcq) những văn bản mà kho chưa có hoặc không tìm thấy. LUÔN dùng skill này khi anh Trung nhắc tới một văn bản (luật, nghị định, thông tư, nghị quyết, quyết định, kết luận, hướng dẫn, công văn, quy định của Đảng/Tỉnh ủy/UBND tỉnh...) mà các skill và tài liệu hiện có không có; khi anh nói "không tìm thấy văn bản", "kho chưa có", "tìm giúp văn bản số...", "văn bản mới ban hành", "cập nhật văn bản", "văn bản này còn hiệu lực không", "văn bản thay thế"; hoặc khi đang soạn báo cáo, kế hoạch, thẩm định, rà soát mà gặp căn cứ pháp lý chưa tra được. Dùng cả khi anh chỉ nói ngắn như "tìm NĐ mới về phụ cấp bản", "văn bản này thay bằng cái gì".
---

# Bổ sung văn bản thiếu – tự tra cứu, xác minh, cập nhật kho

## Mục đích
Khi một văn bản được nhắc tới nhưng **không có trong kho** (skill `ho-so-snv-xdcq`, các Project, lịch sử chat, file anh đã tải lên), skill này tự thực hiện chuỗi: **tìm → xác minh → ghi nhận → đóng gói cập nhật**, để lần sau không phải hỏi lại anh và không bị thiếu căn cứ.

## Nguyên tắc
1. **Tra kho trước, tra mạng sau, hỏi anh sau cùng.** Chỉ yêu cầu anh gửi file khi văn bản là nội bộ, không công khai (xem Bước 2).
2. **Không bịa số hiệu, ngày ban hành, điều khoản, mức tiền.** Không tìm được thì nói rõ đã tra những đâu, không suy đoán.
3. **Luôn kiểm tra hiệu lực.** Mọi văn bản được ghi vào kho phải có tình trạng: còn hiệu lực / hết hiệu lực / được sửa đổi, bổ sung bởi... / bị thay thế bởi...
4. **Văn bản mới thắng văn bản cũ.** Nếu bản mới mâu thuẫn nội dung trong kho, ghi rõ chỗ khác biệt để cập nhật.
5. **Chỉ lưu bản tóm lược**, không chép toàn văn. Trích nguyên văn rất ngắn khi cần chính xác tuyệt đối (số liệu, mức phụ cấp, thẩm quyền).
6. Không tự ghi vào bộ nhớ tài khoản; chỉ ghi vào file tham chiếu của skill, trừ khi anh yêu cầu rõ.

## Quy trình

### Bước 1 – Xác định văn bản cần tìm
Rút ra từ câu của anh: loại văn bản, số hiệu, ngày ban hành, cơ quan ban hành, trích yếu/chủ đề. Thiếu số hiệu thì tìm theo chủ đề + cơ quan + năm; không dừng lại để hỏi nếu còn tìm được.

### Bước 2 – Tra kho nội bộ (bắt buộc làm trước)
1. Đọc `ho-so-snv-xdcq/SKILL.md` và file tham chiếu liên quan; `grep` số hiệu/từ khóa trong `references/`.
2. Đọc `references/so-van-ban-bo-sung.md` của skill này (có thể đã bổ sung trước đó).
3. Kiểm tra `/mnt/user-data/uploads`, rồi `conversation_search` bằng số hiệu hoặc từ khóa nội dung.
4. Nếu thấy → dùng ngay, kết thúc. Nếu văn bản là **nội bộ Đảng/cơ quan, chưa công khai** (kết luận, chỉ đạo nội bộ, công văn mật/hạn chế...) và không thấy trong kho → xin anh file, không tìm mạng.

### Bước 3 – Tra cứu trên mạng
Dùng `web_search` (số hiệu trước, chủ đề sau), rồi `web_fetch` trang kết quả tốt nhất. Thứ tự ưu tiên nguồn xem `references/nguon-tra-cuu.md`. Mỗi văn bản thử tối đa 3–4 cách đặt truy vấn khác nhau (số hiệu đầy đủ; số hiệu rút gọn + năm; tên văn bản; cơ quan + chủ đề) trước khi kết luận "không tìm thấy".

### Bước 4 – Xác minh
Đối chiếu tối thiểu: số hiệu, ngày ban hành, cơ quan ban hành, ngày có hiệu lực, tình trạng hiệu lực, văn bản sửa đổi/thay thế. Gán mức xác minh:

| Mức | Ý nghĩa |
|---|---|
| **A** | Lấy từ nguồn chính thức (cổng của Chính phủ, cơ quan ban hành, CSDL quốc gia về văn bản pháp luật) |
| **B** | Lấy từ nguồn thứ cấp uy tín (thư viện pháp luật, báo chính thống), thông tin khớp ≥ 2 nguồn |
| **C** | Chỉ một nguồn thứ cấp hoặc thông tin chưa khớp – ghi "cần anh xác nhận" |

Mức C không được dùng làm căn cứ pháp lý trong văn bản soạn thảo mà không nhắc anh kiểm tra lại.

### Bước 5 – Ghi nhận vào kho
Chạy script ghi một bản ghi chuẩn vào `references/so-van-ban-bo-sung.md`:

```bash
python scripts/ghi_van_ban.py \
  --so-hieu "..." --ngay "dd/mm/yyyy" --co-quan "..." --trich-yeu "..." \
  --tinh-trang "Còn hiệu lực" --hieu-luc-tu "dd/mm/yyyy" \
  --thay-the "..." --muc-xac-minh A --nguon "https://..." \
  --gop-vao "hdkct-ban-tdp" --tom-luoc "3–6 ý chính, nêu rõ điều khoản then chốt"
```

`--gop-vao` là tên file tham chiếu của `ho-so-snv-xdcq` mà nội dung này nên hợp nhất vào (so-noi-vu-dang-uy, hdkct-ban-tdp, kpi-phong-xdcq, hop-dang-uy-2026, dan-van-dan-chu). Script tự thay bản ghi cũ nếu trùng số hiệu.

### Bước 6 – Đóng gói cập nhật
Thư mục skill đã cài đặt là chỉ đọc nên không tự sửa tại chỗ được. Vì vậy:
1. Sao chép skill sang `/tmp/`, giữ nguyên tên (`bo-sung-van-ban-thieu`).
2. Nếu văn bản mới làm thay đổi nội dung của `ho-so-snv-xdcq` (mâu thuẫn, thay thế, hết hiệu lực) → đồng thời soạn bản sửa file tham chiếu tương ứng, ghi ngày cập nhật, đóng gói lại với tên `ho-so-snv-xdcq`.
3. Đóng gói bằng `package_skill.py`, gửi file `.skill` qua `present_files` để anh bấm **Save skill**.
4. Gộp theo đợt: nếu một phiên tìm nhiều văn bản thì đóng gói **một lần** cuối phiên, không gửi nhiều gói.

## Cách báo cáo cho anh
Ngắn gọn, đi thẳng vào kết quả, theo mẫu:

**Đã bổ sung:** [tên + số hiệu] – [tình trạng hiệu lực] – mức xác minh [A/B/C]
* 3–5 ý chính liên quan trực tiếp việc anh đang làm
* Khác biệt so với nội dung đang có trong kho (nếu có)
* Nguồn: [link]

**Chưa tìm thấy:** liệt kê văn bản, các cách đã tra, đề nghị anh gửi file hoặc cung cấp thêm số hiệu/ngày.

Sau đó tiếp tục ngay công việc anh đang yêu cầu (soạn báo cáo, rà soát...), không dừng ở khâu tra cứu.

## Lưu ý riêng
* Văn bản của Đảng: ưu tiên nguồn của các cơ quan Đảng; thể thức trích dẫn theo skill `van-ban-dang-hd05`. Văn bản hành chính nhà nước: theo `van-ban-nd30`.
* Văn bản quy phạm pháp luật cấp tỉnh: khi cần rà soát, chuyển sang skill `ra-soat-van-ban-quy-pham-phap-luat`.
* Với các văn bản mới ban hành gần đây (sau mốc hiểu biết của Claude), **bắt buộc tra mạng**, không trả lời theo trí nhớ.
* Khi anh nói "cập nhật kho" mà không nêu văn bản cụ thể: đọc `so-van-ban-bo-sung.md`, liệt kê các bản ghi chưa hợp nhất, rồi đề nghị gộp.
