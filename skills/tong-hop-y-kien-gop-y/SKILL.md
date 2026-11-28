---
name: tong-hop-y-kien-gop-y
description: Tổng hợp ý kiến góp ý của các cơ quan, đơn vị, địa phương, cá nhân vào dự thảo văn bản (nghị quyết, quyết định, kế hoạch, công văn, đề án, quy chế, báo cáo...) và lập BẢNG TIẾP THU, GIẢI TRÌNH ý kiến góp ý xuất Word (.docx) và Excel (.xlsx). Đọc toàn bộ công văn trả lời/email/biểu/ý kiến tại cuộc họp, tách từng ý kiến, gắn đúng điều khoản của dự thảo, gộp ý kiến trùng, phân loại, đề xuất hướng tiếp thu/không tiếp thu kèm lý do, thống kê đơn vị có ý kiến, thống nhất, chưa trả lời. HÃY DÙNG skill này khi anh nhắc tới 'tổng hợp ý kiến góp ý', 'bảng tiếp thu giải trình', 'tiếp thu ý kiến', 'giải trình ý kiến', 'lấy ý kiến dự thảo', 'ý kiến tham gia của các sở, ngành, xã, phường', 'phụ lục tổng hợp ý kiến', 'hoàn thiện dự thảo sau góp ý', kể cả khi anh chỉ nói ngắn 'tổng hợp góp ý giúp anh', 'các đơn vị trả lời rồi, làm bảng tiếp thu', 'xem đơn vị nào chưa có ý kiến'.
---

# TỔNG HỢP Ý KIẾN GÓP Ý → BẢNG TIẾP THU, GIẢI TRÌNH

Mục tiêu: biến một đống công văn/email/ý kiến rời rạc thành **một bảng tiếp thu, giải trình đúng thể thức, đối chiếu được, không sót ý kiến**, kèm số liệu thống kê để đưa vào tờ trình/báo cáo hoàn thiện dự thảo.

Nguyên tắc nền: **em đề xuất, anh quyết định.** Hướng xử lý em ghi là *đề xuất của cơ quan chủ trì soạn thảo* để anh duyệt; không tự coi là đã chốt.

## QUY TRÌNH 7 BƯỚC

```
B1. Thu thập đủ đầu vào                         (mục 1)
B2. Lập danh sách đơn vị + tình trạng trả lời   (mục 2)
B3. Tách từng ý kiến, gắn vị trí trong dự thảo  (mục 3)
B4. Gộp ý kiến trùng, phân loại                 (mục 4)
B5. Đề xuất hướng xử lý + viết giải trình       (mục 5, 6)
B6. Lập JSON → chạy script xuất Word + Excel    (mục 7)
B7. Soát 8 điểm, render xem ảnh, bàn giao       (mục 8)
```

## 1. ĐẦU VÀO CẦN CÓ

| Thành phần | Bắt buộc | Ghi chú |
|---|:---:|---|
| Dự thảo văn bản được góp ý (bản gửi lấy ý kiến) | ✅ | Để gắn đúng điều, khoản, điểm. Thiếu → hỏi, không đoán số điều |
| Các văn bản/ý kiến góp ý | ✅ | Công văn Word/PDF, email, biểu Excel, ghi chép họp |
| Công văn/văn bản xin ý kiến (có danh sách nơi nhận, thời hạn) | ⬜ | Là căn cứ lập danh sách đơn vị được hỏi ý kiến |
| Cơ quan chủ trì soạn thảo, tên dự thảo | ✅ | Hỏi nếu chưa rõ |

Trước khi hỏi anh bổ sung tài liệu, **kiểm tra kho `ho-so-snv-xdcq`** (văn bản căn cứ đã có sẵn).

Đọc file: docx → `pandoc -t plain --wrap=none`; pdf → `pdftotext -layout`; xlsx → pandas/openpyxl; ảnh/PDF scan → xem trực tiếp. Mọi file tải lên nằm ở `/mnt/user-data/uploads`.

## 2. DANH SÁCH ĐƠN VỊ VÀ TÌNH TRẠNG TRẢ LỜI

Từ nơi nhận của công văn xin ý kiến, lập danh sách đầy đủ, rồi gán mỗi đơn vị **một** trạng thái:

