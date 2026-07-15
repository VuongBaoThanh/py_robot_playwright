from class_hinhchunhat import HinhChuNhat


def main():
    hcn1 = HinhChuNhat(3, 2)
    hcn2 = HinhChuNhat(4,1)

    if hcn1.so_sanh_chu_vi(hcn2) > 0:
        print(f"chu vi cua {hcn1} > {hcn2}")
    elif hcn1.so_sanh_chu_vi(hcn2) == 0:
        print(f"chu vi cua {hcn1} = {hcn2}")
    else:
        print(f"chu vi cua {hcn1} < {hcn2}")

    if hcn1.so_sanh_dien_tich(hcn2) > 0:
        print(f"dien tich cua {hcn1} > {hcn2}")
    elif hcn1.so_sanh_dien_tich(hcn2) == 0:
        print(f"dien tich cua {hcn1} = {hcn2}")
    else:
        print(f"dien tich cua {hcn1} < {hcn2}")


if __name__ == "__main__":
    main()