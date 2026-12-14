HOC_PHI = 20000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def _tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None


def dang_ky(ma_lop, ma_sv):
    if not ma_lop or not ma_sv:
        return False

    item = _tim_lop(ma_lop)
    if item is None:
        return False

    if ma_sv in item["ds_sv"]:
        return False

    if len(item["ds_sv"]) >= item["si_so"]:
        return False

    item["ds_sv"].append(ma_sv)
    return True


def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        print(f"{item['ma']} | {item['ten']} | Đã đăng ký: {so_sv}/{item['si_so']}")
        tong_hoc_phi += so_sv * HOC_PHI
    return tong_hoc_phi


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if not ma_sv or not lop_cu or not lop_moi:
        return False

    if lop_cu == lop_moi:
        return False

    cls_cu = _tim_lop(lop_cu)
    cls_moi = _tim_lop(lop_moi)
    if cls_cu is None or cls_moi is None:
        return False

    if ma_sv not in cls_cu["ds_sv"]:
        return False

    if ma_sv in cls_moi["ds_sv"]:
        return False

    if len(cls_moi["ds_sv"]) >= cls_moi["si_so"]:
        return False

    cls_cu["ds_sv"].remove(ma_sv)
    cls_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
