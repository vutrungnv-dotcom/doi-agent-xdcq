---
name: van-ban-dang-hd05
description: "Soạn VĂN BẢN CỦA ĐẢNG chuẩn thể thức Hướng dẫn 05-HD/VPTW ngày 27/5/2026 của Văn phòng Trung ương Đảng, xuất file Word (.docx) chính xác từng milimet: Times New Roman, A4, lề 20/20/30/15mm, dãn dòng 18-22pt Exactly, thụt đầu dòng 10mm, tiêu đề ĐẢNG CỘNG SẢN VIỆT NAM cỡ 15 có đường kẻ dài đúng bằng dòng chữ, dấu sao (*) dưới tên cơ quan, 05 dấu gạch nối dưới trích yếu, 'Số 05-CV/TU' không dấu hai chấm, số 0 chỉ thêm cho tháng dưới 3, đề ký T/M - K/T - T/L - Q., số trang ở lề trên ẩn trang 1. Đủ khung nghị quyết, quyết định, quy định, quy chế, chỉ thị, kết luận, chương trình, kế hoạch, hướng dẫn, báo cáo, tờ trình, công văn, thông báo, biên bản, văn bản đại hội, phụ lục, bản sao. HÃY DÙNG skill này khi người dùng muốn: 'soạn nghị quyết/chỉ thị/kết luận của cấp uỷ', 'công văn của tỉnh uỷ, đảng uỷ, chi bộ', 'văn bản của Đảng', 'theo Hướng dẫn 05', 'kiểm tra thể thức văn bản Đảng', kể cả khi chỉ nói 'làm giúp văn bản gửi các chi bộ'. KHÔNG dùng cho văn bản hành chính nhà nước (dùng van-ban-nd30)."
---

# SOẠN VĂN BẢN CỦA ĐẢNG — HƯỚNG DẪN 05-HD/VPTW

Engine `scripts/hd05_engine.py` **đã mã hoá sẵn toàn bộ thể thức** theo Phần II và Phụ lục 1, 2, 3 của HD 05 — cỡ chữ, lề, dãn dòng, độ dài từng đường kẻ, vị trí số trang. **Không code lại thể thức từ đầu, không tự chế cỡ chữ.** Nhiệm vụ chỉ là: chọn loại → điền thông tin → viết nội dung → soát → bàn giao.

> ⚠ Đây **không phải** Nghị định 30/2020/NĐ-CP. Văn bản của Đảng có tiêu đề "ĐẢNG CỘNG SẢN VIỆT NAM" (không có Quốc hiệu — Tiêu ngữ), `Số 05-CV/TU` không dấu hai chấm, kết thúc bằng dấu chấm (không dùng `./.`), đề ký `T/M` `K/T` `T/L`. Danh sách đầy đủ 15 khác biệt ở `references/ky-hieu-viet-tat.md` mục 3 — **đọc trước khi viết nếu quen soạn văn bản nhà nước**.

## QUY TRÌNH 6 BƯỚC

```
B1. Xác định LOẠI văn bản + thu thập thông tin bắt buộc       (mục 1, 2)
B2. Copy engine ra thư mục làm việc                            (mục 3)
B3. Điền CONFIG + viết nội dung                                (mục 4)
B4. Build → chạy kiểm tra tự động → render ảnh → XEM ẢNH       (mục 5)
B5. Soát checklist 14 điểm bằng mắt, lệch thì sửa & build lại  (mục 6)
B6. Copy sang /mnt/user-data/outputs/ + present_files           (mục 7)
```

Thiếu thông tin bắt buộc → **hỏi, tuyệt đối không bịa** tên cơ quan, số văn bản, tên người ký, ngày ban hành.

---

## 1. XÁC ĐỊNH LOẠI VĂN BẢN

