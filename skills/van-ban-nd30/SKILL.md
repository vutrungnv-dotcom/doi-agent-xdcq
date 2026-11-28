---
name: van-ban-nd30
description: "Soạn VĂN BẢN HÀNH CHÍNH chuẩn thể thức Nghị định 30/2020/NĐ-CP, xuất file Word (.docx) chính xác từng milimet: Times New Roman, A4, lề 20/20/30/20mm, đủ 9 thành phần thể thức, đường kẻ ngang đúng tỷ lệ 1/3-1/2 dòng chữ, số trang canh giữa ở LỀ TRÊN không hiện trang 1, viết hoa theo Phụ lục II, chữ viết tắt theo Phụ lục III, trình bày phần/chương/mục/điều/khoản/điểm đúng II.6.đ. Đủ 10 mẫu: công văn, tờ trình, báo cáo, kế hoạch, quyết định, nghị quyết, thông báo, biên bản, giấy mời, giấy giới thiệu, phụ lục và văn bản ban hành kèm theo. HÃY DÙNG skill này khi người dùng muốn: 'soạn công văn', 'làm tờ trình', 'viết báo cáo/kế hoạch/quyết định/thông báo/biên bản/giấy mời/quy chế', 'văn bản theo Nghị định 30', 'văn bản hành chính đúng thể thức', 'soạn văn bản gửi [cơ quan]', 'kiểm tra thể thức văn bản', kể cả khi chỉ nói 'làm giúp cái công văn về …'. KHÔNG dùng cho hợp đồng đào tạo (hop-dong-dao-tao-iviet), nhật ký tư vấn (nktv-*), agenda hay slide."
---

# SOẠN VĂN BẢN HÀNH CHÍNH CHUẨN NGHỊ ĐỊNH 30/2020/NĐ-CP

Engine `scripts/nd30_engine.py` **đã mã hóa sẵn toàn bộ thể thức** theo Phụ lục I — cỡ chữ, lề, kiểu chữ, độ dài từng đường kẻ, vị trí số trang. **Không code lại thể thức từ đầu, không tự chế cỡ chữ.** Nhiệm vụ chỉ là: chọn loại → điền thông tin → viết nội dung → soát → bàn giao.

## QUY TRÌNH 6 BƯỚC

```
B1. Xác định LOẠI văn bản + thu thập thông tin bắt buộc      (mục 1, 2)
B2. Copy engine + builder ra /home/claude/                    (mục 3)
B3. Điền CONFIG + viết nội dung                               (mục 4)
B4. Build → chạy kiểm tra tự động → render PDF → XEM ẢNH      (mục 5)
B5. Soát checklist 12 điểm bằng mắt, lệch thì sửa & build lại (mục 6)
B6. Copy sang /mnt/user-data/outputs/ + present_files          (mục 7)
```

Thiếu thông tin bắt buộc → **hỏi, tuyệt đối không bịa** tên cơ quan, tên người ký, số văn bản.

---

## 1. XÁC ĐỊNH LOẠI VĂN BẢN

| Loại | `LOAI` | Dùng khi |
|---|---|---|
| Công văn | `congvan` | Trao đổi, đề nghị, hướng dẫn — **không có tên loại**, trích yếu sau "V/v" |
| Tờ trình | `totrinh` | Trình cấp trên phê duyệt, đề xuất |
| Báo cáo | `baocao` | Báo cáo kết quả, tình hình |
| Kế hoạch | `kehoach` | Kế hoạch triển khai |
| Quyết định | `quyetdinh` | Thành lập, ban hành, bổ nhiệm — có **Căn cứ** + các **Điều** |
| Thông báo | `thongbao` | Truyền đạt thông tin, kết luận họp |
| Biên bản | `bienban` | Ghi biên bản họp — **2 chữ ký**: Thư ký + Chủ tọa |
| Giấy mời | `giaymoi` | Mời họp, hội nghị |
| Giấy giới thiệu | `giaygioithieu` | Giới thiệu cán bộ đi công tác |
| Chỉ thị, Quy chế, Quy định, Hướng dẫn, Chương trình, Đề án… | `khac` | Dùng khung "văn bản có tên loại" |

