import json, subprocess, urllib.parse, re, time
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def get(url):
    return json.loads(subprocess.check_output(["curl", "-s", "-H", UA, url]).decode())
q = urllib.parse.quote("Örümcek-1")
NEWTITLE = "Örümcek Adam Folyo Balon Set Siyah Rakam Balon Örümcek Çocuk Doğum Günü Konsepti"
def fix(t):
    return re.sub(r"(?i)spider[\s-]*man", "Örümcek Adam", t)
def build():
    data = get(f"{B}/products?productMainId={q}&size=200")
    if "content" not in data:
        print("content yok, ham yanit:", json.dumps(data, ensure_ascii=False)[:600])
        time.sleep(5)
        data = {"content": []}
        for i in range(1, 10):
            d = get(f"{B}/products?barcode=19850204098{i}A")
            if "content" not in d:
                print("barkod", i, "ham yanit:", json.dumps(d, ensure_ascii=False)[:300])
            else:
                data["content"] += d["content"]
    out = []
    for p in data["content"]:
        if not p["barcode"].endswith("A"):
            continue
        attrs = []
        for a in p["attributes"]:
            if a.get("attributeValueId") is not None:
                attrs.append({"attributeId": a["attributeId"], "attributeValueId": a["attributeValueId"]})
            else:
                attrs.append({"attributeId": a["attributeId"], "customAttributeValue": a.get("attributeValue")})
        desc = fix(p["description"]).rstrip()
        if "çocuk doğum günü konsepti" not in desc.lower():
            desc += " Örümcek çocuk doğum günü konsepti için uygundur."
        out.append({"barcode": p["barcode"], "title": NEWTITLE, "productMainId": p["productMainId"], "brandId": 991414,
            "categoryId": 2926, "description": desc, "currencyType": "TRY", "listPrice": p["listPrice"], "salePrice": p["salePrice"],
            "vatRate": 20, "shipmentAddressId": 5746122, "returningAddressId": 5746123, "stockCode": p["stockCode"],
            "images": [{"url": i["url"]} for i in p["images"]], "attributes": attrs})
    return out
items = build()
print("guncellenecek:", len(items))
json.dump({"items": items}, open("/tmp/orumcek_upd.json", "w"), ensure_ascii=False)
r = subprocess.check_output(["curl", "-s", "-X", "PUT", "-H", UA, "-H", "Content-Type: application/json",
    "--data-binary", "@/tmp/orumcek_upd.json", f"{B}/products"]).decode()
print("yanit:", r)
bid = json.loads(r).get("batchRequestId")
time.sleep(60)
if bid:
    res = get(f"{B}/products/batch-requests/{bid}")
    print("batch:", res.get("status"), res.get("itemCount"), res.get("failedItemCount"))
    for it in res.get("items", []):
        print(it.get("status"), "|", "; ".join(it.get("failureReasons", [])))
data = get(f"{B}/products?productMainId={q}&size=200")
if "content" not in data:
    data = {"content": []}
    for i in range(1, 10):
        data["content"] += get(f"{B}/products?barcode=19850204098{i}A").get("content", [])
for p in data["content"]:
    if p["barcode"].endswith("A"):
        txt = (p["title"] + " " + p["description"]).lower()
        print(p["barcode"], "|", p["title"], "| spider kaldi mi:", "spider" not in txt, "| approved:", p.get("approved"), "| reject:", p.get("rejectReasonDetails"))