| Mã | Trạng thái | Khi nào |
|---|---|---|
| `co_gop_y` | Có góp ý cụ thể | Có ít nhất một ý kiến sửa, bổ sung, đề nghị |
| `thong_nhat` | Thống nhất, không có ý kiến khác | Văn bản trả lời nêu rõ thống nhất |
| `chua_tra_loi` | Chưa có văn bản trả lời | Có trong danh sách nơi nhận nhưng không có văn bản |
| `ngoai_han` | Trả lời ngoài thời hạn | Có văn bản nhưng sau thời hạn nêu trong công văn xin ý kiến |

**Không tự suy ra "quá hạn không trả lời coi như thống nhất".** Chỉ ghi như vậy nếu chính công văn xin ý kiến hoặc quy chế áp dụng có câu đó, và phải nêu rõ nguồn. Nếu không, chỉ ghi "chưa có văn bản trả lời".

Đơn vị trả lời nhưng không có trong danh sách nơi nhận → vẫn ghi nhận, đánh dấu "ngoài danh sách".

## 3. TÁCH Ý KIẾN VÀ GẮN VỊ TRÍ

- Mỗi **ý kiến nguyên tử** = một đề nghị/nhận xét về một vị trí. Một công văn có 5 đề nghị → 5 ý kiến.
- Ghi **vị trí trong dự thảo** đúng như bản dự thảo (VD "Điều 5, khoản 2, điểm b"; "Mục III.2"; "Căn cứ ban hành"; "Toàn văn bản"). Ý kiến chung chung → "Ý kiến chung".
- **Giữ sát ý của đơn vị**, tóm gọn nhưng không đổi nghĩa. Có đề nghị câu chữ cụ thể thì giữ nguyên câu chữ đó.
- Ghi **số, ký hiệu, ngày** văn bản góp ý của từng đơn vị trong trường `van_ban` để truy nguyên.
- Vị trí không tìm thấy trong dự thảo (đơn vị góp ý bản cũ?) → đặt `can_xac_nhan: true`, ghi chú rõ, không tự gán.

## 4. GỘP VÀ PHÂN LOẠI

**Gộp** các ý kiến cùng vị trí, cùng nội dung thành một dòng, `don_vi` liệt kê đủ tất cả đơn vị (không bỏ sót tên). Cùng vị trí nhưng khác chiều (đơn vị A đề nghị bỏ, đơn vị B đề nghị giữ) → **tách dòng**, giải trình đối chiếu cả hai.

**Nhóm ý kiến** (`nhom`): `noi_dung` (nội dung, quy phạm, thẩm quyền, chính sách) · `can_cu` (căn cứ pháp lý, viện dẫn) · `the_thuc` (thể thức, kỹ thuật trình bày) · `ky_thuat` (câu chữ, chính tả, viết tắt, số liệu) · `khac`.

## 5. ĐỀ XUẤT HƯỚNG XỬ LÝ

| `huong_xu_ly` | Dùng khi |
|---|---|
| `tiep_thu` | Ý kiến đúng, phù hợp quy định, sửa nguyên văn hoặc theo tinh thần |
| `tiep_thu_mot_phan` | Chấp nhận một phần, nêu rõ phần nào, phần nào không |
| `khong_tiep_thu` | Trái quy định cấp trên, vượt thẩm quyền, không khả thi, đã có quy định khác |
| `giai_trinh` | Đơn vị hiểu chưa đúng hoặc hỏi lại, cần giải thích, không sửa dự thảo |
| `chuyen_co_quan_khac` | Thuộc thẩm quyền cơ quan khác, ghi nhận để kiến nghị |
| `ghi_nhan` | Ý kiến thống nhất, không cần xử lý |

Mỗi dòng bắt buộc có **lý do** (nêu cơ sở cụ thể: điều khoản, thực tiễn, thẩm quyền). Không ghi chung chung kiểu "không phù hợp".

