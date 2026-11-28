# -*- coding: utf-8 -*-
"""
hd05_engine.py — Engine soạn VĂN BẢN CỦA ĐẢNG đúng
Hướng dẫn số 05-HD/VPTW, ngày 27/5/2026 của Văn phòng Trung ương Đảng.

Mọi con số thể thức (cỡ chữ, lề, dãn dòng, độ dài đường kẻ, vị trí số trang)
đã mã hoá sẵn theo Phần II và Phụ lục 1, 2, 3 của HD 05. KHÔNG sửa các hằng số
trong mục THAM SỐ THỂ THỨC trừ khi HD 05 được sửa đổi.

Yêu cầu: python-docx >= 1.0, fontTools (để đo độ dài dòng chữ), font
Liberation Serif hoặc Times New Roman (đo metric).
"""
from __future__ import annotations

import os
import re

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

# ─────────────────────────────────────────────────────────────────────────────
# THAM SỐ THỂ THỨC — HD 05-HD/VPTW (Phần II mục IV + Phụ lục 2)
# ─────────────────────────────────────────────────────────────────────────────
FONT = "Times New Roman"          # IV.1 — Unicode TCVN 6909:2001, màu đen
KHO_GIAY = (Mm(210), Mm(297))     # IV.3 — A4

LE_TREN = Mm(20)                  # IV.4.1.1
LE_DUOI = Mm(20)                  # IV.4.1.2
LE_TRAI = Mm(30)                  # IV.4.1.3
LE_PHAI = Mm(15)                  # IV.4.1.4
RONG_VUNG_CHU = Mm(165)           # 210 - 30 - 15

SO_TRANG_CACH_MEP_TREN = Mm(10)   # IV.5.1 — số trang ở LỀ TRÊN, canh giữa
CO_SO_TRANG = 14                  # Phụ lục 2, dòng 15 (in thường, đứng)

# Cỡ chữ từng thành phần (Phụ lục 2)
CO_TIEU_DE = 15                   # ĐẢNG CỘNG SẢN VIỆT NAM — in hoa, đứng, đậm
CO_TEN_CQ = 14                    # tên cơ quan — in hoa (cấp trên: không đậm)
CO_SO_KY_HIEU = 14                # in thường, đứng
CO_DIA_DANH = 14                  # in thường, NGHIÊNG
CO_TEN_LOAI = 16                  # in hoa, đứng, đậm (cho phép 15-16)
CO_TRICH_YEU = 15                 # in thường, đứng, đậm (cho phép 14-15)
CO_TRICH_YEU_CV = 12              # công văn — in thường, NGHIÊNG
CO_TAC_GIA = 14                   # dòng tác giả trong tên loại (VD: CỦA BAN THƯỜNG VỤ THÀNH UỶ)
CO_NOI_DUNG = 14                  # in thường, đứng (cho phép 14-15)
CO_QUYEN_HAN = 14                 # in hoa, đứng, đậm
CO_CHUC_VU = 14                   # in hoa, đứng (KHÔNG đậm)
CO_HO_TEN = 14                    # in thường, đứng, ĐẬM
CO_KINH_GUI = 14                  # "Kính gửi"/"Kính trình" — NGHIÊNG
CO_NOI_NHAN_TU = 14               # từ "Nơi nhận" — đứng, GẠCH CHÂN
CO_NOI_NHAN_DS = 12               # danh sách nơi nhận — in thường, đứng
CO_KHAN = 14                      # in hoa, đứng, đậm
CO_PHAM_VI = 12                   # chỉ dẫn lưu hành — in hoa, đứng, đậm
CO_DU_THAO = 14                   # chỉ dẫn dự thảo — in thường, NGHIÊNG
CO_KY_HIEU_NSD = 11               # ký hiệu người soạn thảo + số bản
CO_LIEN_HE = 10                   # thông tin liên hệ cơ quan
CO_BAN_SAO = 13                   # "BẢN SAO VĂN BẢN" — Phụ lục 3

# Nội dung văn bản (II.6.2.2)
THUT_DAU_DONG = Mm(10)            # "chữ đầu dòng lùi vào khoảng 10 mm"
CACH_DOAN = Pt(6)                 # Spacing tối thiểu 6pt
DAN_DONG = Pt(20)                 # Line spacing 18pt-22pt, EXACTLY
DAN_DONG_MIN, DAN_DONG_MAX = 18, 22

DAU_SAO = "*"                     # II.2.2.1 — dưới tên cơ quan ban hành
GACH_NGAN_CACH = "-----"          # II.5.2.1 — 05 dấu gạch nối dưới trích yếu
DO_DAY_KE = 6                     # nét liền 0.75pt (sz tính theo 1/8 pt)

# Đường dẫn font để đo độ dài dòng chữ (Liberation Serif tương thích metric
# với Times New Roman)
_FONT_FILES = {
    (False, False): [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "C:/Windows/Fonts/times.ttf",
    ],
    (True, False): [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "C:/Windows/Fonts/timesbd.ttf",
    ],
    (False, True): [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
        "C:/Windows/Fonts/timesi.ttf",
    ],
    (True, True): [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf",
        "C:/Windows/Fonts/timesbi.ttf",
    ],
}
_metric_cache: dict = {}


def do_dai_pt(text: str, size: float, bold: bool = False, italic: bool = False) -> float:
    """Độ dài thực của dòng chữ (đơn vị pt). Dùng để vẽ đường kẻ ngang
    'dài bằng độ dài tiêu đề' (II.1.2)."""
    key = (bold, italic)
    if key not in _metric_cache:
        from fontTools.ttLib import TTFont
        path = next((p for p in _FONT_FILES[key] if os.path.exists(p)), None)
        if path is None:                      # không có font: ước lượng thô
            _metric_cache[key] = None
        else:
            f = TTFont(path, fontNumber=0)
            _metric_cache[key] = (f['head'].unitsPerEm, f.getBestCmap(), f['hmtx'])
    m = _metric_cache[key]
    if m is None:
        return len(text) * size * 0.5
    upem, cmap, hmtx = m
    total = 0
    for ch in text:
        g = cmap.get(ord(ch)) or cmap.get(ord(' '))
        total += hmtx[g][0]
    return total / upem * size


# ─────────────────────────────────────────────────────────────────────────────
# HẠ TẦNG XML
# ─────────────────────────────────────────────────────────────────────────────
_PPR_SAU_PBDR = (
    'w:shd', 'w:tabs', 'w:suppressAutoHyphens', 'w:kinsoku', 'w:wordWrap',
    'w:overflowPunct', 'w:topLinePunct', 'w:autoSpaceDE', 'w:autoSpaceDN',
    'w:bidi', 'w:adjustRightInd', 'w:snapToGrid', 'w:spacing', 'w:ind',
    'w:contextualSpacing', 'w:mirrorIndents', 'w:suppressOverlap', 'w:jc',
    'w:textDirection', 'w:textAlignment', 'w:textboxTightWrap', 'w:outlineLvl',
    'w:divId', 'w:cnfStyle', 'w:rPr', 'w:sectPr', 'w:pPrChange',
)


def _ke_duoi(p, sz: int = DO_DAY_KE):
    """Đường kẻ ngang nét liền dưới đoạn — dài đúng từ lề trái đến lề phải
    của ĐOẠN (nên dùng kèm thụt lề hai bên để canh đúng độ dài)."""
    pPr = p._p.get_or_add_pPr()
    pBdr = pPr.find(qn('w:pBdr'))
    if pBdr is None:
        pBdr = OxmlElement('w:pBdr')
        pPr.insert_element_before(pBdr, *_PPR_SAU_PBDR)
    for tag in ('w:bottom',):
        old = pBdr.find(qn(tag))
        if old is not None:
            pBdr.remove(old)
    b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single')
    b.set(qn('w:sz'), str(sz))
    b.set(qn('w:space'), '1')
    b.set(qn('w:color'), '000000')
    pBdr.append(b)