Chưa rõ loại → suy từ mục đích, hoặc hỏi **một** câu.

## 2. THÔNG TIN ĐẦU VÀO

| Trường | Bắt buộc | Ghi chú |
|---|:---:|---|
| Loại văn bản | ✅ | mục 1 |
| Tên cơ quan ban hành | ✅ | VD "Sở Khoa học và Công nghệ" |
| Cơ quan chủ quản | ⬜ | Cấp trên trực tiếp, VD "Ủy ban nhân dân tỉnh Sơn La" |
| Số, ký hiệu | ⬜ | **Nên dùng `E.so_ky_hieu()`** thay vì gõ tay — tự thêm số 0, tra đúng bảng viết tắt Phụ lục III (Quy định = QyĐ, Chương trình = CTr…) |
| Độ mật / mức khẩn | ⬜ | `do_mat="MẬT"`, `muc_khan="KHẨN"` — engine đặt đúng ô 10a/10b cột trái |
| Địa danh, ngày tháng | ✅ | Ngày <10 và tháng 1,2 engine **tự thêm số 0** |
| Trích yếu | ✅ | Câu ngắn khái quát nội dung |
| Người ký: quyền hạn + chức vụ + họ tên | ✅ | TM./KT./Q./TL./TUQ. — xem `references/the-thuc-chi-tiet.md` mục D |
| Nơi nhận | ⬜ | Dòng cuối luôn `Lưu: VT, <đơn vị> (<số bản>)` |

**Khi cơ quan ban hành là iViet**, điền sẵn:
- CÔNG TY TNHH HỌC VIỆN DOANH NHÂN IVIET — MST 0109562913
- Địa chỉ: Số 11/49 ngõ 165 Dương Quảng Hàm, Phường Nghĩa Đô, TP Hà Nội
- Người ký mặc định: Bà Nguyễn Hằng Trang — Giám đốc

## 3. COPY ENGINE

```bash
mkdir -p /home/claude/vb && cd /home/claude/vb
cp /mnt/skills/user/van-ban-nd30/scripts/nd30_engine.py .
cp /mnt/skills/user/van-ban-nd30/scripts/build_vanban.py .
cp /mnt/skills/user/van-ban-nd30/scripts/kiem_tra_the_thuc.py .
```
Ba file **phải nằm cùng thư mục**.

## 4. ĐIỀN CONFIG + VIẾT NỘI DUNG

Mở `build_vanban.py`, sửa **hai** chỗ:
- **`CONFIG`** — loại, tên cơ quan, số ký hiệu, ngày, người ký, nơi nhận, kính gửi, đường dẫn xuất.
- **`noi_dung(doc)`** — thân văn bản, mỗi đoạn một lệnh `E.doan(doc, "…")`.

Với quyết định: điền thêm `THAM_QUYEN` và `CAN_CU`.
Khung nội dung + code mẫu từng loại → đọc `references/cau-truc-tung-loai.md`.

