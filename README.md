# Đội Agent Phòng Xây dựng chính quyền

**Phòng Xây dựng chính quyền (XDCQ), Sở Nội vụ tỉnh Sơn La**

Kho này lưu toàn bộ cấu hình, kỹ năng (skill), mẫu văn bản và tri thức nghiệp vụ của **Đội Agent hỗ trợ Phòng XDCQ**. Mục tiêu là để các trợ lý AI tham mưu, soạn thảo và tra cứu đúng nghiệp vụ, đúng thể thức, đúng văn phong hành chính của Đảng và Nhà nước.

---

## 1. Mục đích

* Hỗ trợ cán bộ, công chức Phòng XDCQ trong công tác tham mưu thường xuyên.
* Chuẩn hóa văn bản đầu ra theo **Nghị định số 30/2020/NĐ-CP** (văn bản hành chính) và **Hướng dẫn số 05-HD/VPTW** (văn bản của Đảng).
* Tích lũy tri thức nghiệp vụ, căn cứ pháp lý, số liệu địa phương thành kho dùng chung, dễ cập nhật.
* Giảm thời gian soạn thảo, rà soát, tổng hợp; nâng cao chất lượng tham mưu.

## 2. Lĩnh vực nghiệp vụ trọng tâm

| Lĩnh vực | Nội dung chính |
|---|---|
| Chính quyền địa phương | Bầu cử ĐBQH, HĐND; bầu, miễn nhiệm, phê chuẩn kết quả bầu; tổ chức, hoạt động UBND các cấp |
| Địa giới, đơn vị hành chính | Đề án sắp xếp, điều chỉnh ĐVHC; phân loại ĐVHC; hồ sơ, mốc, bản đồ địa giới |
| Dân chủ ở cơ sở, dân vận chính quyền | Thực hiện dân chủ ở cơ sở; đối thoại; Ban Thanh tra nhân dân; hương ước, quy ước |
| Thôn, bản, tổ dân phố | Tổ chức, hoạt động; người hoạt động không chuyên trách |
| Thanh niên | Công tác thanh niên, chính sách đối với thanh niên |

## 3. Cấu trúc kho

```
doi-agent-xdcq/
├── README.md          # Giới thiệu chung (tệp này)
├── CLAUDE.md          # Quy tắc bắt buộc cho mọi agent: văn phong, thể thức
├── agents/            # Định nghĩa từng agent (vai trò, phạm vi, đầu vào/đầu ra)
├── skills/            # Kỹ năng nghiệp vụ dùng chung giữa các agent (18 skill, xem skills/README.md)
├── mau-van-ban/       # Mẫu văn bản chuẩn thể thức
│   ├── nd30/          #   Văn bản hành chính (NĐ 30/2020/NĐ-CP)
│   └── hd05/          #   Văn bản của Đảng (HD 05-HD/VPTW)
└── kho-tri-thuc/      # Tri thức nghiệp vụ, căn cứ pháp lý, số liệu
    ├── van-ban-phap-luat/
    ├── van-ban-dang/
    └── so-lieu-dia-phuong/
```

## 4. Nguyên tắc sử dụng

* Mọi sản phẩm do agent tạo ra là **dự thảo tham mưu**, phải được cán bộ phụ trách rà soát trước khi trình ký.
* **Không đưa tài liệu mật**, thông tin cá nhân nhạy cảm lên kho.
* Kho có chứa dữ liệu nội bộ của Đảng ủy Sở Nội vụ (cơ cấu tổ chức, phân công báo cáo trong `skills/ho-so-snv-xdcq` và `skills/hop-dang-uy-so-noi-vu`), nên phải để chế độ **Private**.
* Căn cứ pháp lý phải ghi rõ số, ký hiệu, ngày ban hành, cơ quan ban hành; kiểm tra hiệu lực trước khi viện dẫn.

## 5. Đầu mối

Trưởng phòng Xây dựng chính quyền, Sở Nội vụ tỉnh Sơn La.