| Loại | Ký hiệu | Dùng khi | Đặc thù |
|---|:--:|---|---|
| Nghị quyết | NQ | Quyết định chủ trương, nhiệm vụ lớn của cấp uỷ | Đề mục `I-`, `II-`; T/M |
| Quyết định | QĐ | Thành lập, kiện toàn, khen thưởng, ban hành kèm theo | Có **căn cứ** + các **Điều** |
| Quy định / Quy chế | QĐ / QC | Quy tắc áp dụng lâu dài | **Chương → Điều → Khoản → Điểm** |
| Chỉ thị | CT | Yêu cầu triển khai nhiệm vụ cấp bách | 1, 2, 3… |
| Kết luận | KL | Kết luận hội nghị, cuộc làm việc | Thường có dòng **tác giả** |
| Thông tri | TT | Hướng dẫn, đôn đốc thực hiện | |
| Chương trình / Kế hoạch | CTr / KH | Kế hoạch triển khai | Mục đích → Nội dung → Tổ chức thực hiện |
| Hướng dẫn | HD | Hướng dẫn nghiệp vụ | `Phần I` → `I-` → `1.` → `1.1.` → `a)` |
| Báo cáo | BC | Báo cáo kết quả, tình hình | |
| Tờ trình | TTr | Trình cấp trên phê duyệt | Có **"Kính trình"**, nơi nhận có "Như trên" |
| Công văn | CV | Trao đổi, đề nghị, đôn đốc | **Không có tên loại**; trích yếu "về việc…" cỡ 12 nghiêng dưới số ký hiệu; có **"Kính gửi"** |
| Thông báo | TB | Truyền đạt thông tin, kết luận | |
| Biên bản | BB | Ghi biên bản hội nghị | **2 khối chữ ký**, không có nơi nhận |
| Văn bản đại hội | …/ĐH | Đại hội, đoàn chủ tịch, đoàn thư ký, ban kiểm phiếu | Ký hiệu cơ quan luôn là **ĐH**; thường cần **xác nhận chữ ký** |
| Báo cáo chính trị trình đại hội | BC | Cấp uỷ khoá đương nhiệm trình đại hội | Có thể ghi **chủ đề đại hội** thay tên loại + trích yếu; **bí thư cấp uỷ ký** |
| Văn bản liên cơ quan | …/CQ1-CQ2 | Hai cơ quan cùng ban hành | Tên cơ quan chủ trì trước; chức vụ ghi kèm tên cơ quan; **chủ trì ký bên phải** |

Chưa rõ loại → suy từ mục đích, hoặc hỏi **một** câu. Khung nội dung + code từng loại: `references/cau-truc-tung-loai.md`.

## 2. THÔNG TIN ĐẦU VÀO

| Trường | Bắt buộc | Ghi chú |
|---|:---:|---|
| Loại văn bản | ✅ | mục 1 |
| Tên cơ quan ban hành | ✅ | Ghi **đúng theo Điều lệ Đảng / quyết định thành lập**; xem bảng 9 trường hợp tại `references/the-thuc-chi-tiet.md` mục C.2 |
| Cơ quan cấp trên trực tiếp | ⬜ | Bắt buộc với đảng uỷ xã/phường/cơ sở, chi bộ, cơ quan tham mưu — VD "Đảng bộ Thành phố Hà Nội" / "ĐẢNG UỶ PHƯỜNG BA ĐÌNH" |
| Số và ký hiệu | ✅ | **Dùng `E.so_ky_hieu()`** thay vì gõ tay — tự thêm số 0, tra bảng viết tắt HD 05. Số đánh liên tục **theo nhiệm kỳ cấp uỷ**, mỗi tên loại một dãy |
| Địa danh, ngày tháng | ✅ | **Dùng `E.ngay_thang()`** — tự xử lý quy tắc số 0 riêng của văn bản Đảng và cảnh báo địa danh một âm tiết (II.4.1.1.c). Địa danh mang tên người hoặc trùng tên riêng tỉnh/thành phố phải tự ghi thêm cấp hành chính: *Phường Ngô Quyền*, *Thành phố Huế*, *Phường Phú Thọ* |
| Trích yếu | ✅ | Cụm từ ngắn phản ánh nội dung chủ yếu |
| Người ký: quyền hạn + chức vụ + họ tên | ✅ | T/M, K/T, T/L, Q. — bảng chọn tại `references/the-thuc-chi-tiet.md` mục D |
| Nơi nhận | ⬜ | Dòng cuối luôn là nơi lưu, VD `Lưu Văn phòng Tỉnh uỷ` |
| Mức khẩn / phạm vi lưu hành / dự thảo | ⬜ | `muc_khan="KHẨN"`, `pham_vi_luu_hanh="TÀI LIỆU HỘI NGHỊ"`, `du_thao="Dự thảo lần 2"` |
| In hai mặt | ⬜ | `in_hai_mat=True` — mặt sau tự đảo lề trái 15 / phải 30 (IV.4.2) |
| Độ mật | ⬜ | `do_mat="MẬT"` — HD 05 **không quy định ô riêng**, engine đặt dưới số & ký hiệu và in cảnh báo; phải xác nhận với văn thư |

## 3. COPY ENGINE

```bash
mkdir -p /home/claude/vb && cd /home/claude/vb
cp /mnt/skills/user/van-ban-dang-hd05/scripts/*.py .
```
Ba file `hd05_engine.py`, `build_vanban_dang.py`, `kiem_tra_hd05.py` **phải nằm cùng thư mục**.