def _truong(p, code: str):
    """Chèn field code (PAGE, NUMPAGES...)."""
    r = p.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = code
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'end')
    r._r.append(f1); r._r.append(it); r._r.append(f2)
    return r


def _khong_ke_bang(tbl):
    tblPr = tbl._tbl.tblPr
    for tag in ('w:tblBorders', 'w:tblCellMar', 'w:tblLayout'):
        old = tblPr.find(qn(tag))
        if old is not None:
            tblPr.remove(old)
    bd = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement('w:' + edge)
        e.set(qn('w:val'), 'none'); e.set(qn('w:sz'), '0'); e.set(qn('w:space'), '0')
        bd.append(e)
    tblPr.append(bd)
    mar = OxmlElement('w:tblCellMar')
    for edge, w in (('top', 0), ('left', 0), ('bottom', 0), ('right', 0)):
        e = OxmlElement('w:' + edge)
        e.set(qn('w:w'), str(w)); e.set(qn('w:type'), 'dxa')
        mar.append(e)
    tblPr.append(mar)
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed')
    tblPr.append(lay)


def _pgnum_start(section, start: int = 1):
    sectPr = section._sectPr
    old = sectPr.find(qn('w:pgNumType'))
    if old is not None:
        sectPr.remove(old)
    el = OxmlElement('w:pgNumType')
    el.set(qn('w:start'), str(start))
    sectPr.append(el)


