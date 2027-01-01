"""Kiem tra file M5 tai ve co dung va du khong (viec B1), dem so SKU du dieu kien (viec B2).
Cach chay: python src/kiem_tra_du_lieu.py data/m5-forecasting-accuracy.zip
Chay duoc tren Windows, macOS, Linux va Google Colab. Chi can pandas."""
import sys
import zipfile

import pandas as pd

CUA_HANG = ["CA_1", "TX_1", "WI_1", "CA_2", "TX_2", "WI_2"]  # 3 tham do, 3 kiem dinh
NGANH = ["HOUSEHOLD", "FOODS"]
SO_TUAN_CO_GIA = 157


def kiem_tra(ten, thuc_te, mong_doi):
    dung = thuc_te == mong_doi
    print(f"[{'DUNG' if dung else 'SAI '}] {ten}: {thuc_te} (can {mong_doi})")
    return dung


def main(duong_dan):
    z = zipfile.ZipFile(duong_dan)
    lich = pd.read_csv(z.open("calendar.csv")).sort_values("date").reset_index(drop=True)
    lich["d"] = [f"d_{i + 1}" for i in range(len(lich))]
    ban = pd.read_csv(z.open("sales_train_evaluation.csv"))
    ngay = [c for c in ban.columns if c.startswith("d_")]
    so_ngay = lich.set_index("d").wm_yr_wk.loc[ngay].value_counts()
    tuan = sorted(so_ngay[so_ngay == 7].index)  # bo tuan khong du 7 ngay

    ok = [kiem_tra("So chuoi ban hang", len(ban), 30490),
          kiem_tra("So ngay", len(ngay), 1941),
          kiem_tra("So tuan du 7 ngay", len(tuan), 277)]

    gia = pd.concat(k[k.store_id.isin(CUA_HANG)]
                    for k in pd.read_csv(z.open("sell_prices.csv"), chunksize=1_000_000))
    gia = gia[gia.wm_yr_wk.isin(tuan[-SO_TUAN_CO_GIA:]) & gia.sell_price.notna()]
    dem = gia.groupby(["store_id", "item_id"]).wm_yr_wk.nunique()
    du = dem[dem == SO_TUAN_CO_GIA].reset_index()[["store_id", "item_id"]]
    bang = ban[["store_id", "item_id", "cat_id"]].merge(du, on=["store_id", "item_id"])
    print(f"\nSo SKU co gia lien tuc {SO_TUAN_CO_GIA} tuan cuoi:")
    for ch in CUA_HANG:
        for ng in NGANH:
            print(f"  {ch} {ng}: {((bang.store_id == ch) & (bang.cat_id == ng)).sum()}")
    return all(ok)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(0 if main(sys.argv[1]) else 1)
