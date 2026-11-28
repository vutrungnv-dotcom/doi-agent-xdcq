#!/usr/bin/env python3
"""Ghi (hoặc thay) một bản ghi văn bản vào references/so-van-ban-bo-sung.md.

Trùng số hiệu thì thay bản ghi cũ. Mỗi bản ghi nằm giữa cặp dấu BEGIN/END.
"""
import argparse
import datetime
import re
import sys
from pathlib import Path

SO = Path(__file__).resolve().parent.parent / "references" / "so-van-ban-bo-sung.md"
MARK = "<!-- Các bản ghi được thêm tự động bên dưới -->"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--so-hieu", required=True)
    p.add_argument("--ngay", default="")
    p.add_argument("--co-quan", default="")
    p.add_argument("--trich-yeu", default="")
    p.add_argument("--tinh-trang", default="Chưa rõ")
    p.add_argument("--hieu-luc-tu", default="")
    p.add_argument("--thay-the", default="")
    p.add_argument("--muc-xac-minh", choices=["A", "B", "C"], default="C")
    p.add_argument("--nguon", default="")
    p.add_argument("--gop-vao", default="")
    p.add_argument("--tom-luoc", default="")
    p.add_argument("--da-hop-nhat", action="store_true")
    a = p.parse_args()

    today = datetime.date.today().strftime("%d/%m/%Y")
    key = a.so_hieu.strip()
    block = f"""<!-- BEGIN:{key} -->
## {key} – {a.trich_yeu}
* Cơ quan ban hành: {a.co_quan} | Ngày ban hành: {a.ngay} | Hiệu lực từ: {a.hieu_luc_tu or 'chưa rõ'}
* Tình trạng: {a.tinh_trang} | Sửa đổi/thay thế: {a.thay_the or 'không có thông tin'}
* Mức xác minh: **{a.muc_xac_minh}** | Nguồn: {a.nguon or 'chưa ghi'}
* Hợp nhất vào: `{a.gop_vao or 'chưa chọn'}` | Trạng thái: {'Đã hợp nhất' if a.da_hop_nhat else 'Chưa hợp nhất'}
* Ghi nhận ngày: {today}

{a.tom_luoc}
<!-- END:{key} -->
"""
    text = SO.read_text(encoding="utf-8")
    pat = re.compile(
        r"<!-- BEGIN:" + re.escape(key) + r" -->.*?<!-- END:" + re.escape(key) + r" -->\n?",
        re.S,
    )
    if pat.search(text):
        text = pat.sub(lambda m: block, text)
        action = "Đã thay bản ghi cũ"
    else:
        if MARK not in text:
            text += "\n" + MARK + "\n"
        text = text.replace(MARK, MARK + "\n\n" + block, 1)
        action = "Đã thêm bản ghi mới"
    SO.write_text(text, encoding="utf-8")
    print(f"{action}: {key}")


if __name__ == "__main__":
    sys.exit(main())
