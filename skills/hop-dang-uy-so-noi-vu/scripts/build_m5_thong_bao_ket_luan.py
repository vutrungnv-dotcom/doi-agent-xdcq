# -*- coding: utf-8 -*-
"""MẪU 05 — THÔNG BÁO Kết luận của Ban Chấp hành Đảng bộ tại phiên họp tháng [N]
(kèm Phụ lục danh sách văn bản quán triệt tại cuộc họp).
Phỏng theo: 7__Du_thao_Ket_luan_BCHDB_T9_2026.docx
"""
import hd05_engine as E
from docx.enum.text import WD_ALIGN_PARAGRAPH

XUAT = "/mnt/user-data/outputs/Mau_05_Thong_bao_Ket_luan_BCH_Dang_bo_hang_thang.docx"


def main():
    doc = E.tao_van_ban(
        tieu_de_dia_danh_ngay="Sơn La, ngày .... tháng .... năm 20....",
        co_quan_cap_tren="Đảng bộ Ủy ban nhân dân tỉnh",
        ten_co_quan="Đảng ủy Sở Nội vụ",
        so_ky_hieu_="Số    -TB/ĐU",
        ten_loai="Thông báo",
        trich_yeu="KẾT LUẬN CỦA BAN CHẤP HÀNH ĐẢNG BỘ\n"
                  "Tại phiên họp tháng .... /20....",
        co_noi_dung=14, dan_dong_pt=20,
    )

    E.doan(doc, "Căn cứ Quy chế làm việc của Ban Chấp hành Đảng bộ sở nhiệm kỳ "
                "2025-2030; chương trình công tác năm ...., ngày __ tháng __ "
                "năm 20...., dưới sự chủ trì của đồng chí Bí thư Đảng ủy, Đảng "
                "ủy Sở Nội vụ "
                "đã họp phiên thường kỳ đánh giá kết quả công tác tháng "
                ".... /20....; triển khai nhiệm vụ trọng tâm công tác tháng "
                ".... /20.... Tham dự cuộc họp có [x]/[y] đồng chí. Trên cơ sở ý "
                "kiến thảo luận, thống nhất, Ban Chấp hành Đảng bộ sở kết luận:")

    E.doan(doc, "1- Giao các đồng chí Ủy viên Ban Chấp hành Đảng bộ sở; Bí thư "
                "các Chi bộ thường xuyên nắm bắt tư tưởng, tâm tư nguyện vọng "
                "của đảng viên, quần chúng thuộc chi bộ, đảng bộ sở; chỉ đạo "
                "thực hiện nghiêm các quy định về công tác phòng, chống ma túy "
                "trong nội bộ cơ quan, gia đình và nơi cư trú.")
    E.doan(doc, "[Nêu thêm nội dung chỉ đạo về công tác tư tưởng, tổ chức bộ máy "
                "trong tháng nếu có].")
    E.doan(doc, "2- Tiếp tục lãnh đạo, chỉ đạo thực hiện hiệu quả chương trình "
                "hành động của Ban Chấp hành Đảng bộ tỉnh thực hiện Nghị quyết "
                "Đại hội đại biểu toàn quốc lần thứ XIV của Đảng; [cập nhật các "
                "nhiệm vụ chính trị lớn đang triển khai]; thực hiện kiểm điểm, "
                "đánh giá, xếp loại chất lượng tổ chức đảng, đảng viên và tập "
                "thể, cá nhân cán bộ lãnh đạo, quản lý các cấp.")
    E.doan(doc, "3- Tiếp tục lãnh đạo, chỉ đạo thực hiện hiệu quả: (1) Đẩy mạnh "
                "học tập, thực hành tư tưởng, đạo đức, phương pháp, phong cách "
                "Hồ Chí Minh trong giai đoạn phát triển mới; (2) Công tác phát "
                "triển đảng; (3) Công tác phòng, chống ma túy; (4) Công tác "
                "quốc phòng, an ninh;… năm .... theo quy định.")
    E.doan(doc, "4- [Nội dung chỉ đạo riêng phát sinh trong tháng — ví dụ: rà "
                "soát, hoàn thiện phương án về cơ sở vật chất, đất đai, tài sản "
                "… nếu có].")
    E.doan(doc, "5- Lãnh đạo, chỉ đạo triển khai, thực hiện các văn bản chỉ đạo "
                "của cấp trên về đánh giá định kỳ hằng tháng đối với cán bộ lãnh "
                "đạo, quản lý các cấp trong hệ thống chính trị theo quy định.")
    E.doan(doc, "Lãnh đạo, chỉ đạo các Chi bộ quán triệt, triển khai các văn bản "
                "chỉ đạo của Trung ương, Tỉnh ủy về đẩy mạnh học tập, thực hành "
                "tư tưởng, đạo đức, phương pháp, phong cách Hồ Chí Minh trong "
                "giai đoạn phát triển mới, trong đó thực hiện nghiêm túc công "
                "tác: xây dựng kế hoạch, chương trình hành động, đưa vào nội "
                "dung sinh hoạt thường kỳ, thường xuyên kiểm tra đôn đốc việc "
                "thực hiện, công khai cam kết cá nhân và tiêu chí nêu gương.")
    E.doan(doc, "6- Lãnh đạo thực hiện nhiệm vụ chính trị. Thực hiện tốt Thông "
                "báo kết luận của đồng chí Giám đốc Sở Nội vụ tại hội nghị giao "
                "ban tháng .... /20...., trọng tâm là: [tóm tắt nhiệm vụ trọng "
                "tâm của các phòng, đơn vị trong tháng tới — tham chiếu Mẫu 02, "
                "Mục II].")
    E.doan(doc, "7- Giao các Chi bộ trực thuộc, các phòng chuyên môn, đơn vị "
                "thuộc Sở tiếp tục tham mưu thực hiện tốt công tác phòng, chống "
                "tham nhũng, lãng phí, tiêu cực đối với lĩnh vực được phân công "
                "phụ trách; [nêu kết quả rà soát trong kỳ báo cáo].")
    E.doan(doc, "8- Về công tác tiếp nhận, giải quyết đơn thư: Trong kỳ báo cáo "
                "(từ ngày __/__ đến ngày __/__/20....), Sở Nội vụ "
                "tiếp nhận [x] đơn, trong đó: [phân loại và kết quả xử lý cụ "
                "thể]. Giao Văn phòng Sở chủ trì, phối hợp với các phòng, đơn vị "
                "thuộc Sở tiếp tục tham mưu xem xét, xử lý, giải quyết kịp thời "
                "các đơn khiếu nại, tố cáo, kiến nghị, phản ánh phát sinh trong "
                "tháng .... /20.... (nếu có).")
    E.doan(doc, "9- Về công tác phát triển đảng viên: Đảng bộ có [x] quần chúng "
                "ưu tú. Qua theo dõi và báo cáo của các chi bộ, các đồng chí có "
                "tư tưởng lập trường vững vàng, chấp hành nghiêm chỉnh chủ "
                "trương, đường lối của Đảng, chính sách pháp luật của Nhà nước, "
                "quy chế làm việc của cơ quan; có ý thức tổ chức kỷ luật, tích "
                "cực học tập, bồi dưỡng nâng cao trình độ lý luận chính trị, "
                "chuyên môn nghiệp vụ; hoàn thành tốt nhiệm vụ được phân công; "
                "nhiệt tình trong hoạt động phong trào do các tổ chức đoàn thể "
                "phát động; không có hạn chế, khuyết điểm. Giao đồng chí Đảng "
                "ủy viên phụ trách công tác đảng vụ tiếp tục theo dõi, hướng "
                "dẫn, đẩy nhanh tiến độ công tác phát triển đảng viên theo kế "
                "hoạch đề ra.")
    E.doan(doc, "10- Về việc học tập và làm theo tư tưởng, đạo đức, phong cách "
                "Hồ Chí Minh và sinh hoạt chuyên đề: Tính đến tháng .... /20...., "
                "các Chi bộ trực thuộc đã hoàn thành [x]/[y] việc đăng ký làm "
                "theo tư tưởng, đạo đức, phong cách Hồ Chí Minh; hoàn thành "
                "[x]/[y] chuyên đề sinh hoạt năm .... Giao các Chi bộ tiếp tục "
                "chỉ đạo đảng viên thực hiện các việc đã đăng ký còn lại, hoàn "
                "thành chuyên đề sinh hoạt theo kế hoạch năm ....")
    E.doan(doc, "11- Chuẩn bị nội dung sinh hoạt chính trị dưới cờ tháng "
                ".... /20....: Giao đồng chí Đảng ủy viên phụ trách đảng vụ tham "
                "mưu chuẩn bị các nội dung cần quán triệt, triển khai liên quan "
                "đến lĩnh vực của ngành; giao Chi bộ được phân công chuẩn bị "
                "nội dung kể chuyện, chia sẻ cảm nhận về học tập tư tưởng, đạo "
                "đức, phong cách Hồ Chí Minh theo lịch phân công của Đảng ủy.")
    E.doan(doc, "Giao Tập thể Lãnh đạo sở chỉ đạo, thực hiện chế độ, chính sách "
                "đối với công chức, viên chức và người lao động năm .... bảo "
                "đảm kịp thời, theo quy định.")
    E.doan(doc, "12- Quán triệt và yêu cầu các Chi bộ trực thuộc quán triệt đến "
                "toàn thể đảng viên, công chức, viên chức thuộc Chi bộ các văn "
                "bản đã được quán triệt tại cuộc họp (có danh sách kèm theo).")
    E.doan(doc, "Đề nghị Tập thể lãnh đạo sở, cấp uỷ các chi bộ nghiêm túc triển "
                "khai thực hiện.")

    E.noi_nhan_va_chu_ky(
        doc,
        noi_nhan=["Đảng ủy Ủy ban nhân dân tỉnh", "Ủy viên Ban Chấp hành Đảng "
                  "bộ Sở", "Tập thể Lãnh đạo Sở", "Các chi bộ trực thuộc"],
        luu="Lưu VT",
        quyen_han="T/M ĐẢNG ỦY", chuc_vu="BÍ THƯ", ho_ten="[Họ và tên]",
    )

    # ================= PHỤ LỤC =================
    E.phu_luc(doc, so="", tieu_de="DANH SÁCH CÁC VĂN BẢN QUÁN TRIỆT "
                                  "THÁNG .... /20....",
              chi_dan="(Ban hành kèm theo Thông báo kết luận của Ban Chấp hành "
                      "Đảng bộ sở số    -TB/ĐU ngày __ tháng __ năm 20....)")
    for i in range(1, 4):
        E.doan(doc, f"({i}) [Tên loại văn bản, số ký hiệu, ngày ban hành, cơ "
                    f"quan ban hành và trích yếu văn bản thứ {i} đã quán triệt "
                    "trong tháng]" + ("." if i == 3 else ";"))
    E.doan(doc, "…(bổ sung/bớt dòng theo số văn bản thực tế phát sinh trong "
                "tháng — nên đồng bộ với Phụ lục của Mẫu 02)…",
           thut=False, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    E.luu_file(doc, XUAT)


if __name__ == "__main__":
    main()
