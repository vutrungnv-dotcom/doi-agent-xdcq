# -*- coding: utf-8 -*-
"""MẪU 04 — BÁO CÁO tổng hợp việc đăng ký, thực hiện việc làm theo tư tưởng,
đạo đức, phong cách Hồ Chí Minh và sinh hoạt chuyên đề của các chi bộ — tháng [N].
Phỏng theo: 6__BC_viec_hoc_tap_lam_theo_tam_guong_dao_duc_HCM_T5.doc
"""
import hd05_engine as E
from docx.enum.text import WD_ALIGN_PARAGRAPH

XUAT = "/mnt/user-data/outputs/Mau_04_Bao_cao_hoc_tap_lam_theo_HCM_va_sinh_hoat_chuyen_de.docx"

CHI_BO = ["Chi bộ I", "Chi bộ II", "Chi bộ III"]


def main():
    doc = E.tao_van_ban(
        tieu_de_dia_danh_ngay="Sơn La, ngày .... tháng .... năm 20....",
        co_quan_cap_tren="Đảng bộ Ủy ban nhân dân tỉnh",
        ten_co_quan="Đảng ủy Sở Nội vụ",
        so_ky_hieu_="",
        ten_loai="Báo cáo",
        trich_yeu="Tổng hợp và kết quả thực hiện việc đăng ký những việc làm\n"
                  "theo tư tưởng, đạo đức, phong cách Hồ Chí Minh\n"
                  "và sinh hoạt chuyên đề tháng .... /20....",
        co_noi_dung=14, dan_dong_pt=20,
    )

    E.doan(doc, "Căn cứ Kế hoạch số 171-KH/ĐU ngày 21 tháng 01 năm 2026 của Đảng "
                "ủy Sở Nội vụ thực hiện Kết luận số 01-KL/TW ngày 18/5/2021 của "
                "Bộ Chính trị về tiếp tục thực hiện Chỉ thị số 05-CT/TW \"Về đẩy "
                "mạnh học tập và làm theo tư tưởng, đạo đức, phong cách Hồ Chí "
                "Minh\"; Nghị quyết số 894-NQ/ĐU ngày 24/12/2024 của Đảng ủy sở về "
                "tổ chức sinh hoạt chuyên đề của các chi bộ trực thuộc năm ....")
    E.doan(doc, "Đảng ủy Sở Nội vụ báo cáo tổng hợp và kết quả thực hiện việc "
                "đăng ký những việc làm theo tư tưởng, đạo đức, phong cách Hồ "
                "Chí Minh; sinh hoạt chuyên đề tính đến tháng .... /20...., như "
                "sau:")

    E.muc_la_ma(doc, "I", "Việc học tập và làm theo tấm gương đạo đức, phong "
                          "cách Hồ Chí Minh")
    for i, cb in enumerate(CHI_BO, start=1):
        E.doan(doc, f"{i}. {cb}: Đã hoàn thành [x]/[y] việc; tính đến tháng "
                    ".... đã hoàn thành [lũy kế x]/[lũy kế y] việc.")
    E.doan(doc, "…(thêm dòng nếu Đảng bộ có nhiều hơn 3 chi bộ trực thuộc)…",
           italic=True)
    E.doan(doc, "(Có biểu chi tiết của các Chi bộ gửi kèm)", thut=False,
           italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    E.doan(doc, "Tổng số: Đã hoàn thành [tổng x]/[tổng y] việc.", bold=True)

    E.muc_la_ma(doc, "II", "Sinh hoạt chuyên đề")
    for i, cb in enumerate(CHI_BO, start=1):
        E.doan(doc, f"{i}. {cb}: [Nêu rõ trong tháng có/không có sinh hoạt "
                    "chuyên đề theo Kế hoạch; nếu có, ghi tên chuyên đề đã sinh "
                    "hoạt]. Lũy kế năm ....: đã hoàn thành [x]/[y] chuyên đề.")
    E.doan(doc, "Tổng số: Đã hoàn thành [tổng x]/[tổng y] chuyên đề.", bold=True)
    E.doan(doc, "(có báo cáo chi tiết của các Chi bộ gửi kèm)", thut=False,
           italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    E.doan(doc, "Xin báo cáo trước cuộc họp Ban Chấp hành Đảng bộ sở tháng "
                ".... /20....", italic=True)

    E.noi_nhan_va_chu_ky(
        doc,
        noi_nhan=["Các đồng chí UV BCH Đảng uỷ Sở"],
        luu="Lưu",
        quyen_han=None, chuc_vu="NGƯỜI TỔNG HỢP", ho_ten="[Họ và tên]",
    )

    E.luu_file(doc, XUAT)


if __name__ == "__main__":
    main()
