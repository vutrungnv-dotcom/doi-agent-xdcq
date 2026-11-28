# -*- coding: utf-8 -*-
"""
kiem_tra_hd05.py — Soát thể thức file .docx theo Hướng dẫn 05-HD/VPTW.

Dùng:  python3 kiem_tra_hd05.py <file.docx> [--cong-van]

Trả về: danh sách LỖI (sai quy định) và CẢNH BÁO (cần nhìn lại bằng mắt).
Thoát mã 1 nếu còn LỖI.
"""
import re
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

LOI, CANH_BAO, DAT = [], [], []
TW = 1440 / 25.4          # twips trên 1 mm


def loi(ma, tb):
    LOI.append(f"[{ma}] {tb}")


def canh_bao(ma, tb):
    CANH_BAO.append(f"[{ma}] {tb}")


def dat(tb):
    DAT.append(tb)


def gan(a, b, sai_so=0.6):
    return abs(a - b) <= sai_so


def cac_doan(doc):
    """Mọi đoạn theo đúng thứ tự trình bày, kể cả đoạn nằm trong ô bảng."""
    return [Paragraph(p, doc) for p in doc.element.body.iter(qn('w:p'))]


def co_chu(p):
    """Cỡ chữ lớn nhất trong đoạn (pt)."""
    cs = [r.font.size.pt for r in p.runs if r.font.size]
    return max(cs) if cs else None


def co_ke_duoi(p):
    pPr = p._p.find(qn('w:pPr'))
    if pPr is None:
        return False
    pBdr = pPr.find(qn('w:pBdr'))
    return pBdr is not None and pBdr.find(qn('w:bottom')) is not None


# ── 1. TRANG GIẤY, LỀ, SỐ TRANG (Phần II mục IV) ─────────────────────────────
def kiem_trang(doc):
    s = doc.sections[0]
    for ten, gt, chuan in (("khổ ngang", s.page_width.mm, 210),
                           ("khổ dọc", s.page_height.mm, 297),
                           ("lề trên", s.top_margin.mm, 20),
                           ("lề dưới", s.bottom_margin.mm, 20),
                           ("lề trái", s.left_margin.mm, 30),
                           ("lề phải", s.right_margin.mm, 15)):
        if gan(gt, chuan, 0.4):
            dat(f"{ten} = {gt:.1f} mm")
        else:
            loi("IV.3-4", f"{ten} = {gt:.1f} mm, phải là {chuan} mm")

    for i, sec in enumerate(doc.sections, 1):
        if not gan(sec.header_distance.mm, 10, 0.4):
            loi("IV.5.1", f"Section {i}: số trang cách mép trên {sec.header_distance.mm:.1f} mm, phải là 10 mm")
    if not doc.sections[0].different_first_page_header_footer:
        loi("IV.5.1", "Chưa bật 'khác trang đầu' ⇒ trang thứ nhất vẫn hiện số trang")
    dat("số trang đặt ở lề trên, cách mép trên 10 mm, ẩn ở trang thứ nhất")

    xml = doc.sections[0].header._element.xml
    if "PAGE" not in xml:
        loi("IV.5.1", "Không tìm thấy trường số trang (PAGE) trong phần đầu trang")
    elif 'w:jc w:val="center"' not in xml:
        canh_bao("IV.5.1", "Số trang có thể chưa canh giữa")
    m = re.search(r'<w:sz w:val="(\d+)"/>', xml)
    if m and int(m.group(1)) != 28:
        loi("PL2.15", f"Số trang cỡ {int(m.group(1))/2:.0f}, phải là cỡ 14")


# ── 2. PHÔNG CHỮ (IV.1) ──────────────────────────────────────────────────────
def _do_dai(text, size, bold=False, italic=False):
    """Độ dài thực của dòng chữ (pt) — dùng engine nếu import được."""
    try:
        import hd05_engine
        return hd05_engine.do_dai_pt(text, size, bold, italic)
    except Exception:
        return None


def _rong_o(p):
    """Chiều rộng vùng chữ của đoạn (pt): rộng ô bảng nếu nằm trong bảng, ngược
    lại là chiều rộng vùng trình bày 165 mm."""
    tc = p._p.getparent()
    if tc.tag == qn('w:tc'):
        tcW = tc.find(qn('w:tcPr'))
        if tcW is not None:
            w = tcW.find(qn('w:tcW'))
            if w is not None and w.get(qn('w:w')):
                return int(w.get(qn('w:w'))) / 20
    return 165 * TW / 20


