# -*- coding: utf-8 -*-
"""MẪU 02 — BÁO CÁO kết quả công tác xây dựng Đảng tháng [N],
chương trình công tác tháng [N+1] (kèm Phụ lục danh mục văn bản đã quán triệt).
Phỏng theo: 2__Bao_cao_T9_2026.docx
"""
import hd05_engine as E
from docx.enum.text import WD_ALIGN_PARAGRAPH
from _helpers import doan_hh

XUAT = "/mnt/user-data/outputs/Mau_02_Bao_cao_cong_tac_xay_dung_Dang_hang_thang.docx"

PHONG_BAN = [
    "Phòng Tổ chức cán bộ", "Phòng Kế hoạch - Tài chính", "Công tác Văn phòng",
    "Phòng Thi đua, khen thưởng", "Phòng Xây dựng chính quyền",
    "Phòng Cải cách hành chính", "Phòng Người có công và Lao động, việc làm",
    "Trung tâm Lưu trữ, việc làm, người có công",
]


def main():
    doc = E.tao_van_ban(
        tieu_de_dia_danh_ngay="Sơn La, ngày .... tháng .... năm 20....",
        co_quan_cap_tren="Đảng bộ Ủy ban nhân dân tỉnh",
        ten_co_quan="Đảng ủy Sở Nội vụ",
        so_ky_hieu_="Số      -BC/ĐU",
        ten_loai="Báo cáo",
        trich_yeu="kết quả công tác xây dựng Đảng tháng .... /20....,\n"
                  "chương trình công tác tháng .... /20....",
        co_noi_dung=14, dan_dong_pt=20,
    )

    E.doan(doc, "Căn cứ Quy chế hoạt động, Đảng ủy Sở Nội vụ báo cáo kết quả công "
                "tác xây dựng Đảng tháng .... /20...., chương trình công tác tháng "
                ".... /20.... như sau:")

    # ================= PHẦN I =================
    E.muc_la_ma(doc, "I", "KẾT QUẢ THỰC HIỆN NHIỆM VỤ THÁNG ..../20....")
    E.doan(doc, "Đảng ủy đã lãnh đạo, chỉ đạo các Chi bộ trực thuộc, các cơ quan, "
                "đơn vị bám sát chương trình công tác tháng .... /20....; tổ chức "
                "sinh hoạt định kỳ, đánh giá kết quả thực hiện nhiệm vụ tháng "
                ".... /20.... bảo đảm đúng quy định.")

    doan_hh(doc, [
        ("1", False, False),
        ("- Đảng ủy đã lãnh đạo cơ quan, đảng viên trong các Chi bộ trực thuộc, "
         "các cơ quan, đơn vị bám sát kế hoạch, chương trình công tác, đặc biệt là "
         "tập trung thực hiện tốt Thông báo kết luận của đồng chí Giám đốc Sở Nội "
         "vụ tại hội nghị giao ban tháng .... /20...., trọng tâm là:", False, False),
    ])
    for i, tp in enumerate(PHONG_BAN, start=1):
        doan_hh(doc, [
            (f"({i}) ", False, False),
            (f"{tp}: ", False, True),
            ("[Nêu cụ thể các nhiệm vụ, văn bản đã tham mưu, kết quả nổi bật trong "
             "tháng của phòng/đơn vị — kèm số liệu nếu có].", False, False),
        ])

    E.doan(doc, "2- Tổ chức quán triệt [số lượng] văn bản của Trung ương, Tỉnh ủy "
                "tới cán bộ, đảng viên trong toàn Đảng bộ bảo đảm nghiêm túc, kịp "
                "thời, đúng tiến độ đề ra (có Phụ lục kèm theo).")
    E.doan(doc, "3- Tiếp tục lãnh đạo, chỉ đạo thực hiện hiệu quả chương trình hành "
                "động của Ban Chấp hành Đảng bộ tỉnh thực hiện Nghị quyết Đại hội "
                "đại biểu toàn quốc lần thứ XIV của Đảng; [cập nhật các nhiệm vụ "
                "chính trị lớn đang triển khai trong tháng]; thực hiện kiểm điểm, "
                "đánh giá, xếp loại chất lượng tổ chức đảng, đảng viên và tập thể, "
                "cá nhân cán bộ lãnh đạo, quản lý các cấp.")
    E.doan(doc, "4- Tiếp tục lãnh đạo, chỉ đạo thực hiện hiệu quả: (1) Đẩy mạnh học "
                "tập, thực hành tư tưởng, đạo đức, phương pháp, phong cách Hồ Chí "
                "Minh trong giai đoạn phát triển mới; (2) Công tác phát triển đảng; "
                "(3) Công tác phòng, chống ma túy; (4) Công tác quốc phòng, an "
                "ninh;… năm .... theo quy định.")
    E.doan(doc, "5- Lãnh đạo, chỉ đạo triển khai, thực hiện các văn bản chỉ đạo của "
                "cấp trên về đánh giá định kỳ hằng tháng đối với cán bộ lãnh đạo, "
                "quản lý các cấp trong hệ thống chính trị theo quy định; lãnh đạo, "
                "chỉ đạo các Chi bộ tiếp tục quán triệt, triển khai việc học tập, "
                "làm theo tư tưởng, đạo đức, phong cách Hồ Chí Minh gắn với sinh "
                "hoạt thường kỳ, kiểm tra, đôn đốc việc thực hiện, công khai cam "
                "kết cá nhân và tiêu chí nêu gương.")
    E.doan(doc, "6- Tổ chức Hội nghị Ban Chấp hành Đảng bộ tháng .... /20.... theo "
                "Chương trình đã ban hành, nghe báo cáo: kết quả công tác xây dựng "
                "Đảng tháng .... /20...., nhiệm vụ tháng .... /20....; tình hình "
                "tiếp nhận, xử lý đơn thư, công tác phòng, chống tham nhũng, tiêu "
                "cực tháng .... /20....; kết quả công tác phát triển đảng tháng "
                ".... /20....; kết quả thực hiện việc đăng ký những việc làm theo "
                "tư tưởng, đạo đức, phong cách Hồ Chí Minh và sinh hoạt chuyên đề "
                "tháng .... /20....")
    E.doan(doc, "7- Thường xuyên nắm bắt tư tưởng, tâm tư, nguyện vọng của đảng "
                "viên, quần chúng thuộc chi bộ, đảng bộ Sở. Chỉ đạo thực hiện "
                "nghiêm các quy định về công tác phòng, chống ma túy trong nội bộ "
                "cơ quan, gia đình và nơi cư trú.")
    E.doan(doc, "8- Tiếp tục lãnh đạo, chỉ đạo công tác phát triển đảng viên của "
                "Đảng bộ theo kế hoạch đề ra. Qua theo dõi, có [số lượng] đồng chí "
                "quần chúng ưu tú có tư tưởng lập trường vững vàng, chấp hành "
                "nghiêm chỉnh chủ trương, đường lối của Đảng, chính sách pháp luật "
                "của Nhà nước, quy chế làm việc của cơ quan; hoàn thành tốt nhiệm "
                "vụ chuyên môn được phân công; nhiệt tình trong hoạt động phong "
                "trào do các tổ chức đoàn thể phát động.")
    E.doan(doc, "9- Lãnh đạo, chỉ đạo thực hiện chế độ, chính sách đối với công "
                "chức, viên chức và người lao động năm .... theo quy định.")

    # ================= PHẦN II =================
    E.muc_la_ma(doc, "II", "CHƯƠNG TRÌNH CÔNG TÁC THÁNG ..../20....")
    E.doan(doc, "1- Tăng cường công tác lãnh đạo, chỉ đạo của cấp ủy, tập trung "
                "lãnh đạo cán bộ, đảng viên thực hiện tốt công tác giáo dục chính "
                "trị tư tưởng, phối hợp giữa quản lý điều hành của chính quyền với "
                "các hoạt động của đoàn thể. Tôn trọng và phát huy quyền làm chủ "
                "của cán bộ, đảng viên, nắm bắt mọi tâm tư, nguyện vọng của cán "
                "bộ, đảng viên và giải quyết theo đúng chế độ, chính sách và pháp "
                "luật lao động.")
    E.doan(doc, "2- Tiếp tục lãnh đạo, chỉ đạo thực hiện hiệu quả chương trình "
                "hành động của Ban Chấp hành Đảng bộ tỉnh thực hiện Nghị quyết Đại "
                "hội đại biểu toàn quốc lần thứ XIV của Đảng; [cập nhật nhiệm vụ "
                "chính trị trọng tâm tháng tới]; thực hiện kiểm điểm, đánh giá, "
                "xếp loại chất lượng tổ chức đảng, đảng viên và tập thể, cá nhân "
                "cán bộ lãnh đạo, quản lý các cấp.")
    E.doan(doc, "3- Tiếp tục lãnh đạo, chỉ đạo thực hiện hiệu quả: (1) Đẩy mạnh "
                "học tập, thực hành tư tưởng, đạo đức, phương pháp, phong cách Hồ "
                "Chí Minh trong giai đoạn phát triển mới; (2) Công tác phát triển "
                "đảng; (3) Công tác phòng, chống ma túy; (4) Công tác quốc phòng, "
                "an ninh;… năm .... theo quy định.")
    E.doan(doc, "4- Lãnh đạo, chỉ đạo tiếp tục triển khai, thực hiện các văn bản "
                "chỉ đạo của cấp trên về đánh giá định kỳ hằng tháng đối với cán "
                "bộ lãnh đạo, quản lý các cấp trong hệ thống chính trị theo quy "
                "định; lãnh đạo, chỉ đạo các Chi bộ tiếp tục quán triệt, triển khai "
                "việc học tập, làm theo tư tưởng, đạo đức, phong cách Hồ Chí Minh "
                "gắn với sinh hoạt thường kỳ, kiểm tra, đôn đốc việc thực hiện, "
                "công khai cam kết cá nhân và tiêu chí nêu gương.")
    doan_hh(doc, [
        ("5", False, False),
        ("- Lãnh đạo thực hiện nhiệm vụ chính trị. Thực hiện tốt Thông báo kết "
         "luận của đồng chí Giám đốc Sở Nội vụ tại hội nghị giao ban tháng "
         ".... /20...., trọng tâm là:", False, False),
    ])
    for i, tp in enumerate(PHONG_BAN, start=1):
        doan_hh(doc, [
            (f"({i}) ", False, False),
            (f"{tp}: ", False, True),
            ("[Nêu nhiệm vụ trọng tâm phòng/đơn vị dự kiến triển khai trong tháng "
             "tới].", False, False),
        ])
    E.doan(doc, "6- Chỉ đạo Ủy ban Kiểm tra đảng ủy tham mưu thực hiện tốt việc "
                "giám sát thường xuyên đối với các chi bộ; giám sát việc thực hiện "
                "chức trách, nhiệm vụ được giao; phẩm chất đạo đức, lối sống; "
                "chấp hành kỷ luật đối với các đồng chí cấp ủy viên các chi bộ "
                "trực thuộc Đảng bộ được phân công phụ trách, báo cáo Đảng ủy "
                "theo quy định.")
    E.doan(doc, "7- Tiếp tục lãnh đạo, chỉ đạo công tác phát triển đảng viên của "
                "Đảng bộ theo kế hoạch đề ra; theo dõi, báo cáo kết quả phát triển "
                "đảng đối với quần chúng ưu tú theo quy định.")
    E.doan(doc, "8- Lãnh đạo, chỉ đạo các đồng chí Ủy viên Ban Chấp hành Đảng ủy, "
                "Bí thư Chi bộ căn cứ chức năng, nhiệm vụ được giao chuẩn bị nội "
                "dung sinh hoạt chính trị dưới cờ tháng .... /20.... đúng quy "
                "định.")
    E.doan(doc, "9- Tiếp tục quán triệt, triển khai kịp thời các nghị quyết, chỉ "
                "thị, kết luận, quy định mới ban hành của Trung ương, Tỉnh ủy tới "
                "cán bộ, đảng viên trong toàn Đảng bộ.")

    E.doan(doc, "Đảng ủy Sở Nội vụ trân trọng báo cáo.", thut=False, sau=0)

    E.noi_nhan_va_chu_ky(
        doc,
        noi_nhan=["Đảng uỷ Ủy ban nhân dân tỉnh", "Các chi bộ trực thuộc"],
        luu="Lưu VT",
        quyen_han="T/M ĐẢNG ỦY", chuc_vu="BÍ THƯ", ho_ten="[Họ và tên]",
    )

    # ================= PHỤ LỤC =================
    E.phu_luc(doc, so="", tieu_de="DANH MỤC VĂN BẢN ĐÃ QUÁN TRIỆT",
              chi_dan="(Kèm theo Báo cáo số      -BC/ĐU của Đảng ủy Sở Nội vụ)")
    for i in range(1, 4):
        E.doan(doc, f"{i}. [Tên loại văn bản, số ký hiệu, ngày ban hành, cơ quan "
                    f"ban hành và trích yếu văn bản thứ {i} đã quán triệt trong "
                    "tháng]" + ("." if i == 3 else ";"))
    E.doan(doc, "…(bổ sung/bớt dòng theo số văn bản thực tế phát sinh trong tháng)…",
           thut=False, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    E.luu_file(doc, XUAT)


if __name__ == "__main__":
    main()