**Các hàm hay dùng:**
```python
E.doan(doc, "…")                    # đoạn thường: justify, thụt 1cm, cách đoạn 6pt
E.doan(doc, "…", thut=False)        # không thụt (biên bản, giấy mời, giấy giới thiệu)
E.doan(doc, "…", bold=True)         # in đậm
E.dieu(doc, 1, "nội dung điều")     # "Điều 1." đậm + nội dung thường
E.dieu(doc, 1, "nd", tieu_de="Phạm vi điều chỉnh")  # "Điều 1. Phạm vi…" đậm cả cụm
E.khoan(doc, 1, "nội dung khoản")   # "1. nội dung"
E.diem(doc, "a", "nội dung điểm")   # "a) nội dung"
E.phan_chuong(doc, "Chương", "I", "Quy định chung")
E.muc_so_thu_tu(doc, "I", "Kết quả đạt được")       # "I. KẾT QUẢ ĐẠT ĐƯỢC"
E.van_ban_kem_theo(doc, "Quy chế", "…", "(Ban hành kèm theo QĐ số …)")  # Mẫu 1.3
E.so_ky_hieu(9, "Quyết định", "SKHCN")      # → "09/QĐ-SKHCN" (tự thêm số 0, tra Phụ lục III)
E.so_ky_hieu(5, vt_co_quan="SKHCN", vt_don_vi="VP", cong_van=True)  # → "05/SKHCN-VP"
E.kiem_tra_so_ky_hieu("5/QĐ - SKHCN")       # → list cảnh báo nếu gõ tay sai
E.phan_ban_sao(doc, "SAO Y", cq_sao="…", …) # Mẫu 3.1 — bản sao sau văn bản gốc
E.cong_dien_dien(doc, "Chủ tịch UBND tỉnh", [...])   # Mẫu 1.6
# Tổ chức tư vấn (Hội đồng, Ban, Tổ) — II.7.c:
E.noi_nhan_va_chu_ky(doc, noi_nhan=[...], chuc_vu="TRƯỞNG BAN",
    chuc_vu_co_quan="Phó Chủ tịch UBND tỉnh Sơn La", ho_ten="…")
E.can_cu(doc, [...])                # căn cứ in nghiêng, tự thêm ; và . cuối
E.kinh_gui(doc, [...])              # 1 nơi cùng dòng, ≥2 nơi mỗi dòng có gạch đầu dòng
E.phu_luc(doc, "I", "TÊN PHỤ LỤC", "(Kèm theo …)")   # sang trang mới
E.dau_muc_do_khan(doc, "KHẨN")      # ô 10b: HỎA TỐC / THƯỢNG KHẨN / KHẨN
E.dau_do_mat(doc, "MẬT")            # ô 10a: TUYỆT MẬT / TỐI MẬT / MẬT
E.chi_dan_pham_vi(doc, "LƯU HÀNH NỘI BỘ")   # ô 11: đặt ở lề trên góc phải
E.noi_nhan_va_chu_ky(doc, …, ky_hieu_nsd="PL.(300)")  # ô 12 dưới nơi nhận
```

**Văn phong**: hành chính, trang trọng, ngắn gọn, không emoji. Đoạn cuối phần nội dung **luôn kết thúc bằng `./.`**

## 5. BUILD + KIỂM TRA TỰ ĐỘNG + RENDER

```bash
cd /home/claude/vb
python3 kiem_tra_the_thuc.py          # 68 phép kiểm tra thể thức — phải 0 LỖI
python3 build_vanban.py
soffice --headless --convert-to pdf van-ban.docx --outdir . >/dev/null 2>&1
pdftoppm -jpeg -r 120 van-ban.pdf pg
ls pg-*.jpg                            # rồi `view` TỪNG ảnh để soát mắt
```

**Bắt buộc `view` ảnh PDF** — không bàn giao file chưa nhìn tận mắt.

## 6. CHECKLIST SOÁT BẰNG MẮT (12 điểm)

Nhìn ảnh PDF, kiểm đủ:

1. **Quốc hiệu** IN HOA đậm, nằm **trọn một dòng**, phía trên cùng bên phải
2. **Tiêu ngữ** đậm, có gạch nối giữa các cụm từ, đường kẻ dưới **bằng đúng độ dài dòng chữ**
3. **Tên cơ quan ban hành** IN HOA đậm; CQ chủ quản IN HOA **không đậm**; đường kẻ dưới dài **~1/2 dòng chữ, cân đối**
   → Tên dài xuống nhiều dòng: kiểm **ngắt đúng cụm từ** ("SỞ KHOA HỌC / VÀ CÔNG NGHỆ" ✔, không phải "…VÀ CÔNG / NGHỆ" ✘). Cụm đặc thù chưa nhận diện → thêm vào `_CUM_TU_LIEN` trong engine