def kiem_font(doc, ds):
    sai = set()
    for p in ds:
        for r in p.runs:
            if r.font.name and r.font.name != "Times New Roman":
                sai.add(r.font.name)
    if sai:
        loi("IV.1", f"Có chữ không phải Times New Roman: {', '.join(sorted(sai))}")
    else:
        dat("toàn bộ dùng phông Times New Roman")


# ── 3. CÁC THÀNH PHẦN THỂ THỨC BẮT BUỘC ─────────────────────────────────────
def kiem_the_thuc(doc, ds, cong_van):
    text = [p.text.strip() for p in ds]

    # 3.1 Tiêu đề "Đảng Cộng sản Việt Nam" (ô 1)
    i_td = next((i for i, t in enumerate(text) if t == "ĐẢNG CỘNG SẢN VIỆT NAM"), None)
    if i_td is None:
        loi("II.1", "Thiếu tiêu đề 'ĐẢNG CỘNG SẢN VIỆT NAM'")
    else:
        p = ds[i_td]
        c = co_chu(p)
        if c != 15:
            loi("PL2.1", f"Tiêu đề cỡ {c}, phải là cỡ 15")
        if not all(r.font.bold for r in p.runs if r.text.strip()):
            loi("PL2.1", "Tiêu đề phải in đậm")
        if not co_ke_duoi(p):
            loi("II.1.2", "Thiếu đường kẻ ngang nét liền dưới tiêu đề")
        else:
            pf = p.paragraph_format
            lui = (pf.left_indent.pt if pf.left_indent else 0) + \
                  (pf.right_indent.pt if pf.right_indent else 0)
            do_ke = _rong_o(p) - lui
            chuan = _do_dai("ĐẢNG CỘNG SẢN VIỆT NAM", 15, True)
            if chuan is None:
                canh_bao("II.1.2", "Không đo được độ dài tiêu đề (thiếu fontTools) — soát bằng mắt")
            elif abs(do_ke - chuan) > 3:            # lệch quá 3 pt ≈ 1 mm
                loi("II.1.2", f"Đường kẻ dưới tiêu đề dài {do_ke * 25.4 / 72:.1f} mm, "
                              f"độ dài tiêu đề là {chuan * 25.4 / 72:.1f} mm — II.1.2 yêu cầu "
                              "đường kẻ dài BẰNG độ dài tiêu đề (thụt lề hai bên đoạn tiêu đề)")
            else:
                dat(f"đường kẻ dưới tiêu đề dài {do_ke * 25.4 / 72:.1f} mm = độ dài tiêu đề")

    # 3.2 Dấu sao dưới tên cơ quan (ô 2)
    if "*" not in text:
        loi("II.2.2.1", "Thiếu dấu sao (*) ngăn cách tên cơ quan với số và ký hiệu văn bản")
    else:
        dat("có dấu sao (*) dưới tên cơ quan ban hành")

    # 3.2b Đậm/không đậm của khối tên cơ quan (Phụ lục 2 dòng 2)
    if "*" in text:
        i_sao = text.index("*")
        khoi = [i for i in range(i_sao) if text[i] and text[i] == text[i].upper()
                and text[i] != "ĐẢNG CỘNG SẢN VIỆT NAM"]
        if khoi:
            # tên cơ quan có thể xuống nhiều dòng ⇒ so theo NHÓM đậm/không đậm:
            # các dòng không đậm (cấp trên trực tiếp) phải nằm TRÊN các dòng đậm
            # (cơ quan ban hành), dòng cuối cùng bắt buộc đậm — Phụ lục 2 dòng 2
            dam = [all(r.font.bold for r in ds[i].runs if r.text.strip()) for i in khoi]
            if not dam[-1]:
                loi("PL2.2", f"Tên cơ quan ban hành '{text[khoi[-1]]}' phải in hoa, ĐẬM")
            elif False in dam[dam.index(True):]:
                xau = [text[khoi[j]] for j, d in enumerate(dam) if not d and j > dam.index(True)]
                loi("PL2.2", "Khối tên cơ quan sai thứ tự đậm/không đậm: tên cơ quan cấp trên "
                             "trực tiếp (in hoa, KHÔNG đậm) phải ở trên tên cơ quan ban hành "
                             f"(in hoa, đậm) — kiểm dòng {xau}")
            for i in khoi:
                if co_chu(ds[i]) not in (None, 14):
                    loi("PL2.2", f"Tên cơ quan '{text[i]}' cỡ {co_chu(ds[i])}, phải là cỡ 14")
            if not any(l.startswith("[PL2.2]") for l in LOI):
                dat("khối tên cơ quan cỡ 14; cấp trên không đậm, cơ quan ban hành đậm")

    # 3.3 Số và ký hiệu (ô 3)
    i_so = next((i for i, t in enumerate(text) if re.match(r"^Số\s*:?\s*\d", t)), None)
    if i_so is None:
        loi("II.3", "Thiếu số và ký hiệu văn bản")
    else:
        s = text[i_so]
        if s.startswith("Số:"):
            loi("II.3.2.2", f"'{s}' — văn bản của Đảng KHÔNG có dấu hai chấm sau chữ 'Số'")
        if not re.match(r"^Số \d{2,}-[^\s/]+/[^\s]+$", s):
            loi("II.3.2.2", f"'{s}' sai mẫu 'Số <2 chữ số>-<viết tắt tên loại>/<viết tắt cơ quan>'")
        else:
            dat(f"số và ký hiệu đúng thể thức: {s}")
        if co_chu(ds[i_so]) not in (None, 14):
            loi("PL2.3", f"Số và ký hiệu cỡ {co_chu(ds[i_so])}, phải là cỡ 14")

    # 3.4 Địa danh, ngày tháng năm (ô 4)
    i_dd = next((i for i, t in enumerate(text)
                 if re.match(r"^.+, ngày \d+ tháng \d+ năm \d{4}$", t)), None)
    if i_dd is None:
        loi("II.4", "Thiếu địa danh và ngày, tháng, năm ban hành văn bản")
    else:
        t = text[i_dd]
        m = re.match(r"^(.+), ngày (\d+) tháng (\d+) năm (\d{4})$", t)
        d, mo = m.group(2), m.group(3)
        if len(d) != 2:
            loi("II.4.2.2", f"'{t}' — ngày phải đủ 2 chữ số (ngày dưới 10 thêm số 0)")
        thang = int(mo)
        if thang < 3 and len(mo) != 2:
            loi("II.4.2.2", f"'{t}' — tháng dưới 3 phải thêm số 0 phía trước")
        if thang >= 3 and len(mo) == 2 and mo.startswith("0"):
            loi("II.4.2.2", f"'{t}' — HD 05 chỉ thêm số 0 cho tháng DƯỚI 3; tháng {thang} ghi là '{thang}' "
                            "(khác Nghị định 30)")
        p = ds[i_dd]
        if not all(r.font.italic for r in p.runs if r.text.strip()):
            loi("PL2.4", "Địa danh và ngày, tháng, năm phải in NGHIÊNG")
        if co_chu(p) not in (None, 14):
            loi("PL2.4", f"Địa danh và ngày cỡ {co_chu(p)}, phải là cỡ 14")
        if not LOI or all("II.4" not in l for l in LOI):
            dat(f"địa danh và ngày tháng đúng thể thức: {t}")

    # 3.5 Tên loại + trích yếu (ô 5a) / trích yếu công văn (ô 5b)
    if cong_van:
        if any(t == "-----" for t in text):
            canh_bao("II.5.1.1", "Công văn không ghi tên loại — kiểm lại khối tên loại/05 dấu gạch nối")
        if i_so is not None and i_so + 1 < len(text) and text[i_so + 1]:
            pt = ds[i_so + 1]
            if co_chu(pt) not in (None, CO_TRICH_YEU_CV := 12):
                loi("PL2.5", f"Trích yếu công văn cỡ {co_chu(pt)}, phải là cỡ 12")
            elif not all(r.font.italic for r in pt.runs if r.text.strip()):
                loi("PL2.5", "Trích yếu nội dung công văn phải in NGHIÊNG")
            else:
                dat("trích yếu công văn cỡ 12 nghiêng, đặt dưới số và ký hiệu")
        i_kg = next((i for i, t in enumerate(text) if t.startswith("Kính gửi")), None)
        if i_kg is None:
            loi("II.9.2.3", "Công văn phải có phần 'Kính gửi'")
        else:
            r0 = ds[i_kg].runs[0] if ds[i_kg].runs else None
            if r0 is not None and not r0.font.italic:
                loi("PL2.9", "Từ 'Kính gửi' phải in nghiêng")
            dat("công văn có 'Kính gửi' đặt chính giữa trang đầu")
    else:
        i_g = next((i for i, t in enumerate(text) if re.fullmatch(r"-{2,}", t)), None)
        if i_g is None:
            loi("II.5.2.1", "Thiếu 05 dấu gạch nối (-----) ngăn cách trích yếu với nội dung")
        elif text[i_g] != "-----":
            loi("II.5.2.1", f"Dòng ngăn cách có {len(text[i_g])} dấu gạch nối, phải đúng 05 dấu (-----)")
        else:
            dat("có đúng 05 dấu gạch nối dưới trích yếu")
        if i_g:
            i_tl = next((i for i in range(i_g - 1, -1, -1)
                         if text[i] and text[i] == text[i].upper() and len(text[i]) > 2
                         and not text[i].startswith("CỦA ")), None)
            if i_tl is not None:
                c = co_chu(ds[i_tl])
                if c is not None and not (15 <= c <= 16):
                    loi("PL2.5", f"Tên loại văn bản cỡ {c}, phải trong khoảng 15-16")
                if not all(r.font.bold for r in ds[i_tl].runs if r.text.strip()):
                    loi("PL2.5", "Tên loại văn bản phải in hoa, ĐẬM")
                else:
                    dat(f"tên loại '{text[i_tl]}' in hoa đậm đúng cỡ")
            i_ty = i_g - 1
            if i_ty >= 0 and i_ty != i_tl and text[i_ty]:
                c = co_chu(ds[i_ty])
                if c is not None and not (14 <= c <= 15):
                    loi("PL2.5", f"Trích yếu nội dung cỡ {c}, phải trong khoảng 14-15")
                if not all(r.font.bold for r in ds[i_ty].runs if r.text.strip()):
                    loi("PL2.5", "Trích yếu nội dung phải in ĐẬM")

    # 3.6 Nơi nhận (ô 9a)
    i_nn = next((i for i, t in enumerate(text) if t == "Nơi nhận:"), None)
    if i_nn is None:
        canh_bao("II.9", "Không thấy phần 'Nơi nhận:' — bắt buộc trừ một số văn bản đại hội, biên bản")
    else:
        p = ds[i_nn]
        if co_chu(p) not in (None, 14):
            loi("PL2.9", f"Từ 'Nơi nhận' cỡ {co_chu(p)}, phải là cỡ 14")
        if not any(r.font.underline for r in p.runs):
            loi("II.9.2.1", "Cụm từ 'Nơi nhận' phải có đường kẻ ngang nét liền phía dưới (gạch chân)")
        else:
            dat("'Nơi nhận:' cỡ 14 có gạch chân")
        if text.count("Nơi nhận:") > 1:
            loi("II.9.2.1", "Có nhiều hơn một phần 'Nơi nhận:' trong văn bản")
        ds_nn = [t for t in text[i_nn + 1:i_nn + 15] if t.startswith("- ")]
        co_kg = any(t.startswith(("Kính gửi", "Kính trình")) for t in text)
        if co_kg and ds_nn and "như trên" not in ds_nn[0].lower():
            loi("II.9.2.3", "Văn bản có 'Kính gửi'/'Kính trình' thì dòng đầu phần 'Nơi nhận' "
                            f"phải là 'Như trên' (đang là '{ds_nn[0]}')")
        elif co_kg and ds_nn:
            dat("dòng đầu phần nơi nhận là 'Như trên' theo đúng II.9.2.3")
        for j, t in enumerate(ds_nn):
            c = co_chu(ds[text.index(t, i_nn)])
            if c is not None and c != 12:
                loi("PL2.9", f"Dòng nơi nhận '{t}' cỡ {c}, phải là cỡ 12")
                break
        if ds_nn:
            if not ds_nn[-1].endswith("."):
                loi("II.9.2.5", f"Dòng cuối phần nơi nhận ('{ds_nn[-1]}') phải kết thúc bằng dấu chấm")
            if any(not t.endswith(";") for t in ds_nn[:-1]):
                loi("II.9.2.5", "Mỗi dòng nơi nhận (trừ dòng cuối) phải kết thúc bằng dấu chấm phẩy")
            if not any("ưu" in t for t in ds_nn):
                canh_bao("II.9.1.1", "Phần nơi nhận nên có dòng lưu văn bản")
            dat("dấu câu phần nơi nhận đúng quy định")

    # Kính gửi / Kính trình — mỗi nơi nhận kết thúc bằng dấu chấm phẩy (II.9.2.5)
    for i, t in enumerate(text):
        if t.startswith(("Kính gửi", "Kính trình")):
            if ":" not in t:
                loi("II.9.2.5", f"Sau '{t[:11]}' phải có dấu hai chấm")
            sau = t.split(":", 1)[1].strip() if ":" in t else ""
            if sau and not sau.endswith(";"):
                loi("II.9.2.5", f"Nơi nhận ở phần '{t.split(':')[0]}' phải kết thúc bằng dấu chấm phẩy")
            for j in range(i + 1, min(i + 12, len(text))):
                if text[j].startswith("- ") and not text[j].endswith(";"):
                    loi("II.9.2.5", f"'{text[j]}' — nơi nhận ở phần Kính gửi/Kính trình "
                                    "phải kết thúc bằng dấu chấm phẩy")
                elif not text[j].startswith("- "):
                    break

    # 3.7 Quyền hạn, chức vụ, họ tên người ký (ô 7)
    qh = [i for i, t in enumerate(text) if re.match(r"^(T/M|K/T|T/L|Q\.) ", t)]
    for i in qh:
        if not all(r.font.bold for r in ds[i].runs if r.text.strip()):
            loi("PL2.7", f"Quyền hạn ký '{text[i]}' phải in hoa, ĐẬM")
        if co_chu(ds[i]) not in (None, 14):
            loi("PL2.7", f"Quyền hạn ký cỡ {co_chu(ds[i])}, phải là cỡ 14")
    if qh:
        dat(f"đề ký đúng ký hiệu văn bản Đảng: {text[qh[0]].split()[0]}")
    for i, t in enumerate(text):
        if t and t == t.upper() and re.match(r"^(BÍ THƯ|PHÓ BÍ THƯ|CHÁNH VĂN PHÒNG|PHÓ CHÁNH VĂN PHÒNG|"
                                             r"TRƯỞNG BAN|PHÓ TRƯỞNG BAN|CHỦ NHIỆM|PHÓ CHỦ NHIỆM|"
                                             r"CHỦ TỊCH|PHÓ CHỦ TỊCH|TỔNG BÍ THƯ|CHỦ TRÌ HỘI NGHỊ|"
                                             r"NGƯỜI GHI BIÊN BẢN|TRƯỞNG ĐOÀN)", t):
            if any(r.font.bold for r in ds[i].runs if r.text.strip()):
                loi("PL2.7", f"Chức vụ người ký '{t}' in hoa nhưng KHÔNG in đậm (chỉ quyền hạn mới đậm)")
            if co_chu(ds[i]) not in (None, 14):
                loi("PL2.7", f"Chức vụ người ký cỡ {co_chu(ds[i])}, phải là cỡ 14")
            if re.search(r"(TỈNH UỶ|THÀNH UỶ|ĐẢNG UỶ|TRUNG ƯƠNG|TỈNH ỦY|THÀNH ỦY|ĐẢNG ỦY)", t) \
                    and "kiêm" not in "\n".join(text[max(i - 2, 0):i + 3]):
                canh_bao("II.7.1.2", f"Chức vụ '{t}' có kèm tên cấp uỷ, tổ chức — II.7.1.2 không "
                                     "ghi tên cấp uỷ kèm chức vụ, trừ ban chỉ đạo/tiểu ban/hội "
                                     "đồng không có dấu riêng và văn bản liên cơ quan")


