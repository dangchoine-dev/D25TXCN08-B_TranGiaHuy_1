import json
try:
    with open("data.json", "r", encoding="utf-8") as f:
        ds = json.load(f)
except:
    ds = []
while True:
    print("===== MENU =====")
    print("1. Hien thi danh sach cau thu")
    print("2. Them moi cau thu")
    print("3. Cap nhat thong tin cau thu")
    print("4. Xoa cau thu")
    print("5. Tim kiem cau thu")
    print("6. Sap xep danh sach cau thu")
    print("7. Thong ke danh hieu")
    print("8. Thong ke so luong theo danh hieu")
    print("9. Hien thi top 1 va top cuoi")
    print("0. Thoat")
    chon = input("Nhap lua chon: ")
    if chon == "1":
        for ct in ds:
            print(ct)
    elif chon == "2":
        ma = input("Nhap ma cau thu: ")
        trung = False
        for ct in ds:
            if ct["ma_ct"] == ma:
                trung = True
                break
        if trung:
            print("Ma cau thu da ton tai")
        else:
            ten = input("Nhap ten cau thu: ")
            so_tran = int(input("Nhap so tran: "))
            ban_thang = int(input("Nhap ban thang: "))
            kien_tao = int(input("Nhap kien tao: "))
            if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
                print("Du lieu khong hop le")
            else:
                diem = ban_thang * 2 + kien_tao
                if diem > 40:
                    danh_hieu = "Vang"
                elif diem > 20:
                    danh_hieu = "Bac"
                else:
                    danh_hieu = "Dong"
                ds.append({
                    "ma_ct": ma,
                    "ten_ct": ten,
                    "so_tran": so_tran,
                    "ban_thang": ban_thang,
                    "kien_tao": kien_tao,
                    "diem_thanh_tich": diem,
                    "danh_hieu": danh_hieu
                })
                with open("data.json", "w", encoding="utf-8") as f:
                    json.dump(ds, f, ensure_ascii=False, indent=4)
                print("Them thanh cong")
    elif chon == "3":
        ma = input("Nhap ma cau thu can sua: ")
        for ct in ds:
            if ct["ma_ct"] == ma:
                ct["ban_thang"] = int(input("Nhap ban thang moi: "))
                ct["kien_tao"] = int(input("Nhap kien tao moi: "))
                diem = ct["ban_thang"] * 2 + ct["kien_tao"]
                if diem > 40:
                    ct["danh_hieu"] = "Vang"
                elif diem > 20:
                    ct["danh_hieu"] = "Bac"
                else:
                    ct["danh_hieu"] = "Dong"
                ct["diem_thanh_tich"] = diem
                with open("data.json", "w", encoding="utf-8") as f:
                    json.dump(ds, f, ensure_ascii=False, indent=4)
                print("Cap nhat thanh cong")
                break
    elif chon == "4":
        ma = input("Nhap ma cau thu can xoa: ")
        for ct in ds:
            if ct["ma_ct"] == ma:
                xac_nhan = input("Ban co chac muon xoa? (y/n): ")
                if xac_nhan.lower() == "y":
                    ds.remove(ct)
                    with open("data.json", "w", encoding="utf-8") as f:
                        json.dump(ds, f, ensure_ascii=False, indent=4)
                    print("Da xoa")
                break
    elif chon == "5":
        tu_khoa = input("Nhap ma hoac ten: ").lower()
        for ct in ds:
            if tu_khoa == ct["ma_ct"].lower() or tu_khoa in ct["ten_ct"].lower():
                print(ct)
    elif chon == "6":
        print("1. Sap xep theo diem")
        print("2. Sap xep theo ban thang")
        lc = input("Chon: ")
        if lc == "1":
            ds.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
        else:
            ds.sort(key=lambda x: x["ban_thang"], reverse=True)
        for ct in ds:
            print(ct)
    elif chon == "7" or chon == "8":
        vang = 0
        bac = 0
        dong = 0
        for ct in ds:
            if ct["danh_hieu"] == "Vang":
                vang += 1
            elif ct["danh_hieu"] == "Bac":
                bac += 1
            else:
                dong += 1
        print("Vang:", vang)
        print("Bac:", bac)
        print("Dong:", dong)
    elif chon == "9":
        if len(ds) > 0:
            top1 = max(ds, key=lambda x: x["diem_thanh_tich"])
            top_cuoi = min(ds, key=lambda x: x["diem_thanh_tich"])
            print("Top 1:")
            print(top1)
            print("Top cuoi:")
            print(top_cuoi)
    elif chon == "0":
        print("Thoat chuong trinh")
        break
    else:
        print("Lua chon khong hop le")