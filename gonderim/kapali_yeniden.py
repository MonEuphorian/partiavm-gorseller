import json, subprocess, urllib.parse, time, re
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def curl(args):
    return subprocess.check_output(["curl", "-s", "-m", "90"] + args).decode()
def get(u):
    return json.loads(curl(["-H", UA, u]))
# 1985020405174 aktif (satista) oldugu icin kapali olan 1985020405175 girilir
BARS = ["1985020405178","1985020405243","1985020405175","1985020405179","1985020405176","1985020405171","1985020400492"]
WEB = {"FrozenMdl15": 7004, "FrozenMdl1": 7004, "TYFEBSD01": 7000}
d = get(f"{B}/products/approved?barcodes={','.join(BARS)}&size=100")
base = {}
for c in d["content"]:
    for v in c["variants"]:
        if v["barcode"] in BARS:
            base[v["barcode"]] = (c, v)
print("okunan:", len(base), "/", len(BARS))
price_of = {}
for m in {c["productMainId"] for c, v in base.values()}:
    r = get(f"{B}/products/approved?productMainId={urllib.parse.quote(m)}&size=100")
    ps = [(v.get("price") or {}).get("salePrice") for c in r["content"] for v in c["variants"] if v.get("onSale")]
    ps = [p for p in ps if p]
    price_of[m] = max(ps) if ps and max(ps) > 500 else 549
print("fiyatlar:", price_of)
def newcode(b):
    return b[:-2] + "A" + b[-1]
def renk_n(v, c):
    for al in (v.get("attributes"), c.get("attributes")):
        for a in al or []:
            if a.get("attributeId") == 47:
                return int(re.search(r"\d+", a.get("attributeValue") or a.get("customAttributeValue")).group())
def mk(b, cand):
    c, v = base[b]
    m = c["productMainId"]
    attrs = []
    for a in c.get("attributes", []):
        if a.get("attributeId") in (47, 348):
            continue
        if a.get("attributeValueId") is not None:
            attrs.append({"attributeId": a["attributeId"], "attributeValueId": a["attributeValueId"]})
        else:
            attrs.append({"attributeId": a["attributeId"], "customAttributeValue": a.get("attributeValue") or a.get("customAttributeValue")})
    attrs.append({"attributeId": 348, "attributeValueId": WEB[m]})
    attrs.append({"attributeId": 47, "customAttributeValue": cand})
    nb = newcode(b)
    p = price_of[m]
    return {"barcode": nb, "title": c["title"], "productMainId": m, "stockCode": nb, "brandId": (c.get("brand") or {}).get("id", 991414),
            "categoryId": (c.get("category") or {}).get("id", 2926), "quantity": 0, "description": c["description"], "currencyType": "TRY",
            "listPrice": p, "salePrice": p, "vatRate": v.get("vatRate", 20), "shipmentAddressId": 5746122, "returningAddressId": 5746123,
            "images": [{"url": i["url"]} for i in c["images"]], "attributes": attrs}
def cands(n, b):
    col = "Gümüş" if base[b][0]["productMainId"] == "TYFEBSD01" else "Mavi"
    return [f"{n} Yaş", f"{n}Yaş", f"{n}YAŞ", f"{n} Yaş {col}"]
todo = {b: 0 for b in base}
final = {}
for rnd in range(4):
    if not todo:
        break
    items = []
    for b, k in todo.items():
        n = renk_n(base[b][1], base[b][0])
        items.append(mk(b, cands(n, b)[k]))
    json.dump({"items": items}, open("/tmp/kapali_items.json", "w"), ensure_ascii=False)
    r = curl(["-X", "POST", "-H", UA, "-H", "Content-Type: application/json", "--data-binary", "@/tmp/kapali_items.json", f"{B}/v2/products"])
    print("tur", rnd + 1, "gonderim:", r[:200])
    bid = json.loads(r)["batchRequestId"]
    time.sleep(50)
    res = get(f"{B}/products/batch-requests/{bid}")
    nxt = {}
    for b, k in todo.items():
        nb = newcode(b)
        hit = [it for it in res.get("items", []) if nb in json.dumps(it, ensure_ascii=False)]
        st = hit[0].get("status") if hit else "?"
        fr = "; ".join(hit[0].get("failureReasons", [])) if hit else ""
        renk = cands(renk_n(base[b][1], base[b][0]), b)[k]
        print(" ", nb, "| Renk:", renk, "|", st, "|", fr[:200])
        if st == "SUCCESS":
            final[nb] = renk
        elif ("zaten" in fr or "aynı" in fr) and k < 3:
            nxt[b] = k + 1
        else:
            final[nb] = "BASARISIZ: " + fr[:150]
    todo = nxt
print("SONUC:", json.dumps(final, ensure_ascii=False))
