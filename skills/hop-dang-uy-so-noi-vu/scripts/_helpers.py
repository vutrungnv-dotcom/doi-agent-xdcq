# -*- coding: utf-8 -*-
"""Hàm dùng chung cho 5 mẫu — đoạn văn có nhiều kiểu chữ (đậm/nghiêng) trộn lẫn
trong cùng một dòng, việc mà E.doan() thuần tuý không hỗ trợ."""
import hd05_engine as E
from docx.enum.text import WD_ALIGN_PARAGRAPH


def doan_hh(doc, runs, thut=True, sau=None, truoc=0,
            align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    """runs: list các tuple (text, bold, italic)."""
    c = doc._hd05
    p = E._p(doc, "", c["co_noi_dung"], align=align,
             thut=E.THUT_DAU_DONG if thut else E.Mm(0),
             sau=(E.CACH_DOAN.pt if sau is None else sau),
             dan_dong=c["dan_dong"], truoc=truoc)
    for text, bold, italic in runs:
        E._dat_font(p.add_run(text), c["co_noi_dung"], bold=bold, italic=italic)
    return p
