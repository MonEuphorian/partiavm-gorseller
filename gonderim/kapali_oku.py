import json, subprocess, urllib.parse
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def curl(u):
    return subprocess.check_output(["curl", "-s", "-m", "60", "-H", UA, u]).decode()
def find(param, val):
    q = urllib.parse.quote(str(val))
    for ep in ["products", "products/unapproved", "products/archived", "products/approved"]:
        try:
            d = json.loads(curl(f"{B}/{ep}?{param}={q}&size=200"))
        except Exception:
            continue
        if d.get("content"):
            return ep, d["content"]
    return None, []
def renk(p):
    for a in p.get("attributes", []):
        if a.get("attributeId") == 47:
            return a.get("attributeValue") or a.get("customAttributeValue")
BARS = ["1985020405178","1985020405243","1985020405174","1985020405179","1985020405176","1985020405171","1985020400492"]
models = {}
for b in BARS:
    ep, c = find("barcode", b)
    if not c:
        print(b, "BULUNAMADI", curl(f"{B}/products?barcode={b}")[:200].replace("https://","HTTPS_"))
        continue
    p = c[0]
    models.setdefault(p["productMainId"], []).append(b)
    print("URUN", b, "|", ep, "|", p.get("title"), "| model:", p["productMainId"], "| Renk:", renk(p), "| qty:", p.get("quantity"), "| fiyat:", p.get("salePrice"), "| onSale:", p.get("onSale"), "| archived:", p.get("archived"), "| blacklisted:", p.get("blacklisted"), "| status:", p.get("status"), "| neden:", json.dumps(p.get("rejectReasonDetails"), ensure_ascii=False)[:150], "| gorsel:", len(p.get("images", [])), "| ozellik:", ",".join(str(a.get("attributeId")) for a in p.get("attributes", [])))
for m, bs in models.items():
    ep, c = find("productMainId", m)
    print("MODEL", m, "| istenen:", ",".join(bs), "| kardesler:", len(c), "| endpoint:", ep)
    for p in c:
        print("  kardes", p["barcode"], "|", renk(p), "|", p.get("salePrice"), "| onSale:", p.get("onSale"), "| archived:", p.get("archived"), "| blacklisted:", p.get("blacklisted"), "| qty:", p.get("quantity"), "| status:", p.get("status"))
