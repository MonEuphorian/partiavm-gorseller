import json, subprocess, time
UA = "User-Agent: 597878 - SelfIntegration"
B = "https://apigw.trendyol.com/integration/product/sellers/597878"
def curl(a): return subprocess.check_output(["curl","-s","-m","90"]+a).decode()
r = curl(["-X","POST","-H",UA,"-H","Content-Type: application/json","--data-binary","@gonderim/bekleyen.json",f"{B}/v2/products"])
print("yanit:", r[:300])
bid = json.loads(r).get("batchRequestId")
time.sleep(60)
j = json.loads(curl(["-H",UA,f"{B}/products/batch-requests/{bid}"]))
print("batch:", j.get("status"), j.get("itemCount"), j.get("failedItemCount"))
for it in j.get("items",[]):
    print(it.get("requestItem",{}).get("product",{}).get("barcode") or it.get("barcode"), "|", it.get("status"), "|", "; ".join(it.get("failureReasons",[])))
