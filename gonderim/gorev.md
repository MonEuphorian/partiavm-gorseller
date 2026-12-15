GÖREV (sadece okuma, hiçbir şey değiştirme):
1. curl -s -H "User-Agent: 597878 - SelfIntegration" "https://apigw.trendyol.com/integration/product/sellers/597878/products?barcode=1985020400566" > /tmp/a.json ve içinden productMainId değerini bul.
2. curl -s -H "User-Agent: 597878 - SelfIntegration" "https://apigw.trendyol.com/integration/product/sellers/597878/products?productMainId=<bulduğun değer>&size=200" > /tmp/b.json
3. python3 ile /tmp/b.json içindeki content listesindeki her ürün için tek satır düz metin yaz: barcode|quantity|salePrice|approved|onSale|archived|blacklisted|locked|Renk(attributeId 47 değeri veya attributeValue)|Web Color(attributeId 348 attributeValueId)|görsel sayısı.
4. Sonra barcode 1985020400566 ürününün başlığını, productMainId, brandId, categoryId, tüm attributes listesini (attributeId:attributeValueId veya customAttributeValue, tam metin), görsel adreslerini (URL'deki "https://" yerine "HTTPS_" yaz) ve açıklamasını (< yerine [ ve > yerine ] yaz) ayrı satırlar halinde yaz.
Çıktı: düz metin satırlar. Kod bloğu, tablo, liste işareti kullanma.
