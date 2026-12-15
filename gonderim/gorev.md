GÖREV:
1. curl -s -X POST -H "User-Agent: 597878 - SelfIntegration" -H "Content-Type: application/json" --data-binary @gonderim/bekleyen.json "https://apigw.trendyol.com/integration/product/sellers/597878/v2/products" ; dönen batchRequestId'yi al.
2. 60 saniye bekle. Sonra GET https://apigw.trendyol.com/integration/product/sellers/597878/products/batch-requests/{batchId} (aynı User-Agent ile). Her ürün için barkod|status|failureReasons metnini yaz.
Çıktı: düz metin satırlar, kod bloğu/tablo/liste işareti yok, URL yazma. Dosyaları değiştirme.
