#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Đọc và ĐỐI CHIẾU biểu thống kê Excel dạng "dòng cha - dòng con"
(ví dụ: xã/phường -> các thôn, bản, tổ dân phố sau sắp xếp).

Điểm mấu chốt (bài học từ sai sót đếm 315 thay vì 314 bản):
  * Một dòng con (kết quả sau sắp xếp) có thể do nhiều dòng nguồn hợp nhất.
    Số hộ/nhân khẩu có thể nằm ở dòng nguồn tiếp theo (cột tên kết quả để trống).
    Script CỘNG DỒN các dòng đó vào dòng con ngay trước.
  * Luôn đối chiếu: tổng con = dòng cha; tổng cha = dòng TOÀN TỈNH; số con = số khai báo.
  * Không tin cột đánh dấu có sẵn; phân loại lại từ số liệu gốc.

Cách dùng nhanh:
  python doi_chieu_bieu.py FILE.xlsx --list-sheets
  python doi_chieu_bieu.py FILE.xlsx --sheet "BIỂU TỔNG"
  python doi_chieu_bieu.py FILE.xlsx --sheet "BIỂU TỔNG" --nguong "xa:150,350;phuong:300,450"
  python doi_chieu_bieu.py FILE.xlsx --sheet "BIỂU TỔNG" --dump "Xã Chiềng Sơn"