def _dat_font(run, size, bold=False, italic=False, underline=False, hoa=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.underline = underline
    run.font.color.rgb = RGBColor(0, 0, 0)
    rPr = run._r.get_or_add_rPr()
    rf = rPr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rPr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rf.set(qn(a), FONT)
    if hoa:
        run.text = run.text.upper()
    return run


def _p(container, text="", size=CO_NOI_DUNG, bold=False, italic=False,
       align=WD_ALIGN_PARAGRAPH.LEFT, thut=None, truoc=0, sau=0,
       dan_dong=None, underline=False, chinh_xac=True):
    """Tạo một đoạn với đầy đủ định dạng (truoc/sau tính bằng pt, dạng số)."""
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = align
    pf.space_before = Pt(truoc)
    pf.space_after = Pt(sau)
    if thut is not None:
        pf.first_line_indent = thut
    if dan_dong is not None:
        pf.line_spacing = dan_dong
        if chinh_xac:
            pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    else:
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    if text:
        _dat_font(p.add_run(text), size, bold, italic, underline)
    return p


# ─────────────────────────────────────────────────────────────────────────────
# NGÀY THÁNG, SỐ VÀ KÝ HIỆU
# ─────────────────────────────────────────────────────────────────────────────
def ngay_thang(dia_danh: str, ngay: int, thang: int, nam: int) -> str:
    """II.4.2.2 — 'Ngày dưới 10 và tháng dưới 3 phải thêm số không (0) phía trước'.
    LƯU Ý: tháng 3 đến tháng 9 KHÔNG thêm số 0 (khác Nghị định 30).
    VD: Hà Nội, ngày 03 tháng 02 năm 2026 / Hà Nội, ngày 27 tháng 5 năm 2026
    """
    _kiem_dia_danh(dia_danh)
    d = f"{ngay:02d}" if ngay < 10 else str(ngay)
    m = f"{thang:02d}" if thang < 3 else str(thang)
    return f"{dia_danh}, ngày {d} tháng {m} năm {nam}"


_CAP_HANH_CHINH = ("Thành phố", "TP", "Tỉnh", "Phường", "Xã", "Đặc khu", "ĐK", "Quận", "Huyện")


def _kiem_dia_danh(dia_danh: str):
    """II.4.1.1.c — ghi thêm cấp hành chính trước địa danh khi địa danh mang tên
    người, địa danh một âm tiết, hoặc tên riêng xã/phường/đặc khu trùng tên riêng
    tỉnh/thành phố (VD: Phường Ngô Quyền, Thành phố Huế, Phường Phú Thọ)."""
    dd = dia_danh.strip()
    if dd.startswith(_CAP_HANH_CHINH):
        return
    if len(dd.split()) == 1:
        print(f"  ⚠ Địa danh '{dd}' là một âm tiết — II.4.1.1.c yêu cầu ghi thêm cấp hành "
              f"chính phía trước (VD 'Thành phố {dd}').")
    # Trường hợp địa danh mang tên người hoặc trùng tên riêng tỉnh/thành phố không
    # nhận diện được tự động — người soạn thảo tự đối chiếu II.4.1.1.c.


def ngay_vien_dan(ngay: int, thang: int, nam: int) -> str:
    """Ngày khi viện dẫn trong nội dung: ngày 09/01/2026, ngày 05/3/2020."""
    d = f"{ngay:02d}"
    m = f"{thang:02d}" if thang < 3 else str(thang)
    return f"{d}/{m}/{nam}"


VIET_TAT_TEN_LOAI = {
    # HD 05 II.3.1.2.a — quy định thống nhất
    "nghị quyết": "NQ", "chỉ thị": "CT", "kết luận": "KL", "quy chế": "QC",
    "báo cáo": "BC", "quyết định": "QĐ", "quy định": "QĐ", "chương trình": "CTr",
    "thông tri": "TT", "tờ trình": "TTr",
    # Suy theo quy tắc "chữ cái đầu các âm tiết" — có ví dụ trong HD 05
    "công văn": "CV", "biên bản": "BB", "hướng dẫn": "HD",
    # Suy theo quy tắc — nên xác nhận với văn thư cơ quan trước khi phát hành
    "kế hoạch": "KH", "thông báo": "TB", "đề án": "ĐA", "quy trình": "QT",
    "công điện": "CĐ", "giấy giới thiệu": "GGT", "giấy mời": "GM",
}


def so_ky_hieu(so: int, ten_loai: str = None, vt_co_quan: str = "",
               vt_ten_loai: str = None, lien_co_quan: list = None) -> str:
    """II.3.2.2 — 'Số 05-HD/VPTW'. KHÔNG có dấu hai chấm sau chữ 'Số'.
    Số < 10 thêm số 0; giữa số và ký hiệu là gạch nối (-); giữa viết tắt tên
    loại và viết tắt cơ quan là gạch chéo (/); giữa các cơ quan là gạch nối (-).
    """
    vt = vt_ten_loai or VIET_TAT_TEN_LOAI.get((ten_loai or "").strip().lower())
    if not vt:
        raise ValueError(
            f"Chưa có chữ viết tắt cho tên loại {ten_loai!r}. "
            "Tra references/ky-hieu-viet-tat.md hoặc truyền vt_ten_loai=..."
        )
    cq = "-".join(lien_co_quan) if lien_co_quan else vt_co_quan
    return f"Số {so:02d}-{vt}/{cq}"


def kiem_tra_so_ky_hieu(s: str) -> list:
    """Trả về danh sách cảnh báo nếu số & ký hiệu gõ tay sai thể thức."""
    loi = []
    if s.startswith("Số:"):
        loi.append("Sau chữ 'Số' KHÔNG có dấu hai chấm (văn bản Đảng: 'Số 05-CV/TU')")
    if not re.match(r"^Số \d{2,}-", s.replace("Số:", "Số")):
        loi.append("Phải là 'Số <2 chữ số>-...' (số nhỏ hơn 10 thêm số 0 phía trước)")
    if "/" not in s:
        loi.append("Thiếu dấu gạch chéo (/) giữa viết tắt tên loại và viết tắt cơ quan")
    if re.search(r"\s-\s|\s/|/\s", s):
        loi.append("Dấu gạch nối và gạch chéo không được cách chữ")
    return loi


# ─────────────────────────────────────────────────────────────────────────────
# TẠO VĂN BẢN + PHẦN THỂ THỨC ĐẦU TRANG
# ─────────────────────────────────────────────────────────────────────────────
def tao_van_ban(*, tieu_de_dia_danh_ngay: str,
                ten_co_quan: str,
                co_quan_cap_tren: str = None,
                so_ky_hieu_: str,
                ten_loai: str = None,
                tac_gia: str = None,
                trich_yeu: str = None,
                cong_van: bool = False,
                muc_khan: str = None,
                do_mat: str = None,
                in_hai_mat: bool = False,
                du_thao: str = None,
                pham_vi_luu_hanh: str = None,
                chu_de: str = None,
                chu_de_ghi_chu: str = None,
                kinh_gui: list = None,
                kinh_trinh: list = None,
                co_noi_dung: int = CO_NOI_DUNG,
                dan_dong_pt: float = 20,
                co_ten_loai: int = CO_TEN_LOAI,
                co_trich_yeu: int = CO_TRICH_YEU):
    """Tạo Document mới đã dựng xong toàn bộ thể thức đầu trang.

    chu_de: chỉ dùng cho báo cáo chính trị do cấp uỷ khoá đương nhiệm trình đại
            hội — ghi chủ đề đại hội thay cho tên loại và trích yếu (II.5.1.2);
            nhiều dòng cách nhau bằng '\n'. chu_de_ghi_chu là dòng trong ngoặc
            đơn ghi tác giả và đại hội được trình.

    tieu_de_dia_danh_ngay: chuỗi do ngay_thang() sinh ra.
    cong_van=True: không có tên loại; trích yếu đặt ở ô 5b (dưới số & ký hiệu,
                   in thường 12 nghiêng); "Kính gửi" đặt giữa trang (ô 5a).
    """
    assert DAN_DONG_MIN <= dan_dong_pt <= DAN_DONG_MAX, \
        "Dãn dòng phải trong khoảng 18pt-22pt (Exactly) — II.6.2.2"
    assert co_noi_dung in (14, 15), "Cỡ chữ nội dung phải là 14 hoặc 15 — Phụ lục 2 dòng 6"
    if co_noi_dung == 15 and dan_dong_pt < 20:
        print(f"  ⚠ Cỡ chữ nội dung 15 với dãn dòng Exactly {dan_dong_pt}pt có thể cắt dấu "
              "tiếng Việt — nên dùng 20-22pt.")
    doc = Document()

    st = doc.styles['Normal']
    st.font.name = FONT
    st.font.size = Pt(co_noi_dung)
    st.font.color.rgb = RGBColor(0, 0, 0)
    rf = st.element.get_or_add_rPr().find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); st.element.get_or_add_rPr().insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rf.set(qn(a), FONT)
    pf = st.paragraph_format
    pf.line_spacing = Pt(dan_dong_pt)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.space_before = Pt(0)
    pf.space_after = CACH_DOAN
    pf.widow_control = True

    s = doc.sections[0]
    s.page_width, s.page_height = KHO_GIAY
    s.top_margin, s.bottom_margin = LE_TREN, LE_DUOI
    s.left_margin, s.right_margin = LE_TRAI, LE_PHAI
    s.header_distance = SO_TRANG_CACH_MEP_TREN      # IV.5.1
    s.footer_distance = Mm(10)
    s.different_first_page_header_footer = True     # trang 1 không có số trang
    _so_trang(s)
    doc._hd05 = dict(co_noi_dung=co_noi_dung, dan_dong=Pt(dan_dong_pt))

    # ô 11a — chỉ dẫn phạm vi lưu hành: trang đầu, góc phải, cách mép trên 10mm
    if pham_vi_luu_hanh:
        hp = s.first_page_header.paragraphs[0]
        hp.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        _dat_font(hp.add_run(pham_vi_luu_hanh.upper()), CO_PHAM_VI, bold=True)

    if in_hai_mat:                                  # IV.4.2 — mặt sau đảo lề
        _dat_in_hai_mat(doc)
    _khoi_dau_trang(doc, tieu_de_dia_danh_ngay, ten_co_quan, co_quan_cap_tren,
                    so_ky_hieu_, trich_yeu if cong_van else None,
                    muc_khan, du_thao, do_mat)

    if chu_de:      # II.5.1.2 — báo cáo chính trị trình đại hội
        dong_cd = [x for x in chu_de.split("\n") if x.strip()]
        for i, d in enumerate(dong_cd):
            _p(doc, d.upper(), co_ten_loai, bold=True,
               align=WD_ALIGN_PARAGRAPH.CENTER, truoc=18 if i == 0 else 0, sau=0)
        for d in (chu_de_ghi_chu or "").split("\n"):
            if d.strip():
                _p(doc, d, co_noi_dung, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
        _p(doc, GACH_NGAN_CACH, co_noi_dung, align=WD_ALIGN_PARAGRAPH.CENTER, sau=6)
    elif not cong_van:
        _khoi_ten_loai(doc, ten_loai, tac_gia, trich_yeu, co_ten_loai, co_trich_yeu)
    if kinh_gui:
        kinh_gui_(doc, kinh_gui)
    if kinh_trinh:
        kinh_gui_(doc, kinh_trinh, tu="Kính trình")
    return doc


def _so_trang(section):
    """IV.5 — số trang chữ số Ả-rập, canh giữa, ở LỀ TRÊN cách mép trên 10mm,
    không hiển thị ở trang thứ nhất."""
    p = section.header.paragraphs[0]
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = _truong(p, "PAGE")
    _dat_font(r, CO_SO_TRANG)
    for run in p.runs:
        _dat_font(run, CO_SO_TRANG)
    fp = section.first_page_header.paragraphs[0]
    fp.paragraph_format.space_before = Pt(0)
    fp.paragraph_format.space_after = Pt(0)
    fp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE


def _bang_2_cot(doc, w_trai: float, w_phai: float, dem_truoc: bool = True):
    """Bảng 2 cột không kẻ, đã zero cell margin. Chèn 1 đoạn trắng trước bảng
    để Word không nhập hai bảng liền nhau thành một."""
    if dem_truoc and doc.element.body.findall(qn('w:tbl')):
        last = list(doc.element.body)[-1]
        if last.tag == qn('w:tbl'):
            _p(doc, "", 1, sau=0)
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl.autofit = False
    _khong_ke_bang(tbl)
    tbl.columns[0].width = Pt(w_trai)
    tbl.columns[1].width = Pt(w_phai)
    ct, cp = tbl.rows[0].cells
    ct.width, cp.width = Pt(w_trai), Pt(w_phai)
    for c in (ct, cp):                     # bỏ đoạn rỗng mặc định trong ô
        c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
    return tbl, ct, cp


# Cụm mở đầu một đơn vị (tầng MẠNH) và một địa danh (tầng YẾU) — ưu tiên xuống
# dòng TRƯỚC các cụm này để không xé đôi tên riêng, khớp các ví dụ tại II.2.1
_CUM_MANH = [
    "ĐẠI HỘI ĐẠI BIỂU", "ĐẠI HỘI", "ĐOÀN CHỦ TỊCH", "ĐOÀN THƯ KÝ",
    "BAN THẨM TRA TƯ CÁCH ĐẠI BIỂU", "BAN THẨM TRA", "BAN KIỂM PHIẾU",
    "LẦN THỨ", "NHIỆM KỲ",
    "ĐẢNG BỘ", "ĐẢNG UỶ", "ĐẢNG ỦY", "CHI BỘ", "TỈNH UỶ", "TỈNH ỦY",
    "THÀNH UỶ", "THÀNH ỦY", "QUÂN UỶ", "QUÂN ỦY",
    "BAN CHẤP HÀNH TRUNG ƯƠNG", "BAN CHẤP HÀNH", "BAN THƯỜNG VỤ",
    "BAN CHỈ ĐẠO TRUNG ƯƠNG", "BAN CHỈ ĐẠO", "TIỂU BAN", "HỘI ĐỒNG",
    "UỶ BAN KIỂM TRA", "ỦY BAN KIỂM TRA", "UỶ BAN", "ỦY BAN",
    "VĂN PHÒNG", "CƠ QUAN", "HỌC VIỆN", "TRƯỜNG CHÍNH TRỊ", "TRUNG TÂM",
    "THÔNG TẤN XÃ", "TẠP CHÍ", "VIỆN HÀN LÂM", "ĐÀI TRUYỀN HÌNH",
    "ĐÀI TIẾNG NÓI", "BÁO", "BAN", "VỤ", "CỤC", "VIỆN", "TRƯỜNG", "PHÒNG",
]
_CUM_YEU = ["THÀNH PHỐ", "ĐẶC KHU", "PHƯỜNG", "XÃ", "TỈNH", "QUẬN", "HUYỆN"]


def _tach_cum(ten: str, tu_khoa: list) -> list:
    """Tách tên cơ quan thành các cụm không nên xé đôi. Quét từ trái sang phải,
    mỗi vị trí lấy cụm khớp DÀI NHẤT rồi nhảy qua cụm đó nên không tạo mốc ngắt
    bên trong một cụm (VD không ngắt 'UỶ BAN | KIỂM TRA')."""
    tu = ten.split()
    kw = sorted({k: None for k in tu_khoa}, key=lambda k: -len(k.split()))
    moc, i = set(), 0
    while i < len(tu):
        khop = None
        for k in kw:
            n = k.split()
            if [t.rstrip(",") for t in tu[i:i + len(n)]] == n:
                khop = n
                break
        if khop:
            if i:
                moc.add(i)
            i += len(khop)
        else:
            if i and tu[i - 1] == "-":
                moc.add(i)
            i += 1
    for j in range(1, len(tu)):
        if tu[j - 1] == "-":
            moc.add(j)
    cum, cur = [], []
    for i, t in enumerate(tu):
        if i in moc and cur:
            cum.append(" ".join(cur)); cur = []
        cur.append(t)
    if cur:
        cum.append(" ".join(cur))
    return cum


def _xep_dong(don_vi: list, rong_pt: float, size: int, bold: bool) -> list:
    dong, cur = [], ""
    for t in don_vi:
        thu = (cur + " " + t).strip()
        if cur and do_dai_pt(thu, size, bold) > rong_pt:
            dong.append(cur); cur = t
        else:
            cur = thu
    if cur:
        dong.append(cur)
    return dong


def _sua_treo(dong: list) -> list:
    """Không để dòng kết thúc bằng liên từ."""
    treo = {"VÀ", "CỦA", "THUỘC", "VỀ", "TRỰC"}
    for i in range(len(dong) - 1):
        w = dong[i].split()
        if len(w) > 1 and w[-1].upper().rstrip(",") in treo:
            dong[i] = " ".join(w[:-1])
            dong[i + 1] = w[-1] + " " + dong[i + 1]
    return [d for d in dong if d]


def _ngat_dong_ten_cq(ten: str, rong_pt: float, size: int, bold: bool) -> list:
    """II.2.2.3 — 'Tên cơ quan ban hành văn bản dài có thể trình bày thành nhiều
    dòng'. Thử ngắt theo cụm mạnh trước, rồi cụm mạnh + yếu, cuối cùng mới ngắt
    theo từ (ưu tiên ngắt sau dấu phẩy như ví dụ ban chỉ đạo trong HD 05)."""
    if do_dai_pt(ten, size, bold) <= rong_pt:
        return [ten]
    for tu_khoa in (_CUM_MANH, _CUM_MANH + _CUM_YEU):
        dong = _xep_dong(_tach_cum(ten, tu_khoa), rong_pt, size, bold)
        if all(do_dai_pt(d, size, bold) <= rong_pt for d in dong):
            return _sua_treo(dong)
    dong = _xep_dong(ten.split(), rong_pt, size, bold)
    for i in range(len(dong) - 1):
        w = dong[i].split()
        for j in range(len(w) - 1, max(len(w) - 4, 0), -1):
            if w[j - 1].endswith(","):
                dong[i + 1] = " ".join(w[j:]) + " " + dong[i + 1]
                dong[i] = " ".join(w[:j])
                break
    return _sua_treo(dong)


def _dat_in_hai_mat(doc):
    """IV.4.2 — in hai mặt: mặt sau lề trái 15 mm, lề phải 30 mm. Trong Word là
    chế độ lề đối xứng (mirror margins): lề trong 30 mm, lề ngoài 15 mm."""
    st = doc.settings.element
    if st.find(qn('w:mirrorMargins')) is not None:
        return
    el = OxmlElement('w:mirrorMargins')
    zoom = st.find(qn('w:zoom'))
    if zoom is not None:
        zoom.addnext(el)
    else:
        st.insert(0, el)


def trang_ngang(doc):
    """IV.4.3 — bảng, biểu có thể trình bày theo chiều ngang trang văn bản.
    Mở một section khổ A4 ngang, giữ nguyên định lề của HD 05."""
    ns = doc.add_section(WD_SECTION.NEW_PAGE)
    ns.orientation = WD_ORIENT.LANDSCAPE
    ns.page_width, ns.page_height = KHO_GIAY[1], KHO_GIAY[0]
    ns.top_margin, ns.bottom_margin = LE_TREN, LE_DUOI
    ns.left_margin, ns.right_margin = LE_TRAI, LE_PHAI
    ns.header_distance = SO_TRANG_CACH_MEP_TREN
    ns.footer_distance = Mm(10)
    ns.different_first_page_header_footer = False
    ns.header.is_linked_to_previous = False
    _so_trang(ns)
    return ns


def _khoi_dau_trang(doc, dia_danh_ngay, ten_co_quan, co_quan_cap_tren,
                    so_kh, trich_yeu_cv, muc_khan, du_thao, do_mat=None):
    """Ô 1, 2, 3, 4, 5b, 10, 11b — bảng 2 cột không kẻ."""
    TIEU_DE = "ĐẢNG CỘNG SẢN VIỆT NAM"
    w_td = do_dai_pt(TIEU_DE, CO_TIEU_DE, bold=True)                    # 206.67pt
    w_dd = do_dai_pt(dia_danh_ngay, CO_DIA_DANH, italic=True)
    # IV.4.2.3 — cấp hành chính trước địa danh có thể ghi chữ viết tắt; dùng khi
    # địa danh quá dài để tên cơ quan bên trái không bị xé vụn
    if w_dd > RONG_VUNG_CHU.pt * 0.55:
        for dai, tat in (("Thành phố ", "TP "), ("Đặc khu ", "ĐK ")):
            if dia_danh_ngay.startswith(dai):
                dia_danh_ngay = tat + dia_danh_ngay[len(dai):]
                print(f"  ⓘ Địa danh dài → viết tắt cấp hành chính (IV.4.2.3): {dia_danh_ngay}")
                w_dd = do_dai_pt(dia_danh_ngay, CO_DIA_DANH, italic=True)
                break
    w_phai = max(w_td, w_dd) + 4                                        # +4pt đệm
    rong_tong = RONG_VUNG_CHU.pt
    w_phai = min(w_phai, rong_tong * 0.66)   # địa danh dài nhất vẫn gọn 1 dòng
    w_trai = rong_tong - w_phai
    tbl, ct, cp = _bang_2_cot(doc, w_trai, w_phai, dem_truoc=False)

    # ── Cột trái: ô 2 → 3 → 5b → 11b → 10
    if co_quan_cap_tren:
        for d in _ngat_dong_ten_cq(co_quan_cap_tren.upper(), w_trai - 6, CO_TEN_CQ, False):
            _p(ct, d, CO_TEN_CQ, align=WD_ALIGN_PARAGRAPH.CENTER)
    for d in _ngat_dong_ten_cq(ten_co_quan.upper(), w_trai - 6, CO_TEN_CQ, True):
        _p(ct, d, CO_TEN_CQ, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    _p(ct, DAU_SAO, CO_TEN_CQ, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    _p(ct, so_kh, CO_SO_KY_HIEU, align=WD_ALIGN_PARAGRAPH.CENTER, truoc=2)
    if do_mat:                                        # dấu chỉ mức độ mật
        print("  ⓘ Vị trí dấu chỉ mức độ mật theo quy định của pháp luật về bảo vệ bí "
              "mật nhà nước (HD 05 không quy định ô riêng) — engine đặt dưới số và ký "
              "hiệu, cần kiểm lại với văn thư cơ quan.")
        _p(ct, do_mat.upper(), CO_KHAN, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    if trich_yeu_cv:                                  # ô 5b — trích yếu công văn
        _p(ct, trich_yeu_cv, CO_TRICH_YEU_CV, italic=True,
           align=WD_ALIGN_PARAGRAPH.CENTER)
    if du_thao:                                       # ô 11b
        _p(ct, du_thao, CO_DU_THAO, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    if muc_khan:                                      # ô 10
        _p(ct, muc_khan.upper(), CO_KHAN, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    # ── Cột phải: ô 1 (có đường kẻ dài BẰNG ĐÚNG độ dài tiêu đề) → ô 4
    lui = max((w_phai - w_td) / 2, 0)
    p1 = _p(cp, TIEU_DE, CO_TIEU_DE, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    p1.paragraph_format.left_indent = Pt(lui)
    p1.paragraph_format.right_indent = Pt(lui)
    _ke_duoi(p1)
    _p(cp, dia_danh_ngay, CO_DIA_DANH, italic=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, truoc=2)
    return tbl


def _khoi_ten_loai(doc, ten_loai, tac_gia, trich_yeu, co_ten_loai, co_trich_yeu):
    """Ô 5a — tên loại + (tác giả) + trích yếu, chính giữa, dưới có 05 gạch nối."""
    if not ten_loai:
        raise ValueError("Văn bản có tên loại phải truyền ten_loai (trừ công văn).")
    _p(doc, ten_loai.upper(), co_ten_loai, bold=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, truoc=18, sau=0)
    if tac_gia:
        _p(doc, tac_gia.upper(), CO_TAC_GIA, bold=True,
           align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    if trich_yeu:
        _p(doc, trich_yeu, co_trich_yeu, bold=True,
           align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    _p(doc, GACH_NGAN_CACH, CO_NOI_DUNG, align=WD_ALIGN_PARAGRAPH.CENTER, sau=6)


def kinh_gui_(doc, noi_nhan: list, tu: str = "Kính gửi", dau_cuoi: str = ";"):
    """II.9.2.3/9.2.4 — 'Kính gửi' (công văn, ô 5a) / 'Kính trình' (tờ trình,
    ô 9b): từ dẫn in nghiêng 14; tên cơ quan in thường 14-15 đứng.
    II.9.2.5 — sau mỗi nơi nhận có dấu chấm phẩy (;). Cơ quan có thói quen để
    trống khi chỉ có 01 nơi nhận thì truyền dau_cuoi=''.
    """
    cd = doc._hd05["co_noi_dung"]
    if len(noi_nhan) == 1:
        p = _p(doc, "", align=WD_ALIGN_PARAGRAPH.CENTER, truoc=12, sau=12)
        _dat_font(p.add_run(f"{tu}: "), CO_KINH_GUI, italic=True)
        _dat_font(p.add_run(noi_nhan[0].rstrip(" ;.") + dau_cuoi), cd)
        return p
    # canh danh sách thẳng dưới chữ đầu của từ dẫn (đang canh giữa)
    lui = max((RONG_VUNG_CHU.pt - do_dai_pt(f"{tu}:", CO_KINH_GUI, italic=True)) / 2, 0)
    p = _p(doc, f"{tu}:", CO_KINH_GUI, italic=True,
           align=WD_ALIGN_PARAGRAPH.CENTER, truoc=12, sau=0)
    for i, n in enumerate(noi_nhan):
        q = _p(doc, f"- {n.rstrip(' ;.')};", cd,
               sau=0 if i < len(noi_nhan) - 1 else 12)
        q.paragraph_format.left_indent = Pt(lui)
    return p


# ─────────────────────────────────────────────────────────────────────────────
# NỘI DUNG VĂN BẢN (ô 6)
# ─────────────────────────────────────────────────────────────────────────────
def doan(doc, text: str, bold=False, italic=False, thut=True, sau=None,
         align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    """Đoạn nội dung: dàn đều hai lề, thụt đầu dòng 10mm, cách đoạn 6pt,
    dãn dòng Exactly theo cấu hình."""
    c = doc._hd05
    return _p(doc, text, c["co_noi_dung"], bold, italic, align,
              thut=THUT_DAU_DONG if thut else Mm(0),
              sau=(CACH_DOAN.pt if sau is None else sau), dan_dong=c["dan_dong"])


def can_cu(doc, danh_sach: list, nghieng: bool = False):
    """II.6.2.3 — mỗi căn cứ một dòng/khổ riêng, trước có gạch ngang (-),
    sau có dấu chấm phẩy (;), căn cứ cuối cùng có dấu chấm (.).
    HD 05 không quy định kiểu chữ riêng cho căn cứ ⇒ theo nội dung (đứng)."""
    n = len(danh_sach)
    for i, cc in enumerate(danh_sach):
        t = cc.rstrip(" ;.")
        t += "." if i == n - 1 else ";"
        doan(doc, "- " + t, italic=nghieng, thut=False)


def phan_chuong(doc, tu: str, so: str, ten: str = None):
    """II.6.2.4.a — 'Phần I' / 'Chương II' cùng dòng, chính giữa; tên phần,
    chương IN HOA ở dòng liền kề phía dưới."""
    c = doc._hd05
    _p(doc, f"{tu} {so}", c["co_noi_dung"], bold=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, truoc=12, sau=0)
    if ten:
        _p(doc, ten.upper(), c["co_noi_dung"], bold=True,
           align=WD_ALIGN_PARAGRAPH.CENTER, sau=6)


def muc(doc, so: str, ten: str = None):
    """II.6.2.4.b — 'Mục 1' chính giữa, tên mục IN HOA dòng dưới."""
    c = doc._hd05
    _p(doc, f"Mục {so}", c["co_noi_dung"], bold=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, truoc=10, sau=0)
    if ten:
        _p(doc, ten.upper(), c["co_noi_dung"], bold=True,
           align=WD_ALIGN_PARAGRAPH.CENTER, sau=6)


def dieu(doc, so: int, noi_dung: str = "", ten: str = None):
    """II.6.2.4.c — 'Điều 1.' + tên điều (hoặc nội dung) cùng dòng, in đậm
    phần 'Điều <số>. <tên điều>'."""
    c = doc._hd05
    p = _p(doc, "", c["co_noi_dung"], align=WD_ALIGN_PARAGRAPH.JUSTIFY,
           thut=THUT_DAU_DONG, sau=CACH_DOAN.pt, dan_dong=c["dan_dong"])
    if ten:
        _dat_font(p.add_run(f"Điều {so}. {ten}"), c["co_noi_dung"], bold=True)
        if noi_dung:                     # nội dung xuống dòng riêng, không dính tên điều
            doan(doc, noi_dung)
    else:
        _dat_font(p.add_run(f"Điều {so}. "), c["co_noi_dung"], bold=True)
        _dat_font(p.add_run(noi_dung), c["co_noi_dung"])
    return p


def khoan(doc, so, noi_dung: str, ten: str = None):
    """II.6.2.4.d — số thứ tự khoản là chữ số Ả-rập, sau số có dấu chấm."""
    c = doc._hd05
    p = _p(doc, "", c["co_noi_dung"], align=WD_ALIGN_PARAGRAPH.JUSTIFY,
           thut=THUT_DAU_DONG, sau=CACH_DOAN.pt, dan_dong=c["dan_dong"])
    if ten:
        dau = "" if ten.rstrip()[-1] in ".:;?!" else "."
        _dat_font(p.add_run(f"{so}. {ten}{dau}"), c["co_noi_dung"], bold=True)
        if noi_dung:
            _dat_font(p.add_run(" " + noi_dung), c["co_noi_dung"])
    else:
        _dat_font(p.add_run(f"{so}. {noi_dung}"), c["co_noi_dung"])
    return p


# II.6.2.4.đ — dãy chữ cái tiếng Việt dùng cho điểm (HD 05 dùng a, b, c, d, đ,
# e, g… — không có f, j, w, z)
CHU_DIEM = ["a", "b", "c", "d", "đ", "e", "g", "h", "i", "k", "l", "m", "n",
            "o", "p", "q", "r", "s", "t", "u", "v", "x", "y"]


def diem(doc, chu, noi_dung: str):
    """II.6.2.4.đ — điểm ghi bằng chữ cái tiếng Việt, sau chữ cái có dấu ngoặc
    đơn đóng: 'a) ...'. Truyền SỐ thứ tự (1, 2, 3…) để engine tra đúng dãy chữ
    cái tiếng Việt: 5 → 'đ)', 6 → 'e)', 7 → 'g)'."""
    if isinstance(chu, int):
        chu = CHU_DIEM[chu - 1]
    return doan(doc, f"{chu}) {noi_dung}")


def muc_la_ma(doc, so: str, ten: str):
    """Đề mục cấp 1 kiểu văn bản Đảng: 'I- Các thành phần thể thức bắt buộc'."""
    c = doc._hd05
    return _p(doc, f"{so}- {ten}", c["co_noi_dung"], bold=True,
              align=WD_ALIGN_PARAGRAPH.LEFT, truoc=10, sau=CACH_DOAN.pt,
              dan_dong=c["dan_dong"])


def de_muc(doc, text: str, cap: int = 1):
    """Đề mục dạng số nhiều cấp: '1. …' (cap=1, đậm) / '1.1. …' (cap=2, đậm)."""
    c = doc._hd05
    return _p(doc, text, c["co_noi_dung"], bold=True,
              align=WD_ALIGN_PARAGRAPH.JUSTIFY, thut=THUT_DAU_DONG,
              truoc=6 if cap == 1 else 0, sau=CACH_DOAN.pt, dan_dong=c["dan_dong"])


def rong_vung_chu(doc):
    """Chiều rộng vùng trình bày của section hiện tại: 165 mm với trang dọc,
    252 mm với trang ngang (IV.4.3)."""
    s = doc.sections[-1]
    return Mm((s.page_width - s.left_margin - s.right_margin) / 36000)


def bang(doc, du_lieu: list, rong: list = None, dam_dong_dau: bool = True,
         co_chu: int = None):
    """Bảng dữ liệu trong nội dung (có kẻ khung), cỡ chữ = cỡ nội dung.
    IV.4.3 — bảng biểu rộng có thể trình bày theo chiều ngang trang giấy."""
    c = doc._hd05
    co_chu = co_chu or c["co_noi_dung"]
    t = doc.add_table(rows=len(du_lieu), cols=len(du_lieu[0]))
    t.style = 'Table Grid'
    t.autofit = False
    tong = rong_vung_chu(doc).pt
    rong = rong or [tong / len(du_lieu[0])] * len(du_lieu[0])
    for j, w in enumerate(rong):
        t.columns[j].width = Pt(w)
    for i, hang in enumerate(du_lieu):
        for j, o in enumerate(hang):
            cell = t.rows[i].cells[j]
            cell.width = Pt(rong[j])
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            if i == 0 and dam_dong_dau:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            _dat_font(p.add_run(str(o)), co_chu, bold=(i == 0 and dam_dong_dau))
    return t


# ─────────────────────────────────────────────────────────────────────────────
# NƠI NHẬN + CHỮ KÝ (ô 7, 8, 9a, 12)
# ─────────────────────────────────────────────────────────────────────────────
def _dong(x):
    """Cho phép truyền nhiều dòng bằng '\n' (VD chức vụ của văn bản liên cơ quan
    'CHÁNH VĂN PHÒNG\nTỈNH UỶ' — II.7.1.4.g)."""
    return [d for d in str(x).split("\n") if d.strip()] if x else []


def _o_chu_ky(cell, quyen_han, chuc_vu, ho_ten, chuc_vu_kiem=None,
              dong_trong=3, ghi_chu=None, chu_ky_anh=None, cao_chu_ky_mm=18):
    for d in _dong(quyen_han):
        _p(cell, d.upper(), CO_QUYEN_HAN, bold=True,
           align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    if chuc_vu_kiem:                     # II.7.1.4.đ(ii) — 'kiêm'
        for d in _dong(chuc_vu):
            _p(cell, d.upper(), CO_CHUC_VU, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
        _p(cell, "kiêm", CO_CHUC_VU, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
        for d in _dong(chuc_vu_kiem):
            _p(cell, d.upper(), CO_CHUC_VU, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    else:
        for d in _dong(chuc_vu):
            _p(cell, d.upper(), CO_CHUC_VU, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    if chu_ky_anh and os.path.exists(chu_ky_anh):
        pk = _p(cell, "", CO_HO_TEN, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
        pk.add_run().add_picture(chu_ky_anh, height=Mm(cao_chu_ky_mm))
    else:
        if chu_ky_anh:
            print(f"  ⚠ Không tìm thấy ảnh chữ ký: {chu_ky_anh} — để trống chỗ ký.")
        for _ in range(dong_trong):      # chỗ ký + đóng dấu (ô 7c, 8)
            _p(cell, "", CO_HO_TEN, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    _p(cell, ho_ten, CO_HO_TEN, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    if ghi_chu:
        _p(cell, ghi_chu, CO_NOI_NHAN_DS, italic=True,
           align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)


def noi_nhan_va_chu_ky(doc, *, noi_nhan: list = None, quyen_han: str = None,
                       chuc_vu: str = None, ho_ten: str,
                       chuc_vu_kiem: str = None, ky_hieu_nsd: str = None,
                       dong_trong: int = 3, luu: str = None,
                       chu_ky_anh: str = None):
    """Ô 9a (nơi nhận, góc trái) + ô 7a/7b/7c (quyền hạn, chức vụ, họ tên,
    chữ ký, góc phải) trên cùng một hàng.

    noi_nhan: danh sách nơi nhận, engine tự thêm ';' và dấu '.' ở dòng lưu cuối.
    luu: nơi lưu, VD 'Lưu Văn phòng Tỉnh uỷ' (nếu chưa có trong noi_nhan).
    chu_ky_anh: đường dẫn ảnh chữ ký số (.png nền trong suốt, mực xanh — II.7.2.2),
                đặt canh giữa chức vụ và họ tên; để None thì chừa chỗ ký tay.
    """
    w_trai = RONG_VUNG_CHU.pt * 0.55
    w_phai = RONG_VUNG_CHU.pt - w_trai
    tbl, ct, cp = _bang_2_cot(doc, w_trai, w_phai)
    if noi_nhan:
        ds = list(noi_nhan)
        if luu:
            ds.append(luu)
        if not any("ưu" in x for x in ds):
            print("  ⚠ Phần nơi nhận chưa có dòng lưu văn bản — II.9.2.5 quy định "
                  "'kết thúc nơi lưu văn bản có dấu chấm'. Truyền luu='Lưu Văn phòng …'.")
        _p(ct, "Nơi nhận:", CO_NOI_NHAN_TU, underline=True, sau=0)
        for i, n in enumerate(ds):
            t = n.strip().lstrip("- ").rstrip(" ;.")
            t += "." if i == len(ds) - 1 else ";"
            _p(ct, "- " + t, CO_NOI_NHAN_DS, sau=0)
        if ky_hieu_nsd:                                        # ô 12
            _p(ct, ky_hieu_nsd, CO_KY_HIEU_NSD, sau=0, truoc=4)
    _o_chu_ky(cp, quyen_han, chuc_vu, ho_ten, chuc_vu_kiem, dong_trong,
              chu_ky_anh=chu_ky_anh)
    return tbl


def ky_hai_ben(doc, *, ben_trai: dict, ben_phai: dict, xac_nhan: dict = None):
    """II.7.2.4 — biên bản hội nghị và văn bản liên cơ quan: người chịu trách
    nhiệm chính / cơ quan chủ trì ở PHÍA PHẢI, người tham gia khác ở PHÍA TRÁI.

    ben_trai/ben_phai: dict(quyen_han=, chuc_vu=, ho_ten=, chuc_vu_kiem=)
    xac_nhan: dict(dong_dau='Xác nhận chữ ký của đồng chí…', quyen_han=,
                   chuc_vu=, ho_ten=) — cho văn bản đại hội, biên bản không
                   được đóng dấu lên chữ ký người chủ trì.
    """
    w = RONG_VUNG_CHU.pt / 2
    tbl, ct, cp = _bang_2_cot(doc, w, w)
    _o_chu_ky(ct, ben_trai.get("quyen_han"), ben_trai.get("chuc_vu"),
              ben_trai["ho_ten"], ben_trai.get("chuc_vu_kiem"),
              chu_ky_anh=ben_trai.get("chu_ky_anh"))
    _o_chu_ky(cp, ben_phai.get("quyen_han"), ben_phai.get("chuc_vu"),
              ben_phai["ho_ten"], ben_phai.get("chuc_vu_kiem"),
              chu_ky_anh=ben_phai.get("chu_ky_anh"))
    if xac_nhan:
        xac_nhan_chu_ky(doc, **xac_nhan)
    return tbl


def xac_nhan_chu_ky(doc, *, dong_dau: str = "Xác nhận chữ ký của đồng chí...",
                    quyen_han: str = "T/L BAN THƯỜNG VỤ",
                    chuc_vu: str = "CHÁNH VĂN PHÒNG", ho_ten: str = "Họ và tên"):
    """II.7.1.4.a(ii) — khối xác nhận chữ ký, đặt dưới khối chữ ký được xác nhận,
    ở phía phải."""
    w = RONG_VUNG_CHU.pt / 2
    tbl, ct, cp = _bang_2_cot(doc, w, w)
    _p(ct, "", CO_NOI_DUNG, sau=0)
    _p(cp, dong_dau, CO_NOI_DUNG, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER,
       sau=0, truoc=6)
    _o_chu_ky(cp, quyen_han, chuc_vu, ho_ten)
    return tbl


def chan_trang_cuoi(doc, lien_he: str = None, khong_pho_bien: bool = False,
                    chan_trang: bool = False,
                    text_khong_pho_bien: str = "KHÔNG PHỔ BIẾN TRÊN PHƯƠNG TIỆN THÔNG TIN ĐẠI CHÚNG"):
    """Hai thành phần bổ sung chỉ có ở TRANG CUỐI:
    • ô 13 — thông tin liên hệ (in thường 10 đứng) dưới một đường kẻ nét liền
      kéo dài hết chiều ngang vùng trình bày, đáy nằm ở lề dưới (20 mm);
    • chỉ dẫn 'Không phổ biến trên phương tiện thông tin đại chúng' — chính
      giữa, cách mép dưới trang 10 mm (in hoa 12 đứng đậm).
    chan_trang=False (mặc định): đặt cuối dòng chảy nội dung — luôn in đúng một
    lần ở trang cuối, vị trí phụ thuộc độ dài nội dung.
    chan_trang=True: đặt vào chân trang với đúng khoảng cách mép dưới; Word và
    LibreOffice chỉ đặt được chân trang theo section nên khối này sẽ hiện ở mọi
    trang của section — dùng cho văn bản 01 trang.
    """
    if not lien_he and not khong_pho_bien:
        return None
    if not chan_trang:                 # dòng chảy nội dung — luôn hiện đúng 1 lần
        if lien_he:
            p = _p(doc, "", CO_LIEN_HE, truoc=14, sau=0)
            _ke_duoi(p)                # kẻ hết chiều ngang vùng trình bày
            _p(doc, lien_he, CO_LIEN_HE, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
        if khong_pho_bien:
            _p(doc, text_khong_pho_bien, CO_PHAM_VI, bold=True,
               align=WD_ALIGN_PARAGRAPH.CENTER, truoc=8, sau=0)
        return None
    # đặt ở CHÂN TRANG (đúng khoảng cách mép dưới) — áp cho mọi trang của
    # section hiện tại, nên chỉ dùng với văn bản 1 trang hoặc sau khi đã tách
    # section riêng cho trang cuối
    s = doc.sections[-1]
    s.footer_distance = Mm(10) if khong_pho_bien else Mm(20)
    s.footer.is_linked_to_previous = False
    s.first_page_footer.is_linked_to_previous = False
    print("  ⓘ Chân trang áp cho mọi trang của section — kiểm lại nếu văn bản nhiều trang.")
    for ft in (s.first_page_footer, s.footer):
        goc = ft.paragraphs[0]
        for r in list(goc.runs):
            r._r.getparent().remove(r._r)
        goc.paragraph_format.space_before = Pt(0)
        goc.paragraph_format.space_after = Pt(0)
        goc.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        goc.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if lien_he:
            _ke_duoi(goc)
            _p(ft, lien_he, CO_LIEN_HE, align=WD_ALIGN_PARAGRAPH.CENTER, sau=0
               ).paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        if khong_pho_bien:
            _p(ft, text_khong_pho_bien, CO_PHAM_VI, bold=True,
               align=WD_ALIGN_PARAGRAPH.CENTER, sau=0
               ).paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    return s


def thong_tin_lien_he(doc, text: str):
    """Tương thích tên gọi cũ — xem chan_trang_cuoi()."""
    return chan_trang_cuoi(doc, lien_he=text)


def chi_dan_khong_pho_bien(doc):
    """Tương thích tên gọi cũ — xem chan_trang_cuoi()."""
    return chan_trang_cuoi(doc, khong_pho_bien=True)


# ─────────────────────────────────────────────────────────────────────────────
# PHỤ LỤC (thành phần bổ sung 1) — sang trang mới, số trang ghi riêng
# ─────────────────────────────────────────────────────────────────────────────
def phu_luc(doc, so: str = "", tieu_de: str = "", chi_dan: str = ""):
    """Từ 'Phụ lục' + số thứ tự một dòng riêng, cách đều hai mép; tiêu đề phụ
    lục dòng dưới; dưới tiêu đề là chỉ dẫn (số, ký hiệu, ngày, cơ quan ban
    hành) in nghiêng; dưới cùng là 05 dấu gạch nối. Số trang phụ lục ghi riêng
    cho từng phụ lục.

    Văn bản chỉ có MỘT phụ lục thì không ghi số thứ tự (để so=""); từ hai phụ lục
    trở lên mới ghi số thứ tự bằng chữ số Ả-rập.
    Nhớ đóng DẤU TREO lên trang đầu phụ lục, trùm một phần tên phụ lục (II.8.2.4).
    """
    c = doc._hd05
    ns = doc.add_section(WD_SECTION.NEW_PAGE)
    ns.page_width, ns.page_height = KHO_GIAY
    ns.top_margin, ns.bottom_margin = LE_TREN, LE_DUOI
    ns.left_margin, ns.right_margin = LE_TRAI, LE_PHAI
    ns.header_distance = SO_TRANG_CACH_MEP_TREN
    ns.footer_distance = Mm(10)
    ns.different_first_page_header_footer = True
    ns.header.is_linked_to_previous = False
    ns.first_page_header.is_linked_to_previous = False
    _so_trang(ns)
    _pgnum_start(ns, 1)
    _p(doc, f"Phụ lục {so}".strip(), c["co_noi_dung"], bold=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    _p(doc, tieu_de, c["co_noi_dung"], bold=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    _p(doc, chi_dan, c["co_noi_dung"], italic=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    _p(doc, GACH_NGAN_CACH, c["co_noi_dung"], align=WD_ALIGN_PARAGRAPH.CENTER, sau=6)
    return ns


def van_ban_kem_theo(doc, ten_loai: str, trich_yeu: str, chi_dan: str,
                     co_ten_loai: int = CO_TEN_LOAI):
    """Văn bản ban hành kèm theo (quy chế, quy định… kèm quyết định). HD 05 không
    quy định riêng cho thành phần này ⇒ trình bày tương tự phụ lục: sang trang
    mới, tên loại IN HOA đậm, trích yếu đậm, chỉ dẫn in nghiêng, 05 dấu gạch nối.
    """
    c = doc._hd05
    trang_moi = phu_luc(doc, "", "", "")
    for _ in range(4):                   # dọn khối phụ lục rỗng vừa tạo
        p = doc.paragraphs[-1]
        if p.text.strip() in ("", "Phụ lục", GACH_NGAN_CACH):
            p._p.getparent().remove(p._p)
        else:
            break
    _p(doc, ten_loai.upper(), co_ten_loai, bold=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    _p(doc, trich_yeu, CO_TRICH_YEU, bold=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    _p(doc, chi_dan, c["co_noi_dung"], italic=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, sau=0)
    _p(doc, GACH_NGAN_CACH, c["co_noi_dung"], align=WD_ALIGN_PARAGRAPH.CENTER, sau=6)
    return trang_moi


# ─────────────────────────────────────────────────────────────────────────────
# BẢN SAO (Phần II mục III + Phụ lục 3)
# ─────────────────────────────────────────────────────────────────────────────
def phan_ban_sao(doc, *, co_quan_sao: str, so_ban_sao: int, hinh_thuc_sao: str,
                 dia_danh_ngay_sao: str, noi_nhan_ban_sao: str,
                 quyen_han: str = None, chuc_vu: str, ho_ten: str):
    """III.2 — dấu 'Bản sao văn bản' (80x50mm, bên trái) + quyền hạn, chức vụ,
    họ tên, chữ ký người ký sao (bên phải), ngăn cách với văn bản cần sao bằng
    một đường kẻ nét liền hết chiều ngang vùng trình bày.
    hinh_thuc_sao: 'Sao y' | 'Sao lục' | 'Trích sao'. Ký hiệu bản sao là 'BS'.
    """
    p = _p(doc, "", CO_NOI_DUNG, truoc=12, sau=6)
    _ke_duoi(p)                        # đường ngăn cách với văn bản cần sao
    w_dau = 80 * 72 / 25.4             # dấu bản sao 80 mm
    w_phai = RONG_VUNG_CHU.pt - w_dau
    tbl, ct, cp = _bang_2_cot(doc, w_dau, w_phai)
    # khung dấu "Bản sao văn bản" 80 mm x 50 mm (mực đỏ khi đóng dấu thật)
    kt = ct.add_table(rows=1, cols=1)
    kt.autofit = False
    kt.columns[0].width = Pt(w_dau)
    o = kt.rows[0].cells[0]
    o.width = Pt(w_dau)
    o.paragraphs[0]._p.getparent().remove(o.paragraphs[0]._p)
    trPr = kt.rows[0]._tr.get_or_add_trPr()
    h = OxmlElement('w:trHeight'); h.set(qn('w:val'), str(int(50 * 56.7)))
    h.set(qn('w:hRule'), 'atLeast'); trPr.append(h)
    for edge in ('top', 'left', 'bottom', 'right'):
        tcPr = o._tc.get_or_add_tcPr()
        bd = tcPr.find(qn('w:tcBorders'))
        if bd is None:
            bd = OxmlElement('w:tcBorders'); tcPr.append(bd)
        e = OxmlElement('w:' + edge)
        e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '8')
        e.set(qn('w:color'), 'FF0000')
        bd.append(e)
    _p(o, "BẢN SAO VĂN BẢN", CO_BAN_SAO, bold=True,
       align=WD_ALIGN_PARAGRAPH.CENTER, sau=4, truoc=2)
    for t in (f"Cơ quan sao: {co_quan_sao}",
              f"Số, ký hiệu bản sao: {so_ban_sao:02d}-BS",
              f"Hình thức sao: {hinh_thuc_sao}",
              f"Địa danh và ngày tháng năm sao: {dia_danh_ngay_sao}",
              f"Nơi nhận bản sao: {noi_nhan_ban_sao}"):
        _p(o, t, CO_NOI_NHAN_DS, sau=2)
    for pp in o.paragraphs:               # Phụ lục 3 — mực dấu màu đỏ
        for r in pp.runs:
            r.font.color.rgb = RGBColor(0xFF, 0x00, 0x00)
    _p(ct, "", 2, sau=0)               # đoạn chốt sau bảng lồng
    _o_chu_ky(cp, quyen_han, chuc_vu, ho_ten)
    return tbl


# ─────────────────────────────────────────────────────────────────────────────
def luu_file(doc, path: str):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    doc.save(path)
    print(f"✔ Đã lưu: {path}")
    return path
