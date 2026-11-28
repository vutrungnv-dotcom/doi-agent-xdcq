---
name: "tham-dinh-van-ban-hanh-chinh"
description: "Thẩm định, rà soát dự thảo văn bản hành chính (công văn hướng dẫn, kế hoạch, tờ trình…) đối chiếu từng điều khoản với văn bản pháp luật cấp trên, thẩm định hồ sơ trình ký, xuất bảng kết quả mẫu và bản dự thảo chỉnh sửa bôi đỏ."
---

# Thẩm định văn bản hành chính

Quy trình thẩm định một dự thảo văn bản hành chính (đặc biệt là công văn hướng dẫn thực hiện một văn bản pháp luật) theo hướng: **đúng căn cứ – đúng thẩm quyền – không vượt quy định – khả thi – đúng thể thức – đủ hồ sơ**.

## Nguyên tắc bắt buộc

1. **Không kết luận khi chưa có văn bản gốc.** Chỉ coi một viện dẫn là "đúng" khi đã đọc nguyên văn điều, khoản được viện dẫn. Nếu chỉ có bài báo, tóm tắt hoặc kết quả tìm kiếm, ghi rõ "chưa kiểm chứng" và đề nghị người dùng gửi file văn bản gốc (docx/pdf). Không suy đoán nội dung điều khoản, số hiệu, ngày ban hành.
2. **Không vượt thẩm quyền của văn bản hướng dẫn.** Công văn hướng dẫn chỉ giải thích, tổng hợp, chỉ đạo tổ chức thực hiện; không được đặt thêm quy phạm mới (nghĩa vụ, thủ tục, điều kiện, thời hạn) mà văn bản cấp trên không có, cũng không thu hẹp hay mở rộng quy định.
3. **Trung thực về giới hạn.** Nếu một nguồn tra cứu không mở được hoặc người dùng từ chối, nêu rõ và không dùng nguồn đó; không lách bằng cách khác (curl, bản lưu trữ…). Nếu phát hiện kết luận trước đây của mình sai khi có thêm tài liệu, nêu rõ và rút lại.
4. Xưng "em", gọi người dùng là "anh"; văn phong hành chính, đi thẳng trọng tâm: kết luận ngắn trước, chi tiết sau; trình bày bằng tiêu đề phân cấp, bảng, gạch đầu dòng.

## Quy trình

### Bước 1. Tiếp nhận và đọc dự thảo
- Đọc toàn văn: `pandoc -t plain --wrap=none file.docx` (docx) hoặc `pdftotext -layout file.pdf -` (pdf).
- Lập danh sách: (a) văn bản pháp luật được viện dẫn (tên, số hiệu, ngày, điều/khoản); (b) từng nội dung, hướng dẫn, con số, thời hạn, nghĩa vụ mà dự thảo nêu; (c) phần trích dẫn nguyên văn.

### Bước 2. Thu thập văn bản căn cứ
- Ưu tiên file người dùng cung cấp. Nếu chưa có: WebSearch/WebFetch (Công báo, cổng thông tin Chính phủ/bộ, thuvienphapluat.vn, luatvietnam.vn…). Ghi nguồn.
- Văn bản chỉ tìm được ở dạng tóm tắt: đánh dấu "chưa kiểm chứng" và yêu cầu bản gốc.
- Nếu tra cứu thất bại: dừng phần đó, báo rõ, đề nghị người dùng gửi file. Chỉ dùng AskUserQuestion khi thật sự cần quyết định của người dùng.

### Bước 3. Đối chiếu từng điều khoản
Lập bảng cho **mọi** viện dẫn và nội dung: Nội dung dự thảo | Quy định tại văn bản gốc (điều, khoản, trích ngắn) | Kết quả (Đúng / Đúng nhưng cần lưu ý / Viện dẫn chưa khớp / Vượt quy định / Chưa kiểm chứng).

