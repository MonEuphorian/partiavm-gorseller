import json, subprocess, urllib.parse
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def curl(u):
    return subprocess.check_output(["curl", "-s", "-m", "60", "-H", UA, u]).decode()
def attrs_s(al):
    return ",".join(f'{a.get("attributeId")}:{a.get("attributeValueId") or a.get("attributeValue") or a.get("customAttributeValue")}' for a in al or [])
def renk(v, c):
    for al in (v.get("attributes"), c.get("attributes")):
        for a in al or []:
            if a.get("attributeId") == 47:
                return a.get("attributeValue") or a.get("customAttributeValue")
BARS = ["1985020405178","1985020405243","1985020405174","1985020405179","1985020405176","1985020405171","1985020400492"]
d = json.loads(curl(f"{B}/products/approved?barcodes={','.join(BARS)}&size=100"))
if "content" not in d:
    print("HATA:", json.dumps(d, ensure_ascii=False)[:500]); raise SystemExit
json.dump(d, open("/tmp/kapali_istenen.json", "w"), ensure_ascii=False)
models = {}
for c in d["content"]:
    for v in c["variants"]:
        if v["barcode"] in BARS:
            models.setdefault(c["productMainId"], []).append(v["barcode"])
            print("URUN", v["barcode"], "| model:", c["productMainId"], "| baslik:", c.get("title"), "| Renk:", renk(v, c), "| qty:", (v.get("stock") or {}).get("quantity"), "| fiyat:", (v.get("price") or {}).get("salePrice"), "| onSale:", v.get("onSale"), "| archived:", v.get("archived"), "| blacklisted:", v.get("blacklisted"), "| locked:", v.get("locked"), "| gorsel:", len(c.get("images", [])), "| icerik ozellik:", attrs_s(c.get("attributes")), "| varyant ozellik:", attrs_s(v.get("attributes")))
print("bulunan:", sum(len(x) for x in models.values()), "/", len(BARS))
for m, bs in models.items():
    r = json.loads(curl(f"{B}/products/approved?productMainId={urllib.parse.quote(m)}&size=100"))
    print("MODEL", m, "| istenen:", ",".join(bs))
    for c in r.get("content", []):
        for v in c["variants"]:
            print("  kardes", v["barcode"], "|", renk(v, c), "|", (v.get("price") or {}).get("salePrice"), "| onSale:", v.get("onSale"), "| archived:", v.get("archived"), "| blacklisted:", v.get("blacklisted"), "| qty:", (v.get("stock") or {}).get("quantity"), "| web color:", [a.get("attributeValueId") for a in v.get("attributes", []) if a.get("attributeId") == 348])