## 4. ĐIỀN CONFIG + VIẾT NỘI DUNG

Mở `build_vanban_dang.py`, sửa **hai** chỗ: `CONFIG` và hàm `noi_dung(doc)`.

**Các hàm hay dùng:**
```python
E.ngay_thang("Sơn La", 5, 6, 2026)        # → "Sơn La, ngày 05 tháng 6 năm 2026"
E.ngay_vien_dan(9, 1, 2026)               # → "09/01/2026" (viện dẫn trong nội dung)
E.so_ky_hieu(5, "công văn", "TU")         # → "Số 05-CV/TU"
E.so_ky_hieu(5, "quy chế", lien_co_quan=["BTCTU","BNCTU"])   # → "Số 05-QC/BTCTU-BNCTU"
E.kiem_tra_so_ky_hieu("Số: 5/CV-TU")      # → list cảnh báo nếu gõ tay sai

E.doan(doc, "…")                          # đoạn nội dung: justify, thụt 10mm, 6pt, Exactly
E.doan(doc, "…", thut=False)              # không thụt đầu dòng
E.can_cu(doc, ["Điều lệ Đảng", "…"])      # tự thêm gạch ngang, dấu ; và . cuối
E.phan_chuong(doc, "Chương", "I", "Quy định chung")
E.muc(doc, "1", "Quản lý văn bản đi")
E.dieu(doc, 1, "nội dung", ten="Phạm vi điều chỉnh")
E.khoan(doc, 1, "nội dung khoản")         # "1. nội dung"
E.diem(doc, "a", "nội dung điểm")         # "a) nội dung"
E.diem(doc, 5, "nội dung điểm")           # → "đ)" — tự tra dãy chữ cái tiếng Việt
E.muc_la_ma(doc, "I", "Tình hình")        # "I- Tình hình"  (kiểu văn bản Đảng)
E.de_muc(doc, "1.1. Phạm vi điều chỉnh")
E.bang(doc, [["TT","Nội dung"],["1","…"]], rong=[40, 427])

E.noi_nhan_va_chu_ky(doc, noi_nhan=[...], luu="Lưu Văn phòng Tỉnh uỷ",
    quyen_han="T/M BAN THƯỜNG VỤ", chuc_vu="BÍ THƯ", ho_ten="…", ky_hieu_nsd="…",
    chu_ky_anh="chuky.png")               # ảnh chữ ký số .png nền trong suốt (II.7.2.2)
E.ky_hai_ben(doc, ben_trai={...}, ben_phai={...}, xac_nhan={...})   # biên bản, liên cơ quan
E.phu_luc(doc, "1", "tiêu đề phụ lục", "(Kèm theo …)")   # so="" nếu chỉ có 01 phụ lục
E.van_ban_kem_theo(doc, "Quy chế", "làm việc của …", "(Ban hành kèm theo Quyết định số …)")
E.trang_ngang(doc)                        # IV.4.3 — trang A4 ngang cho bảng biểu rộng
E.rong_vung_chu(doc)                      # 165mm trang dọc / 252mm trang ngang
E.phan_ban_sao(doc, co_quan_sao="…", so_ban_sao=7, hinh_thuc_sao="Sao y", …)
E.chan_trang_cuoi(doc, lien_he="…", khong_pho_bien=True)
E.luu_file(doc, "/mnt/user-data/outputs/van-ban.docx")
```

**Văn phong**: trang trọng, ngắn gọn, gọi cán bộ đảng viên là "đồng chí", không emoji. Đoạn cuối nội dung kết thúc bằng **dấu chấm** — không dùng `./.`

## 5. BUILD + KIỂM TRA TỰ ĐỘNG + RENDER

```bash
cd /home/claude/vb
python3 build_vanban_dang.py
python3 kiem_tra_hd05.py van-ban.docx          # thêm --cong-van nếu là công văn
soffice --headless --convert-to pdf van-ban.docx --outdir . >/dev/null 2>&1
pdftoppm -jpeg -r 110 van-ban.pdf pg
ls pg-*.jpg                                    # rồi `view` TỪNG ảnh để soát mắt
```

`kiem_tra_hd05.py` chạy 63 phép kiểm (lề, số trang, phông, cỡ chữ từng thành phần, dấu câu nơi nhận, quy tắc số 0 của ngày tháng, lẫn thể thức Nghị định 30…). **Phải 0 LỖI** mới bàn giao; mục CẢNH BÁO thì nhìn lại bằng mắt rồi tự quyết.

**Bắt buộc `view` ảnh** — không bàn giao file chưa nhìn tận mắt.

## 6. CHECKLIST SOÁT BẰNG MẮT (14 điểm)