Các điểm phải kiểm tra:
1. **Số hiệu, ngày, tên văn bản, số điều/khoản/điểm** có khớp không. Văn bản sửa đổi bổ sung phải nêu đủ (ví dụ luật được sửa đổi bởi nhiều luật thì nêu đủ các luật).
2. **Trích dẫn nguyên văn**: so từng câu, từng khoản, kể cả cụm từ nhỏ.
3. **Điều khoản được viện dẫn có thực sự quy định nội dung mà dự thảo gán cho nó không** (lỗi hay gặp: viện dẫn điều chỉ nêu nguyên tắc chung để đặt ra một nghĩa vụ/trình tự cụ thể).
4. **Nội dung mới do dự thảo tự đặt**: những câu như "không gia hạn", "không chỉ định nối tiếp", "phải đối chiếu tại hai thời điểm"… nếu văn bản gốc không có thì phân loại là suy luận/hướng dẫn thêm; đề xuất diễn đạt lại theo hướng "đề nghị", "theo đó" hoặc nêu rõ cơ sở.
5. **Thẩm quyền của cơ quan ban hành**: đối chiếu điều khoản giao nhiệm vụ (ví dụ cơ quan chỉ "tham mưu UBND tỉnh" hay được "hướng dẫn" trực tiếp). Đề xuất cách viết "theo chức năng, nhiệm vụ được giao", "hướng dẫn nghiệp vụ" khi cần.
6. **Điều khoản chuyển tiếp và hiệu lực**: văn bản gốc có quy định chuyển tiếp không; dự thảo có vô tình áp dụng hồi tố không (ví dụ tính thời hạn từ ngày trước khi văn bản có hiệu lực); có khoảng trống cho đối tượng đặc biệt (người lâm thời, người đương nhiệm, trường hợp đã phát sinh trước hiệu lực). Không tự đặt quy định chuyển tiếp; hướng xử lý an toàn là yêu cầu địa phương báo cáo để cơ quan có thẩm quyền hướng dẫn.
7. **Phân biệt khái niệm dễ nhầm** (ví dụ thời hạn chỉ định lâm thời với nhiệm kỳ; tiêu chuẩn với tiêu chí ưu tiên).
8. **Cơ sở pháp lý của chính văn bản làm căn cứ** (ví dụ điều khoản giao UBND tỉnh quy định cụ thể) để bảo đảm chuỗi thẩm quyền hợp lệ.

### Bước 4. Đánh giá tính khả thi
Xét trên thực tiễn địa phương (vùng cao, thiếu nhân sự, năng lực cán bộ cấp xã…):
- Tiêu chuẩn/điều kiện có thực hiện được không, có tiêu chí xác định rõ không (tránh mỗi xã hiểu một kiểu).
- Thời hạn có đủ không, có cơ chế xử lý khi không đạt (bầu không thành, không có người đủ tiêu chuẩn…).
- Hậu quả thực tế với đối tượng đang đương nhiệm (nguy cơ miễn nhiệm hàng loạt nếu không có hướng dẫn bồi dưỡng).
- Có cần tham mưu sửa đổi văn bản cấp trên (ví dụ bổ sung ngoại lệ) thay vì để công văn hướng dẫn tự xử lý.

### Bước 5. Kiểm tra thể thức (Nghị định 30/2020/NĐ-CP)
Quốc hiệu, tiêu ngữ; tên cơ quan; số, ký hiệu (dự thảo có thể để trống); địa danh, ngày tháng; trích yếu "V/v"; "Kính gửi"; nội dung, cách đánh số phần/mục/điểm; kết thúc "./."; quyền hạn, chức vụ người ký (KT./TM.); nơi nhận (đủ đối tượng liên quan, ví dụ Mặt trận Tổ quốc khi liên quan bầu cử ở cơ sở); viết hoa, viết tắt. Đây là điểm kỹ thuật, không lẫn với lỗi nội dung.

### Bước 6. Thẩm định hồ sơ trình ký (khi người dùng cung cấp hoặc hỏi về hồ sơ)
Đối chiếu với quy chế làm việc/quy trình văn thư của cơ quan (nếu có); không tự đặt yêu cầu ngoài quy chế. Danh mục kiểm tra:

| STT | Thành phần hồ sơ | Nội dung kiểm tra |
|---|---|---|
| 1 | Tờ trình/phiếu trình | Nêu rõ sự cần thiết, căn cứ, nội dung chính, đề xuất; đúng người ký trình |
| 2 | Dự thảo văn bản | Bản cuối, đã chỉnh theo kết quả thẩm định; thể thức đúng |
| 3 | Văn bản căn cứ | Đủ, còn hiệu lực, đúng số hiệu, có bản gốc hoặc bản sao hợp lệ |
| 4 | Ý kiến của các đơn vị liên quan | Có đủ các đơn vị cần lấy ý kiến; có tổng hợp tiếp thu, giải trình |
| 5 | Ý kiến pháp chế/thẩm định (nếu quy chế yêu cầu) | Có ý kiến bằng văn bản; đã tiếp thu |
| 6 | Thẩm quyền ký | Đúng chức danh, đúng ủy quyền (KT./TM./TL.) |
| 7 | Nơi nhận | Đủ đối tượng; không thừa/thiếu |
| 8 | Độ khẩn, độ mật, thời hạn | Phù hợp nội dung |
| 9 | Phụ lục, biểu mẫu kèm theo | Đủ, khớp số liệu với nội dung |