# ── 4. NỘI DUNG VĂN BẢN (II.6.2) ────────────────────────────────────────────
def kiem_noi_dung(doc, ds):
    nf = doc.styles['Normal'].paragraph_format          # định dạng kế thừa
    than = [p for p in ds
            if p.paragraph_format.alignment == WD_ALIGN_PARAGRAPH.JUSTIFY and p.text.strip()]
    if not than:
        canh_bao("II.6.2.2", "Không thấy đoạn nội dung nào dàn đều hai lề")
        return
    n_sai_thut = n_sai_dan = n_sai_doan = 0
    for p in than:
        pf = p.paragraph_format
        thut = pf.first_line_indent if pf.first_line_indent is not None else nf.first_line_indent
        dan = pf.line_spacing if pf.line_spacing is not None else nf.line_spacing
        quy = pf.line_spacing_rule if pf.line_spacing is not None else nf.line_spacing_rule
        sau = pf.space_after if pf.space_after is not None else nf.space_after
        if thut is None or not gan(thut.mm, 10, 1.0):
            n_sai_thut += 1
        if quy != WD_LINE_SPACING.EXACTLY or dan is None or not (18 <= dan.pt <= 22):
            n_sai_dan += 1
        if sau is None or sau.pt < 6:
            n_sai_doan += 1
    if n_sai_thut:
        canh_bao("II.6.2.2", f"{n_sai_thut}/{len(than)} đoạn nội dung chưa lùi đầu dòng 10 mm "
                             "(chấp nhận với đoạn không thụt như căn cứ, điểm gạch đầu dòng)")
    if n_sai_dan:
        loi("II.6.2.2", f"{n_sai_dan}/{len(than)} đoạn có dãn dòng khác 18-22 pt kiểu Exactly")
    else:
        d0 = than[0].paragraph_format.line_spacing or nf.line_spacing
        dat(f"dãn dòng {d0.pt:.0f} pt (Exactly) đúng khoảng 18-22 pt")
    if n_sai_doan:
        loi("II.6.2.2", f"{n_sai_doan}/{len(than)} đoạn có khoảng cách đoạn nhỏ hơn 6 pt")
    else:
        dat("khoảng cách giữa các đoạn ≥ 6 pt")
    cuoi = than[-1].text.strip()
    if cuoi.endswith("./."):
        loi("II.6.2.2", "Văn bản của Đảng kết thúc nội dung bằng DẤU CHẤM, không dùng './.' như Nghị định 30")
    elif not cuoi.endswith((".", ":", ";")):
        canh_bao("II.6.2.2", f"Đoạn cuối nội dung chưa kết thúc bằng dấu chấm: '…{cuoi[-40:]}'")
    else:
        dat("nội dung kết thúc bằng dấu chấm")
    for p in than:
        c = co_chu(p)
        if c is not None and not (14 <= c <= 15):
            loi("PL2.6", f"Nội dung cỡ {c}, phải trong khoảng 14-15")
            break


