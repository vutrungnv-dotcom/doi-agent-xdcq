# -*- coding: utf-8 -*-
"""MẪU 03 — BÁO CÁO kết quả công tác phát triển đảng viên tháng [N]
(báo cáo nội bộ của đồng chí phụ trách công tác đảng vụ trình Đảng ủy — không
có tên cơ quan ban hành/số ký hiệu, đúng như văn bản gốc).
Phỏng theo: 5__Bao_cao_phat_trien_dang_vien_T9_2026.doc
"""
import hd05_engine as E

XUAT = "/mnt/user-data/outputs/Mau_03_Bao_cao_cong_tac_phat_trien_dang_vien_hang_thang.docx"


def tao_van_ban_don_gian(dia_danh_ngay, ten_loai, trich_yeu,
                          co_noi_dung=14, dan_dong_pt=20):
    """Thể thức rút gọn: chỉ có tiêu đề 'ĐẢNG CỘNG SẢN VIỆT NAM' + địa danh,
    ngày — không có tên cơ quan ban hành, không số ký hiệu (văn bản làm việc
    nội bộ, do cá nhân đảng ủy viên báo cáo, không phải văn bản do Đảng ủy ban
    hành nên không áp khối thể thức đầy đủ của HD 05)."""
    doc = E.Document()
    st = doc.styles['Normal']
    st.font.name = E.FONT
    st.font.size = E.Pt(co_noi_dung)
    st.font.color.rgb = E.RGBColor(0, 0, 0)
    rf = st.element.get_or_add_rPr().find(E.qn('w:rFonts'))
    if rf is None:
        rf = E.OxmlElement('w:rFonts')
        st.element.get_or_add_rPr().insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rf.set(E.qn(a), E.FONT)
    pf = st.paragraph_format
    pf.line_spacing = E.Pt(dan_dong_pt)
    pf.line_spacing_rule = E.WD_LINE_SPACING.EXACTLY
    pf.space_before = E.Pt(0)
    pf.space_after = E.CACH_DOAN
    pf.widow_control = True

    s = doc.sections[0]
    s.page_width, s.page_height = E.KHO_GIAY
    s.top_margin, s.bottom_margin = E.LE_TREN, E.LE_DUOI
    s.left_margin, s.right_margin = E.LE_TRAI, E.LE_PHAI
    s.header_distance = E.SO_TRANG_CACH_MEP_TREN
    s.footer_distance = E.Mm(10)
    s.different_first_page_header_footer = True
    E._so_trang(s)
    doc._hd05 = dict(co_noi_dung=co_noi_dung, dan_dong=E.Pt(dan_dong_pt))

    TIEU_DE = "ĐẢNG CỘNG SẢN VIỆT NAM"
    w_td = E.do_dai_pt(TIEU_DE, E.CO_TIEU_DE, bold=True)
    lui = max((E.RONG_VUNG_CHU.pt - w_td) / 2, 0)
    p1 = E._p(doc, TIEU_DE, E.CO_TIEU_DE, bold=True,
              align=E.WD_ALIGN_PARAGRAPH.CENTER)
    p1.paragraph_format.left_indent = E.Pt(lui)
    p1.paragraph_format.right_indent = E.Pt(lui)
    E._ke_duoi(p1)
    E._p(doc, dia_danh_ngay, E.CO_DIA_DANH, italic=True,
         align=E.WD_ALIGN_PARAGRAPH.CENTER, truoc=2, sau=12)

    E._p(doc, ten_loai.upper(), E.CO_TEN_LOAI, bold=True,
         align=E.WD_ALIGN_PARAGRAPH.CENTER, truoc=6, sau=0)
    E._p(doc, trich_yeu, E.CO_TRICH_YEU, bold=True,
         align=E.WD_ALIGN_PARAGRAPH.CENTER, sau=12)
    return doc


def khoi_nguoi(doc, so_muc, ten_va_chuc_vu, nhiem_vu_phan_cong,
               tong_so_nv, so_hoan_thanh, chi_tiet, ghi_chu_don_vi=""):
    E.de_muc(doc, f"{so_muc}- {ten_va_chuc_vu}{ghi_chu_don_vi}")
    E.doan(doc, f"Nhiệm vụ được phân công: {nhiem_vu_phan_cong}")
    E.doan(doc, f"+ Tổng số nhiệm vụ được giao: {tong_so_nv}.")
    E.doan(doc, f"+ Số việc đã hoàn thành: {so_hoan_thanh} nhiệm vụ “{chi_tiet}”.")
    E.doan(doc, "* Đánh giá chung tháng .... /20....: Có ý thức chấp hành nghiêm "
                "đường lối, chủ trương, chính sách của Đảng và pháp luật của Nhà "
                "nước, quy chế của cơ quan; có phẩm chất chính trị, đạo đức và "
                "lối sống tốt; có tinh thần trách nhiệm trong công việc, hoàn "
                "thành tốt nhiệm vụ được giao đảm bảo tiến độ, chất lượng.")
    E.doan(doc, "Hạn chế, khuyết điểm: [Không / nêu cụ thể nếu có].")


