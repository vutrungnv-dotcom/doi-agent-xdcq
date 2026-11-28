# KHUNG NỘI DUNG & CODE MẪU TỪNG LOẠI VĂN BẢN

Mọi mẫu dưới đây đều bắt đầu bằng:
```python
import hd05_engine as E
doc = E.tao_van_ban(
    tieu_de_dia_danh_ngay=E.ngay_thang("Sơn La", 5, 6, 2026),
    co_quan_cap_tren=None,                    # bỏ trống nếu không có cấp trên trực tiếp
    ten_co_quan="Tỉnh uỷ Sơn La",
    so_ky_hieu_=E.so_ky_hieu(12, "nghị quyết", "TU"),
    ten_loai="Nghị quyết",
    trich_yeu="về đẩy mạnh chuyển đổi số trong hoạt động của cấp uỷ các cấp",
)
```
Tham số tuỳ chọn của `tao_van_ban()`:

| Tham số | Dùng để |
|---|---|
| `tac_gia="của Ban Thường vụ Thành uỷ"` | dòng tác giả trong khối tên loại (II.5.1.1) |
| `cong_van=True` | công văn — không có tên loại |
| `muc_khan="KHẨN"` | KHẨN / THƯỢNG KHẨN / HOẢ TỐC (ô 10) |
| `do_mat="MẬT"` | dấu chỉ mức độ mật — HD 05 **không quy định ô riêng**, vị trí theo pháp luật về bảo vệ bí mật nhà nước; engine đặt dưới số & ký hiệu và in cảnh báo để kiểm lại với văn thư |
| `du_thao="Dự thảo lần 2"` | chỉ dẫn dự thảo (ô 11b) |
| `pham_vi_luu_hanh="TÀI LIỆU HỘI NGHỊ"` | chỉ dẫn phạm vi lưu hành (ô 11a) |
| `kinh_gui=[...]` / `kinh_trinh=[...]` | công văn / tờ trình |
| `in_hai_mat=True` | IV.4.2 — mặt sau đảo lề (trái 15, phải 30) |
| `co_noi_dung=15`, `dan_dong_pt=22` | chọn cỡ chữ nội dung 14 hoặc 15; dãn dòng 18-22 pt |
| `chu_de=`, `chu_de_ghi_chu=` | báo cáo chính trị trình đại hội — xem mục 18 |

Kết thúc luôn bằng `E.noi_nhan_va_chu_ky(...)` rồi `E.luu_file(doc, "…")`.

---

## 1. NGHỊ QUYẾT (NQ)
Cấp uỷ ban hành để quyết định chủ trương, nhiệm vụ lớn. Đề ký **T/M**.

```
I- TÌNH HÌNH VÀ NGUYÊN NHÂN
II- QUAN ĐIỂM, MỤC TIÊU
   1. Quan điểm
   2. Mục tiêu tổng quát
   3. Chỉ tiêu chủ yếu đến năm …
III- NHIỆM VỤ, GIẢI PHÁP
IV- TỔ CHỨC THỰC HIỆN
```
```python
E.muc_la_ma(doc, "I", "Tình hình và nguyên nhân")
E.doan(doc, "…")
E.de_muc(doc, "1. Quan điểm"); E.doan(doc, "…")
E.diem(doc, "a", "…")   # hoặc E.diem(doc, 5, "…") → "đ)" 
```

## 2. QUYẾT ĐỊNH (QĐ)
Thành lập, kiện toàn, ban hành văn bản kèm theo, khen thưởng, kỷ luật, chuẩn y. Có **căn cứ**, kết cấu theo **Điều**.

