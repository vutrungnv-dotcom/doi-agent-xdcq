# -*- coding: utf-8 -*-
"""
build_vanban_dang.py — MẪU ĐỂ ĐIỀN.
Sửa CONFIG + hàm noi_dung(), rồi chạy: python3 build_vanban_dang.py
"""
import hd05_engine as E

CONFIG = dict(
    # ── Thể thức đầu trang ────────────────────────────────────────────────
    dia_danh="Sơn La", ngay=5, thang=6, nam=2026,
    co_quan_cap_tren=None,              # VD "Đảng bộ Thành phố Hà Nội"
    ten_co_quan="Tỉnh uỷ Sơn La",
    so=12, ten_loai="Nghị quyết", vt_co_quan="TU",
    trich_yeu="về đẩy mạnh chuyển đổi số trong hoạt động của cấp uỷ các cấp",
    tac_gia=None,                       # VD "của Ban Thường vụ Tỉnh uỷ"
    cong_van=False,                     # True: công văn (không có tên loại)
    muc_khan=None,                      # "KHẨN" | "THƯỢNG KHẨN" | "HOẢ TỐC"
    du_thao=None,                       # "Dự thảo lần 2"
    pham_vi_luu_hanh=None,              # "TÀI LIỆU HỘI NGHỊ", "LƯU HÀNH NỘI BỘ"
    kinh_gui=None,                      # công văn: ["…", "…"]
    kinh_trinh=None,                    # tờ trình: ["Ban Thường vụ Tỉnh uỷ"]

    # ── Cỡ chữ nội dung (14 hoặc 15) và dãn dòng (18-22pt) ────────────────
    co_noi_dung=14, dan_dong_pt=20,

    # ── Nơi nhận và người ký ──────────────────────────────────────────────
    noi_nhan=["Ban Thường vụ các đảng uỷ trực thuộc",
              "Các cơ quan chuyên trách tham mưu, giúp việc Tỉnh uỷ",
              "Các đồng chí Tỉnh uỷ viên"],
    luu="Lưu Văn phòng Tỉnh uỷ",
    quyen_han="T/M TỈNH UỶ",            # T/M | K/T | T/L | Q. | None (ký trực tiếp)
    chuc_vu="BÍ THƯ",
    ho_ten="Nguyễn Văn A",
    ky_hieu_nsd=None,                   # "NguyenVanAn-40"

    xuat="/mnt/user-data/outputs/van-ban.docx",
)


def noi_dung(doc):
    """Thân văn bản — xem references/cau-truc-tung-loai.md để lấy khung."""
    E.muc_la_ma(doc, "I", "Tình hình và nguyên nhân")
    E.doan(doc, "…")
    E.muc_la_ma(doc, "II", "Quan điểm, mục tiêu")
    E.de_muc(doc, "1. Quan điểm")
    E.doan(doc, "…")
    E.muc_la_ma(doc, "III", "Tổ chức thực hiện")
    E.doan(doc, "… Ban Thường vụ Tỉnh uỷ yêu cầu các cấp uỷ, tổ chức đảng "
                "nghiêm túc quán triệt và triển khai thực hiện Nghị quyết này.")


def main():
    c = CONFIG
    doc = E.tao_van_ban(
        tieu_de_dia_danh_ngay=E.ngay_thang(c["dia_danh"], c["ngay"], c["thang"], c["nam"]),
        co_quan_cap_tren=c["co_quan_cap_tren"],
        ten_co_quan=c["ten_co_quan"],
        so_ky_hieu_=E.so_ky_hieu(c["so"], c["ten_loai"], c["vt_co_quan"]),
        ten_loai=None if c["cong_van"] else c["ten_loai"],
        tac_gia=c["tac_gia"], trich_yeu=c["trich_yeu"], cong_van=c["cong_van"],
        muc_khan=c["muc_khan"], du_thao=c["du_thao"],
        pham_vi_luu_hanh=c["pham_vi_luu_hanh"],
        kinh_gui=c["kinh_gui"], kinh_trinh=c["kinh_trinh"],
        co_noi_dung=c["co_noi_dung"], dan_dong_pt=c["dan_dong_pt"],
    )
    noi_dung(doc)
    E.noi_nhan_va_chu_ky(
        doc, noi_nhan=c["noi_nhan"], luu=c["luu"], quyen_han=c["quyen_han"],
        chuc_vu=c["chuc_vu"], ho_ten=c["ho_ten"], ky_hieu_nsd=c["ky_hieu_nsd"])
    E.luu_file(doc, c["xuat"])


if __name__ == "__main__":
    main()
