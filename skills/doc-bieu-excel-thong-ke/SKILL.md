---
name: doc-bieu-excel-thong-ke
description: Đọc, đếm, tổng hợp và đối chiếu số liệu trong biểu thống kê Excel (.xlsx) dạng dòng cha - dòng con, nhất là biểu thôn, bản, tiểu khu, tổ dân phố theo xã, phường; biểu sắp xếp, hợp nhất đơn vị; biểu có dòng TOÀN TỈNH. LUÔN dùng skill này khi người dùng tải lên file Excel và yêu cầu đọc kỹ, đếm số lượng, phân loại theo ngưỡng số hộ hoặc nhân khẩu, lập bảng thống kê, rà soát số liệu, đối chiếu với báo cáo, hoặc khi người dùng nói số em đếm bị sai lệch. Dùng cả khi người dùng chỉ nói ngắn như đọc biểu này, đếm giúp anh, bao nhiêu bản dưới 150 hộ.
---

# Đọc và đối chiếu biểu thống kê Excel

Skill này tồn tại vì một sai sót thật: đếm **315** bản xã dưới 150 hộ trong khi số đúng là **314**. Nguyên nhân là biểu có bản được hợp nhất từ hai bản cũ, số hộ và nhân khẩu của bản cũ thứ hai nằm ở dòng nguồn kế tiếp (ô tên kết quả để trống). Em chỉ đọc dòng đầu nên thiếu 108 hộ và bản đó bị xếp nhầm nhóm.

**Nguyên tắc chính: không báo cáo một con số nào khi chưa đối chiếu tổng khớp.**

## Quy trình bắt buộc

1. **Liệt kê sheet** và chọn sheet chuẩn. Các sheet khác thường là bản làm việc cũ (tổng khác nhau). Nói rõ với người dùng sheet nào được dùng, sheet nào bỏ qua.
2. **Xem 25 dòng đầu** (tiêu đề, dòng TOÀN TỈNH, 1-2 xã mẫu) để hiểu cấu trúc cột trước khi viết mã.
3. **Chạy script đối chiếu** thay vì tự viết mã đọc:
   ```bash
   python /mnt/skills/user/doc-bieu-excel-thong-ke/scripts/doi_chieu_bieu.py FILE.xlsx --sheet "BIỂU TỔNG" --nguong "xa:150,350;phuong:300,450"
   ```
   Đường dẫn skill có thể khác tùy nơi cài; dùng `find / -name doi_chieu_bieu.py 2>/dev/null` nếu không thấy. Cột mặc định theo mẫu biểu Phụ lục II (B xã, C trước, D sau, E giảm, F hộ, G nhân khẩu). Biểu khác cột thì chỉnh bằng các tham số `--cot-*`.
4. **Đọc phần "ĐỐI CHIẾU" của kết quả.** Phải ĐẠT: tổng các bản bằng dòng xã, tổng các xã bằng dòng TOÀN TỈNH, số bản đếm được bằng số khai báo, trước trừ sau bằng giảm. Nếu có điểm lệch, **không được bỏ qua**: dùng `--dump "<tên xã>"` để xem từng dòng, tìm dòng gây lệch rồi mới tiếp tục.
5. **Xử lý phần "dòng nguồn có số liệu riêng"** mà script cảnh báo: đây chính là chỗ dễ sót. Xác nhận bằng mắt một vài trường hợp.
6. **Soát bản sát ngưỡng** (±1 so với ngưỡng, ví dụ 149, 150, 151 hộ). Xác định ngưỡng là "dưới 150" hay "từ 150 trở xuống" theo văn bản pháp lý đi kèm, không tự quy ước.
7. **Chỉ khi đối chiếu đạt mới trả lời**, kèm một câu nêu các phép kiểm tra đã làm.

## Các bẫy đã gặp trong biểu thôn, bản, TDP

| Bẫy | Cách xử lý |
|---|---|
| Số hộ, nhân khẩu của bản hợp nhất nằm ở **dòng nguồn thứ hai** (ô tên kết quả trống) | Cộng dồn vào bản kết quả ngay trước, script đã làm |
| Nhiều ô số lưu dạng chữ (`'27'`, `'1.234'`) | Ép về số trước khi cộng, so sánh |
| **Cột đánh dấu có sẵn** ("dưới 150", "150-350") thiếu, sai | Không dùng để đếm; tính lại từ số hộ. Lần này cột đánh dấu chỉ có 299 dấu, thiếu 15 so với 314 |
| Nhiều sheet có tổng khác nhau (2.233 / 2.016 / 385) | Chỉ dùng sheet chuẩn, nêu rõ |
| Xã và phường dùng ngưỡng khác nhau (xã 150/350, phường 300/450) | Phân loại tách theo tiền tố "Phường" |
| Cột "Giữ nguyên", "Đổi tên", "Nhất trí" lẫn chữ lạ | Không dùng làm số liệu đếm nếu chưa soát |

## Khi người dùng nói "số này sai"

Người dùng thường có số đã kiểm chứng từ nguồn khác. Khi họ đưa số khác:
1. Không đếm lại theo cách cũ. **Tìm đúng bản ghi gây chênh** bằng cách so từng nhóm, từng xã, hoặc xem dòng lệch ở bước đối chiếu.
2. Giải thích nguyên nhân cụ thể (tên xã, tên bản, số dòng) và nhận lỗi nếu lỗi do cách đọc.
3. Cập nhật mọi số liên quan (bảng phân loại, số bản trung bình, số xã), không chỉ số bị hỏi.

## Mẫu trình bày kết quả

- Tóm tắt kết luận trước (số liệu chính).
- Bảng số liệu đã sửa.
- Mục "Kết quả kiểm tra": tổng bản, hộ, nhân khẩu khớp dòng TOÀN TỈNH; xã nào có dòng cộng dồn.
- Mục "Lưu ý": ô lưu dạng chữ, cột đánh dấu không đáng tin, sheet phụ.

Xem thêm `references/bai-hoc.md` để biết chi tiết vụ việc 314 / 315.