```python
E.can_cu(doc, [
    "Điều lệ Đảng",
    "Quy chế làm việc của Ban Chấp hành Đảng bộ tỉnh khoá …",
    "Đề nghị của Ban Tổ chức Tỉnh uỷ tại Tờ trình số 15-TTr/BTCTU, ngày 10/6/2026",
])
E.dieu(doc, 1, "Thành lập Tổ công tác chuyển đổi số Tỉnh uỷ gồm các đồng chí có tên trong danh sách kèm theo.")
E.dieu(doc, 2, "Tổ công tác có nhiệm vụ …")
E.dieu(doc, 3, "Các cơ quan chuyên trách tham mưu, giúp việc Tỉnh uỷ và các đồng chí có tên tại Điều 1 chịu trách nhiệm thi hành Quyết định này.")
```
> Quyết định ban hành kèm quy chế/quy định: Điều 1 ghi "Ban hành kèm theo Quyết định này Quy chế …", sau đó dùng `E.phu_luc()` hoặc trang mới cho văn bản kèm theo.

## 3. QUY ĐỊNH / QUY CHẾ (QĐ / QC)
Kết cấu **Chương → Điều → Khoản → Điểm**.
```python
E.phan_chuong(doc, "Chương", "I", "Quy định chung")
E.dieu(doc, 1, "…", ten="Phạm vi điều chỉnh và đối tượng áp dụng")
E.khoan(doc, 1, "…")
E.diem(doc, "a", "…")
E.phan_chuong(doc, "Chương", "II", "Những quy định cụ thể")
E.phan_chuong(doc, "Chương", "III", "Tổ chức thực hiện")
```

## 4. CHỈ THỊ (CT)
Yêu cầu triển khai nhiệm vụ cấp bách. Mở đầu nêu tình hình, sau đó "Ban Thường vụ Tỉnh uỷ yêu cầu:" rồi đánh số 1, 2, 3…, kết thúc bằng nơi tổ chức thực hiện, theo dõi, báo cáo.

## 5. KẾT LUẬN (KL)
Ghi kết quả hội nghị/cuộc làm việc. Thường có dòng tác giả:
```python
doc = E.tao_van_ban(…, ten_loai="Kết luận",
    tac_gia="của Ban Thường vụ Thành uỷ",
    trich_yeu="về phát triển kinh tế tư nhân")
```
Khung: *"Tại hội nghị ngày …, sau khi nghe …, Ban Thường vụ … kết luận:"* → 1, 2, 3… → phân công thực hiện.

## 6. THÔNG TRI (TT)
Hướng dẫn, đôn đốc thực hiện nghị quyết, chỉ thị. Khung như chỉ thị nhưng nhấn vào cách làm.

## 7. CHƯƠNG TRÌNH (CTr) / KẾ HOẠCH (KH)
```
I- MỤC ĐÍCH, YÊU CẦU
II- NỘI DUNG (hoặc NỘI DUNG, TIẾN ĐỘ)
III- TỔ CHỨC THỰC HIỆN (phân công + kinh phí + chế độ báo cáo)
```
Bảng tiến độ dùng `E.bang(doc, [[...]], rong=[40, 240, 100, 87])`.

## 8. HƯỚNG DẪN (HD)
Kết cấu như chính HD 05: `Phần I` → `I-` → `1.` → `1.1.` → `a)`.
```python
E.phan_chuong(doc, "Phần", "I", "Hướng dẫn chung")
E.muc_la_ma(doc, "I", "Phạm vi điều chỉnh và đối tượng áp dụng")
E.de_muc(doc, "1. Phạm vi điều chỉnh"); E.diem(doc, "a", "…")
```

## 9. BÁO CÁO (BC)
```
I- KẾT QUẢ ĐẠT ĐƯỢC
II- HẠN CHẾ, NGUYÊN NHÂN
III- PHƯƠNG HƯỚNG, NHIỆM VỤ THỜI GIAN TỚI
IV- ĐỀ XUẤT, KIẾN NGHỊ
```

