# Yalnizca GET. PRT-KRMSET ve karsilastirma icin PRT-KUZU durumunu okur.
import json, subprocess
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def get(p):
    o = subprocess.check_output(["curl", "-s", "-m", "60", "-w", "\n%{http_code}", "-H", UA, f"{B}/{p}"]).decode()
    body, code = o.rsplit("\n", 1)
    try: return code, json.loads(body)
    except ValueError: return code, {"ham": body[:300]}
for bc in [f"PRT-KRMSET-R{n}" for n in range(1, 10)] + ["PRT-KUZU-R1"]:
    c, d = get(f"products/unapproved?barcode={bc}")
    print("ONAYSIZ", bc, c, "adet:", len(d.get("content") or []))
    for p in d.get("content") or []:
        s = {k: v for k, v in p.items() if k not in ("description", "images", "title", "attributes")}
        print("   ", json.dumps(s, ensure_ascii=False)[:700])
        print("    ozellik:", [(a.get("attributeId"), str(a.get("attributeValue") or a.get("customAttributeValue"))[:60]) for a in p.get("attributes") or []])
    if "content" not in d: print("   ", json.dumps(d, ensure_ascii=False)[:300])
    c, d = get(f"products/approved?barcodes={bc}&size=10")
    print("ONAYLI", bc, c, "adet:", len(d.get("content") or []))
