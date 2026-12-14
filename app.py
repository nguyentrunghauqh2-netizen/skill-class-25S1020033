HOC_PHI = 40000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    # Tìm lớp học theo mã lớp
    for l in lop:
        if l["ma"] == ma_lop:

            # Kiểm tra lớp đã đủ sĩ số
            if len(l["ds_sv"]) >= l["si_so"]:
                return False

            # Ngăn sinh viên đăng ký trùng trong cùng một lớp
            if ma_sv in l["ds_sv"]:
                return False

            # Thêm sinh viên khi đáp ứng đủ điều kiện
            l["ds_sv"].append(ma_sv)
            return True

    # Không tìm thấy lớp học
    return False

def xem_lop():
    tong_hoc_phi = 0

    # Tính học phí dựa trên số sinh viên thực tế đã đăng ký
    for lop_hoc in lop:
        so_da_dang_ky = len(lop_hoc["ds_sv"])
        tong_hoc_phi += so_da_dang_ky * HOC_PHI

        # Hiển thị thông tin của từng lớp học
        print(f"Mã lớp: {lop_hoc['ma']} - "
              f"Tên lớp: {lop_hoc['ten']} - "
              f"Số sinh viên đã đăng ký: {so_da_dang_ky} - "
              f"Sĩ số: {lop_hoc['si_so']}")

    return tong_hoc_phi


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")