## 10. TỜ TRÌNH (TTr)
Có **"Kính trình"** đặt dưới tên loại và trích yếu; phần nơi nhận dòng đầu ghi **"Như trên"**.
```python
doc = E.tao_van_ban(…, ten_loai="Tờ trình",
    trich_yeu="về việc phê duyệt Đề án chuyển đổi số của Tỉnh uỷ giai đoạn 2026 - 2030",
    kinh_trinh=["Ban Thường vụ Tỉnh uỷ"])
# Khung: 1. Sự cần thiết → 2. Nội dung trình → 3. Đề xuất, kiến nghị
E.noi_nhan_va_chu_ky(doc, noi_nhan=["Như trên", …], luu="Lưu Văn phòng Tỉnh uỷ", …)
```

## 11. CÔNG VĂN (CV)
**Không có tên loại**; trích yếu nằm dưới số & ký hiệu; "Kính gửi" đặt chính giữa trang đầu.
```python
doc = E.tao_van_ban(…, cong_van=True,
    trich_yeu="về việc báo cáo kết quả tập huấn ứng dụng trí tuệ nhân tạo",
    kinh_gui=["Các đảng uỷ xã, phường trực thuộc Tỉnh uỷ"])
E.doan(doc, "Thực hiện …, đề nghị các đơn vị …")
E.doan(doc, "Nhận được Công văn này, đề nghị các cơ quan, đơn vị nghiêm túc triển khai thực hiện.")
E.noi_nhan_va_chu_ky(doc, noi_nhan=["Như trên", "Đồng chí Bí thư Tỉnh uỷ (để b/c)"], …)
```

## 12. THÔNG BÁO (TB)
Truyền đạt kết luận, kết quả. Khung: mở đầu nêu căn cứ/sự việc → nội dung thông báo (1, 2, 3…) → yêu cầu thực hiện.

## 13. BIÊN BẢN (BB)
Không có nơi nhận; **hai khối chữ ký**: người ghi biên bản **bên trái**, chủ trì hội nghị **bên phải**.
```python
E.ky_hai_ben(doc,
    ben_trai={"chuc_vu": "NGƯỜI GHI BIÊN BẢN", "ho_ten": "Trần Thị B"},
    ben_phai={"chuc_vu": "CHỦ TRÌ HỘI NGHỊ", "ho_ten": "Nguyễn Văn C"},
    # chỉ dùng khi KHÔNG được đóng dấu lên chữ ký người chủ trì:
    xac_nhan={"dong_dau": "Xác nhận chữ ký của đồng chí Nguyễn Văn C",
              "quyen_han": "T/L BAN THƯỜNG VỤ", "chuc_vu": "CHÁNH VĂN PHÒNG",
              "ho_ten": "Lê Văn D"})
```

## 14. VĂN BẢN CỦA ĐẠI HỘI
Tên cơ quan ban hành là **tên đại hội** (+ tên đoàn chủ tịch/đoàn thư ký/ban thẩm tra tư cách đại biểu/ban kiểm phiếu); ký hiệu cơ quan luôn là **ĐH**; số ghi liên tục từ 01 chung cho mọi tên loại từ phiên trù bị đến bế mạc.
```python
doc = E.tao_van_ban(
    tieu_de_dia_danh_ngay=E.ngay_thang("Sơn La", 8, 8, 2026),
    ten_co_quan="Đại hội đại biểu Đảng bộ tỉnh Sơn La lần thứ XVI\nĐoàn Chủ tịch",
    so_ky_hieu_=E.so_ky_hieu(3, "báo cáo", "ĐH"),
    ten_loai="Báo cáo", trich_yeu="kết quả thẩm tra tư cách đại biểu")
```
*(Tên cơ quan hai dòng: truyền `co_quan_cap_tren="Đại hội đại biểu Đảng bộ tỉnh Sơn La lần thứ XVI"` và `ten_co_quan="Đoàn Chủ tịch"` để dòng đầu không đậm, dòng sau đậm — đúng mẫu HD 05.)*

