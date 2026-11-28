#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xuất BẢNG TIẾP THU, GIẢI TRÌNH ý kiến góp ý (Word + Excel) từ y_kien.json.

Dùng:
  python3 build_bang_tiep_thu.py --input y_kien.json --outdir /mnt/user-data/outputs
Thể thức Word: A4 ngang, Times New Roman, lề trên/dưới/phải 20mm, trái 30mm,
số trang canh giữa lề trên, ẩn trang đầu (theo Nghị định 30/2020/NĐ-CP).
"""
import argparse
import json
import os
import sys
from collections import Counter, OrderedDict

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

TRANG_THAI = OrderedDict([
    ("co_gop_y", "Có góp ý cụ thể"),
    ("thong_nhat", "Thống nhất, không có ý kiến khác"),
    ("chua_tra_loi", "Chưa có văn bản trả lời"),
    ("ngoai_han", "Trả lời ngoài thời hạn"),
])
NHOM = OrderedDict([
    ("noi_dung", "Nội dung"), ("can_cu", "Căn cứ pháp lý"), ("the_thuc", "Thể thức"),
    ("ky_thuat", "Kỹ thuật, câu chữ"), ("khac", "Khác"),
])
HUONG = OrderedDict([
    ("tiep_thu", "Tiếp thu"),
    ("tiep_thu_mot_phan", "Tiếp thu một phần"),
    ("khong_tiep_thu", "Không tiếp thu"),
    ("giai_trinh", "Giải trình"),
    ("chuyen_co_quan_khac", "Chuyển cơ quan khác"),
    ("ghi_nhan", "Ghi nhận"),
])
FONT = "Times New Roman"


# --------------------------------------------------------------------------
# Kiểm tra dữ liệu
# --------------------------------------------------------------------------
def kiem_tra(data):
    loi, canh_bao = [], []
    dt = data.get("du_thao") or {}
    for k in ("ten", "co_quan_chu_tri"):
        if not dt.get(k):
            loi.append(f"Thiếu du_thao.{k}")
    dv_list = data.get("don_vi") or []
    yk_list = data.get("y_kien") or []
    if not dv_list:
        loi.append("Danh sách don_vi trống")
    ten_dv = []
    for i, dv in enumerate(dv_list, 1):
        ten = (dv.get("ten") or "").strip()
        if not ten:
            loi.append(f"don_vi #{i}: thiếu ten")
            continue
        if ten in ten_dv:
            loi.append(f"don_vi trùng tên: {ten}")
        ten_dv.append(ten)
        if dv.get("trang_thai") not in TRANG_THAI:
            loi.append(f"don_vi '{ten}': trang_thai không hợp lệ ({dv.get('trang_thai')})")
    trang_thai = {d.get("ten"): d.get("trang_thai") for d in dv_list}

    co_y = {}
    for i, yk in enumerate(yk_list, 1):
        tag = f"y_kien #{i} ({yk.get('vi_tri', '?')})"
        for k in ("vi_tri", "noi_dung", "ly_do"):
            if not (yk.get(k) or "").strip():
                loi.append(f"{tag}: thiếu {k}")
        if yk.get("nhom") not in NHOM:
            loi.append(f"{tag}: nhom không hợp lệ ({yk.get('nhom')})")
        if yk.get("huong_xu_ly") not in HUONG:
            loi.append(f"{tag}: huong_xu_ly không hợp lệ ({yk.get('huong_xu_ly')})")
        dvs = yk.get("don_vi") or []
        if not dvs:
            loi.append(f"{tag}: don_vi rỗng")
        for ten in dvs:
            if ten not in trang_thai:
                loi.append(f"{tag}: đơn vị '{ten}' không có trong danh sách don_vi (sai chính tả?)")
                continue
            co_y.setdefault(ten, 0)
            co_y[ten] += 1
            tt = trang_thai[ten]
            if tt == "thong_nhat":
                loi.append(f"{tag}: đơn vị '{ten}' đang là 'thống nhất' nhưng có ý kiến góp ý")
            if tt == "chua_tra_loi":
                loi.append(f"{tag}: đơn vị '{ten}' đang là 'chưa trả lời' nhưng có ý kiến góp ý")
        if yk.get("huong_xu_ly") in ("tiep_thu", "tiep_thu_mot_phan") and not (yk.get("noi_dung_chinh_sua") or "").strip():
            canh_bao.append(f"{tag}: tiếp thu nhưng chưa ghi noi_dung_chinh_sua")
    for dv in dv_list:
        if dv.get("trang_thai") == "co_gop_y" and not co_y.get(dv.get("ten")):
            loi.append(f"Đơn vị '{dv.get('ten')}' là 'có góp ý' nhưng không có dòng ý kiến nào")
    return loi, canh_bao


def sap_xep(yk_list):
    return sorted(enumerate(yk_list), key=lambda p: (p[1].get("thu_tu", 10 ** 6), p[0]))


def thong_ke(data):
    dv = data["don_vi"]
    yk = data["y_kien"]
    c_dv = Counter(d["trang_thai"] for d in dv)
    c_h = Counter(y["huong_xu_ly"] for y in yk)
    c_n = Counter(y["nhom"] for y in yk)
    luot = sum(len(y["don_vi"]) for y in yk)
    xac_nhan = [y for y in yk if y.get("can_xac_nhan")]
    return {
        "tong_dv": len(dv), "c_dv": c_dv, "tong_yk": len(yk), "luot": luot,
        "c_h": c_h, "c_n": c_n, "xac_nhan": xac_nhan,
        "da_tra_loi": sum(c_dv[k] for k in ("co_gop_y", "thong_nhat", "ngoai_han")),
    }


# --------------------------------------------------------------------------
# Word
# --------------------------------------------------------------------------
def _font(run, size=13, bold=False, italic=False):
    run.font.name = FONT
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic


def _para(container, text="", size=13, bold=False, italic=False, align=None,
          before=0, after=0, first_indent=None, line=None):
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    if line:
        pf.line_spacing = line
    if align is not None:
        p.alignment = align
    if first_indent:
        pf.first_line_indent = Mm(first_indent)
    if text:
        _font(p.add_run(text), size, bold, italic)
    return p


def _shade(cell, fill="D9D9D9"):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def _repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _no_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _set_cell(cell, width_mm):
    cell.width = Mm(width_mm)


def _cell_text(cell, text, size=12, bold=False, italic=False, align=None, first=True):
    p = cell.paragraphs[0] if first and not cell.paragraphs[0].text and not cell.paragraphs[0].runs else cell.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    if align is not None:
        p.alignment = align
    _font(p.add_run(text), size, bold, italic)
    return p


def _add_page_field(paragraph):
    run = paragraph.add_run()
    _font(run, 13)
    for t, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if t:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), t)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = txt
        run._r.append(el)


def _borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "000000")
        b.append(e)
    tblPr.append(b)


def _fixed_layout(table):
    tblPr = table._tbl.tblPr
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)


def _grid(table, widths_mm):
    """Ép độ rộng cột (tblGrid + từng ô) để Word/LibreOffice đều hiểu."""
    grid = table._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths_mm):
        gc.set(qn("w:w"), str(int(w * 56.7)))
    for col, w in zip(table.columns, widths_mm):
        col.width = Mm(w)
    for row in table.rows:
        for cell, w in zip(row.cells, widths_mm):
            cell.width = Mm(w)


def build_docx(data, path):
    dt = data["du_thao"]
    st = thong_ke(data)
    doc = Document()

    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Mm(297), Mm(210)
    sec.top_margin, sec.bottom_margin = Mm(20), Mm(20)
    sec.left_margin, sec.right_margin = Mm(30), Mm(20)
    sec.header_distance = Mm(12)
    sec.different_first_page_header_footer = True
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _add_page_field(hp)

    st_normal = doc.styles["Normal"]
    st_normal.font.name = FONT
    st_normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st_normal.font.size = Pt(13)

    C = WD_ALIGN_PARAGRAPH.CENTER
    _para(doc, "TỔNG HỢP Ý KIẾN GÓP Ý, TIẾP THU, GIẢI TRÌNH", 14, True, align=C)
    _para(doc, f"đối với {dt['ten']}", 14, True, align=C, after=2)
    if dt.get("van_ban_xin_y_kien"):
        _para(doc, f"(Kèm theo {dt['van_ban_xin_y_kien']})", 13, italic=True, align=C)
    _para(doc, "", after=4)

    # I. Thống kê
    _para(doc, "I. TÌNH HÌNH LẤY Ý KIẾN", 13, True, before=4, after=3)
    c = st["c_dv"]
    dong = (f"Cơ quan chủ trì ({dt['co_quan_chu_tri']}) đã lấy ý kiến của {st['tong_dv']} cơ quan, đơn vị"
            + (f", thời hạn trả lời đến ngày {dt['han_tra_loi']}" if dt.get("han_tra_loi") else "")
            + f". Đến thời điểm tổng hợp, có {st['da_tra_loi']}/{st['tong_dv']} đơn vị có văn bản trả lời")
    dong += (f" (trong đó {c['co_gop_y']} đơn vị có góp ý cụ thể, {c['thong_nhat']} đơn vị thống nhất"
             + (f", {c['ngoai_han']} đơn vị trả lời ngoài thời hạn" if c["ngoai_han"] else "") + ")")
    dong += f"; {c['chua_tra_loi']} đơn vị chưa có văn bản trả lời."
    _para(doc, dong, 13, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=10, after=3, line=1.15)
    h = st["c_h"]
    parts = [f"{h[k]} ý kiến {HUONG[k].lower()}" for k in HUONG if h[k]]
    dong2 = (f"Tổng hợp được {st['tong_yk']} ý kiến (sau khi gộp các ý kiến trùng nhau; tương ứng {st['luot']} lượt góp ý của các đơn vị): "
             + "; ".join(parts) + ".")
    _para(doc, dong2, 13, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=10, after=6, line=1.15)

    # II. Bảng chính
    _para(doc, "II. NỘI DUNG TIẾP THU, GIẢI TRÌNH", 13, True, before=4, after=4)
    widths = [12, 30, 78, 72, 55]  # = 247 mm
    heads = ["STT", "Nội dung dự thảo", "Cơ quan, đơn vị và nội dung góp ý",
             "Tiếp thu, giải trình của cơ quan chủ trì", "Nội dung chỉnh sửa trong dự thảo"]
    tb = doc.add_table(rows=1, cols=5)
    tb.alignment = WD_TABLE_ALIGNMENT.CENTER
    tb.autofit = False
    _fixed_layout(tb)
    _borders(tb)
    for i, (hd, w) in enumerate(zip(heads, widths)):
        cell = tb.rows[0].cells[i]
        _set_cell(cell, w)
        _shade(cell)
        _cell_text(cell, hd, 12, True, align=C)
    _repeat_header(tb.rows[0])
    r2 = tb.add_row()
    for i, w in enumerate(widths):
        _set_cell(r2.cells[i], w)
        _shade(r2.cells[i], "F2F2F2")
        _cell_text(r2.cells[i], str(i + 1), 11, italic=True, align=C)
    _repeat_header(r2)

    ordered = sap_xep(data["y_kien"])
    for n, (_, yk) in enumerate(ordered, 1):
        row = tb.add_row()
        _no_split(row)
        for i, w in enumerate(widths):
            _set_cell(row.cells[i], w)
        _cell_text(row.cells[0], str(n), 12, align=C)
        _cell_text(row.cells[1], yk["vi_tri"], 12)
        _cell_text(row.cells[2], "Ý kiến của: " + "; ".join(yk["don_vi"]), 12, True)
        _cell_text(row.cells[2], yk["noi_dung"], 12, first=False)
        _cell_text(row.cells[3], HUONG[yk["huong_xu_ly"]], 12, True)
        _cell_text(row.cells[3], yk["ly_do"], 12, first=False)
        if yk.get("can_cu"):
            _cell_text(row.cells[3], "Căn cứ: " + yk["can_cu"], 12, italic=True, first=False)
        if yk.get("can_xac_nhan"):
            _cell_text(row.cells[3], "[Cần lãnh đạo xác nhận]" + (f" {yk['ghi_chu']}" if yk.get("ghi_chu") else ""),
                       11, True, True, first=False)
        _cell_text(row.cells[4], yk.get("noi_dung_chinh_sua") or "—", 12,
                   align=None if yk.get("noi_dung_chinh_sua") else C)

    _grid(tb, widths)

    # III. Danh sách đơn vị theo trạng thái
    _para(doc, "III. DANH SÁCH ĐƠN VỊ THEO TÌNH TRẠNG TRẢ LỜI", 13, True, before=10, after=4)
    t2 = doc.add_table(rows=1, cols=4)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    t2.autofit = False
    _fixed_layout(t2)
    _borders(t2)
    w2 = [12, 85, 60, 90]
    for i, (hd, w) in enumerate(zip(["STT", "Cơ quan, đơn vị", "Tình trạng", "Văn bản trả lời"], w2)):
        _set_cell(t2.rows[0].cells[i], w)
        _shade(t2.rows[0].cells[i])
        _cell_text(t2.rows[0].cells[i], hd, 12, True, align=C)
    _repeat_header(t2.rows[0])
    thu_tu_tt = list(TRANG_THAI.keys())
    dvs = sorted(data["don_vi"], key=lambda d: thu_tu_tt.index(d["trang_thai"]))
    for n, d in enumerate(dvs, 1):
        r = t2.add_row()
        for i, w in enumerate(w2):
            _set_cell(r.cells[i], w)
        _cell_text(r.cells[0], str(n), 12, align=C)
        _cell_text(r.cells[1], d["ten"], 12)
        _cell_text(r.cells[2], TRANG_THAI[d["trang_thai"]], 12)
        _cell_text(r.cells[3], d.get("van_ban") or "—", 12)

    _grid(t2, w2)

    # IV. Cần xác nhận
    if st["xac_nhan"]:
        _para(doc, "IV. Ý KIẾN CẦN LÃNH ĐẠO XÁC NHẬN TRƯỚC KHI HOÀN THIỆN DỰ THẢO", 13, True, before=10, after=4)
        for yk in st["xac_nhan"]:
            _para(doc, f"- {yk['vi_tri']} ({'; '.join(yk['don_vi'])}): {yk['noi_dung']}"
                  + (f" Ghi chú: {yk['ghi_chu']}" if yk.get("ghi_chu") else ""),
                  13, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=2, line=1.15)

    doc.save(path)


# --------------------------------------------------------------------------
# Excel
# --------------------------------------------------------------------------
def build_xlsx(data, path):
    st = thong_ke(data)
    wb = Workbook()
    thin = Side(style="thin", color="000000")
    box = Border(left=thin, right=thin, top=thin, bottom=thin)
    head_fill = PatternFill("solid", fgColor="D9D9D9")
    wrap = Alignment(wrap_text=True, vertical="top")

    def sheet(ws, headers, rows, widths):
        ws.append(headers)
        for r in rows:
            ws.append(r)
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=len(headers)):
            for c in row:
                c.border = box
                c.alignment = wrap
                c.font = Font(name=FONT, size=12, bold=(c.row == 1))
                if c.row == 1:
                    c.fill = head_fill
                    c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions

    ws = wb.active
    ws.title = "Tổng hợp"
    rows = []
    for n, (_, y) in enumerate(sap_xep(data["y_kien"]), 1):
        rows.append([n, y["vi_tri"], "; ".join(y["don_vi"]), len(y["don_vi"]), NHOM[y["nhom"]],
                     y["noi_dung"], HUONG[y["huong_xu_ly"]], y["ly_do"], y.get("can_cu", ""),
                     y.get("noi_dung_chinh_sua", ""), "Có" if y.get("can_xac_nhan") else "", y.get("ghi_chu", "")])
    sheet(ws, ["STT", "Vị trí trong dự thảo", "Đơn vị góp ý", "Số đơn vị", "Nhóm", "Nội dung góp ý",
               "Hướng xử lý (đề xuất)", "Lý do, giải trình", "Căn cứ", "Nội dung chỉnh sửa", "Cần xác nhận", "Ghi chú"],
          rows, [6, 24, 30, 9, 16, 50, 18, 50, 30, 45, 12, 30])

    ws2 = wb.create_sheet("Theo đơn vị")
    rows2 = []
    van_ban = {d["ten"]: d.get("van_ban", "") for d in data["don_vi"]}
    for _, y in sap_xep(data["y_kien"]):
        for ten in y["don_vi"]:
            rows2.append([ten, van_ban.get(ten, ""), y["vi_tri"], NHOM[y["nhom"]], y["noi_dung"], HUONG[y["huong_xu_ly"]]])
    rows2.sort(key=lambda r: r[0])
    sheet(ws2, ["Đơn vị", "Văn bản góp ý", "Vị trí", "Nhóm", "Nội dung góp ý", "Hướng xử lý"],
          rows2, [30, 32, 22, 16, 60, 18])

    ws3 = wb.create_sheet("Thống kê")
    r3 = [["Tổng số đơn vị được lấy ý kiến", st["tong_dv"]]]
    for k, v in TRANG_THAI.items():
        r3.append([f"  {v}", st["c_dv"][k]])
    r3.append(["Tổng số ý kiến (đã gộp)", st["tong_yk"]])
    r3.append(["Tổng số lượt góp ý của các đơn vị", st["luot"]])
    for k, v in HUONG.items():
        r3.append([f"  {v}", st["c_h"][k]])
    for k, v in NHOM.items():
        r3.append([f"  Nhóm: {v}", st["c_n"][k]])
    r3.append(["Ý kiến cần xác nhận", len(st["xac_nhan"])])
    sheet(ws3, ["Chỉ tiêu", "Số lượng"], r3, [48, 12])

    ws4 = wb.create_sheet("Cần xác nhận")
    r4 = [[y["vi_tri"], "; ".join(y["don_vi"]), y["noi_dung"], HUONG[y["huong_xu_ly"]], y.get("ghi_chu", "")]
          for y in st["xac_nhan"]]
    sheet(ws4, ["Vị trí", "Đơn vị", "Nội dung góp ý", "Hướng xử lý (đề xuất)", "Ghi chú, phương án"],
          r4, [24, 30, 60, 20, 60])
    wb.save(path)


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--ten-file", default="Bang_tiep_thu_giai_trinh")
    a = ap.parse_args()
    with open(a.input, encoding="utf-8") as f:
        data = json.load(f)
    loi, canh_bao = kiem_tra(data)
    for w in canh_bao:
        print("CẢNH BÁO:", w)
    if loi:
        print("LỖI DỮ LIỆU, chưa xuất file:")
        for e in loi:
            print(" -", e)
        sys.exit(1)
    os.makedirs(a.outdir, exist_ok=True)
    p1 = os.path.join(a.outdir, a.ten_file + ".docx")
    p2 = os.path.join(a.outdir, "Tong_hop_y_kien_gop_y.xlsx")
    build_docx(data, p1)
    build_xlsx(data, p2)
    st = thong_ke(data)
    print(f"Đã xuất: {p1}\n         {p2}")
    print(f"Đơn vị: {st['tong_dv']} | có văn bản: {st['da_tra_loi']} | ý kiến (gộp): {st['tong_yk']} | lượt: {st['luot']}")
    print("Xử lý:", ", ".join(f"{HUONG[k]} {st['c_h'][k]}" for k in HUONG if st["c_h"][k]))
    print(f"Cần xác nhận: {len(st['xac_nhan'])}")


if __name__ == "__main__":
    main()