Kết luận hồ sơ: **Đủ điều kiện trình ký / Chưa đủ (nêu rõ thành phần thiếu)**.

### Bước 7. Trình bày kết quả theo MẪU CỐ ĐỊNH
Luôn dùng đúng cấu trúc sau (bỏ mục nào không áp dụng thì ghi "Không áp dụng", không đổi thứ tự):

```
## PHIẾU KẾT QUẢ THẨM ĐỊNH

### I. Thông tin chung
| Tên văn bản | ... |
| Cơ quan soạn thảo | ... |
| Loại văn bản | ... |
| Văn bản căn cứ đã đối chiếu | (liệt kê; ghi rõ đã có bản gốc / chưa kiểm chứng) |
| Ngày thẩm định | ... |

### II. Kết luận nhanh
(2–4 câu: phù hợp / chưa phù hợp; đủ điều kiện ký chưa; số điểm cần chỉnh theo từng mức)

### III. Bảng đối chiếu
| STT | Nội dung dự thảo | Quy định tại văn bản gốc | Kết quả |

### IV. Các điểm cần chỉnh
| Mức | Vấn đề | Căn cứ | Đề xuất chỉnh sửa |
Mức: Nghiêm trọng (xử lý trước khi ký) / Quan trọng / Kỹ thuật – thể thức / Cần xác nhận

### V. Tính khả thi
| Nội dung | Nhận xét | Đề xuất |

### VI. Thẩm định hồ sơ trình ký
(bảng Bước 6; hoặc "Không áp dụng")

### VII. Việc còn lại trước khi ký
(danh sách: điểm chưa kiểm chứng, chỗ để trống, việc cần người dùng quyết định)
```

- Cuối câu trả lời hỏi ngắn gọn người dùng có muốn soạn bản chỉnh sửa (Bước 8) hoặc xuất phiếu thẩm định ra file Word không. Nếu cần xuất file, dùng skill docx (phiếu thẩm định) hoặc van-ban-nd30 (nếu là văn bản hành chính hoàn chỉnh), lưu vào `/mnt/user-data/outputs/`.
- Nếu có dùng kết quả tìm kiếm web, thêm mục "Sources:" ở cuối liệt kê liên kết.

### Bước 8. Soạn bản dự thảo chỉnh sửa (khi được yêu cầu)
- **Sửa trực tiếp trên file docx gốc** để giữ nguyên thể thức: dùng python-docx, sao chép định dạng run đầu của đoạn (font, cỡ chữ), viết lại đoạn cần sửa theo các đoạn nhỏ (segment), đặt màu đỏ (RGB FF0000) cho phần **sửa đổi, bổ sung**; phần giữ nguyên văn để màu đen; phần in nghiêng trong bản gốc giữ in nghiêng.
- Đoạn mới chèn bằng cách sao chép phần tử đoạn liền kề (`copy.deepcopy(p._p)`; `p._p.addnext`) rồi thay nội dung; ô "Nơi nhận" thêm dòng mới cùng cách và giữ cỡ chữ.
- Chỗ chưa có thông tin (ngày, số hiệu quyết định…) để dấu "…" bôi đỏ và nói rõ với người dùng.
- Nội dung bị thay thế/xóa: liệt kê trong câu trả lời (không cần gạch ngang trong file).
- Với điểm cần quyết định mà người dùng chưa chọn, soạn theo phương án an toàn nhất (ví dụ không tự đặt quy định chuyển tiếp, yêu cầu báo cáo xin ý kiến) và nói rõ giả định đã dùng.
- Ghi file vào `/mnt/user-data/outputs/`, chuyển sang PDF bằng soffice và xem lại ảnh trang để kiểm tra hiển thị (tô đỏ đúng, không lệch thể thức) rồi gửi bằng SendUserFile.
- Nhắc người dùng chuyển chữ đỏ về màu đen trước khi trình ký.

## Lỗi thường gặp cần soát (checklist nhanh)
- Viện dẫn điều/khoản không khớp nội dung được gán.
- Thiếu văn bản sửa đổi bổ sung trong phần căn cứ.
- Công văn đặt thêm nghĩa vụ, trình tự, thời hạn ngoài văn bản gốc.
- Áp dụng hồi tố hoặc bỏ sót khoảng trống chuyển tiếp.
- Điều kiện mơ hồ, không có tiêu chí xác định.
- Không có cơ chế xử lý khi không đạt/thất bại.
- Thẩm quyền ghi trong dự thảo rộng hơn thẩm quyền được giao.
- Thiếu đối tượng nhận văn bản liên quan.
- Hồ sơ thiếu ý kiến các đơn vị hoặc bảng tiếp thu, giải trình.
- Kết luận khi chưa có văn bản gốc.