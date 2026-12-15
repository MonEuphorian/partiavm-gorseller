GÖREV:
1. curl -s -X POST -H "User-Agent: 597878 - SelfIntegration" -H "Content-Type: application/json" --data-binary @gonderim/bekleyen.json "https://apigw.trendyol.com/integration/product/sellers/597878/v2/products" ; dönen batchRequestId'yi not et (A).
2. curl -s -X POST -H "User-Agent: 597878 - SelfIntegration" -H "Content-Type: application/json" --data-binary @gonderim/fiyatstok.json "https://apigw.trendyol.com/integration/inventory/sellers/597878/products/price-and-inventory" ; dönen batchRequestId'yi not et (B).
3. 60 saniye bekle. Sonra GET https://apigw.trendyol.com/integration/product/sellers/597878/products/batch-requests/{A} ve {B} (aynı User-Agent ile). Her ürün için barkod|status|failureReasons metnini yaz.
4. Sonra GET https://apigw.trendyol.com/integration/product/sellers/597878/products?productMainId=TYMKAM1&size=200 oku ve her ürün için barcode|quantity|salePrice|approved|onSale|blacklisted|rejectReasonDetails yaz.
Çıktı: düz metin satırlar, kod bloğu/tablo/liste işareti yok, URL yazma. Dosyaları değiştirme.