1. **"ĐẢNG CỘNG SẢN VIỆT NAM"** ở góc phải dòng đầu, in hoa đậm cỡ 15, nằm **trọn một dòng**; đường kẻ dưới **dài đúng bằng dòng chữ**, không dài hơn không ngắn hơn
2. **Tên cơ quan ban hành** góc trái **ngang hàng** với tiêu đề, in hoa đậm; cơ quan cấp trên in hoa **không đậm**; tên dài ngắt **đúng cụm từ** ("ĐẢNG BỘ / THÀNH PHỐ HỒ CHÍ MINH" ✔, không phải "…HỒ CHÍ / MINH" ✘)
3. **Dấu sao (\*)** cân đối dưới tên cơ quan ban hành
4. **`Số 09-QĐ/ĐU`** — không dấu hai chấm, số đủ 2 chữ số, gạch nối và gạch chéo không cách chữ
5. **Địa danh + ngày** in **nghiêng**, cân đối **dưới tiêu đề**, ngày đủ 2 chữ số, **tháng 3-12 không có số 0**
6. **Tên loại** in hoa đậm cỡ 15-16 chính giữa; **trích yếu** đậm cỡ 14-15; dưới cùng đúng **05 dấu gạch nối `-----`** (công văn: không có khối này, trích yếu nằm dưới số ký hiệu, cỡ 12 nghiêng)
7. **Kính gửi / Kính trình** in nghiêng, tên cơ quan sau đó in đứng, mỗi nơi nhận kết thúc `;`
8. **Căn cứ** mỗi dòng một gạch ngang, kết thúc `;`, căn cứ cuối `.`
9. **Nội dung** dàn đều hai lề, thụt đầu dòng đều nhau, dãn dòng thoáng đều, kết thúc bằng **dấu chấm**
10. **Chương/Điều/Khoản/Điểm** đúng cấp: "Chương I" + tên chương IN HOA dòng dưới; "Điều 1." đậm; "1." khoản; "a)" điểm
11. **"Nơi nhận:"** cỡ 14 **gạch chân**, sát lề trái, **ngang hàng** với dòng quyền hạn ký; danh sách cỡ 12, dòng cuối là nơi lưu kết thúc bằng dấu chấm
12. **Quyền hạn ký** in hoa **đậm**; **chức vụ** in hoa **không đậm**; **họ tên** đậm; chừa đủ khoảng trống ký và đóng dấu (dấu trùm 1/3 chữ ký về bên trái); chữ ký **bút mực xanh**, chữ ký số màu xanh .png nền trong suốt
13. **Số trang** ở **lề trên canh giữa**, trang thứ nhất **không có số**; phụ lục đánh số trang riêng
14. **Phụ lục**: chỉ một phụ lục thì không ghi số; trang đầu phụ lục có chỗ đóng **dấu treo**; số trang phụ lục đánh riêng
15. **Không lẫn** thể thức Nghị định 30: không Quốc hiệu — Tiêu ngữ, không `TM./KT./TL.`, không `V/v`, không `./.`, không `Lưu: VT`

## 7. BÀN GIAO

```bash
mkdir -p /mnt/user-data/outputs && cp van-ban.docx /mnt/user-data/outputs/
```
Rồi gọi `present_files`. Báo lại ngắn gọn: loại văn bản, số ký hiệu, số trang, và những chỗ người dùng cần điền tay (số văn bản thật do văn thư cấp, chữ ký, con dấu).

---

## TÀI LIỆU TRA CỨU

| File | Đọc khi |
|---|---|
| `references/the-thuc-chi-tiet.md` | Cần tra cỡ chữ/kiểu chữ chính xác của một thành phần, cách ghi tên cơ quan, quy tắc đánh số, chọn quyền hạn ký, thành phần bổ sung, phụ lục, bản sao |
| `references/ky-hieu-viet-tat.md` | Cần viết tắt tên loại hoặc tên cơ quan; **cần đối chiếu 15 khác biệt với Nghị định 30**; quy tắc viết hoa |
| `references/cau-truc-tung-loai.md` | Cần khung nội dung + code mẫu cho từng loại văn bản |

**Nguồn pháp lý**: Hướng dẫn số 05-HD/VPTW, ngày 27/5/2026 của Văn phòng Trung ương Đảng, thực hiện Quy định số 399-QĐ/TW, ngày 09/01/2026 của Ban Bí thư. Hiệu lực từ ngày ký, thay thế Hướng dẫn số 36-HD/VPTW ngày 04/3/2018; bãi bỏ Công văn số 5053-CV/VPTW và Công văn số 3294-CV/VPTW/nb ngày 11/3/2019.