Đại hội **không có con dấu riêng** → thêm khối xác nhận chữ ký:
```python
E.ky_hai_ben(doc, ben_trai={"ho_ten": ""},
    ben_phai={"quyen_han": "T/M ĐOÀN CHỦ TỊCH", "ho_ten": "Nguyễn Văn A"},
    xac_nhan={"quyen_han": "T/L BAN THƯỜNG VỤ", "chuc_vu": "CHÁNH VĂN PHÒNG", "ho_ten": "…"})
```
Riêng **nghị quyết đại hội** do bí thư/phó bí thư cấp uỷ xác nhận: `xac_nhan={"quyen_han": "T/M TỈNH UỶ", "chuc_vu": "BÍ THƯ", "ho_ten": "…"}`.

## 14b. VĂN BẢN LIÊN CƠ QUAN
II.7.1.4.g — ghi **đầy đủ chức vụ + tên cơ quan**; cơ quan **chủ trì ở phía PHẢI**. Chức vụ nhiều dòng thì cách nhau bằng `\n`:
```python
E.ky_hai_ben(l,
   ben_trai={"chuc_vu": "GIÁM ĐỐC\nCÔNG AN TỈNH", "ho_ten": "Trần Văn M"},
   ben_phai={"quyen_han": "T/M UỶ BAN KIỂM TRA",
             "chuc_vu": "CHỦ NHIỆM\nUỶ BAN KIỂM TRA TỈNH UỶ", "ho_ten": "Lê Thị N"})
```

## 15. PHỤ LỤC
```python
E.phu_luc(doc, "1", "danh mục biểu mẫu kèm theo Quy định",
          "(Kèm theo Quy định số 09-QĐ/ĐU, ngày 20/10/2026 của Đảng uỷ phường Bến Thành)")
```
Sang trang mới, số trang của phụ lục bắt đầu lại từ 1 và ẩn ở trang đầu phụ lục. Nhớ **đóng dấu treo** lên trang đầu phụ lục (trùm một phần tên phụ lục) khi in; **dấu giáp lai** đóng giữa mép phải các trang, mỗi khuôn tối đa 5 tờ.

⚠ Văn bản chỉ có **một** phụ lục thì **không ghi số thứ tự** — truyền `so=""`. Từ hai phụ lục trở lên mới đánh số Ả-rập.

**Văn bản ban hành kèm theo** (quy chế, quy định kèm quyết định) — HD 05 không quy định riêng, trình bày tương tự phụ lục:
```python
E.van_ban_kem_theo(doc, "Quy chế", "làm việc của Ban Chấp hành Đảng bộ tỉnh khoá XVI",
    "(Ban hành kèm theo Quyết định số 21-QĐ/TU, ngày 09/3/2027 của Ban Chấp hành Đảng bộ tỉnh)")
```

**Bảng, biểu rộng** — IV.4.3 cho phép trình bày theo chiều ngang trang; vùng trình bày khi đó là **252 mm**, `E.bang()` tự lấy đúng chiều rộng:
```python
E.trang_ngang(doc)          # mở trang A4 ngang, vẫn hiện số trang
E.bang(doc, du_lieu)        # không truyền rong= thì engine tự chia đều 252 mm
```

## 16. BẢN SAO
```python
E.phan_ban_sao(doc, co_quan_sao="Văn phòng Tỉnh uỷ Lào Cai", so_ban_sao=7,
    hinh_thuc_sao="Sao y",              # Sao y | Sao lục | Trích sao
    dia_danh_ngay_sao=E.ngay_thang("Lào Cai", 9, 7, 2026),
    noi_nhan_ban_sao="Các chi bộ trực thuộc",
    quyen_han="T/L BAN THƯỜNG VỤ", chuc_vu="CHÁNH VĂN PHÒNG", ho_ten="Hoàng Văn G")
```
Engine vẽ khung dấu đúng **80 × 50 mm, chữ và khung màu đỏ** như mẫu Phụ lục 3; khi phát hành vẫn phải đóng dấu cơ quan sao trùm **1/3 chữ ký** người ký sao về bên trái.

