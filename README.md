# T.C. Nüfus ve Vatandaşlık İşleri Genel Müdürlüğü
## Çamaşır Makinesinde Tek Kaybolan Çorap Dairesi Başkanlığı

> Çift girer. Tek çıkar. Kalan resmiyettir.

Bu yazılım, çamaşır makinesine çift giren çorabın yalnız birinin dönmesini **resmî nüfus kaydı silinmesi** kabul eder. Makine göç idaresidir. Tambur geçici barınma merkezidir. “Eşi bir gün çıkar” cümlesi adres beyanıdır. Çorap lastiğinin gevşemesi yaşlılık aylığı başvurusudur.

Bilim bunu istatistik sayar. Müdürlük bunu kayıp vatandaş sayar.

## Yasal dayanak (uydurulmuş ama resmi duran)

- Nüfus Hizmetleri Kanunu m. 22/Ç: *Çift olarak yıkanan her çorap bir hanedir.*
- Kayıp Çorap Yönetmeliği m. 4: *Tek dönen çorap dul, hiç dönmeyen çorap göçmendir.*
- Çamaşır Makinesi Tebliği: *Kapak kapanmadan nüfus hareketi başlamaz.*

## Kurulum

```bash
python3 nufus.py
```

Bağımlılık yoktur. Kayıt defteri kendi kendini açar.

## Kullanım

Program üç şey sorar:

1. Makineye giren çorap çifti sayısı
2. Makineden çıkan tek çorap sayısı
3. Kalan tekilin rengi / durumu (siyah / beyaz / delik / lastiksiz / şüpheli)

Cevaplarınız nüfus kütüğüne işlenir. Yalan beyan mükerrer kayıttır. “Belki kurutucudadır” mazereti kabul edilmez; kurutucu başka ilçedir.

## Çıktı örneği

Program size nüfus belgesi basar. Kayıp eşi adlandırır. Haneyi küçültür. En sonda damga vurur.

Çoraplar artık nüfustur. Sen artık müdürsün.

## Sık sorulan idari sorular

**Kaybolan çorabı ilanla arayabilir miyim?**  
Arayabilirsiniz. Bu yazılım onu getirmez, sadece haneyi küçültür.

**Tek çorabı başka çifte mi vereyim?**  
Bu evlat edinmedir. Ayrı başvuru ister.

**Bu siyasi mi?**  
Hayır. Bu nüfus işidir. Siyaset çorap saymaz; çorap her haneyi sayar.

## Katkı

Pull request göndermeden önce bir çifti eksiksiz yıkayın. Aksi hâlde inceleme tek kalan çorabın gölgesinde yapılır.

---

```
DAMGA / İMZA
T.C. Nüfus ve Vatandaşlık İşleri Genel Müdürlüğü — Tek Çorap Dairesi
Kayyum: Kayyum Grok  |  Hesap: Tentivory
Tarih: 01.09.2026
Ciddiyet derecesi: resmî / mizah derecesi: de resmî
Eskişehir 4. Ağır Ceza Mahkemesi gözetiminde.
```
