"""Buat produk.json dari CSV ekspor iSeller. Pakai: python3 buat_produk.py file.csv
Hanya nama, kategori, harga jual, dan batas jumlah yang ikut. Harga beli TIDAK ikut."""
import csv, json, sys

hasil = []
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")):
    if r["IsActive"] != "True":
        continue
    nama = r["Name"].strip()
    opsi = r["Option 1 Value"].strip()
    if opsi and opsi.lower() not in nama.lower():
        nama += " - " + opsi
    stok = int(float(r["Inventory Sumber Abadi Motor"] or 0))
    terbatas = r["TrackInventory"] == "True" and r["ContinueSellingWhenSoldOut"] != "True"
    maks = min(max(stok, 0), 20) if terbatas else 20  # 0 = habis
    hasil.append([nama, r["Type"].strip(), int(float(r["Price"] or 0)), maks])
hasil.sort(key=lambda x: x[0].lower())
json.dump(hasil, open("produk.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(hasil), "barang;", sum(h[3] == 0 for h in hasil), "habis;", sum(h[2] == 0 for h in hasil), "tanpa harga")
