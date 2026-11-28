# -*- coding: utf-8 -*-
"""MẪU 01 — CHƯƠNG TRÌNH họp Ban Chấp hành Đảng bộ Sở Nội vụ hằng tháng.
Phỏng theo: 1__Chuong_trinh_T9_2026.doc
"""
import hd05_engine as E
from docx.enum.text import WD_ALIGN_PARAGRAPH
from _helpers import doan_hh

XUAT = "/mnt/user-data/outputs/Mau_01_Chuong_trinh_hop_BCH_Dang_bo_hang_thang.docx"


def main():
    doc = E.tao_van_ban(
        tieu_de_dia_danh_ngay="Sơn La, ngày .... tháng .... năm 20....",
        co_quan_cap_tren="Đảng bộ Ủy ban nhân dân tỉnh",
        ten_co_quan="Đảng ủy Sở Nội vụ",
        so_ky_hieu_="",
        ten_loai="Chương trình",
        trich_yeu="Họp Ban Chấp hành Đảng bộ tháng .... năm 20....",
        co_noi_dung=14, dan_dong_pt=20,
    )

    doan_hh(doc, [("(Dự kiến bắt đầu từ __ h00’, ngày __ tháng __ năm 20__ "
                   "tại Phòng họp số 01, Sở Nội vụ)", False, True)],
            thut=False, align=WD_ALIGN_PARAGRAPH.CENTER, sau=14)

    doan_hh(doc, [
        ("1", True, False),
        ("- Báo cáo kết quả công tác xây dựng đảng tháng .... /20...., "
         "nhiệm vụ tháng .... /20.... ", False, False),
        ("(Đ/c [Họ và tên] - Bí thư đảng ủy).", False, True),
    ])
    doan_hh(doc, [
        ("2", True, False),
        ("- Nghe báo cáo tình hình tiếp nhận, xử lý đơn thư tháng .... /20....; "
         "báo cáo công tác phòng, chống tham nhũng, tiêu cực tháng .... /20.... ", False, False),
        ("(Đ/c [Họ và tên] - Phó Bí thư đảng ủy).", False, True),
    ])
    doan_hh(doc, [
        ("3", True, False),
        ("- Báo cáo kết quả công tác phát triển đảng tháng .... /20.... ", False, False),
        ("(Đ/c [Họ và tên] - Đảng ủy viên).", False, True),
    ])
    doan_hh(doc, [
        ("4", True, False),
        ("- Báo cáo tổng hợp và kết quả thực hiện việc đăng ký những việc làm "
         "theo tư tưởng, đạo đức, phong cách Hồ Chí Minh và sinh hoạt chuyên đề "
         "tháng .... /20.... ", False, False),
        ("(Đ/c [Họ và tên] - Đảng ủy viên).", False, True),
    ])
    doan_hh(doc, [
        ("5", True, False),
        ("- Quán triệt các văn bản:", False, False),
    ])
    for i, ph in enumerate(
        ["[Tên loại, số ký hiệu, ngày ban hành, cơ quan ban hành và trích yếu "
         "văn bản thứ nhất cần quán triệt trong tháng]",
         "[Văn bản thứ hai …]",
         "[Văn bản thứ ba … — bổ sung/bớt dòng theo số văn bản thực tế phát sinh "
         "trong tháng]"], start=1):
        E.doan(doc, f"({i}) {ph};" if i < 3 else f"({i}) {ph}.")

    E.chan_trang_cuoi(doc, khong_pho_bien=False)
    E.luu_file(doc, XUAT)


if __name__ == "__main__":
    main()
