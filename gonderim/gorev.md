GÖREV (sadece okuma, hiçbir şey değiştirme):
1. curl -s -H "User-Agent: 597878 - SelfIntegration" "https://apigw.trendyol.com/integration/product/sellers/597878/products?productMainId=TYMKAM1&size=200" > /tmp/b.json
2. python3 ile content listesindeki her ürün için şunları ayrı satırlarda düz metin yaz: önce barcode, sonra ürünün TÜM anahtarlarını (description, images, attributes hariç) anahtar=değer biçiminde tek satırda (özellikle blacklisted, onSale, locked, archived, rejectReasonDetails, productContentId, stockCode, listPrice, salePrice, quantity, pimCategoryId, brand, categoryName, dimensionalWeight, vatRate gibi alanlar), sonra görsel adresleri (URL'deki "https://" yerine "HTTPS_" yaz), sonra attributes listesi (attributeId:attributeValueId/attributeValue).
3. Barkodlar: 1985020400562, 1985020400563, 1985020400564, 1985020400565, 1985020400566, 1985020400567, 1985020400568, 1985020400569 hepsi için yap.
Çıktı: düz metin satırlar. Kod bloğu, tablo, liste işareti kullanma.
