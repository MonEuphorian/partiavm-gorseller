import json, subprocess, urllib.parse, re, time, sys
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def get(url):
    return json.loads(subprocess.check_output(["curl", "-s", "-H", UA, url]).decode())
q = urllib.parse.quote("Örümcek-1")
data = get(f"{B}/products?productMainId={q}&size=200")
items = []
for p in data["content"]:
    renk = None
    attrs = []
    for a in p["attributes"]:
        aid = a.get("attributeId")
        if aid == 47:
            renk = a.get("attributeValue") or a.get("customAttributeValue")
            continue
        if a.get("attributeValueId") is not None:
            attrs.append({"attributeId": aid, "attributeValueId": a["attributeValueId"]})
        else:
            attrs.append({"attributeId": aid, "customAttributeValue": a.get("attributeValue") or a.get("customAttributeValue")})
    n = int(re.search(r"\d+", renk).group())
    attrs.append({"attributeId": 47, "customAttributeValue": f"{n} Yaş Set"})
    bc = p["barcode"] + "A"
    items.append({
        "barcode": bc, "title": p["title"], "productMainId": p["productMainId"], "stockCode": bc,
        "brandId": 991414, "categoryId": 2926, "quantity": 0, "description": p["description"],
        "currencyType": "TRY", "listPrice": 549, "salePrice": 549, "vatRate": 20,
        "shipmentAddressId": 5746122, "returningAddressId": 5746123,
        "images": [{"url": i["url"]} for i in p["images"]], "attributes": attrs})
items.sort(key=lambda x: x["barcode"])
json.dump({"items": items}, open("/tmp/orumcek_items.json", "w"), ensure_ascii=False)
print("hazirlanan:", len(items))
for it in items:
    print(it["barcode"], [a["customAttributeValue"] for a in it["attributes"] if a["attributeId"] == 47], len(it["images"]))
r = subprocess.check_output(["curl", "-s", "-X", "POST", "-H", UA, "-H", "Content-Type: application/json",
    "--data-binary", "@/tmp/orumcek_items.json", f"{B}/v2/products"]).decode()
print("gonderim yaniti:", r)
bid = json.loads(r)["batchRequestId"]
time.sleep(60)
res = get(f"{B}/products/batch-requests/{bid}")
print("batch durum:", res.get("status"), "adet:", res.get("itemCount"), "hatali:", res.get("failedItemCount"))
for it in res.get("items", []):
    print(it["requestItem"]["product"]["barcode"] if "requestItem" in it and "product" in it["requestItem"] else it.get("barcode"), "|", it.get("status"), "|", "; ".join(it.get("failureReasons", [])))
