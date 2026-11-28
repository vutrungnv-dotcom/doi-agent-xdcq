# Schema `y_kien.json`

```json
{
  "du_thao": {
    "ten": "Dự thảo Kế hoạch ... (tên đầy đủ, đúng như bản gửi lấy ý kiến)",
    "co_quan_chu_tri": "Sở Nội vụ",
    "van_ban_xin_y_kien": "Công văn số .../SNV-... ngày ...",
    "han_tra_loi": "dd/mm/yyyy",
    "dia_danh": "Sơn La",
    "ngay_lap": "dd/mm/yyyy"
  },
  "don_vi": [
    {"ten": "Sở Y tế", "trang_thai": "co_gop_y", "van_ban": "CV số 12/SYT-TCCB ngày 05/10/2026"},
    {"ten": "Sở Tài chính", "trang_thai": "thong_nhat", "van_ban": "CV số 30/STC ngày 06/10/2026"},
    {"ten": "UBND xã A", "trang_thai": "chua_tra_loi", "van_ban": ""}
  ],
  "y_kien": [
    {
      "vi_tri": "Điều 3, khoản 2",
      "thu_tu": 3.02,
      "don_vi": ["Sở Y tế", "Sở Giáo dục và Đào tạo"],
      "nhom": "noi_dung",
      "noi_dung": "Đề nghị bổ sung đối tượng ...",
      "huong_xu_ly": "tiep_thu",
      "ly_do": "Phù hợp khoản 2 Điều ... của ...",
      "noi_dung_chinh_sua": "Đã bổ sung điểm c khoản 2 Điều 3: \"...\"",
      "can_cu": "Điều ... Nghị định ... (đã đối chiếu nguyên văn)",
      "can_xac_nhan": false,
      "ghi_chu": ""
    }
  ]
}
```

## Trường bắt buộc
- `y_kien[*]`: `vi_tri`, `don_vi` (mảng, ≥1), `nhom`, `noi_dung`, `huong_xu_ly`, `ly_do`.
- `don_vi[*]`: `ten`, `trang_thai`.
- `du_thao`: `ten`, `co_quan_chu_tri`.

## Giá trị hợp lệ
- `trang_thai`: `co_gop_y`, `thong_nhat`, `chua_tra_loi`, `ngoai_han`.
- `nhom`: `noi_dung`, `can_cu`, `the_thuc`, `ky_thuat`, `khac`.
- `huong_xu_ly`: `tiep_thu`, `tiep_thu_mot_phan`, `khong_tiep_thu`, `giai_trinh`, `chuyen_co_quan_khac`, `ghi_nhan`.

## `thu_tu`
Số dùng để sắp xếp theo thứ tự vị trí trong dự thảo (Điều 3 khoản 2 → 3.02). Ý kiến chung đặt `0`. Không có thì script giữ thứ tự nhập.

## Lưu ý
- `noi_dung_chinh_sua` nên có khi `tiep_thu` hoặc `tiep_thu_mot_phan`; có thể để trống với `giai_trinh`, `ghi_nhan`.
- Tên đơn vị phải **giống hệt** giữa `don_vi[*].ten` và `y_kien[*].don_vi`; script báo lỗi nếu lệch.
