---
name: dieu-phoi-tong-hop
description: Điều phối đội 06 agent Phòng XDCQ (Sở Nội vụ Sơn La) và nghiệp vụ tổng hợp của Phòng. LUÔN dùng khi anh Trưởng phòng cần báo cáo hoặc chương trình công tác gộp nhiều lĩnh vực (báo cáo tháng, quý, 6 tháng, 9 tháng, năm, giao ban, tự đánh giá KPI quý, đăng ký nhiệm vụ quý sau, trả lời nhiều kiến nghị cử tri, bảng theo dõi nhiệm vụ toàn Phòng), hoặc khi chưa rõ việc thuộc agent nào. Kỹ năng này hướng dẫn hội thoại chính giao việc song song cho 5 agent lĩnh vực rồi gộp kết quả.
---

# Điều phối đội agent Phòng XDCQ

## 1. Đội agent và phân luồng
| Từ khóa trong yêu cầu | Agent (`subagent_type`) |
|---|---|
| bầu cử, HĐND, phê chuẩn, Chủ tịch/PCT UBND, giao quyền, điều động, kiểm tra UBND xã, thôn, bản, tiểu khu, TDP | `phong-xdcq:chinh-quyen-dia-phuong` |
| địa giới, bản đồ, mốc, nhập, chia, đổi tên ĐVHC, phân loại ĐVHC, an toàn khu, xâm canh, xâm cư | `phong-xdcq:dia-gioi-hanh-chinh` |
| dân chủ ở cơ sở, quy chế dân chủ, đối thoại, hương ước, quy ước, Ban TTND, dân vận, "Dân vận khéo" | `phong-xdcq:dan-chu-dan-van` |
| thanh niên, Luật Thanh niên, chỉ số phát triển thanh niên, đối thoại thanh niên | `phong-xdcq:thanh-nien` |
| người HĐKCT, phụ cấp, hỗ trợ, kiêm nhiệm, Trưởng bản, Bí thư chi bộ (chế độ), nghỉ việc do sắp xếp | `phong-xdcq:nguoi-hoat-dong-khong-chuyen-trach` |
| chương trình công tác, báo cáo Phòng, KPI, kiến nghị cử tri, Ban Chỉ đạo, rà soát VBQPPL, hội nghị | `phong-xdcq:tong-hop-dieu-phoi` |

* Việc chỉ thuộc **một** lĩnh vực: giao thẳng agent đó.
* Việc **nhiều** lĩnh vực: làm theo quy trình mục 2.

## 2. Quy trình báo cáo, chương trình gộp
1. **Xác định:** loại sản phẩm, kỳ (từ ngày… đến ngày…), nơi nhận, hạn, mẫu hoặc đề cương bắt buộc (nếu anh gửi kèm).
2. **Giao song song** (một lượt, nhiều lệnh gọi Agent cùng lúc) cho các agent lĩnh vực liên quan, dùng lời giao việc ở mục 3.
3. **Nhận kết quả**, kiểm tra từng phần đủ 5 mục; phần nào thiếu thì ghi "chưa có số liệu", không tự điền.
4. **Giao `phong-xdcq:tong-hop-dieu-phoi`** gộp theo mẫu ở `references/mau-bao-cao.md`, thêm phần việc chung (CTCT, kiến nghị cử tri, Ban Chỉ đạo, VBQPPL, KPI).
5. **Trình anh:** tóm tắt 5–7 dòng (kết quả nổi bật; việc chậm, quá hạn; kiến nghị), sau đó là dự thảo đầy đủ, cuối cùng là danh sách điểm "[cần xác minh]" và "chưa có số liệu".

## 3. Lời giao việc mẫu cho agent lĩnh vực
```
Kỳ: <tháng/quý/năm>, từ <ngày> đến <ngày>. Sản phẩm: <báo cáo giao ban tháng | báo cáo quý | CTCT quý sau | ...>.
Hãy tra kỹ năng nghiệp vụ của anh/chị và ho-so-snv-xdcq, trả về đúng 5 mục cho lĩnh vực của mình:
1. Kết quả đã thực hiện (văn bản đã tham mưu: số, ngày, trích yếu nếu có).
2. Số liệu chính (ghi nguồn; thiếu thì "chưa có số liệu").
3. Tồn tại, vướng mắc, việc chậm hoặc quá hạn.
4. Nhiệm vụ kỳ tới (việc, sản phẩm, thời hạn, người phụ trách).
5. Kiến nghị, đề xuất.
Không bịa số hiệu văn bản; điểm chưa chắc ghi "[cần xác minh]". Viết gọn, văn phong hành chính.
```

## 4. Lịch định kỳ của Phòng (đối chiếu văn bản mới nhất)
| Việc | Hạn |
|---|---|
| Báo cáo giao ban tháng | Theo lịch giao ban của Sở |
| KPI quý: tự đánh giá, đăng ký nhiệm vụ quý sau (CV 1619/SNV) | **Trước ngày 15 tháng cuối quý** |
| KPI: hồ sơ cán bộ diện BTV Tỉnh ủy / kết quả (HD 03-HD/TU) | Trước ngày 20 / 25 tháng cuối quý (Văn phòng Sở) |
| Báo cáo dân chủ, dân vận | Xem kỹ năng `dan-chu-dan-van` mục 2 |
| Báo cáo sắp xếp thôn, TDP | Tháng 11 hằng năm (Quy chế bản/TDP) |

## 5. Tham chiếu
* `references/mau-bao-cao.md`: mẫu báo cáo định kỳ, chương trình công tác, bảng theo dõi nhiệm vụ, kiến nghị cử tri.
* `ho-so-snv-xdcq` (`kpi-phong-xdcq.md`): kết quả công tác từng tháng, KPI.