def main():
    doc = tao_van_ban_don_gian(
        dia_danh_ngay="Sơn La, ngày .... tháng .... năm 20....",
        ten_loai="Báo cáo",
        trich_yeu="Kết quả công tác phát triển đảng tháng .... /20....",
    )

    E.doan(doc, "Căn cứ báo cáo của các chi bộ, tôi báo cáo kết quả công tác "
                "phát triển đảng tháng .... /20...., cụ thể như sau:")

    E.de_muc(doc, "1- Số lượng quần chúng ưu tú: [X]")
    for i, (ten, cv, gc) in enumerate([
        ("[Họ và tên]", "[Chức danh/chức vụ, phòng/đơn vị công tác]", ""),
        ("[Họ và tên]", "[Chức danh/chức vụ, phòng/đơn vị công tác]",
         " (Biệt phái tại [đơn vị], nếu có)"),
    ], start=1):
        E.doan(doc, f"1.{i}. Quần chúng {ten}, {cv}{gc}.")
    E.doan(doc, "…(liệt kê đủ số lượng quần chúng ưu tú thực tế của tháng, đánh "
                "số 1.3, 1.4… tiếp theo)…", italic=True)

    E.de_muc(doc, "2- Về phẩm chất chính trị")
    E.doan(doc, "Có tư tưởng lập trường vững vàng, luôn chấp hành nghiêm chỉnh "
                "chủ trương, đường lối của Đảng, chính sách pháp luật của Nhà "
                "nước, quy chế làm việc của cơ quan.")

    E.de_muc(doc, "3- Về năng lực công tác và kết quả thực hiện nhiệm vụ")
    E.doan(doc, "- Có ý thức tổ chức kỷ luật; tích cực nghiên cứu, học tập, bồi "
                "dưỡng để không ngừng nâng cao kiến thức về lý luận chính trị, "
                "trình độ chuyên môn nghiệp vụ đáp ứng yêu cầu nhiệm vụ được "
                "giao, có tinh thần trách nhiệm trong công việc. Hoàn thành tốt "
                "nhiệm vụ chuyên môn được phân công.")
    E.doan(doc, "- Nhiệt tình trong hoạt động phong trào do các tổ chức đoàn thể "
                "phát động, đóng đoàn phí công đoàn đầy đủ, đúng thời gian quy "
                "định.")

    E.de_muc(doc, "4- Kết quả triển khai, thực hiện nhiệm vụ")
    khoi_nguoi(
        doc, "4.1", "[Họ và tên], [Chức danh, phòng/đơn vị]",
        "[Tóm tắt nhiệm vụ thường xuyên được phân công].",
        "[số]", "[số]/[số]",
        "[Liệt kê cụ thể từng đầu việc đã hoàn thành trong tháng, đánh số "
        "(1), (2), (3)…]",
    )
    khoi_nguoi(
        doc, "4.2", "[Họ và tên], [Chức danh, phòng/đơn vị]",
        "[Tóm tắt nhiệm vụ thường xuyên được phân công].",
        "[số]", "[số]/[số]",
        "[Liệt kê cụ thể từng đầu việc đã hoàn thành trong tháng, đánh số "
        "(1), (2), (3)…]",
    )
    E.doan(doc, "…(lập một khối 4.x riêng cho từng quần chúng ưu tú tại mục 1, "
                "theo đúng thứ tự đã nêu)…", italic=True)

    E.de_muc(doc, "5- Về đạo đức, lối sống")
    E.doan(doc, "Có lối sống lành mạnh, hoà nhã, đoàn kết với mọi người, thẳng "
                "thắn không vụ lợi cá nhân, biết đặt lợi ích của bản thân trong "
                "lợi ích của tập thể.")
    E.doan(doc, "Tích cực xây dựng và củng cố tình đoàn kết, gắn bó trong nội bộ "
                "cơ quan, hoà đồng với đồng nghiệp, với nhân dân.")

    E.doan(doc, "Trên đây là báo cáo kết quả công tác phát triển đảng tháng "
                ".... /20....")

    E._p(doc, "", E.CO_NOI_DUNG, sau=0, truoc=18)
    E._p(doc, "NGƯỜI BÁO CÁO", E.CO_HO_TEN, bold=True,
         align=E.WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    for _ in range(3):
        E._p(doc, "", E.CO_HO_TEN, align=E.WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    E._p(doc, "[Họ và tên]", E.CO_HO_TEN, bold=True,
         align=E.WD_ALIGN_PARAGRAPH.CENTER, sau=0)

    E.luu_file(doc, XUAT)


if __name__ == "__main__":
    main()