**Đối chiếu căn cứ pháp lý** (khi ý kiến hoặc lý do dựa vào văn bản khác):
1. Tra trước trong kho `ho-so-snv-xdcq`; thiếu thì dùng skill `bo-sung-van-ban-thieu`.
2. Chỉ ghi điều, khoản cụ thể sau khi **đã đọc nguyên văn**. Chưa đọc được → ghi "chưa kiểm chứng" vào `can_cu` và đặt `can_xac_nhan: true`.
3. Không bịa số hiệu, ngày ban hành, số điều.
4. Đề nghị của đơn vị mà dự thảo/văn bản gốc không cho phép → không tiếp thu, nêu đúng điều khoản giới hạn. Cần rà sâu hơn thì chuyển sang skill `tham-dinh-van-ban-hanh-chinh` hoặc `ra-soat-van-ban-quy-pham-phap-luat`.

Ý kiến cần anh quyết định chính sách (đánh đổi, ảnh hưởng nhiều đơn vị) → `can_xac_nhan: true`, ghi 2 phương án ngắn gọn trong `ghi_chu`.

## 6. VIẾT CÂU TIẾP THU, GIẢI TRÌNH

Văn phong hành chính, ngắn, nêu **đã làm gì ở đâu**. Mẫu câu và ví dụ → `references/mau-cau-giai-trinh.md`. Quy tắc:
- Tiếp thu → nêu rõ vị trí đã sửa và nội dung sau sửa (cột `noi_dung_chinh_sua`).
- Không tiếp thu → lý do + căn cứ, giọng trân trọng, không phủ định đơn vị.
- Script **tự in nhãn kết quả in đậm** ("Tiếp thu", "Không tiếp thu"...) ở đầu ô, nên trường `ly_do` **không lặp lại nhãn**: viết thẳng "Đã chỉnh sửa tại ...", "Nội dung này đã được quy định tại ...".
- Không dùng "em", không dùng lời nói thường, không viết tắt khi chưa có trong Phụ lục III Nghị định 30.

## 7. XUẤT FILE

Lập `y_kien.json` theo schema trong `references/schema.md`, rồi:

```bash
cd /home/claude/tong-hop-y-kien-gop-y/scripts
python3 build_bang_tiep_thu.py --input /home/claude/y_kien.json --outdir /mnt/user-data/outputs
```

Script tạo:
- `Bang_tiep_thu_giai_trinh.docx`: A4 ngang, Times New Roman, lề 20/20/30/20 mm, số trang ở lề trên ẩn trang 1, tiêu đề, thống kê, bảng chính, danh sách đơn vị chưa trả lời, mục cần anh xác nhận.
- `Tong_hop_y_kien_gop_y.xlsx`: 4 trang tính (Tổng hợp, Theo đơn vị, Thống kê, Cần xác nhận) để lọc, đếm, đối chiếu.

Script tự kiểm: ý kiến thiếu lý do, thiếu hướng xử lý, đơn vị trùng trạng thái, số liệu thống kê. Báo lỗi thì sửa JSON rồi chạy lại. **Không tự tay sửa file đầu ra.**

Thể thức văn bản kèm theo (tờ trình, báo cáo hoàn thiện dự thảo) → dùng skill `van-ban-nd30` hoặc `van-ban-dang-hd05`. Bảng này thường là **phụ lục** của văn bản đó.

## 8. SOÁT TRƯỚC KHI BÀN GIAO

1. Mọi văn bản góp ý đều có ít nhất một dòng, hoặc ghi `thong_nhat`.
2. Tổng ý kiến bằng tổng các nhóm xử lý trong bảng thống kê.
3. Không dòng nào thiếu lý do hoặc vị trí.
4. Tên đơn vị trong dòng gộp đủ, đúng chính tả (so với công văn gốc).
5. Mọi trích dẫn điều khoản đã đối chiếu nguyên văn hoặc đã ghi "chưa kiểm chứng".
6. Dòng đối lập cùng vị trí đã tách riêng, giải trình có đối chiếu hai phía.
7. Render PDF, xem ảnh: bảng không tràn, tiêu đề lặp đầu trang, không trang trống.
8. Danh sách "cần anh xác nhận" nêu rõ trong câu trả lời, kèm số lượng.

## 9. TRẢ LỜI ANH

Cấu trúc ngắn: **kết luận số liệu trước** (X đơn vị được hỏi, Y có ý kiến, Z ý kiến: a tiếp thu, b một phần, c không tiếp thu...), sau đó bảng các ý kiến **cần anh quyết định**, rồi file đính kèm bằng `present_files`. Không dán lại toàn bảng vào câu trả lời.