**Chữ ký số** (II.7.2.2 — màu xanh, .png nền trong suốt, canh giữa chức vụ và họ tên):
```python
E.noi_nhan_va_chu_ky(doc, …, chu_ky_anh="chuky.png")
E.ky_hai_ben(doc, ben_trai={…, "chu_ky_anh": "ky1.png"}, ben_phai={…, "chu_ky_anh": "ky2.png"})
```
Con dấu cơ quan (.png đỏ, trùm 1/3 chữ ký) do hệ thống ký số hoặc văn thư đóng — engine không tự chèn.

## 17. THÀNH PHẦN CUỐI TRANG
```python
E.chan_trang_cuoi(doc, lien_he="Số 1, Đường Tô Hiệu, phường Tô Hiệu, tỉnh Sơn La; "
                               "điện thoại: 0212.3852.115; email: vptu@sonla.dcs.vn")
E.chan_trang_cuoi(doc, khong_pho_bien=True, chan_trang=True)   # văn bản 01 trang
```
`chan_trang=False` (mặc định) đặt cuối dòng chảy nội dung — luôn in đúng một lần. `chan_trang=True` đặt vào chân trang đúng khoảng cách mép dưới nhưng áp cho **mọi trang của section**, chỉ dùng cho văn bản 01 trang.

---

## 18. BÁO CÁO CHÍNH TRỊ TRÌNH ĐẠI HỘI (II.5.1.2)
Có thể ghi **chủ đề đại hội** thay cho tên loại và trích yếu:
```python
doc = E.tao_van_ban(
    tieu_de_dia_danh_ngay=E.ngay_thang("Hà Nội", 15, 1, 2027),
    ten_co_quan="Ban Chấp hành Trung ương",
    so_ky_hieu_=E.so_ky_hieu(1, "báo cáo", "TW"),
    chu_de="Dưới lá cờ vẻ vang của Đảng, chung sức, đồng lòng\nthực hiện thắng lợi các mục tiêu phát triển đất nước",
    chu_de_ghi_chu="(Báo cáo của Ban Chấp hành Trung ương Đảng khoá XIII\ntrình Đại hội đại biểu toàn quốc lần thứ XIV của Đảng)")
```
Ngắt dòng chủ đề bằng `\n` để canh cân đối. Báo cáo chính trị, báo cáo kiểm điểm của ban chấp hành, báo cáo công tác nhân sự do **bí thư cấp uỷ ký** (II.7.1.4.b.v).

## VĂN PHONG VĂN BẢN CỦA ĐẢNG

- Trang trọng, ngắn gọn, không hoa mỹ, không emoji, không gạch đầu dòng tuỳ tiện trong đoạn văn.
- Xưng hô: **"đồng chí"** với cán bộ, đảng viên; chủ ngữ là tên cơ quan ("Ban Thường vụ Tỉnh uỷ yêu cầu…").
- Câu chỉ đạo dùng: *yêu cầu, giao, đề nghị, phân công, thống nhất, kết luận, chỉ đạo, quán triệt, triển khai thực hiện*.
- Viện dẫn văn bản lần đầu ghi đủ tên loại, số, ký hiệu, ngày tháng năm, cơ quan ban hành và trích yếu; lần sau chỉ ghi tên loại + số, ký hiệu.
- Kết thúc: *"… chịu trách nhiệm thi hành …"* (quyết định), *"Nhận được Công văn này, đề nghị …"* (công văn), *"… báo cáo Ban Thường vụ Tỉnh uỷ xem xét, quyết định."* (tờ trình).
- **Không bịa** tên cơ quan, số văn bản, tên người ký, ngày tháng — thiếu thì hỏi lại.
