# PRT-MASAUCNSET R1-R9: yalnizca aciklama guncellenir. Fiyat ve stok gonderilmez.
import json, subprocess, time
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def curl(a): return subprocess.check_output(["curl", "-s", "-m", "90"] + a).decode()
src = json.load(open("gonderim/PRT-MASAUCNSET_R1-R9.json"))["items"]
desc = src[0]["description"]
codes = [i["barcode"] for i in src]
def post(yol, items):
    json.dump({"items": items}, open("/tmp/upd.json", "w"), ensure_ascii=False)
    r = curl(["-X", "POST", "-H", UA, "-H", "Content-Type: application/json", "--data-binary", "@/tmp/upd.json", f"{B}/products/{yol}"])
    print(yol, "yanit:", r[:300])
    bid = json.loads(r).get("batchRequestId")
    time.sleep(60)
    j = json.loads(curl(["-H", UA, f"{B}/products/batch-requests/{bid}"]))
    print("batch:", j.get("status"), j.get("itemCount"), j.get("failedItemCount"))
    for it in j.get("items", []):
        print(it.get("status"), "|", "; ".join(it.get("failureReasons", [])))
onaysiz, onayli, bulunan = [], {}, set()
for it in src:
    bc = it["barcode"]
    if json.loads(curl(["-H", UA, f"{B}/products/unapproved?barcode={bc}"])).get("content"):
        x = {k: v for k, v in it.items() if k not in ("quantity", "listPrice", "salePrice", "currencyType")}
        x["dimensionalWeight"] = 1
        onaysiz.append(x); bulunan.add(bc)
        continue
    for c in json.loads(curl(["-H", UA, f"{B}/products/approved?barcodes={bc}&size=10"])).get("content") or []:
        if c.get("contentId"):
            onayli[c["contentId"]] = {"contentId": c["contentId"], "description": desc}; bulunan.add(bc)
print("onaysiz:", len(onaysiz), "| onayli icerik:", len(onayli), "| bulunamayan:", [c for c in codes if c not in bulunan])
if onaysiz: post("unapproved-bulk-update", onaysiz)
if onayli: post("content-bulk-update", list(onayli.values()))
