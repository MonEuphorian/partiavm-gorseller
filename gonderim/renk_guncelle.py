import json, subprocess, time
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def curl(args):
    return subprocess.check_output(["curl", "-s", "-m", "60"] + args).decode()
BC = "19850204052A3"
NEW = "3 Yaş Mavi"
d = json.loads(curl(["-H", UA, f"{B}/products/unapproved?barcode={BC}"]))
p = d["content"][0]
print("durum:", p.get("status"), "| neden:", json.dumps(p.get("rejectReasonDetails") or p.get("rejectReasons"), ensure_ascii=False)[:300])
attrs = []
for a in p.get("attributes", []):
    aid = a.get("attributeId")
    if aid == 47:
        attrs.append({"attributeId": 47, "customAttributeValue": NEW})
    elif a.get("attributeValueId") is not None:
        attrs.append({"attributeId": aid, "attributeValueId": a["attributeValueId"]})
    else:
        attrs.append({"attributeId": aid, "customAttributeValue": a.get("attributeValue") or a.get("customAttributeValue")})
item = {"barcode": BC, "title": p["title"], "description": p["description"], "productMainId": p["productMainId"],
    "brandId": p.get("brandId", 991414), "categoryId": p.get("pimCategoryId") or p.get("categoryId") or 2926,
    "stockCode": p.get("stockCode", BC), "vatRate": p.get("vatRate", 20), "dimensionalWeight": p.get("dimensionalWeight") or 1,
    "shipmentAddressId": 5746122, "returningAddressId": 5746123,
    "images": [{"url": i["url"]} for i in p.get("images", [])], "attributes": attrs}
json.dump({"items": [item]}, open("/tmp/renk_upd.json", "w"), ensure_ascii=False)
r = curl(["-X", "POST", "-H", UA, "-H", "Content-Type: application/json", "--data-binary", "@/tmp/renk_upd.json", f"{B}/products/unapproved-bulk-update"])
print("yanit:", r[:400])
bid = json.loads(r).get("batchRequestId")
time.sleep(30)
j = json.loads(curl(["-H", UA, f"{B}/products/batch-requests/{bid}"]))
for it in j.get("items", []):
    print(it.get("status"), "|", "; ".join(it.get("failureReasons", [])))
d = json.loads(curl(["-H", UA, f"{B}/products/unapproved?barcode={BC}"]))
c = d["content"][0]
print("kontrol:", c.get("status"), [a.get("attributeValue") or a.get("customAttributeValue") for a in c["attributes"] if a.get("attributeId") == 47])
