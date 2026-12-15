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
shown = False
for n in range(1, 10):
    bc = f"19850204098{n}A"
    d = json.loads(curl(["-H", UA, f"{B}/products/unapproved?barcode={bc}"]))
    c = d.get("content", [])
    if not c:
        print(bc, "bulunamadi:", json.dumps(d, ensure_ascii=False)[:200])
        continue
    p = c[0]
    if not shown:
        print("alanlar:", sorted(p.keys()))
        print("durum:", p.get("status"), "| neden:", json.dumps(p.get("rejectReasonDetails") or p.get("rejectReasons"), ensure_ascii=False)[:300])
        print("ornek attributes:", json.dumps(p.get("attributes"), ensure_ascii=False)[:500])
        shown = True
    attrs = []
    for a in p.get("attributes", []):
        aid = a.get("attributeId")
        if a.get("attributeValueId") is not None:
            attrs.append({"attributeId": aid, "attributeValueId": a["attributeValueId"]})
        else:
            attrs.append({"attributeId": aid, "customAttributeValue": a.get("attributeValue") or a.get("customAttributeValue")})
    items.append({"barcode": bc, "title": TITLE, "description": DESC, "productMainId": p.get("productMainId", "Örümcek-1"),
        "brandId": p.get("brandId", 991414), "categoryId": p.get("pimCategoryId") or p.get("categoryId") or 2926,
        "stockCode": p.get("stockCode", bc), "vatRate": p.get("vatRate", 20), "dimensionalWeight": p.get("dimensionalWeight") or 1,
        "shipmentAddressId": 5746122, "returningAddressId": 5746123,
        "images": [{"url": i["url"]} for i in p.get("images", [])], "attributes": attrs})
print("hazirlanan:", len(items), "| ilk urun gorsel sayisi:", len(items[0]["images"]) if items else 0, "| ozellik sayisi:", len(items[0]["attributes"]) if items else 0)
json.dump({"items": items}, open("/tmp/orumcek_upd.json", "w"), ensure_ascii=False)
r = curl(["-X", "POST", "-H", UA, "-H", "Content-Type: application/json", "--data-binary", "@/tmp/orumcek_upd.json", f"{B}/products/unapproved-bulk-update"])
print("guncelleme yaniti:", r[:600])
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
        print("batch ham:", res[:600])
    for n in (1, 5, 9):
        d = json.loads(curl(["-H", UA, f"{B}/products/unapproved?barcode=19850204098{n}A"]))
        c = d.get("content", [{}])[0]
        print("kontrol", n, "|", c.get("title"), "|", c.get("status"), "| spider yok:", "spider" not in (str(c.get("title")) + str(c.get("description"))).lower())
