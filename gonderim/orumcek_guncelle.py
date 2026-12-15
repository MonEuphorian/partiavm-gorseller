import json, subprocess, time
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def curl(args):
    return subprocess.check_output(["curl", "-s", "-m", "60"] + args).decode()
TITLE = "Örümcek Adam Folyo Balon Set Siyah Rakam Balon Örümcek Çocuk Doğum Günü Konsepti"
DESC = ("Örümcek Adam Siyah Rakamlı Balon Set. Paket İçeriği: Rakam Folyo Balon: 76 cm 1 adet. Örümcek Adam Karakter Balon (78x66 cm): 1 adet. "
        "Yıldız Folyo Balon: 2 adet 45 cm. Örümcek Adam Küre Balon: 2 adet 45 cm. Kırmızı Pastel Latex Balon 30 cm: 4 adet. "
        "Mavi Pastel Latex Balon 30 cm: 4 adet. Siyah Pastel Latex Balon 30 cm: 4 adet. Folyo Balon Şişirme Pipeti: 1 adet. "
        "Örümcek çocuk doğum günü konsepti için uygundur. Not: Tüm set balonlar şişirilmemiş olarak gönderilmektedir.")
items = []
for n in range(1, 10):
    bc = f"19850204098{n}A"
    items.append({"barcode": bc, "title": TITLE, "description": DESC, "productMainId": "Örümcek-1", "brandId": 991414,
                  "categoryId": 2926, "stockCode": bc, "vatRate": 20, "shipmentAddressId": 5746122, "returningAddressId": 5746123})
json.dump({"items": items}, open("/tmp/orumcek_upd.json", "w"), ensure_ascii=False)
r = curl(["-X", "POST", "-H", UA, "-H", "Content-Type: application/json", "--data-binary", "@/tmp/orumcek_upd.json", f"{B}/products/unapproved-bulk-update"])
print("guncelleme yaniti:", r[:700])
try:
    bid = json.loads(r).get("batchRequestId")
except Exception:
    bid = None
if bid:
    time.sleep(45)
    res = curl(["-H", UA, f"{B}/products/batch-requests/{bid}"])
    try:
        j = json.loads(res)
        print("batch:", j.get("status"), j.get("itemCount"), j.get("failedItemCount"))
        for it in j.get("items", []):
            print(it.get("status"), "|", "; ".join(it.get("failureReasons", [])))
    except Exception:
        print("batch ham:", res[:700])
for u in [f"{B}/products/unapproved?barcode=198502040981A", f"{B}/v2/products?barcode=198502040981A", f"{B}/products/unapproved-products?barcode=198502040981A"]:
    print("probe", u.replace("https://", "HTTPS_"), "->", curl(["-H", UA, u])[:250])
