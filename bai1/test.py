don_hang = [
    {"ma": "DH001", "chi_nhanh": "Ha Noi",  "thanh_tien": 12_000_000},
    {"ma": "DH002", "chi_nhanh": "Da Nang", "thanh_tien": 8_500_000},
    {"ma": "DH003", "chi_nhanh": "Ha Noi",  "thanh_tien": 21_000_000},
    {"ma": "DH004", "chi_nhanh": "TP HCM",  "thanh_tien": 4_200_000},
    {"ma": "DH005", "chi_nhanh": "Da Nang", "thanh_tien": 15_300_000},
]

chi_nhanh_th={}
sum=0
for don in don_hang:
    sum+=don["thanh_tien"]
    if don["chi_nhanh"] not in chi_nhanh_th:
        chi_nhanh_th[don["chi_nhanh"]] = {"chi_nhanh": don["chi_nhanh"], "doanh_thu": 0, "so_don": 0}

    chi_nhanh_th[don["chi_nhanh"]]["doanh_thu"] += don["thanh_tien"]
    chi_nhanh_th[don["chi_nhanh"]]["so_don"]+= 1    

print(f"{'Chi nhanh':12s} {'So don':>7s} {'Doanh thu':>15s} {'Ty trong':>9s}")
for chi_nhanh in sorted(chi_nhanh_th, key=lambda k: chi_nhanh_th[k]["doanh_thu"], reverse=True):
    data = chi_nhanh_th[chi_nhanh]
    print(f"{data['chi_nhanh']:12s} {data['so_don']:>7d} {data['doanh_thu']:>15,.0f} {data['doanh_thu']/sum*100:>8.1f}%")

print(f"{'TONG':12s} {len(don_hang):>7d} {sum:>15,.0f} {100.0:>8.1f}%")