4. **Số, ký hiệu**: `Số: 05/QĐ-SKHCN` — có số 0 nếu <10, gạch chéo và gạch nối **không cách chữ**
5. **Địa danh + ngày** **in nghiêng**, có dấu phẩy sau địa danh, ngày/tháng đủ 2 chữ số, và **NGANG HÀNG với dòng "Số:"** (II.4.c)
6. **Tên loại** IN HOA đậm (công văn thì không có); **trích yếu** đậm + đường kẻ ~1/2
7. **Kính gửi**: 1 nơi cùng dòng; ≥2 nơi mỗi dòng có gạch đầu dòng **thẳng hàng dưới dấu hai chấm**, cuối `;`, dòng cuối `.`
8. **Nội dung** canh đều hai lề, thụt đầu dòng đều nhau, kết thúc `./.`
9. **"Nơi nhận:"** nghiêng đậm cỡ nhỏ, **ngang hàng** với dòng quyền hạn/chức vụ, sát lề trái; **dòng cuối cùng** là `Lưu: VT, <đơn vị> (<số bản>).` (engine tự thêm nếu thiếu)
10. **Quyền hạn + chức vụ** IN HOA đậm, **họ tên** đậm canh giữa, có khoảng trống ký và đóng dấu
11. **Số trang** ở **lề trên canh giữa**, trang 1 **không có số** (văn bản ≥2 trang)
12. **Viết hoa** tên cơ quan, địa danh, tên người đúng Phụ lục II; không lỗi font tiếng Việt
13. **Số, ký hiệu** đúng bảng Phụ lục III: Quy định = `QyĐ` (không phải QĐ), Chương trình = `CTr` (không phải CT), Hợp đồng = `HĐ`, Hướng dẫn = `HD`
14. Văn bản có **Kính gửi** → dòng đầu Nơi nhận phải là **"Như trên"** (II.9.b)
15. Văn bản của **Hội đồng / Ban / Tổ** (tổ chức tư vấn): lấy **hệ thống số riêng** (II.3.a); nếu được dùng dấu cơ quan thì ghi **chức danh trong tổ chức tư vấn + chức vụ trong cơ quan** (II.7.c)

Lệch → sửa CONFIG/nội dung, hoặc chỉnh tham số trong `nd30_engine.py` (xem `references/the-thuc-chi-tiet.md`), rồi **build lại và xem lại ảnh**.

## 7. BÀN GIAO

```bash
cp /home/claude/vb/van-ban.docx /mnt/user-data/outputs/<ten-van-ban>.docx
```
Rồi `present_files`. Tóm tắt ngắn: loại văn bản + xác nhận đúng thể thức NĐ30 + **nhắc điền nốt các chỗ để trống** (số văn bản, ngày ký, họ tên người ký) nếu còn.

---

## TÀI LIỆU THAM CHIẾU

- **`references/the-thuc-chi-tiet.md`** — bảng cỡ chữ/kiểu chữ đầy đủ 14 ô thể thức, 3 loại đường kẻ, quy tắc trình bày phần/chương/mục/điều/khoản/điểm, quyền hạn người ký, quy định con dấu, sơ đồ bố trí ô số. *Đọc khi cần chỉnh tay hoặc soát chi tiết.*
- **`references/viet-hoa-ky-hieu.md`** — toàn bộ quy tắc viết hoa Phụ lục II, bảng 30 chữ viết tắt tên loại Phụ lục III, công thức số/ký hiệu, danh mục 14 mẫu trình bày. *Đọc khi đặt số văn bản hoặc phân vân viết hoa.*
- **`references/cau-truc-tung-loai.md`** — khung nội dung + code mẫu cho 10 loại văn bản, bảng tra nhanh "loại nào có gì". *Đọc khi viết nội dung một loại cụ thể.*

## NGUYÊN TẮC

- **Không bịa** tên cơ quan, người ký, số văn bản — thiếu thì để `…` hoặc hỏi.
- **Không tự đổi cỡ chữ/lề** ngoài khoảng cho phép. Nếu đổi bộ cỡ chữ (13/14 ↔ 12/13) phải đổi **đồng bộ** Quốc hiệu + Tiêu ngữ + địa danh (chú thích Mục V Phụ lục I).
- **Luôn chạy `kiem_tra_the_thuc.py`** trước khi build — phải 0 lỗi.
- **Luôn render PDF và xem ảnh** trước khi bàn giao.
- Mọi văn bản kết thúc nội dung bằng `./.`