"""
import argparse, json, sys
from collections import Counter, defaultdict
from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string as ci


def to_int(x):
    """Đổi ô số hoặc ô dạng chữ ('1.234', ' 27 ') sang int; không được thì None."""
    if x is None or isinstance(x, bool):
        return None
    if isinstance(x, (int, float)):
        return int(round(x))
    s = str(x).strip().replace('.', '').replace(',', '').replace('\u00a0', '')
    return int(s) if s.lstrip('-').isdigit() else None


def doc_bieu(path, sheet, a):
    wb = load_workbook(path, data_only=True)
    ws = wb[sheet]
    c_ten, c_truoc, c_sau, c_giam = ci(a.cot_cha), ci(a.cot_truoc), ci(a.cot_sau), ci(a.cot_giam)
    c_hoten, c_ho, c_nk = ci(a.cot_con), ci(a.cot_ho), ci(a.cot_nk)
    c_nguon = ci(a.cot_nguon)
    tong = None
    cha_list, cur, last = [], None, None
    for i, r in enumerate(ws.iter_rows(min_row=a.dong_dau, values_only=True), a.dong_dau):
        g = lambda c: r[c - 1] if c - 1 < len(r) else None
        ten, truoc = g(c_ten), to_int(g(c_truoc))
        if ten and truoc is not None:                       # dòng cha (xã/phường) hoặc dòng tổng
            d = dict(row=i, ten=str(ten).strip(), truoc=truoc, sau=to_int(g(c_sau)),
                     giam=to_int(g(c_giam)), ho=to_int(g(c_ho)), nk=to_int(g(c_nk)),
                     con=[], gop=[])
            if 'TOÀN' in d['ten'].upper() and tong is None:
                tong = d; cur = None; last = None
            else:
                cha_list.append(d); cur = d; last = None
            continue
        if cur is None:
            continue
        if g(c_hoten):                                      # dòng con (kết quả sau sắp xếp)
            last = dict(row=i, ten=str(g(c_hoten)).strip(), ho=to_int(g(c_ho)) or 0,
                        nk=to_int(g(c_nk)) or 0, nguon=[str(g(c_nguon) or '').strip()])
            cur['con'].append(last)
        elif last is not None:                              # dòng nguồn tiếp theo của cùng bản
            ho, nk = to_int(g(c_ho)), to_int(g(c_nk))
            if ho is not None or nk is not None:            # <-- CHỖ DỄ SÓT: số liệu nằm ở dòng nguồn
                last['ho'] += ho or 0
                last['nk'] += nk or 0
                cur['gop'].append(dict(row=i, ten_nguon=str(g(c_nguon) or '').strip(),
                                       vao=last['ten'], ho=ho, nk=nk))
            last['nguon'].append(str(g(c_nguon) or '').strip())
    return tong, cha_list


def doi_chieu(tong, cha_list):
    loi = []
    for c in cha_list:
        s_ho = sum(b['ho'] for b in c['con']); s_nk = sum(b['nk'] for b in c['con'])
        if c['sau'] != len(c['con']):
            loi.append(f"{c['ten']}: khai báo {c['sau']} bản nhưng đếm được {len(c['con'])}")
        if c['ho'] != s_ho:
            loi.append(f"{c['ten']}: dòng xã {c['ho']} hộ ≠ cộng các bản {s_ho} (lệch {c['ho']-s_ho})")
        if c['nk'] != s_nk:
            loi.append(f"{c['ten']}: dòng xã {c['nk']} nhân khẩu ≠ cộng các bản {s_nk} (lệch {c['nk']-s_nk})")
        if None not in (c['truoc'], c['sau'], c['giam']) and c['truoc'] - c['sau'] != c['giam']:
            loi.append(f"{c['ten']}: trước {c['truoc']} - sau {c['sau']} ≠ giảm {c['giam']}")
    if tong:
        for k, nhan in (('truoc', 'trước'), ('sau', 'sau'), ('giam', 'giảm'), ('ho', 'hộ'), ('nk', 'nhân khẩu')):
            tc = sum(c[k] or 0 for c in cha_list)
            if tong[k] is not None and tong[k] != tc:
                loi.append(f"TOÀN TỈNH: {nhan} khai báo {tong[k]} ≠ cộng các xã {tc}")
        n_con = sum(len(c['con']) for c in cha_list)
        if tong['sau'] is not None and tong['sau'] != n_con:
            loi.append(f"TOÀN TỈNH: sau {tong['sau']} ≠ số bản đếm được {n_con}")
    return loi


def phan_loai(cha_list, nguong, tien_to_do_thi):
    """nguong: {'xa':(150,350),'phuong':(300,450)} -> (<a, a..b-1, >=b)"""
    dem, thap_theo_xa, bien = Counter(), defaultdict(int), []
    for c in cha_list:
        loai = 'phuong' if c['ten'].startswith(tien_to_do_thi) else 'xa'
        a, b = nguong[loai]
        for x in c['con']:
            h = x['ho']
            nhom = 'thap' if h < a else ('giua' if h < b else 'cao')
            dem[(loai, nhom)] += 1
            if nhom == 'thap' and loai == 'xa':
                thap_theo_xa[c['ten']] += 1
            if h in (a - 1, a, a + 1, b - 1, b, b + 1):
                bien.append((c['ten'], x['ten'], h))
    return dem, thap_theo_xa, bien


def main():
    p = argparse.ArgumentParser()
    p.add_argument('file'); p.add_argument('--sheet'); p.add_argument('--list-sheets', action='store_true')
    p.add_argument('--dong-dau', type=int, default=6, help='dòng bắt đầu dữ liệu (sau dòng TOÀN TỈNH)')
    p.add_argument('--cot-cha', default='B'); p.add_argument('--cot-truoc', default='C')
    p.add_argument('--cot-sau', default='D'); p.add_argument('--cot-giam', default='E')
    p.add_argument('--cot-ho', default='F'); p.add_argument('--cot-nk', default='G')
    p.add_argument('--cot-con', default='D', help='cột tên đơn vị SAU sắp xếp')
    p.add_argument('--cot-nguon', default='C', help='cột tên đơn vị TRƯỚC sắp xếp')
    p.add_argument('--nguong', help='vd "xa:150,350;phuong:300,450"')
    p.add_argument('--tien-to-do-thi', default='Phường')
    p.add_argument('--dump', help='in toàn bộ dòng của một xã/phường để soát bằng mắt')
    p.add_argument('--json', help='ghi dữ liệu đã cộng dồn ra file JSON')
    a = p.parse_args()

    wb = load_workbook(a.file, data_only=True)
    if a.list_sheets or not a.sheet:
        for ws in wb:
            print(f"- {ws.title!r}: {ws.max_row} dòng x {ws.max_column} cột")
        print("→ Chọn sheet chuẩn, các sheet khác coi là bản làm việc, nói rõ với người dùng.")
        return
    tong, cha = doc_bieu(a.file, a.sheet, a)
    print(f"Đã đọc {len(cha)} đơn vị cha, {sum(len(c['con']) for c in cha)} đơn vị con.")
    if tong:
        print(f"Dòng tổng: trước {tong['truoc']}, sau {tong['sau']}, giảm {tong['giam']}, hộ {tong['ho']}, nhân khẩu {tong['nk']}")
    gop = [(c['ten'], g) for c in cha for g in c['gop']]
    if gop:
        print(f"\n[!] {len(gop)} dòng nguồn có số liệu riêng, đã cộng dồn vào bản kết quả:")
        for t, g in gop:
            print(f"   - {t}, dòng {g['row']}: '{g['ten_nguon']}' ({g['ho']} hộ, {g['nk']} nk) → cộng vào '{g['vao']}'")
    loi = doi_chieu(tong, cha)
    print("\nĐỐI CHIẾU:", "ĐẠT, mọi tổng khớp." if not loi else f"{len(loi)} điểm lệch, PHẢI xử lý trước khi báo cáo:")
    for l in loi:
        print("   -", l)
    if a.nguong:
        ng = {}
        for part in a.nguong.split(';'):
            k, v = part.split(':'); lo, hi = v.split(','); ng[k.strip()] = (int(lo), int(hi))
        dem, thap, bien = phan_loai(cha, ng, a.tien_to_do_thi)
        print("\nPHÂN LOẠI THEO SỐ HỘ (tính lại từ số liệu gốc, KHÔNG dùng cột đánh dấu có sẵn):")
        for loai in ('xa', 'phuong'):
            t, g, c = (dem[(loai, n)] for n in ('thap', 'giua', 'cao'))
            print(f"   {loai:7s}: thấp {t} | giữa {g} | cao {c} | cộng {t+g+c}   (ngưỡng {ng[loai]})")
        print(f"   Số XÃ có bản ở nhóm thấp: {len(thap)}; nhiều nhất:",
              sorted(thap.items(), key=lambda x: -x[1])[:6])
        print(f"   Bản sát ngưỡng (±1) cần soát tay: {len(bien)}")
        for b in bien[:10]:
            print("     ", b)
    if a.dump:
        for c in cha:
            if c['ten'] == a.dump:
                print(f"\n--- {c['ten']} (dòng {c['row']}): sau={c['sau']}, hộ={c['ho']}, nk={c['nk']}")
                for x in c['con']:
                    print(f"   dòng {x['row']:5d} {x['ten']:35s} {x['ho']:6d} hộ {x['nk']:7d} nk  ← từ: {'; '.join(x['nguon'])}")
    if a.json:
        json.dump(dict(tong=tong, cha=cha), open(a.json, 'w'), ensure_ascii=False, indent=1)
        print("Đã ghi", a.json)


if __name__ == '__main__':
    main()
