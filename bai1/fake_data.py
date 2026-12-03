import csv
import random
from datetime import date, timedelta

random.seed(42)          # cung mot seed -> lan nao chay cung ra file giong nhau

KHACH = ["Cty An Phat", "Cty Minh Long", "Nha hang Sen", "Khach le",
         "Cty Hoa Binh", "Cua hang Tam An"]
KENH = ["Online", "Truc tiep", "Dai ly"]
SAN_PHAM = {"Ban ghe": 1500000, "Tu ho so": 2200000, "Ghe xoay": 850000, "Ban hop": 4500000}
NHAN_VIEN = ["An", "Binh", "Cuong"]


def tao_don_hang(so_don, ngay_bat_dau):
    """Tra ve list cac dict, moi dict la mot don hang."""
    don_hang = []
    for i in range(so_don):
        san_pham = random.choice(list(SAN_PHAM))
        don_gia = SAN_PHAM[san_pham]
        so_luong = random.randint(1, 6)
        ngay = ngay_bat_dau + timedelta(days=random.randint(0, 29))
        don_hang.append({
            "Ngay": ngay.strftime("%d/%m/%Y"),
            "Ma_don": f"DH{i + 1:04d}",
            "Khach": random.choice(KHACH),
            "Kenh": random.choice(KENH),
            "San_pham": san_pham,
            "So_luong": so_luong,
            "Don_gia": don_gia,
            "Thanh_tien": so_luong * don_gia,
            "Nhan_vien": random.choice(NHAN_VIEN),
        })
    return don_hang


def ghi_csv(don_hang, ten_file):
    with open(ten_file, "w", newline="", encoding="utf-8-sig") as f:
        ghi = csv.DictWriter(f, fieldnames=list(don_hang[0].keys()),delimiter=";")
        ghi.writeheader()
        ghi.writerows(don_hang)


if __name__ == "__main__":
    don_hang = tao_don_hang(200, date(2026, 8, 1))
    ghi_csv(don_hang, "du_lieu_mau.csv")

    tong = sum(d["Thanh_tien"] for d in don_hang)
    # Chi doi dau phay cua RIENG con so, khong doi ca cau
    tong_dep = f"{tong:,.0f}".replace(",", ".")
    print(f"Da tao {len(don_hang)} don, tong {tong_dep} d")

    print("Nam dong dau:")
    for d in don_hang[:5]:
        tien = f"{d['Thanh_tien']:,}".replace(",", ".")
        print(f"  {d['Ngay']} {d['Ma_don']} {d['Khach']:<16} {tien:>12}")