# ── 5. NHỮNG THỨ CỦA NGHỊ ĐỊNH 30 KHÔNG ĐƯỢC LẪN SANG ───────────────────────
def kiem_nham_nd30(ds):
    toan_van = "\n".join(p.text for p in ds)
    cam = [
        (r"CỘNG HOÀ XÃ HỘI CHỦ NGHĨA VIỆT NAM|CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM",
         "Quốc hiệu của văn bản hành chính nhà nước — văn bản Đảng dùng tiêu đề 'ĐẢNG CỘNG SẢN VIỆT NAM'"),
        (r"Độc lập\s*-\s*Tự do\s*-\s*Hạnh phúc", "Tiêu ngữ Nghị định 30, không dùng trong văn bản của Đảng"),
        (r"\bTM\.\s|\bKT\.\s|\bTL\.\s|\bTUQ\.\s",
         "Đề ký kiểu Nghị định 30 (TM./KT./TL.) — văn bản Đảng dùng T/M, K/T, T/L"),
        (r"\bV/v\b", "Ký hiệu trích yếu 'V/v' của Nghị định 30 — văn bản Đảng ghi 'về việc …'"),
        (r"Số:\s*\d", "Dấu hai chấm sau chữ 'Số' — văn bản Đảng ghi 'Số 05-CV/TU'"),
        (r"\./\.", "Dấu './.' kết thúc kiểu Nghị định 30 — văn bản Đảng kết thúc bằng dấu chấm"),
    ]
    for mau, tb in cam:
        if re.search(mau, toan_van):
            loi("Khác ND30", tb)
    if not any("Khác ND30" in l for l in LOI):
        dat("không lẫn thể thức Nghị định 30/2020/NĐ-CP")


def main(path, cong_van=False):
    doc = Document(path)
    ds = cac_doan(doc)
    kiem_trang(doc)
    kiem_font(doc, ds)
    kiem_the_thuc(doc, ds, cong_van)
    kiem_noi_dung(doc, ds)
    kiem_nham_nd30(ds)

    print(f"\n═══ SOÁT THỂ THỨC HD 05-HD/VPTW: {path} ═══")
    print(f"\n✔ ĐẠT ({len(DAT)}):")
    for t in DAT:
        print("   ·", t)
    if CANH_BAO:
        print(f"\n⚠ CẢNH BÁO ({len(CANH_BAO)}) — nhìn lại bằng mắt:")
        for t in CANH_BAO:
            print("   ·", t)
    if LOI:
        print(f"\n✘ LỖI ({len(LOI)}) — phải sửa trước khi phát hành:")
        for t in LOI:
            print("   ·", t)
    else:
        print("\n✘ LỖI (0) — không phát hiện lỗi thể thức.")
    return 1 if LOI else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], "--cong-van" in sys.argv))
