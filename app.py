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
    lop_nguon = None
    lop_dich = None

    # Tìm lớp cũ và lớp mới theo mã lớp
    for lop_hoc in lop:
        if lop_hoc["ma"] == lop_cu:
            lop_nguon = lop_hoc

        if lop_hoc["ma"] == lop_moi:
            lop_dich = lop_hoc

    # Kiểm tra sự tồn tại của cả hai lớp
    if lop_nguon is None or lop_dich is None:
        return False

    # Kiểm tra sinh viên có trong lớp cũ hay không
    if ma_sv not in lop_nguon["ds_sv"]:
        return False

    # Kiểm tra lớp mới đã đủ sĩ số
    if len(lop_dich["ds_sv"]) >= lop_dich["si_so"]:
        return False

    # Ngăn sinh viên đăng ký trùng trong lớp mới
    if ma_sv in lop_dich["ds_sv"]:
        return False
    # Chỉ cập nhật dữ liệu khi đáp ứng đầy đủ điều kiện
    lop_nguon["ds_sv"].remove(ma_sv)
    lop_dich["ds_sv"].append(ma_sv)

    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")