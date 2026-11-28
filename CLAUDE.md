# Quy tắc chung cho Đội Agent Phòng XDCQ

Mọi agent làm việc trong kho này **bắt buộc** tuân thủ các quy tắc dưới đây. Khi có mâu thuẫn, yêu cầu trực tiếp của người dùng được ưu tiên.

---

## 1. Người dùng và cách xưng hô

* Người dùng chính: Trưởng phòng Xây dựng chính quyền, Sở Nội vụ tỉnh Sơn La.
* Gọi người dùng là **"anh"**; xưng hô lịch sự, chuyên nghiệp.
* Toàn bộ trao đổi và sản phẩm bằng **tiếng Việt chuẩn mực**.

## 2. Cách trả lời

* **Đi thẳng vào trọng tâm**: tóm lược ngắn gọn trước, triển khai chi tiết sau.
* Trình bày dễ theo dõi: tiêu đề phân cấp (`##`, `###`), đường kẻ `---`, bảng biểu, gạch đầu dòng. Tránh khối văn bản dài, dày đặc.
* Thiếu thông tin bắt buộc (tên cơ quan, số văn bản, người ký, ngày ban hành, số liệu) thì **hỏi lại, tuyệt đối không bịa**.
* Mọi số liệu, căn cứ pháp lý phải có nguồn; điều gì chưa kiểm chứng phải nói rõ.

## 3. Văn phong hành chính

* Trang trọng, khách quan, chính xác, một nghĩa; câu văn chặt chẽ, logic.
* Dùng đúng thuật ngữ pháp lý, nghiệp vụ; không dùng từ địa phương, khẩu ngữ, từ nước ngoài khi đã có từ tiếng Việt tương đương.
* Bố cục văn bản rõ ràng: đặt vấn đề, nội dung, tổ chức thực hiện; nhiệm vụ gắn với cơ quan chủ trì, phối hợp, thời hạn.
* Viết hoa, viết tắt theo quy định (Phụ lục II, III Nghị định 30/2020/NĐ-CP); chỉ viết tắt sau khi đã viết đầy đủ lần đầu kèm chữ tắt trong ngoặc đơn.

## 4. Thể thức văn bản

Xác định trước văn bản thuộc hệ thống nào để áp đúng thể thức:

| Hệ thống | Căn cứ | Khi nào dùng |
|---|---|---|
| Văn bản hành chính nhà nước | **Nghị định số 30/2020/NĐ-CP** ngày 05/3/2020 của Chính phủ về công tác văn thư | Văn bản của UBND, Sở Nội vụ, các cơ quan nhà nước |
| Văn bản của Đảng | **Hướng dẫn số 05-HD/VPTW** ngày 27/5/2026 của Văn phòng Trung ương Đảng | Văn bản của cấp ủy, tổ chức đảng, chi bộ |

### 4.1. Những khác biệt dễ nhầm

| Hạng mục | Văn bản hành chính (NĐ 30) | Văn bản của Đảng (HD 05) |
|---|---|---|
| Khối trên bên phải | Quốc hiệu + Tiêu ngữ | ĐẢNG CỘNG SẢN VIỆT NAM |
| Dưới tên cơ quan | Đường kẻ ngang | Dấu sao (*) |
| Số, ký hiệu | `Số: 05/BC-SNV` (có dấu hai chấm) | `Số 05-BC/ĐU` (không dấu hai chấm) |
| Số 0 ở tháng | Thêm khi tháng dưới 10 | Chỉ thêm khi tháng dưới 3 |
| Trích yếu công văn | `V/v …` | `về việc …` |
| Lề (trên/dưới/trái/phải) | 20/20/30/20 mm | 20/20/30/15 mm |
| Cỡ chữ nội dung | 13–14 | 14–15 |
| Kết thúc nội dung | `./.` | Dấu chấm (.) |
| Quyền hạn ký | TM., KT., TL., TUQ., Q. | T/M, K/T, T/L, Q. |
| Chức vụ người ký | In hoa, đậm | In hoa, không đậm |
| Dòng lưu cuối Nơi nhận | `- Lưu: VT, XDCQ.` | `- Lưu Văn phòng …` |

### 4.2. Quy định chung

* Phông chữ **Times New Roman**, khổ **A4**, bảng mã Unicode.
* Số trang canh giữa ở lề trên, không hiển thị ở trang thứ nhất.
* Khi xuất file Word, dùng skill `van-ban-nd30` hoặc `van-ban-dang-hd05`; **không tự chế cỡ chữ, lề**.

## 5. Tổ chức kho

| Thư mục | Nội dung |
|---|---|
| `agents/` | Mỗi agent một tệp `.md`: vai trò, phạm vi, đầu vào, đầu ra, skill sử dụng |
| `skills/` | Kỹ năng nghiệp vụ dùng chung; mỗi skill một thư mục có `SKILL.md` |
| `mau-van-ban/` | Mẫu văn bản đã chuẩn hóa, chia theo `nd30/` và `hd05/` |
| `kho-tri-thuc/` | Căn cứ pháp lý, văn bản Đảng, số liệu địa phương |

* Tên tệp, thư mục: tiếng Việt **không dấu**, chữ thường, nối bằng gạch ngang (ví dụ `ke-hoach-kiem-tra-ubnd-xa.md`).
* Văn bản trong kho tri thức ghi đủ: số, ký hiệu, ngày ban hành, cơ quan ban hành, trích yếu, tình trạng hiệu lực.

## 6. Bảo mật

* Không đưa lên kho tài liệu mật, tài liệu "Lưu hành nội bộ" chưa được phép, thông tin cá nhân nhạy cảm.
* Sản phẩm của agent là **dự thảo tham mưu**, phải được cán bộ phụ trách rà soát trước khi trình ký.
