# -*- coding: utf-8 -*-
"""
Spotçu İstanbul — statik site üretici.
Çalıştır:  python3 build.py
Üretir: 8 bölge sayfası, sitemap.xml, _redirects, _headers
index.html ayrıca elle (patch) güncellenir.
"""
import json, os, urllib.parse, datetime

OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()
BASE = "https://spotcuistanbul.com"
TEL = "+905386467971"
TEL_DISPLAY = "+90 538 646 79 71"
WA = "905386467971"
FB = ("https://www.facebook.com/people/%D8%A7%D9%86%D9%88%D8%A7%D8%B1-%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D9%86%D8%A9-medine-mobilya/100035988672502/")

# ---- Nakliyat fiyat çıpası + Google yorum sayısı (Khaled onayı: 15 Kas 2026) -------------
# Kaynak: Esenyurt/Beylikdüzü gerçek teklif ortalamaları (1+1 ~20.7-26.0k, 2+1 ~26.0-28.1k)
# ile yayınlanan tarifeler (1+1 11.2-16k, 2+1 17-24.5k) arasında konumlandırıldı.
# Fiyat değişirse: PRICE_1_1 / PRICE_2_1 + MOVING[*]["meta_desc"] birlikte güncellenir.
PRICE_1_1 = "14.900"
PRICE_2_1 = "21.900"
GBP_RATING = "4,7"
GBP_COUNT = "30"
# CID link: 0x952cb33362cb2d2b -> 10749163443908717867 (doğrulandı: MEDINE MOBILYA 2, Mehterçeşme)
GBP_URL = "https://www.google.com/maps?cid=10749163443908717867&amp;hl=tr"

TOKEN = ["koltuk takımı, yatak odası, beyaz eşya vb."]

def wa_link(area_name):
    # TEK SATIR + FILTRE (25 Kas 2026). Iki ders:
    # 1) 6 soruluk anket WhatsApp'i acan kisiyi kaciriyordu (26 tiklama -> 0 mesaj).
    # 2) Filtre ("3 parca ve uzeri") mesajdan tamamen cikarilirsa tek parca
    #    saticilari geri gelir; o filtre bedava bir elek, onu koruyoruz.
    # "web sitenizden yaziyorum" ifadesi bilerek sabit: Khaled WhatsApp'ta bu
    # ifadeyi aratip reklamdan gelen sohbetleri tam olarak sayabiliyor.
    txt = ("Merhaba, web sitenizden yazıyorum (%s). 3 parça ve üzeri, iyi durumda ikinci el eşya "
           "satmak istiyorum. Fotoğraf gönderebilirim.") % area_name
    return "https://wa.me/%s?text=%s" % (WA, urllib.parse.quote(txt))

# ---------------------------------------------------------------- BÖLGE VERİSİ
AREAS = [
dict(
 slug="beylikduzu", name="Beylikdüzü", loc="Beylikdüzü bölgesinde",
 meta_title="Beylikdüzü İkinci El Eşya Alanlar | Spotçu İstanbul — Medine Mobilya",
 meta_desc="Beylikdüzü'nde ikinci el koltuk takımı, yatak odası, beyaz eşya ve komple ev eşyanızı adresinizden nakit alıyoruz. Adnan Kahveci, Gürpınar, Kavaklı ve tüm mahallelerde aynı gün alım.",
 keywords="Beylikdüzü ikinci el eşya alanlar, Beylikdüzü spotçu, Beylikdüzü mobilya alım satım, Beylikdüzü beyaz eşya alan yerler, Gürpınar ikinci el eşya, Adnan Kahveci spotçu",
 intro="Beylikdüzü, İstanbul'un batısında Marmara Denizi kıyısında yer alan ve planlı yapılaşmasıyla öne çıkan bir ilçedir. Geniş bulvarları, ağaçlandırılmış caddeleri ve site içi geniş daireleriyle bilinen Beylikdüzü'nde taşınma, ev yenileme ve miras kaynaklı eşya satışları çok sık yaşanır. Medine Mobilya olarak Beylikdüzü'nün tamamında kendi nakliye aracımızla adresinize geliyor, komple veya kompleye yakın ev eşyalarınızı yerinde değerlendirip nakit ödüyoruz.",
 items=["İkinci el koltuk takımı, L koltuk ve chester koltuklar",
        "Yatak odası takımı, gardırop ve bazalar",
        "Buzdolabı, çamaşır ve bulaşık makinesi",
        "Yemek odası ve yemek masası takımları",
        "Televizyon, TV ünitesi ve elektronik eşya",
        "Büro ve ofis mobilyaları",
        "Site içi dairelerin komple ev eşyası"],
 about=[
  "Beylikdüzü, 39 km² yüzölçümü ve 365 binden fazla nüfusuyla İstanbul'un en düzenli kentleşen ilçelerinden biridir. İlçede gecekondu yapılaşması yok denecek kadar azdır; cadde ve sokaklar simetrik aralıklarla ağaçlandırılmıştır. Kişi başına düşen yeşil alan 10 m²'yi aşar ve bu oran bir Avrupa kenti standardındadır.",
  "Cumhuriyet ile Adnan Kahveci mahalleleri arasından sahile kadar uzanan Beylikdüzü Yaşam Vadisi, İstanbul'un ilk yaşam vadisi olma özelliğini taşır. İlçenin Gürpınar sahilinde İstanbul Su Ürünleri Hali bulunur. Kavaklı mahallesi ilçenin çekirdeğini oluşturur; ilçe 2008 yılında Büyükçekmece'den ayrılarak ilçe statüsü kazanmıştır.",
  "Beylikdüzü'nde konutların büyük bölümü site içinde ve geniş metrekareli olduğu için ev eşyaları da hacimlidir: büyük L koltuklar, yemek odası takımları, geniş gardıroplar ve ankastre beyaz eşyalar. Bu tür eşyaların tek tek satılması hem zordur hem de düşük bedel getirir; komple satışta ise tek seferde daha yüksek toplam bedel alırsınız.",
 ],
 why="Beylikdüzü'nün Gürpınar, Kavaklı, Adnan Kahveci ve Yakuplu bölgelerine kendi aracımızla aynı gün gelebiliyoruz. Ücretsiz ekspertiz sonrası anlaştığımız tutarı eşyalar yüklenmeden önce kapıda nakit veya aynı gün havale ile ödüyoruz. Beylikdüzü'nde sık yaşanan site içi taşınmalarda asansör ve taşıma planlamasını biz yapıyoruz.",
 mahalleler=["Adnan Kahveci","Barış","Beylikdüzü OSB","Büyükşehir","Cumhuriyet","Dereağzı","Gürpınar","Kavaklı","Marmara","Sahil","Yakuplu"],
 extra=["Site içi geniş dairelerin komple mobilya takımları","Ankastre ve gömme dolaplı mutfak eşyaları"],
 yakin=["esenyurt","buyukcekmece","avcilar"],
 faq=[("Beylikdüzü'nde aynı gün eşya alımı yapıyor musunuz?",
       "Evet. Beylikdüzü merkez, Gürpınar, Kavaklı ve Yakuplu dahil ilçenin tamamına aynı gün gelebiliyoruz. Sabah gönderilen fotoğraflara genellikle aynı gün içinde alım yapılır."),
      ("Beylikdüzü'nde sadece tek parça eşya alıyor musunuz?",
       "Hayır, tek parça eşya almıyoruz. Beylikdüzü'nde site içi geniş dairelerde koltuk takımı, yatak odası, yemek odası ve beyaz eşyanın birlikte satıldığı komple ev eşyası alımları yapıyoruz."),
      ("Beylikdüzü Yaşam Vadisi çevresindeki dairelerden alım yapıyor musunuz?",
       "Evet. Cumhuriyet, Adnan Kahveci ve Barış mahalleleri dahil Yaşam Vadisi çevresindeki tüm sitelerden komple ev eşyası alımı yapıyoruz.")],
),
dict(
 slug="avcilar", name="Avcılar", loc="Avcılar bölgesinde",
 meta_title="Avcılar İkinci El Eşya Alanlar | Spotçu İstanbul — Medine Mobilya",
 meta_desc="Avcılar'da ikinci el mobilya, koltuk takımı, beyaz eşya ve komple ev eşyanızı adresinizden nakit alıyoruz. Ambarlı, Cihangir, Firuzköy ve tüm mahallelerde aynı gün alım.",
 keywords="Avcılar ikinci el eşya alanlar, Avcılar spotçu, Ambarlı ikinci el eşya, Avcılar mobilya alım satım, Firuzköy spotçu, Avcılar beyaz eşya alan yerler",
 intro="Avcılar, D-100 ve TEM otoyolunun geçtiği, metrobüsün en yoğun kullanıldığı ilçelerden biri olması nedeniyle İstanbul içinde sürekli hareket halinde olan bir ilçedir. Öğrenci nüfusu ve kiracı hareketliliği yüksek olduğu için Avcılar'da taşınma kaynaklı eşya satışı çok sık yaşanır. Medine Mobilya olarak Avcılar'ın tüm mahallelerine geliyor, komple ev eşyanızı yerinde değerlendirip nakit ödüyoruz.",
 items=["Koltuk takımı, köşe koltuk ve oturma grubu",
        "Yatak odası takımı ve gardırop",
        "Buzdolabı, çamaşır makinesi, bulaşık makinesi",
        "Yemek masası ve sandalye takımı",
        "Televizyon ve elektrikli ev aletleri",
        "Öğrenci evi mobilyaları (komple set hâlinde)"],
 about=[
  "Avcılar, 1992 yılında Küçükçekmece'den ayrılarak ilçe olmuştur. Doğusunda Küçükçekmece Gölü, kuzeyinde Başakşehir, batısında Esenyurt ve Beylikdüzü, güneyinde ise Marmara Denizi bulunur. Yüzölçümü 50 km², nüfusu 430 binin üzerindedir.",
  "İlçenin ekonomisi sanayi ve ticarete dayanır; madeni eşya, dokuma ve giyim alanında 250'den fazla sanayi tesisi faaliyet gösterir. Ancak Avcılar'ın en belirgin özelliği ulaşımıdır: D-100 ve TEM otoyolları ilçe sınırlarından geçer, Avcılar Merkez–Üniversite Kampüsü metrobüs istasyonu hem Beylikdüzü'ne hem de Söğütlüçeşme yönüne bağlantı sağlar.",
  "İstanbul Üniversitesi-Cerrahpaşa'nın Avcılar yerleşkesi ilçeye yoğun bir öğrenci nüfusu getirir. Bu nedenle Avcılar'da eşyalı kiralık daireler ve öğrenci evleri yaygındır: dönem başında ve sonunda eşya el değiştirir, taşınmalar sıklaşır. Ambarlı ve Firuzköy çevresindeki geniş dairelerde ise komple ev eşyası satışı öne çıkar.",
 ],
 why="Avcılar'da Ambarlı, Cihangir, Denizköşkler, Gümüşpala ve Merkez dahil tüm mahallelere kendi aracımızla geliyoruz. Öğrenci evi mobilyalarında takım hâlinde alım yaptığımız için asansörsüz binalarda ve dar sokaklarda taşımayı kendi ekibimiz üstlenir.",
 mahalleler=["Avcılar Merkez","Ambarlı","Cihangir","Gümüşpala","Denizköşkler","Üniversite","Mustafa Kemal Paşa","Firuzköy","Tahtakale","Yeşilkent"],
 extra=["Öğrenci evi mobilya setleri","D-100 ve metrobüs çevresindeki dairelerin komple eşyası"],
 yakin=["kucukcekmece","beylikduzu","esenyurt"],
 faq=[("Avcılar'da hangi mahallelere geliyorsunuz?",
       "Avcılar'ın tamamına geliyoruz: Ambarlı, Cihangir, Gümüşpala, Denizköşkler, Üniversite, Mustafa Kemal Paşa, Firuzköy, Tahtakale, Yeşilkent ve Avcılar Merkez."),
      ("Öğrenci evinden mobilya alıyor musunuz?",
       "Evet, ancak tek parça değil. Öğrenci evlerinde genellikle koltuk takımı, yatak, çalışma masası ve beyaz eşyanın birlikte satıldığı setler bizim için uygundur."),
      ("Avcılar'da ne kadar sürede geliyorsunuz?",
       "Avcılar merkeze yakınlığımız nedeniyle genellikle aynı gün içinde gelebiliyoruz; fotoğrafları WhatsApp'tan ilettiğinizde saat aralığını birlikte netleştiriyoruz.")],
),
dict(
 slug="basaksehir", name="Başakşehir", loc="Başakşehir bölgesinde",
 meta_title="Başakşehir İkinci El Eşya Alanlar | Spotçu İstanbul — Medine Mobilya",
 meta_desc="Başakşehir'de ikinci el mobilya, koltuk takımı ve beyaz eşyanızı adresinizden nakit alıyoruz. Bahçeşehir, Kayabaşı, Güvercintepe ve tüm mahallelerde aynı gün alım. Arapça hizmet mevcuttur.",
 keywords="Başakşehir ikinci el eşya alanlar, Bahçeşehir ikinci el eşya, Başakşehir spotçu, Kayabaşı mobilya alım, Başakşehir beyaz eşya alan yerler",
 intro="Başakşehir, 2008 yılında kurulan genç bir ilçe olmasına rağmen İstanbul'un en hızlı büyüyen ve en kozmopolit ilçelerinden biridir. Bahçeşehir ve Kayabaşı çevresindeki yeni konut projeleri, ilçeye sürekli yeni taşınan aileler getirir. Medine Mobilya olarak Başakşehir'in tüm mahallelerinde komple ev eşyanızı adresinizden değerlendirip nakit ödüyoruz.",
 items=["Koltuk takımı ve oturma grubu",
        "Yatak odası takımı, gardırop ve baza",
        "Buzdolabı, çamaşır makinesi, bulaşık makinesi",
        "Yemek odası ve yemek masası takımı",
        "Televizyon ve elektronik eşya",
        "Yeni taşınan ailelerin değiştirdiği eski takımlar"],
 about=[
  "Başakşehir, 2008 yılında Küçükçekmece, Esenler ve Büyükçekmece ilçelerinden ayrılan bölgelerin birleştirilmesiyle kurulmuştur. Yüzölçümü 107 km², nüfusu 520 binin üzerindedir ve Türkiye'de en hızlı nüfus artışı gösteren ilçeler arasındadır.",
  "İlçe, yabancı uyruklu sakinlerin en yoğun yaşadığı bölgelerden biridir. Orta Doğu ve Afrika'dan gelen göç nedeniyle Başakşehir'de Arapça, Fransızca ve İngilizce konuşan nüfus oranı yüksektir; bölgede Arapça eğitim veren özel okullar da bulunur. Bu nedenle eşya satışında iletişim dilini netleştirmek önemlidir — bizim ekibimiz Arapça konuşan müşterilerle de rahatça çalışır.",
  "Başakşehir'de Bahçeşehir Gölet Parkı, Atatürk Olimpiyat Stadyumu, Başakşehir Fatih Terim Stadyumu ve Çam ve Sakura Şehir Hastanesi gibi büyük yatırımlar bulunur. İkitelli OSB ve çevresindeki iş merkezleri nedeniyle ofis mobilyası satışları da yaygındır. Kayabaşı ve Bahçeşehir'deki yüksek katlı yeni projelerde standart dairelerden daha çok 3+1 ve 4+1 geniş daireler tercih edildiği için eşyalar hacimli olur.",
 ],
 why="Başakşehir'de Bahçeşehir 1. ve 2. Kısım, Kayabaşı, Güvercintepe, Altınşehir ve Ziya Gökalp mahallelerine geliyoruz. Yeni taşınan ailelerin eski takımlarını tek seferde alıyor, böylece hem taşınma gününüzü hem bütçenizi kolaylaştırıyoruz. Ekibimizde Arapça iletişim kurabilen personel bulunur.",
 mahalleler=["Altınşehir","Bahçeşehir 1. Kısım","Bahçeşehir 2. Kısım","Başak","Başakşehir","Güvercintepe","İkitelli OSB","Kayabaşı","Şahintepe","Şamlar","Ziya Gökalp"],
 extra=["Yeni projelere taşınan ailelerin eski mobilya takımları","İkitelli OSB çevresindeki büro mobilyaları"],
 yakin=["esenyurt","kucukcekmece","avcilar"],
 faq=[("Başakşehir'de yabancı müşterilerle çalışıyor musunuz?",
       "Evet. Başakşehir'de Arapça konuşan geniş bir nüfus yaşıyor; ekibimizde Arapça iletişim kurabilen personel bulunur. Fotoğraf gönderip fiyat almak için dil bilmeniz gerekmez."),
      ("Bahçeşehir ve Kayabaşı'na geliyor musunuz?",
       "Evet. Bahçeşehir 1. ve 2. Kısım, Kayabaşı, Altınşehir, Güvercintepe ve Şahintepe dahil Başakşehir'in tamamına hizmet veriyoruz."),
      ("İkitelli OSB bölgesinden ofis mobilyası alıyor musunuz?",
       "Evet, ofis mobilyaları alıyoruz. Ancak tek bir masa veya tek sandalye değil; büronun komple boşaltılması ya da birlikte satılan mobilya grupları şeklinde alım yapıyoruz.")],
 arabic="نتحدث العربية — أرسلوا صور الأثاث على واتساب واحصلوا على عرض سعر فوري. نخدم جميع أحياء باشاك شهير.",
),
dict(
 slug="kucukcekmece", name="Küçükçekmece", loc="Küçükçekmece bölgesinde",
 meta_title="Küçükçekmece İkinci El Eşya Alanlar | Spotçu İstanbul — Medine Mobilya",
 meta_desc="Küçükçekmece'de ikinci el mobilya, koltuk takımı, beyaz eşya ve komple ev eşyanızı adresinizden nakit alıyoruz. Halkalı, Sefaköy, Atakent ve tüm mahallelerde aynı gün alım.",
 keywords="Küçükçekmece ikinci el eşya alanlar, Halkalı ikinci el eşya, Sefaköy spotçu, Küçükçekmece mobilya alım satım, Atakent beyaz eşya alan yerler",
 intro="Küçükçekmece, adını verdiği gölün çevresine kurulmuş, İstanbul'un en kalabalık ilçelerinden biridir. Halkalı ve Sefaköy gibi büyük semtleri barındıran ilçede apartman yoğunluğu yüksektir ve taşınma hareketliliği fazladır. Medine Mobilya olarak Küçükçekmece'nin tüm mahallelerinde komple ev eşyanızı adresinizden değerlendirip nakit ödüyoruz.",
 items=["Koltuk takımı ve oturma grubu",
        "Yatak odası takımı ve gardırop",
        "Buzdolabı, çamaşır ve bulaşık makinesi",
        "Yemek odası takımı",
        "Televizyon ve elektronik eşya",
        "Tadilat ve güçlendirme öncesi boşaltılan ev eşyaları"],
 about=[
  "Küçükçekmece, 1987 yılında Bakırköy'den ayrılarak ilçe olmuştur ve bugün 21 mahalleden oluşur. Yüzölçümü 44 km², nüfusu 780 binin üzerindedir. İlçe, İstanbul'un 39 ilçesi arasında yaşam kalitesi endeksinde üst sıralarda yer alır.",
  "İlçenin tarihi İstanbul'un tarihiyle iç içedir. Bugün Tepeüstü denilen yükseklikte antik Rhegion kenti bulunuyordu ve Roma'yı Bizans'a bağlayan Via Egnatia yolu buradan geçerdi. İlçede 17. yüzyıla ait Küçükçekmece Köprüsü, 4. yüzyıla ait Menekşe Deresi Köprüsü ve Osmanlı Kibrit Fabrikası gibi tarihi yapılar vardır.",
  "Küçükçekmece 1. derece deprem bölgesinde yer aldığı için ilçede bina güçlendirme ve tadilat çalışmaları sık yapılır. Bu çalışmalar sırasında evlerin kısmen veya tamamen boşaltılması gerekir; kullanılabilir durumdaki eşyaların bu süreçte satılması hem evi boşaltır hem de ek gelir sağlar. Halkalı ve Sefaköy çevresinde eski apartman daireleri yoğun olduğu için bu tür talepler bize sık gelir.",
 ],
 why="Küçükçekmece'de Halkalı, Sefaköy, Atakent, Cennet, Kanarya, İnönü ve Beşyol dahil tüm mahallelere geliyoruz. Tadilat veya deprem güçlendirmesi öncesi evin bir bölümünü boşaltmanız gerekiyorsa, alacağımız eşyaları belirleyip kalan düzeni bozmadan çalışıyoruz.",
 mahalleler=["Atakent","Atatürk","Beşyol","Cennet","Cumhuriyet","Fatih","Fevzi Çakmak","Gültepe","Halkalı Merkez","İnönü","İstasyon","Kanarya","Kartaltepe","Kemalpaşa","Mehmet Akif","Söğütlüçeşme","Sultanmurat","Tevfikbey","Yenimahalle","Yeşilova","Yarımburgaz"],
 extra=["Deprem güçlendirme ve tadilat öncesi boşaltılan evler","Halkalı ve Sefaköy'deki eski apartman dairelerinin komple eşyası"],
 yakin=["avcilar","basaksehir","florya","buyukcekmece"],
 faq=[("Küçükçekmece'de tadilat öncesi eşya alıyor musunuz?",
       "Evet. Deprem güçlendirmesi veya tadilat nedeniyle evi boşaltmanız gerektiğinde, kullanılabilir durumdaki mobilya ve beyaz eşyaları komple veya takım hâlinde alıyoruz."),
      ("Halkalı ve Sefaköy'e geliyor musunuz?",
       "Evet. Halkalı Merkez, Sefaköy çevresi, Atakent, Cennet, Kanarya ve Küçükçekmece'nin 21 mahallesinin tamamına hizmet veriyoruz."),
      ("Küçükçekmece için ne kadar sürede teklif veriyorsunuz?",
       "WhatsApp'a gönderdiğiniz net fotoğraflardan sonra genellikle aynı gün içinde fiyat aralığı iletiyoruz; uygun olursa aynı gün veya ertesi gün alım yapıyoruz.")],
),
dict(
 slug="esenyurt", name="Esenyurt", loc="Esenyurt bölgesinde",
 meta_title="Esenyurt İkinci El Eşya Alanlar | Spotçu İstanbul — Medine Mobilya",
 meta_desc="Esenyurt'ta ikinci el mobilya, koltuk takımı ve beyaz eşyanızı adresinizden nakit alıyoruz. Mağazamız Mehterçeşme'de. Tüm Esenyurt mahallelerinde aynı gün alım, Arapça hizmet mevcuttur.",
 keywords="Esenyurt ikinci el eşya alanlar, Esenyurt spotçu, Mehterçeşme spotçu, Esenyurt mobilya alan yerler, Esenyurt beyaz eşya alım satım",
 intro="Esenyurt, Türkiye'nin nüfus bakımından en kalabalık ilçesi ve nüfusu 1 milyonu aşan ilk ilçesidir. Yoğun apartman yapılaşması, yüksek kiracı oranı ve sürekli taşınma hareketi nedeniyle İstanbul'da ikinci el ev eşyası satışının en sık yaşandığı ilçedir. Mağazamız da Esenyurt Mehterçeşme'de bulunur; Medine Mobilya olarak Esenyurt'un her mahallesine aynı gün gelebiliyoruz.",
 items=["Koltuk takımı, L koltuk ve chester takımlar",
        "Yatak odası takımı, baza ve gardırop",
        "Buzdolabı, çamaşır makinesi, bulaşık makinesi",
        "Yemek masası ve sandalye takımı",
        "Televizyon ve elektronik eşya",
        "Kiralık dairelerin komple ev eşyası"],
 about=[
  "Esenyurt, 2008 yılında Kıraç beldesiyle birleştirilerek ilçe olmuştur; öncesinde Büyükçekmece'nin bir semtiydi. Yüzölçümü 43 km²dir. TÜİK 2025 verilerine göre nüfusu 1.003.905 kişiye ulaşarak Türkiye'de nüfusu 1 milyonu aşan ilk ilçe olmuştur.",
  "İlçe 1989'da belediye statüsü kazanmış, belediye teşkilatının kurulmasıyla bölgenin gelişimi hızlanmıştır. Esenyurt yerleşiminin çekirdeği Merkez Mahallesi'ndeki Köyiçi mevkiinde oluşmuş; 1920-1938 yılları arasında Romanya ve Bulgaristan'dan gelen göçmenlerle nüfus genişlemiştir. Bugün ilçede Roman Mahallesi olarak bilinen bölge ve göçmen mahallesi yerleşimin en eski alanlarıdır.",
  "Esenyurt'ta konutların büyük kısmı apartman dairesidir ve kiracı oranı yüksektir. Bu iki etken bir araya geldiğinde çok sık taşınma olur: kiracılar çıktığında ev eşyasını satar, yeni taşınanlar ise eksik parçaları tamamlar. Türkiye'nin en kalabalık ilçesinde bu döngü sürekli işlediği için Esenyurt, bizim en yoğun çalıştığımız bölgedir. Mağazamız Mehterçeşme, Cumhuriyet Caddesi No:28'de olduğu için ilçenin tamamına ulaşımımız çok hızlıdır.",
 ],
 why="Mağazamız Esenyurt Mehterçeşme'de bulunuyor; bu yüzden Esenyurt'un tamamına — Akçaburgaz, Akevler, Akşemseddin, Ardıçlı, Aşık Veysel, Bağlarçeşme, Balıkyolu dahil — en hızlı gelen ekip biziz. Fotoğraf gönderdikten sonra genellikle aynı gün ekspertiz yapıp nakit ödeme ile eşyayı alıyoruz. Arapça konuşan müşterilerimizle de Arapça ilerleyebiliyoruz.",
 mahalleler=["Akçaburgaz","Akevler","Akşemseddin","Ardıçlı","Aşık Veysel","Atatürk","Bağlarçeşme","Balıkyolu","Mehterçeşme"],
 extra=["Kiralık dairelerin komple ev eşyası","Kiracı çıkışlarında hızlı boşaltım"],
 yakin=["beylikduzu","avcilar","basaksehir","buyukcekmece"],
 faq=[("Esenyurt'ta mağazanız nerede?",
       "Mağazamız Mehterçeşme, Cumhuriyet Caddesi No:28, 34515 Esenyurt/İstanbul adresindedir. İlçenin tamamına buradan hızlı ulaşabiliyoruz."),
      ("Kiracı olarak evden çıkıyorum, eşyaları ne yapabilirim?",
       "Esenyurt'ta kiracı çıkışlarında en sık yaşanan durum budur. Komple ev eşyanızı (koltuk takımı, yatak odası, beyaz eşya, yemek odası) tek seferde alıp nakliyesini üstleniyoruz; siz yalnızca taşınacak birkaç parçanızı ayırıyorsunuz."),
      ("Esenyurt'ta aynı gün eşya alımı mümkün mü?",
       "Evet. Mağazamız Esenyurt içinde olduğu için, fotoğrafları sabah ilettiğinizde çoğu talepte aynı gün öğleden sonra alım yapıyoruz.")],
 arabic="نتحدث العربية — يمكنكم إرسال صور الأثاث على واتساب والحصول على سعر فوري.",
),
dict(
 slug="buyukcekmece", name="Büyükçekmece", loc="Büyükçekmece bölgesinde",
 meta_title="Büyükçekmece İkinci El Eşya Alanlar | Spotçu İstanbul — Medine Mobilya",
 meta_desc="Büyükçekmece'de ikinci el mobilya, koltuk takımı ve beyaz eşyanızı adresinizden nakit alıyoruz. Mimaroba, Kumburgaz, Güzelce ve tüm mahallelerde aynı gün alım. Yazlık ev boşaltma.",
 keywords="Büyükçekmece ikinci el eşya alanlar, Mimaroba ikinci el eşya, Kumburgaz spotçu, Büyükçekmece mobilya alım satım, yazlık ev eşyası alımı",
 intro="Büyükçekmece, uzun sahil şeridi ve yazlık kent kimliğiyle İstanbul'un en geniş yaşam alanlarından biridir. İlçede hem kalıcı oturan aileler hem de yalnızca yaz aylarında kullandığı yazlığı bulunan çok sayıda kişi yaşar. Medine Mobilya olarak Büyükçekmece'nin tüm mahallelerinde komple ev ve yazlık eşyasını adresinizden değerlendirip nakit ödüyoruz.",
 items=["Yazlık evlerin komple mobilya takımları",
        "Koltuk takımı ve oturma grubu",
        "Yatak odası takımı ve gardırop",
        "Beyaz eşya (buzdolabı, çamaşır makinesi)",
        "Yemek odası ve masa-sandalye takımı",
        "Bahçe ve teras mobilyaları (takım hâlinde)"],
 about=[
  "Büyükçekmece, 1987 yılında Çatalca'ya bağlı bir bucak merkeziyken ilçe olmuştur. Yüzölçümü 163 km², nüfusu 280 binin üzerindedir. İlçe doğusunda Beylikdüzü ve Esenyurt, batısında Silivri, kuzeyinde Çatalca ve Arnavutköy, güneyinde Marmara Denizi ile çevrilidir.",
  "İlçe bir yazlık kenttir: uzun bir sahil şeridi, beş yıldızlı oteller, su parkı, tiyatro ve çarşısı vardır. Türkiye'nin en büyük sergi alanı olan TÜYAP ile Türkiye'nin en yüksek, Avrupa'nın üçüncü en yüksek TV kulesi Büyükçekmece'de bulunur. Her yıl 1-7 Temmuz arasında düzenlenen Büyükçekmece Kültür ve Sanat Festivali ilçenin en bilinen etkinliğidir.",
  "Büyükçekmece'de Mimaroba, Mimarsinan, Kumburgaz, Güzelce, Celaliye ve Kamiloba gibi sahil mahallelerinde çok sayıda yazlık konut vardır. Bu evler sezon dışında kapalı kalır. Aile büyüklerinin vefatı, evin satılması ya da yazlığa olan ihtiyacın bitmesi durumunda bu evlerin eşyalarının tamamı elden çıkarılmak istenir — bu, komple eşya alımının en tipik örneğidir ve bizim en sık çalıştığımız senaryolardan biridir.",
 ],
 why="Büyükçekmece'nin sahil mahalleleri Mimaroba, Mimarsinan, Kumburgaz ve Güzelce'ye kendi aracımızla geliyoruz. Yazlık evlerin sezon dışında boşaltılması gerektiğinde tüm eşyayı tek seferde alıyor, bina içi ve bahçe taşımasını ekibimiz yapıyor. Kapalı ve havalandırılmamış yazlıklarda rutubet kontrolünü de yerinde yapıyoruz.",
 mahalleler=["Ahmediye","Alkent 2000","Atatürk","Bahçelievler","Batıköy","Celaliye","Cumhuriyet","Çakmaklı","Dizdariye","Ekinoba","Fatih","Güzelce","Hürriyet","Kamiloba","Karaağaç","Kumburgaz","Mimaroba","Mimarsinan","Pınartepe","Sinanoba","Türkoba","Ulus","Yenimahalle"],
 extra=["Yazlık evlerin komple boşaltılması","Bahçe ve teras mobilya takımları"],
 yakin=["beylikduzu","esenyurt","silivri"],
 faq=[("Büyükçekmece'de yazlık ev eşyası alıyor musunuz?",
       "Evet. Mimaroba, Mimarsinan, Kumburgaz, Güzelce ve Celaliye çevresindeki yazlık evlerin komple eşyasını alıyoruz; sezon dışı boşaltmalarda tek seferde gelip tüm eşyayı taşıyoruz."),
      ("Kumburgaz ve Mimaroba'ya geliyor musunuz?",
       "Evet. Büyükçekmece'nin 23 mahallesinin tamamına, sahil şeridi dahil hizmet veriyoruz."),
      ("Rutubet görmüş yazlık eşyası alıyor musunuz?",
       "Rutubet, küf veya yanık nedeniyle kullanılamayacak durumda olan eşyaları almıyoruz. Kapalı yazlıklarda bazen birkaç parça hasarlı çıkar; kalan sağlam eşyayı değerlendirip komple alım yapabiliyoruz.")],
),
dict(
 slug="silivri", name="Silivri", loc="Silivri bölgesinde",
 meta_title="Silivri İkinci El Eşya Alanlar | Spotçu İstanbul — Medine Mobilya",
 meta_desc="Silivri'de ikinci el mobilya, koltuk takımı, beyaz eşya ve komple ev/yazlık eşyanızı adresinizden nakit alıyoruz. Selimpaşa, Gümüşyaka, Değirmenköy ve tüm mahalleler.",
 keywords="Silivri ikinci el eşya alanlar, Selimpaşa ikinci el eşya, Gümüşyaka spotçu, Silivri mobilya alım satım, Silivri yazlık ev eşyası alımı",
 intro="Silivri, İstanbul'un en büyük ikinci ilçesi olup 45 kilometrelik sahil şeridine sahiptir. Yaz aylarında nüfusu yaklaşık 1 milyona kadar yükselen ilçe, hem kalıcı yerleşim hem de yazlık kullanım açısından yoğun bir bölgedir. Medine Mobilya olarak Silivri'nin merkez mahallelerine ve sahil beldelerine geliyor, komple ev ve yazlık eşyanızı adresinizden değerlendirip nakit ödüyoruz.",
 items=["Yazlık ve müstakil evlerin komple eşyası",
        "Koltuk takımı ve oturma grubu",
        "Yatak odası takımı ve gardırop",
        "Beyaz eşya (buzdolabı, çamaşır makinesi)",
        "Yemek odası ve masa-sandalye takımı",
        "Bahçe mobilyaları (takım hâlinde)"],
 about=[
  "Silivri, İstanbul il merkezinin 69 km batısında, Marmara Denizi kıyısında yer alır. 858 km² yüzölçümüyle İstanbul'un en büyük ikinci ilçesidir ve sahili yaklaşık 45 km uzunluğundadır. Kışın 240 bin civarında olan nüfus, yaz aylarında 1 milyona yaklaşır.",
  "İlçenin tarihi antik Selymbria kentine dayanır. Silivri Kalesi ve çevresi bugün şehir parkı olarak kullanılır. Mimar Sinan'ın Kanuni Sultan Süleyman adına 1562'de inşa ettiği 32 gözlü Uzunköprü ile Bizans döneminden kalma Anastasius Surları ilçenin en önemli tarihi yapılarıdır. Silivri'de 1961 yılından bu yana her yıl Yoğurt Festivali düzenlenir; Selimpaşa'da kavun-bamya, Kadıköy'de karpuz, Değirmenköy'de domates festivali yapılır.",
  "İlçede merkez 22 mahalleye ayrılmış, ayrıca Selimpaşa, Gümüşyaka, Değirmenköy, Çanta, Ortaköy ve Kavaklı gibi sahil ve kırsal yerleşimler bulunur. Bu bölgelerde müstakil evler, bahçeli yazlıklar ve site içi villa tipi konutlar yaygındır. Silivri'de yazlık kullanımın güçlü olması nedeniyle sezon dışı komple ev boşaltma talepleri sık gelir; ayrıca aile büyüklerinden kalan müstakil evlerin tamamen boşaltılması da ilçede tipik bir ihtiyaçtır.",
 ],
 why="Silivri merkez, Selimpaşa, Gümüşyaka, Kavaklı ve Değirmenköy'e kendi aracımızla geliyoruz. Bahçeli ve çok katlı olmayan evlerde eşyayı kapıdan araca kadar kendimiz taşıyoruz. Komple ev boşaltmada büyük hacimli eşyalar (beyaz eşya, gardırop, yatak odası) için ekstra işçilik talep etmiyoruz.",
 mahalleler=["Alibey","Alipaşa","Büyük Çavuşlu","Büyük Kılıçlı","Cumhuriyet","Çanta Balaban","Çanta Sancaktepe","Çayırdere","Değirmenköy Fevzipaşa","Değirmenköy İsmetpaşa","Fatih","Fener","Gazitepe","Gümüşyaka","Kadıköy","Kavaklı Hürriyet","Kavaklı İstiklal","Mimar Sinan","Ortaköy","Piri Mehmet Paşa","Selimpaşa","Semizkumlar","Seymen","Yeni","Yolçatı"],
 extra=["Yazlık ve müstakil evlerin komple boşaltılması","Bahçeli evlerde yerinde taşıma ve yükleme"],
 yakin=["buyukcekmece","esenyurt"],
 faq=[("Silivri'nin hangi mahallelerine geliyorsunuz?",
       "Silivri merkez mahalleleri ile birlikte Selimpaşa, Gümüşyaka, Kavaklı, Ortaköy, Değirmenköy ve Çanta dahil ilçenin tamamına hizmet veriyoruz."),
      ("Silivri'de müstakil evi komple boşaltıyor musunuz?",
       "Evet. Silivri'de en sık yaptığımız iş, müstakil veya yazlık bir evin komple boşaltılmasıdır: kullanılabilir durumdaki tüm mobilya ve beyaz eşyayı tek seferde alıp taşımasını üstleniyoruz."),
      ("Yazın Silivri çok kalabalık, bekleme olur mu?",
       "Yaz sezonunda randevu sayısı artar, bu nedenle bir gün önceden WhatsApp'tan fotoğraf göndermenizi öneririz; böylece gün ve saat aralığını netleştirip boşuna beklemezsiniz.")],
),
dict(
 slug="florya", name="Florya", loc="Florya bölgesinde",
 meta_title="Florya İkinci El Eşya Alanlar | Spotçu İstanbul — Medine Mobilya",
 meta_desc="Florya'da ikinci el mobilya, koltuk takımı ve beyaz eşyanızı adresinizden nakit alıyoruz. Bakırköy Florya ve Şenlikköy çevresinde komple ev eşyası alımı, aynı gün ekspertiz.",
 keywords="Florya ikinci el eşya alanlar, Bakırköy Florya spotçu, Şenlikköy ikinci el eşya, Florya mobilya alım satım, Florya beyaz eşya alan yerler",
 intro="Florya, Bakırköy ilçesine bağlı, Marmara Denizi kıyısında yer alan ve İstanbul'un en bakımlı sahil semtlerinden biri olarak bilinen bir yerleşimdir. Villalar ve kaliteli apartman daireleriyle öne çıkan Florya'da ev değişimleri genellikle yüksek değerli eşyalarla yapılır. Medine Mobilya olarak Florya ve çevresinde komple ev eşyanızı adresinizden değerlendirip nakit ödüyoruz.",
 items=["Kaliteli koltuk takımları ve oturma grupları",
        "Yatak odası takımı ve gardırop",
        "Beyaz eşya ve ankastre ürünler",
        "Yemek odası ve masa-sandalye takımı",
        "Televizyon, ses sistemi ve elektronik eşya",
        "Villa tipi konutların komple eşyası"],
 about=[
  "Florya, idari olarak Bakırköy ilçesine bağlı bir semttir; Marmara Denizi boyunca uzanır ve kuzeydoğusunda Yeşilköy ile komşudur. Semtin büyük bölümü Şenlikköy mahallesi sınırları içinde yer alır. Atatürk Havalimanı'na yakınlığı, sahil şeridi ve düzenli yapılaşması Florya'yı İstanbul'un prestijli adreslerinden biri yapmıştır.",
  "Semtte 1935'te açılan Florya Atatürk Deniz Köşkü bulunur; bu yapı günümüzde müze olarak ziyarete açıktır. Florya Plajı ve sahil yürüyüş yolu semtin en bilinen kamusal alanlarıdır.",
  "Florya'da konutlar çoğunlukla bakımlı apartman daireleri ve villa tipi yapılardır. Ev sahipleri genellikle mobilya ve beyaz eşyada kaliteli markaları tercih eder; bu da ikinci el değerlerin ilçenin geneline göre yüksek olması anlamına gelir. Florya'da ev yenileme, yurt dışına taşınma ve miras kaynaklı komple boşaltma talepleri bize en sık gelen başvuru tipleridir.",
 ],
 why="Florya ve komşusu Yeşilköy çevresine kendi aracımızla geliyoruz. Semtte villa ve bahçe katı daireler yaygın olduğu için yükleme planlamasını önceden yapıyoruz. Yüksek değerli mobilya takımlarında ekspertizi yerinde ve ayrıntılı yapıyor, ödemeyi eşya yüklenmeden önce tamamlıyoruz.",
 mahalleler=["Şenlikköy (Florya)"],
 extra=["Villa tipi konutların komple eşyası","Yüksek değerli mobilya ve beyaz eşya takımları"],
 yakin=["kucukcekmece","avcilar","bakirkoy"],
 faq=[("Florya'da hangi bölgelere hizmet veriyorsunuz?",
       "Florya ve Şenlikköy çevresinin tamamına, ayrıca komşu Yeşilköy ve Bakırköy'ün sahil kesimlerine hizmet veriyoruz."),
      ("Florya'da villa eşyası alıyor musunuz?",
       "Evet. Villa tipi konutların komple eşyasını alıyoruz; bahçe ve teras mobilyaları dahil tüm takımları tek seferde değerlendirebiliyoruz."),
      ("Florya'da değerleme nasıl yapılıyor?",
       "Eşyaların fotoğraflarını WhatsApp'tan gönderiyorsunuz; marka, yaş ve durum bilgisine göre ön fiyat aralığı veriyoruz. Kesin tutar, yerinde yapılan ücretsiz ekspertizde netleşir ve eşya yüklenmeden önce nakit ödenir.")],
),
]

NEARBY_NAMES = {a["slug"]: a["name"] for a in AREAS}

# ---------------------------------------------------------------- NAKLİYE VERİSİ
# Hizmet bölgesi KASITLI olarak yalnızca 2 ilçe: Esenyurt + Beylikdüzü.
MOVING = [
{
 "slug": "esenyurt",
 "name": "Esenyurt",
 "other_slug": "beylikduzu",
 "other_name": "Beylikdüzü",
 "meta_title": "Esenyurt Evden Eve Nakliyat | Ev Taşıma — Spotçu İstanbul",
 "meta_desc": "Esenyurt evden eve nakliyat: 1+1 daire 14.900 ₺'den, 2+1 daire 21.900 ₺'den başlayan fiyatlar. Kendi aracımız ve kendi ekibimiz; fiyat taşınma günü değişmez. Yalnızca Esenyurt + Beylikdüzü.",
 "keywords": "Esenyurt evden eve nakliyat, Esenyurt ev taşıma, Esenyurt nakliyat firması, Esenyurt eşya taşıma, Esenyurt Beylikdüzü nakliyat, Mehterçeşme nakliyat",
 "h1": "Esenyurt Evden Eve Nakliyat — Kapıdan Kapıya Ev Taşıma",
 "intro": "Esenyurt, Türkiye'nin nüfus bakımından en kalabalık ilçesi ve taşınma hareketinin en yoğun yaşandığı yer. Medine Mobilya olarak Esenyurt içinde ve Esenyurt–Beylikdüzü hattında kendi aracımız ve kendi yükleme-indirme ekibimizle evden eve nakliyat yapıyoruz. Mağazamız Esenyurt Mehterçeşme'de olduğu için ilçenin her mahallesine aynı gün ekip çıkarabiliyoruz; yolu ve ekibi önceden planladığımız için bekleme olmuyor. İsterseniz uzman ekibimiz gardırop, baza ve dolap gibi parçaları söküp yeni evde kuruyor; paketlemeyi de talep ettiğinizde ayrı fiyatla yapıyoruz.",
 "about": [
  "Esenyurt'ta konutların neredeyse tamamı apartman dairesi ve binaların önemli bölümü 5–8 katlı. Bu binalarda asansör olsa bile çoğu zaman dar ve eşya taşımaya uygun değil; koltuk takımı, gardırop ve baza gibi parçalar merdivenden indirilmek zorunda kalıyor. Bu yüzden Esenyurt'ta taşınmanın süresini belirleyen şey araç değil, kattan indirme işidir. Ekibimizi ve süreyi buna göre planlıyoruz.",
  "İlçenin yoğun yapısı bir başka pratik sorunu beraberinde getiriyor: sokaklar dar, araç park edecek yer sınırlı. Taşınma günü aracın bina önüne yaklaşamaması, eşyanın sokağın ortasında bekletilmesi demek. Bu yüzden adresi önceden konuşuyor, aracın yanaşabileceği noktayı ve gerekirse taşıma mesafesini fiyata baştan dahil ediyoruz.",
  "Esenyurt'ta kiracı oranı yüksek olduğu için taşınmalar genellikle hızlı planlanır: sözleşme biter, birkaç gün içinde ev boşaltılır. Bu tempoya alışkınız. Eşyalarınızı toplayıp kutuladığınız anda aracı ve ekibi ayarlıyoruz; aynı gün içinde taşıma yapılabilir.",
  "Bir de takvim meselesi var: Esenyurt'ta taşınmalar ay sonunda yoğunlaşır, çünkü kira sözleşmeleri ay başında başlar. O haftalarda hem ekip hem araç sıkışır. Tarihiniz esnekse ayın ilk yarısını seçmeniz hem daha rahat plan yapmanızı hem daha iyi fiyat almanızı sağlar.",
 ],
 "included": [
  "Kendi nakliye aracımız — Esenyurt içi ve Esenyurt–Beylikdüzü hattı",
  "Kendi yükleme ve indirme ekibimiz (kat içinden araca, araçtan yeni daireye)",
  "Eşyaların araçta kaymayacak şekilde yerleştirilmesi ve sabitlenmesi",
  "Merdiven veya asansörle kattan indirme ve yeni binada kata çıkarma",
  "Taşınma günü tek seferde planlanmış tek araç ve tek ekip",
 ],
 "optional": [
  "Mobilya sökme ve takma — kendi uzman ekibimiz söküyor ve yeni evde kuruyor",
  "Paketleme (kutu, streç film, koruyucu malzeme) — talep üzerine",
  "Beyaz eşya ve cam/ayna koruma paketlemesi — talep üzerine",
 ],
 "excluded": [
  "Esenyurt ve Beylikdüzü dışına taşıma yok",
  "Depolama (eşya emaneti) hizmeti yok",
  "Dış cephe mobil asansör / vinç ile cepheden indirme yok",
 ],
 "price_factors": [
  "Eşya hacmi: kaç odalı ev, kaç büyük parça (koltuk takımı, gardırop, baza, beyaz eşya)",
  "Kat durumu: kaçıncı kat, bina asansörü eşya taşımaya uygun mu",
  "Araç yaklaşma mesafesi: bina önünde park imkânı var mı, eşya sokakta ne kadar taşınacak",
  "Mesafe: Esenyurt içi mi, Esenyurt–Beylikdüzü arası mı",
  "Sökme-takma veya paketleme talep edilirse ayrı kalem olarak fiyata eklenir",
 ],
 "faq": [
  ("Esenyurt'un hangi mahallelerine nakliyat yapıyorsunuz?",
   "Akçaburgaz, Akevler, Akşemseddin, Ardıçlı, Aşık Veysel, Atatürk, Bağlarçeşme, Balıkyolu, Mehterçeşme dahil Esenyurt'un tamamına geliyoruz. Mahalleniz listede yoksa yazın; hizmet alanımız ilçenin bütünü."),
  ("Fiyat nasıl belirleniyor?",
   "Üç şey belirliyor: eşyanın hacmi, çıkış ve varış katları (asansör durumu) ve mesafe. WhatsApp'tan eşyaların fotoğraflarını veya oda oda bir liste gönderin; aynı gün net fiyat veriyoruz. Fiyat taşınma günü değişmez."),
  ("Mobilyaları söküp takıyor musunuz, eşyaları paketliyor musunuz?",
   "Evet, ikisini de yapıyoruz ama şekilleri farklı. Sökme-takmayı kendi uzman ekibimiz yapıyor: gardırop, baza, yatak başlığı ve dolap gibi parçaları söküp yeni evde kuruyoruz. Paketleme de var, ancak talep üzerine yapılıyor ve fiyata ayrı ekleniyor; kutu, streç film ve koruyucu malzeme o hizmete dahil. Sadece taşıma isterseniz fiyat yükleme-indirme üzerinden hesaplanır."),
  ("Sökme-takma ve paketleme fiyatı ayrı mı?",
   "Evet. Taşıma fiyatı her zaman aynı mantıkla hesaplanır; sökme-takma ve paketleme istediğinizde bunlar ayrı kalem olarak eklenir. Taşınmadan önce her kalemin tutarını net olarak söyleriz, sonradan ek ücret çıkmaz."),
  ("Beylikdüzü'ne taşınma yapıyor musunuz?",
   "Evet. Esenyurt'tan Beylikdüzü'ne ve Beylikdüzü'nden Esenyurt'a taşıma yapıyoruz; hizmet bölgemiz bu iki ilçedir. Bu iki ilçenin dışındaki adreslere taşıma yapmıyoruz."),
  ("Aynı gün taşınabilir miyim?",
   "Çoğu zaman evet. Araç ve ekip Esenyurt içinde olduğu için sabah teyit edilen taşınmaları aynı gün yapabiliyoruz. Ay sonu ve hafta sonu yoğunluğunda bir gün önceden aramanızı öneririz."),
 ],
},
{
 "slug": "beylikduzu",
 "name": "Beylikdüzü",
 "other_slug": "esenyurt",
 "other_name": "Esenyurt",
 "meta_title": "Beylikdüzü Evden Eve Nakliyat | Ev Taşıma — Spotçu İstanbul",
 "meta_desc": "Beylikdüzü evden eve nakliyat: 1+1 daire 14.900 ₺'den, 2+1 daire 21.900 ₺'den başlayan fiyatlar. Site içi daireler dahil kapıdan kapıya taşıma. Yalnızca Beylikdüzü + Esenyurt.",
 "keywords": "Beylikdüzü evden eve nakliyat, Beylikdüzü ev taşıma, Beylikdüzü nakliyat firması, Beylikdüzü eşya taşıma, Gürpınar nakliyat, Yakuplu ev taşıma",
 "h1": "Beylikdüzü Evden Eve Nakliyat — Site ve Daire Taşıma",
 "intro": "Beylikdüzü'nde taşınma çoğu zaman önceden planlanır: güvenlikli site girişi, asansör kullanım saati, geniş dairelerin hacimli eşyaları. Medine Mobilya olarak Beylikdüzü'nde kendi aracımız ve kendi yükleme-indirme ekibimizle kapıdan kapıya ev taşıma yapıyoruz. Hizmet bölgemiz Beylikdüzü ve Esenyurt ile sınırlıdır; iki ilçe arasındaki taşınmaları da yapıyoruz. Mobilyalarınızı uzman ekibimiz söküp yeni evde kuruyor; paketlemeyi talep ederseniz ayrı fiyatla yapıyoruz.",
 "about": [
  "Beylikdüzü planlı gelişmiş bir ilçe: geniş bulvarlar, simetrik sokaklar ve büyük ölçüde site içi konutlar. Bu düzen aracın binaya yaklaşmasını kolaylaştırır ama başka bir şart getirir — sitelerin çoğunda girişte güvenlik kaydı, taşıma için yönetimden izin ve asansör rezervasyonu gerekir. Bu üç adım önceden halledilmezse ekip kapıda bekler. Taşınma gününden önce site yönetimiyle konuşmanızı hatırlatıyor, saat planını buna göre kuruyoruz.",
  "Beylikdüzü daireleri Esenyurt'a göre daha geniş metrekareli. Bu da eşya hacminin büyük olması demek: geniş L koltuk takımları, yemek odası takımı, büyük gardıroplar, ankastre beyaz eşya. Tek bir araç ve kalabalık bir ekiple bu hacmi aynı gün bitirmek mümkün; ama yanlış planlanırsa ikinci güne sarkar. Bu yüzden fiyatı verirken parça sayısını tek tek konuşuyoruz.",
  "İlçenin yapısı mahalle mahalle değişiyor. Kavaklı ve Cumhuriyet çevresinde apartman ve site yoğunluğu yüksek; Gürpınar ve Dereağzı'nda sahile yakın daha az katlı, bahçeli yapılar var. Yakuplu ve Marmara mahallelerinde ise yeni siteler ağırlıkta. Az katlı bahçeli bir evden site içi daireye taşınmak ile iki site arasında taşınmak aynı iş değil; ekip sayısını buna göre ayarlıyoruz.",
  "Beylikdüzü'nde sık karşılaştığımız bir durum da aynı site içinde blok değiştirmek. Mesafe kısa görünür ama iki ayrı bina girişi, iki kez güvenlik kaydı ve iki kez asansör kullanımı demektir. Bu taşınmalarda süreyi mesafeye göre değil, iki bina girişine göre planlıyoruz; yoksa iş yarım gün boşa gider.",
 ],
 "included": [
  "Kendi nakliye aracımız — Beylikdüzü içi ve Beylikdüzü–Esenyurt hattı",
  "Kendi yükleme ve indirme ekibimiz (daire içinden araca, araçtan yeni daireye)",
  "Site içi dairelerde giriş–asansör–kat arası taşıma planlaması",
  "Eşyaların araçta kaymayacak şekilde yerleştirilmesi ve sabitlenmesi",
  "Az katlı / bahçeli konutlarda kat ve bahçe içi taşıma",
 ],
 "optional": [
  "Mobilya sökme ve takma — kendi uzman ekibimiz söküyor ve yeni evde kuruyor",
  "Paketleme (kutu, streç film, koruyucu malzeme) — talep üzerine",
  "Beyaz eşya ve cam/ayna koruma paketlemesi — talep üzerine",
 ],
 "excluded": [
  "Beylikdüzü ve Esenyurt dışına taşıma yok",
  "Depolama (eşya emaneti) hizmeti yok",
  "Dış cephe mobil asansör / vinç ile cepheden indirme yok",
 ],
 "price_factors": [
  "Eşya hacmi: oda sayısı ve büyük parça adedi (geniş dairelerde bu kalem belirleyici)",
  "Kat ve asansör: site asansörü eşya taşımaya uygun mu, rezervasyon gerekiyor mu",
  "Site girişi: güvenlik izni ve araç yaklaşma mesafesi",
  "Mesafe: Beylikdüzü içi mi, Beylikdüzü–Esenyurt arası mı",
  "Sökme-takma veya paketleme talep edilirse ayrı kalem olarak fiyata eklenir",
 ],
 "faq": [
  ("Beylikdüzü'nde hangi mahallelere geliyorsunuz?",
   "Adnan Kahveci, Barış, Büyükşehir, Cumhuriyet, Dereağzı, Gürpınar, Kavaklı, Marmara, Sahil, Yakuplu ve Beylikdüzü OSB dahil ilçenin tamamına geliyoruz."),
  ("Site yönetiminden izin almam gerekiyor mu?",
   "Evet, güvenlikli sitelerde taşıma için yönetimden izin ve asansör rezervasyonu isteniyor. Bu izinleri sizin almanız gerekiyor; biz taşınma saatini aldığınız izne göre planlıyoruz. İzin yoksa ekip siteye alınmıyor ve süre boşa gidiyor."),
  ("Eşyalarımı söküyor musunuz, paketliyor musunuz?",
   "Evet. Sökme-takmayı kendi uzman ekibimiz yapıyor ve parçaları yeni evde kuruyor. Paketleme talep üzerine yapılıyor; kutu, streç film ve koruyucu malzeme kullanılan bu hizmet fiyata ayrı ekleniyor. İkisini de istemezseniz sadece taşıma fiyatı geçerli olur."),
  ("Sökme-takma ve paketleme fiyatı ayrı mı?",
   "Evet. Taşıma bedeli sabit mantıkla hesaplanır; sökme-takma ve paketlemeyi istediğinizde ayrı kalem olarak fiyata eklenir. Taşınmadan önce her kalemi tek tek söyleriz; taşınma günü ek ücret çıkmaz."),
  ("Esenyurt'tan Beylikdüzü'ne taşıma yapıyor musunuz?",
   "Evet. Beylikdüzü ve Esenyurt hizmet bölgemizin tamamı; iki ilçe arasındaki taşınmaları düzenli yapıyoruz. Bu iki ilçenin dışına taşıma yapmıyoruz."),
  ("Fiyat taşınma günü değişir mi?",
   "Hayır. Fotoğraf ve parça listesine göre verdiğimiz fiyat taşınma günü aynı kalır. Fiyatın değişmesi için eşya listesinin veya adresin değişmesi gerekir; o durumda da yeni fiyatı işe başlamadan önce yazılı olarak bildiririz."),
 ],
},
]

def moving_wa(area_name):
    txt = ("Merhaba, evden eve nakliyat için fiyat teklifi istiyorum.\n"
           "1) Taşınacağım ilçe/mahalle: %s\n"
           "2) Çıkış adresi ve kat (asansör var mı):\n"
           "3) Varış adresi ve kat:\n"
           "4) Eşya listesi (kaç oda, büyük parçalar):\n"
           "5) Taşınma tarihi:\n"
           "6) Sökme-takma ve paketleme ister misiniz?") % area_name
    return "https://wa.me/%s?text=%s" % (WA, urllib.parse.quote(txt))


# ---------------------------------------------------------------- ŞABLON
def page(a):
    n = a["name"]
    wl = wa_link(n)
    items = "\n".join(f"        <li>{i}</li>" for i in a["items"])
    about = "\n".join(
        f'      <p style="font-size: 16px; line-height: 1.8; color: #444; margin-top: 14px;">{p}</p>'
        for p in a["about"])
    mah = "".join(f'<li style="background:#f1e7dc;padding:6px 14px;border-radius:20px;">{m}</li>' for m in a["mahalleler"])
    extra = "\n".join(f"            <li>{e}</li>" for e in a["extra"])
    yakin = "\n".join(
        f'        <li><a href="/{s}-ikinci-el-esya-alim-satim" style="color: #7b4f2c; font-weight: bold;">{NEARBY_NAMES[s]} İkinci El Eşya Alım Satım</a></li>'
        for s in a["yakin"] if s in NEARBY_NAMES)
    faq_html = "\n".join(
        f'      <h3 style="margin-top:22px;">{q}</h3>\n      <p>{ans}</p>' for q, ans in a["faq"])
    faq_schema = json.dumps({
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faq"]]
    }, ensure_ascii=False, indent=2)
    arabic = ""
    if a.get("arabic"):
        arabic = ('      <p dir="rtl" lang="ar" style="font-size:17px;line-height:1.9;background:#f1e7dc;'
                  'padding:14px 18px;border-radius:10px;margin-top:22px;">%s</p>' % a["arabic"])

    # nakliye hizmeti yalnızca bu iki ilçede: sadece o sayfalarda çapraz bağlantı
    moving_block = ""
    _mv = next((x for x in MOVING if x["slug"] == a["slug"]), None)
    if _mv:
        _ms = _mv["slug"]
        moving_block = (
            '      <div style="background:#fdf3e7;border:2px solid #d98324;padding:20px;border-radius:12px;margin-top:40px;">\n'
            f'        <h2 style="color:#5a3921;font-size:19px;margin:0;">{n}\'da evden eve nakliyat da yapıyoruz</h2>\n'
            f'        <p style="margin-top:10px;font-size:15px;line-height:1.7;color:#444;">Kendi aracımız ve kendi yükleme-indirme ekibimizle {n} içinde ve Esenyurt–Beylikdüzü hattında ev taşıma hizmeti veriyoruz. Hizmet bölgemiz yalnızca bu iki ilçedir.</p>\n'
            f'        <p style="margin-top:10px;"><a href="/evden-eve-nakliyat-{_ms}" style="color:#7b4f2c;font-weight:bold;text-decoration:underline;">{n} Evden Eve Nakliyat — fiyat ve detaylar →</a></p>\n'
            '      </div>\n')

    schema = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Service",
             "name": f"{n} İkinci El Eşya Alım Satım",
             "serviceType": "İkinci el eşya ve mobilya alımı",
             "description": a["meta_desc"],
             "areaServed": {"@type": "Place", "name": f"{n}, İstanbul"},
             "provider": {
                 "@type": "FurnitureStore",
                 "@id": BASE + "/#store",
                 "name": "Spotçu İstanbul",
                 "legalName": "Medine Mobilya",
                 "telephone": TEL,
                 "url": BASE + "/",
                 "address": {"@type": "PostalAddress",
                             "streetAddress": "Mehterçeşme, Cumhuriyet Cd No:28",
                             "addressLocality": "Esenyurt", "addressRegion": "İstanbul",
                             "postalCode": "34515", "addressCountry": "TR"}}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": f"{n} İkinci El Eşya Alım Satım",
                 "item": f"{BASE}/{a['slug']}-ikinci-el-esya-alim-satim"}]},
            json.loads(faq_schema),
        ]
    }, ensure_ascii=False, indent=2)

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <!-- Google tag (gtag.js) — Google Ads + GA4 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=AW-609406158"></script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-X6K0RD6BKC"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'AW-609406158');
    gtag('config', 'G-X6K0RD6BKC');
  </script>

  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{a['meta_title']}</title>
  <meta name="description" content="{a['meta_desc']}">
  <meta name="keywords" content="{a['keywords']}">
  <meta name="robots" content="index, follow, max-image-preview:large">

  <link rel="canonical" href="{BASE}/{a['slug']}-ikinci-el-esya-alim-satim">

  <meta property="og:locale" content="tr_TR">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Spotçu İstanbul">
  <meta property="og:title" content="{a['meta_title']}">
  <meta property="og:description" content="{a['meta_desc']}">
  <meta property="og:url" content="{BASE}/{a['slug']}-ikinci-el-esya-alim-satim">
  <meta property="og:image" content="{BASE}/images/hero.jpg">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="stylesheet" href="style.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">

  <script type="application/ld+json">
{schema}
  </script>
</head>
<body>

  <header class="navbar">
    <div class="logo">
      <a href="/" style="text-decoration: none; color: inherit;">SPOTÇU İSTANBUL</a>
      <span class="logo-sub">Spotçu İstanbul | Medine Mobilya — {n} İkinci El Eşya Alım Satım</span>
    </div>

    <nav class="nav-links" aria-label="Ana Menü">
      <a href="/">Ana Sayfa</a>
      <a href="/#about">Hakkımızda</a>
      <a href="/#features">Hizmetlerimiz</a>
      <a href="/#areas">Hizmet Bölgeleri</a>
      <a href="{wl}" class="nav-cta" target="_blank" rel="noopener"><i class="fab fa-whatsapp"></i> WhatsApp Teklif</a>
    </nav>
  </header>

  <main style="padding-top: 100px; max-width: 900px; margin: auto; padding-left: 20px; padding-right: 20px;">
    <nav aria-label="breadcrumb" style="font-size:14px;color:#777;margin-bottom:14px;">
      <a href="/" style="color:#7b4f2c;">Ana Sayfa</a> › <span>{n} İkinci El Eşya Alım Satım</span>
    </nav>

    <section class="about" style="margin-top: 20px;">
      <h1>{n} İkinci El Eşya Alanlar — Spotçu İstanbul | Medine Mobilya</h1>
      <p style="font-size: 18px; line-height: 1.8; color: #444; margin-top: 15px;">{a['intro']}</p>
{arabic}

      <div style="background: #f1e7dc; padding: 25px; border-radius: 12px; margin-top: 25px; text-align: center;">
        <h3 style="color: #5a3921; font-size: 22px;">{n} bölgesinde 5 dakikada fiyat teklifi alın</h3>
        <p style="margin-top: 10px; font-size: 16px;">Eşyalarınızın fotoğrafını WhatsApp ile gönderin, fiyat aralığını hemen iletelim.</p>
        <a href="{wl}" target="_blank" rel="noopener" class="hero-btn" style="margin-top: 15px; display: inline-block;">
          <i class="fab fa-whatsapp"></i> WhatsApp ile Fiyat Al
        </a>
        <a href="tel:{TEL}" class="hero-btn" style="margin-top: 15px; display: inline-block; margin-left: 10px;"><i class="fas fa-phone"></i> {TEL_DISPLAY}</a>
      </div>

      <h2 style="margin-top: 40px; text-align: left;">{n} bölgesinde satın aldığımız eşyalar</h2>
      <ul style="line-height: 2; font-size: 16px; margin-left: 20px; color: #333; margin-top: 15px;">
{items}
      </ul>

      <h2 style="margin-top: 40px; text-align: left;">{n} hakkında</h2>
{about}

      <h2 style="margin-top: 40px; text-align: left;">Hangi mahallelerde hizmet veriyoruz?</h2>
      <p style="font-size: 16px; line-height: 1.8; color: #444; margin-top: 10px;">
        {n} bölgesinde aşağıdaki mahallelerin tamamına geliyoruz. Mahalleniz listede yoksa yine de yazın; sınır komşusu sokaklara da hizmet veriyoruz.
      </p>
      <ul style="display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin-top:15px;padding:0;">
        {mah}
      </ul>

      <h2 style="margin-top: 40px; text-align: left;">Neden Medine Mobilya — {n}?</h2>
      <p style="font-size: 16px; line-height: 1.8; color: #444; margin-top: 10px;">{a['why']}</p>

      <h2 style="margin-top: 40px; text-align: left;">{n} bölgesinde neleri alıyoruz, neleri almıyoruz?</h2>
      <p style="font-size: 16px; line-height: 1.8; color: #444; margin-top: 10px;">
        Şehir içinde büyük araç ve iki-üç kişilik ekiple çalışıyoruz. Tek bir parça için araç ve ekip çıkarmak, o parçanın bedelini aştığı için bu tür talepleri karşılayamıyoruz. Eşyalarınız komple olduğunda hem sizin hem bizim için iş mantıklı oluyor: tek seferde geliyoruz, tek seferde ödüyoruz.
      </p>
      <div style="display: flex; flex-wrap: wrap; gap: 20px; margin-top: 20px;">
        <div style="flex: 1 1 300px; background: #f7f3ef; border-left: 4px solid #7b4f2c; padding: 18px; border-radius: 8px;">
          <h3 style="color: #5a3921; font-size: 18px;">Neleri alıyoruz?</h3>
          <ul style="line-height: 1.9; font-size: 15px; margin-top: 10px; margin-left: 18px;">
            <li>Komple veya kompleye yakın ev eşyası — taşınma, boşaltma, miras, tadilat durumlarında evin tüm eşyaları</li>
            <li>Birlikte satılan gruplar: koltuk takımı + yatak odası + yemek odası + beyaz eşya</li>
            <li>Kullanılabilir, çalışır ve iyi durumda olan eşyalar</li>
            <li>Aynı adreste toplanmış, tek seferde alınabilecek eşyalar</li>
{extra}
          </ul>
        </div>
        <div style="flex: 1 1 300px; background: #fbf2f1; border-left: 4px solid #b3261e; padding: 18px; border-radius: 8px;">
          <h3 style="color: #5a3921; font-size: 18px;">Neleri almıyoruz?</h3>
          <ul style="line-height: 1.9; font-size: 15px; margin-top: 10px; margin-left: 18px;">
            <li>Tek parça eşyalar: tek kişilik baza/yatak, tek koltuk veya sandalye, tek TV ünitesi, tek dolap</li>
            <li>Çok eski, yıpranmış, kırık, yanmış veya rutubet görmüş eşyalar</li>
            <li>Çalışmayan beyaz eşya (arızalı buzdolabı, çamaşır makinesi, bulaşık makinesi vb.)</li>
            <li>Nakliye ve işçilik maliyeti kendi değerinden yüksek olan parçalar — ücretsiz verilse bile</li>
          </ul>
        </div>
      </div>

      <h2 style="margin-top: 40px; text-align: left;">{n} için sık sorulan sorular</h2>
{faq_html}

{moving_block}      <h2 style="margin-top: 40px; text-align: left;">Yakın bölgeler</h2>
      <ul style="line-height: 2; font-size: 16px; margin-left: 20px; margin-top: 15px; list-style: none;">
{yakin}
      </ul>

      <div style="margin-top: 30px; border-top: 1px solid #eee; padding-top: 20px;">
        <p style="font-weight: bold; color: #5a3921;">
          <i class="fas fa-map-marker-alt"></i> Mağaza adresimiz: Mehterçeşme, Cumhuriyet Cd No:28, 34515 Esenyurt/İstanbul
        </p>
        <p style="margin-top: 8px;">
          <a href="/" style="color: #7b4f2c; font-weight: bold; text-decoration: underline;">← Ana sayfaya dön</a>
        </p>
      </div>
    </section>
  </main>

  <div class="nk-sticky">
    <a href="{wl}" target="_blank" rel="noopener" class="s-wa"><i class="fab fa-whatsapp"></i> WhatsApp</a>
    <a href="tel:{TEL}" class="s-tel"><i class="fas fa-phone"></i> Hemen Ara</a>
  </div>


  <footer>
    <p><strong>SPOTÇU İSTANBUL</strong> — Medine Mobilya | {n} İkinci El Eşya Alım Satım</p>
    <p><i class="fas fa-map-marker-alt"></i> Mehterçeşme, Cumhuriyet Cd No:28, 34515 Esenyurt/İstanbul</p>
    <p>© {datetime.date.today().year} Spotçu İstanbul (Medine Mobilya) | Tel: <a href="tel:{TEL}" style="color: inherit; text-decoration: underline;">{TEL_DISPLAY}</a> | WhatsApp: 05386467971</p>
    <p style="margin-top: 10px;">
      <a href="{FB}" target="_blank" rel="noopener" style="color:#fff;text-decoration:none;font-weight:bold;background:#1877f2;padding:6px 14px;border-radius:15px;display:inline-block;">
        <i class="fab fa-facebook"></i> Medine Mobilya Facebook Sayfası
      </a>
    </p>
  </footer>

  <a href="{wl}" class="floating-whatsapp" target="_blank" rel="noopener" aria-label="WhatsApp İletişim"><i class="fab fa-whatsapp"></i></a>

  <script src="/tracking.js" defer></script>
</body>
</html>
"""

# ---------------------------------------------------------------- NAKLİYE ŞABLONU
def moving_page(m):
    n = m["name"]
    wl = moving_wa(n)
    other = next(x for x in MOVING if x["slug"] == m["other_slug"])
    inc = "\n".join(f"            <li>{i}</li>" for i in m["included"])
    opt = "\n".join(f"            <li>{i}</li>" for i in m["optional"])
    exc = "\n".join(f"            <li>{i}</li>" for i in m["excluded"])
    prc = "\n".join(f"            <li>{i}</li>" for i in m["price_factors"])
    about = "\n".join(
        f'      <p class="nk-prose-p">{p}</p>'
        for p in m["about"])
    h1_html = m['h1'].replace(" — ", "<br>")
    faq_html = "\n".join(
        f'      <details><summary>{q}</summary><div class="nk-answer">{ans}</div></details>' for q, ans in m["faq"])
    faq_schema = json.dumps({
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in m["faq"]]
    }, ensure_ascii=False, indent=2)

    schema = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Service",
             "name": f"{n} Evden Eve Nakliyat",
             "serviceType": "Evden eve nakliyat",
             "description": m["meta_desc"],
             "areaServed": [{"@type": "Place", "name": "Esenyurt, İstanbul"},
                            {"@type": "Place", "name": "Beylikdüzü, İstanbul"}],
             "provider": {
                 "@type": "FurnitureStore",
                 "@id": BASE + "/#store",
                 "name": "Spotçu İstanbul",
                 "legalName": "Medine Mobilya",
                 "telephone": TEL,
                 "url": BASE + "/",
                 "address": {"@type": "PostalAddress",
                             "streetAddress": "Mehterçeşme, Cumhuriyet Cd No:28",
                             "addressLocality": "Esenyurt", "addressRegion": "İstanbul",
                             "postalCode": "34515", "addressCountry": "TR"}}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": f"{n} Evden Eve Nakliyat",
                 "item": f"{BASE}/evden-eve-nakliyat-{m['slug']}"}]},
            json.loads(faq_schema),
        ]
    }, ensure_ascii=False, indent=2)

    p11, p21 = PRICE_1_1, PRICE_2_1

    price_block = f"""
    <section class="nk-section nk-section--tight" id="fiyatlar">
      <div class="nk-wrap">
        <a class="nk-reviews" href="{GBP_URL}" target="_blank" rel="noopener">
          <span class="nk-reviews__stars" aria-hidden="true">★★★★★</span>
          <b>Google'da {GBP_RATING} / 5</b>
          <span>{GBP_COUNT} müşteri yorumu</span>
          <span class="nk-reviews__dot">·</span>
          <span><i class="fas fa-store"></i> Mağazamız Mehterçeşme, Esenyurt'ta</span>
          <span class="nk-reviews__more">Yorumları Google'da gör <i class="fas fa-arrow-right"></i></span>
        </a>
        <h2><span class="nk-bar"></span>{n} nakliyat fiyatları</h2>
        <p class="nk-lead">Aşağıdaki rakamlar <strong>taşıma + yükleme/indirme ekibi</strong> dahil başlangıç fiyatlarıdır. Kesin fiyatı eşyaların fotoğraflarından sonra aynı gün veriyoruz ve taşınma günü değişmiyor.</p>
        <div class="nk-price-grid">
          <div class="nk-price">
            <span class="nk-price__type">1+1 daire</span>
            <strong class="nk-price__num">{p11}<small> ₺'den</small></strong>
            <ul class="nk-price__list">
              <li><i class="fas fa-check"></i> Kendi aracımız, kendi ekibimiz</li>
              <li><i class="fas fa-check"></i> Kattan indirme / kata çıkarma dahil</li>
              <li><i class="fas fa-check"></i> Aynı gün taşıma imkânı</li>
            </ul>
            <a href="{wl}" target="_blank" rel="noopener" class="nk-btn nk-btn--wa nk-btn--block">1+1 için fiyat al</a>
          </div>
          <div class="nk-price nk-price--feat">
            <span class="nk-price__type">2+1 daire</span>
            <strong class="nk-price__num">{p21}<small> ₺'den</small></strong>
            <ul class="nk-price__list">
              <li><i class="fas fa-check"></i> Kendi aracımız, kendi ekibimiz</li>
              <li><i class="fas fa-check"></i> Kattan indirme / kata çıkarma dahil</li>
              <li><i class="fas fa-check"></i> Fiyat taşınma günü değişmez</li>
            </ul>
            <a href="{wl}" target="_blank" rel="noopener" class="nk-btn nk-btn--wa nk-btn--block">2+1 için fiyat al</a>
          </div>
        </div>
        <p class="nk-price__note"><i class="fas fa-circle-info"></i> Sökme-takma ve paketleme talep üzerine yapılır ve ayrı fiyatlandırılır; tutarı taşınmadan önce net olarak söylenir. 3+1 ve üzeri dairelerde fiyat fotoğraftan çıkarılır.</p>
      </div>
    </section>
"""

    form_block = f"""
    <section class="nk-section" style="padding-top:0;">
      <div class="nk-wrap">
        <div class="nk-formbox">
          <div class="nk-formbox__copy">
            <h2><span class="nk-bar"></span>Üç bilgi yeterli</h2>
            <p class="nk-formbox__p">Adınızı, telefonunuzu ve daire tipini yazın; butona bastığınızda WhatsApp açılır ve bilgiler mesaja hazır eklenir. Fotoğrafları oradan gönderin — aynı gün net fiyat veriyoruz.</p>
            <p class="nk-formbox__tel"><i class="fas fa-phone"></i> Telefonla konuşmak isterseniz: <a href="tel:{TEL}">{TEL_DISPLAY}</a></p>
          </div>
          <form class="nk-form" id="nkf" action="#" novalidate>
            <label for="nkf-ad">Ad Soyad</label>
            <input id="nkf-ad" name="ad" type="text" autocomplete="name" placeholder="Adınız" required>
            <label for="nkf-tel">Telefon</label>
            <input id="nkf-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" placeholder="05xx xxx xx xx" required>
            <label for="nkf-oda">Daire tipi</label>
            <select id="nkf-oda" name="oda">
              <option>1+1</option>
              <option>2+1</option>
              <option>3+1</option>
              <option>4+1 ve üzeri</option>
            </select>
            <a href="{wl}" id="nkf-btn" target="_blank" rel="noopener" class="nk-btn nk-btn--wa nk-btn--block"><i class="fab fa-whatsapp"></i> WhatsApp'tan Gönder</a>
            <p class="nk-form__note">Form sunucuya gönderilmez — bilgiler WhatsApp mesajına eklenir.</p>
          </form>
        </div>
      </div>
    </section>
"""

    form_js = """
  <script>
  /* Nakliyat formu: 3 alanı WhatsApp mesajının başına ekler.
     Buton gerçek bir <a> olduğu için tracking.js whatsapp_click dönüşümünü
     normal şekilde yakalar (ayrı gtag çağrısı yok, çift sayım olmaz). */
  (function () {
    var btn = document.getElementById("nkf-btn");
    if (!btn) return;
    var base = null;
    btn.addEventListener("click", function () {
      if (!base) base = btn.getAttribute("href");
      var ad = (document.getElementById("nkf-ad").value || "").trim();
      var tel = (document.getElementById("nkf-tel").value || "").trim();
      var oda = document.getElementById("nkf-oda").value;
      var head = [];
      if (ad) head.push("Ad Soyad: " + ad);
      if (tel) head.push("Telefon: " + tel);
      head.push("Daire tipi: " + oda);
      try {
        var u = new URL(base);
        var t = u.searchParams.get("text") || "";
        u.searchParams.set("text", head.join("\\n") + "\\n\\n" + t);
        btn.href = u.toString();
      } catch (e) { /* URL API yoksa düz link açılır */ }
    });
  })();
  </script>
"""

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <!-- Google tag (gtag.js) — Google Ads + GA4 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=AW-609406158"></script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-X6K0RD6BKC"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'AW-609406158');
    gtag('config', 'G-X6K0RD6BKC');
  </script>

  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{m['meta_title']}</title>
  <meta name="description" content="{m['meta_desc']}">
  <meta name="keywords" content="{m['keywords']}">
  <meta name="robots" content="index, follow, max-image-preview:large">

  <link rel="canonical" href="{BASE}/evden-eve-nakliyat-{m['slug']}">

  <meta property="og:locale" content="tr_TR">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Spotçu İstanbul">
  <meta property="og:title" content="{m['meta_title']}">
  <meta property="og:description" content="{m['meta_desc']}">
  <meta property="og:url" content="{BASE}/evden-eve-nakliyat-{m['slug']}">
  <meta property="og:image" content="{BASE}/images/hero.jpg">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="stylesheet" href="style.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
  <link rel="stylesheet" href="/nakliyat.css">

  <script type="application/ld+json">
{schema}
  </script>
</head>
<body class="nk">

  <header class="navbar">
    <div class="logo">
      <a href="/" style="text-decoration: none; color: inherit;">SPOTÇU İSTANBUL</a>
      <span class="logo-sub">Spotçu İstanbul | Medine Mobilya — {n} Evden Eve Nakliyat</span>
    </div>

    <nav class="nav-links" aria-label="Ana Menü">
      <a href="/">Ana Sayfa</a>
      <a href="/{m['slug']}-ikinci-el-esya-alim-satim">Eşya Alımı</a>
      <a href="/evden-eve-nakliyat-{other['slug']}">{other['name']} Nakliyat</a>
      <a href="{wl}" class="nav-cta" target="_blank" rel="noopener"><i class="fab fa-whatsapp"></i> WhatsApp Teklif</a>
    </nav>
  </header>

  <main class="nk-main">
    <section class="nk-hero">
      <div class="nk-wrap">
        <nav aria-label="breadcrumb" style="font-size:13px;color:rgba(255,255,255,.55);margin-bottom:16px;">
          <a href="/" style="color:rgba(255,255,255,.75);text-decoration:none;">Ana Sayfa</a> › <span>{n} Evden Eve Nakliyat</span>
        </nav>
        <div class="nk-hero__grid">
          <div>
            <span class="nk-pill"><i class="fas fa-location-dot"></i> Esenyurt · Beylikdüzü</span>
            <h1>{h1_html}</h1>
            <p class="nk-hero__sub">Kendi nakliye aracımız ve kendi yükleme-indirme ekibimizle kapıdan kapıya taşıma. <strong>1+1 daire {p11} ₺'den, 2+1 daire {p21} ₺'den</strong> başlar. Fotoğrafları gönderin, aynı gün net fiyat alın — fiyat taşınma günü değişmez.</p>
            <div class="nk-cta-row">
              <a href="{wl}" target="_blank" rel="noopener" class="nk-btn nk-btn--wa"><i class="fab fa-whatsapp"></i> WhatsApp'tan Fiyat Al</a>
              <a href="tel:{TEL}" class="nk-btn nk-btn--call"><i class="fas fa-phone"></i> {TEL_DISPLAY}</a>
            </div>
            <p class="nk-hero__note"><i class="fas fa-circle-info"></i> Yalnızca Esenyurt ve Beylikdüzü — iki ilçe ve arası.</p>
          </div>
          <aside class="nk-card-spec">
            <h2>Hizmet özeti</h2>
            <div class="nk-spec"><i class="fas fa-map-location-dot"></i><div><b>Hizmet bölgesi</b><span>Esenyurt ve Beylikdüzü (ilçe içi + iki ilçe arası)</span></div></div>
            <div class="nk-spec"><i class="fas fa-truck-fast"></i><div><b>Araç ve ekip</b><span>Kendi nakliye aracımız, kendi yükleme-indirme ekibimiz</span></div></div>
            <div class="nk-spec"><i class="fas fa-file-invoice-dollar"></i><div><b>Başlangıç fiyatı</b><span>1+1 daire <strong>{p11} ₺</strong> · 2+1 daire <strong>{p21} ₺</strong>'den — kesin fiyat aynı gün</span></div></div>
            <div class="nk-spec"><i class="fas fa-screwdriver-wrench"></i><div><b>Sökme-takma</b><span>Kendi uzman ekibimiz — talep üzerine, ayrı kalem</span></div></div>
          </aside>
        </div>
      </div>
    </section>

    <div class="nk-wrap">
      <div class="nk-trust">
        <div class="nk-trust__item"><i class="fas fa-bolt"></i><b>Aynı gün taşıma</b><span>Araç ve ekip Esenyurt'ta olduğu için çoğu taşınma aynı gün yapılır.</span></div>
        <div class="nk-trust__item"><i class="fas fa-receipt"></i><b>Fiyat günü değişmez</b><span>Fotoğraf ve parça listesine göre verilen fiyat taşınma günü aynı kalır.</span></div>
        <div class="nk-trust__item"><i class="fas fa-stairs"></i><b>Kat planı baştan</b><span>Asansör, merdiven ve araç yaklaşması fiyata baştan dahil.</span></div>
        <div class="nk-trust__item"><i class="fas fa-calendar-check"></i><b>Ay sonu yoğunluğu</b><span>Kira dönüşü haftalarına alışkınız; tarihi önceden planlıyoruz.</span></div>
      </div>
    </div>

{price_block}
    <section class="nk-section nk-section--tight">
      <div class="nk-wrap">
        <div class="nk-notice">
          <i class="fas fa-map-marked-alt"></i>
          <div>
            <h3>Hizmet bölgemiz: yalnızca Esenyurt ve Beylikdüzü</h3>
            <p>
              Evden eve nakliyat hizmetimiz <strong>sadece Esenyurt ve Beylikdüzü</strong> sınırları içinde ve bu iki ilçe arasında geçerlidir.
              Bu iki ilçenin dışındaki adreslere (Avcılar, Bağcılar, Sultangazi, Küçükçekmece, Büyükçekmece ve diğer ilçeler) taşıma yapmıyoruz.
              Lütfen teklif istemeden önce adresinizin bu iki ilçede olduğunu kontrol edin.
            </p>
          </div>
        </div>
      </div>
    </section>

    <section class="nk-section">
      <div class="nk-wrap">
        <h2><span class="nk-bar"></span>{n} evden eve nakliyat</h2>
        <p class="nk-lead">{m['intro']}</p>
      </div>
    </section>

    <section class="nk-section" style="padding-top:0;">
      <div class="nk-wrap">
        <h2><span class="nk-bar"></span>Taşımaya neler dahil?</h2>
        <p class="nk-lead">Fiyata dahil olan işler, talep üzerine ayrı fiyatlandırılan hizmetler ve kapsam dışındaki işler — hepsi baştan net.</p>
        <div class="nk-cards-2">
          <div class="nk-card">
            <h3><i class="fas fa-circle-check" style="color:#1faa53;"></i> Taşıma fiyatına dahil</h3>
            <p class="nk-hint">Aşağıdaki işler taşıma bedeline dahildir.</p>
            <ul class="nk-list nk-list--yes">
{inc}
            </ul>
          </div>
          <div class="nk-card nk-card--opt">
            <h3><i class="fas fa-circle-plus" style="color:#b57212;"></i> Talep üzerine — ayrı fiyat</h3>
            <p class="nk-hint">Bu hizmetleri istemek zorunda değilsiniz. İstediğinizde <strong>taşıma bedeline ek olarak</strong> ayrı hesaplanır ve taşınma gününden önce tutarı net olarak söylenir.</p>
            <ul class="nk-list nk-list--opt">
{opt}
            </ul>
          </div>
        </div>
        <div class="nk-card nk-card--no" style="margin-top:22px;">
          <h3><i class="fas fa-circle-minus" style="color:#98a2ae;"></i> Neler dahil değil?</h3>
          <p class="nk-hint">Bunları baştan yazıyoruz ki taşınma günü sürpriz olmasın. Aşağıdaki işler hizmet kapsamımızda değildir; paketlemeyi talep etmezseniz eşyalarınızın kutulanmış olması gerekir.</p>
          <ul class="nk-list nk-list--no">
{exc}
          </ul>
        </div>
      </div>
    </section>

    <section class="nk-section" style="background:#fff;border-top:1px solid #e3e8ee;border-bottom:1px solid #e3e8ee;">
      <div class="nk-wrap">
        <h2><span class="nk-bar"></span>Nasıl çalışıyoruz?</h2>
        <p class="nk-lead">Dört adım: fotoğraf, net fiyat, plan, taşıma.</p>
        <div class="nk-steps">
          <div class="nk-step"><div class="nk-step__n">1</div><b>Fotoğraf gönderin</b><span>Eşyaların ve dairenin fotoğraflarını ya da oda oda listeyi WhatsApp'tan iletin.</span></div>
          <div class="nk-step"><div class="nk-step__n">2</div><b>Aynı gün net fiyat</b><span>Hacim, kat ve mesafeye göre fiyatı aynı gün bildiriyoruz.</span></div>
          <div class="nk-step"><div class="nk-step__n">3</div><b>Günü planlayın</b><span>Taşınma gününü ve saati birlikte belirliyoruz; araç ve ekip ona göre ayrılıyor.</span></div>
          <div class="nk-step"><div class="nk-step__n">4</div><b>Biz taşıyoruz</b><span>Kendi aracımız ve ekibimizle kapıdan kapıya taşıma, yeni evde yerleştirme.</span></div>
        </div>
      </div>
    </section>

    <section class="nk-section">
      <div class="nk-wrap">
        <h2><span class="nk-bar"></span>Fiyatı ne belirler?</h2>
        <p class="nk-lead">Fiyat kişiye göre değil, şu beş kaleme göre hesaplanır.</p>
        <div class="nk-factors">
          <div class="nk-factor"><i class="fas fa-couch"></i><span>Eşya hacmi</span></div>
          <div class="nk-factor"><i class="fas fa-stairs"></i><span>Kat ve asansör durumu</span></div>
          <div class="nk-factor"><i class="fas fa-truck-ramp-box"></i><span>Araç yaklaşma mesafesi</span></div>
          <div class="nk-factor"><i class="fas fa-route"></i><span>Mesafe</span></div>
          <div class="nk-factor"><i class="fas fa-screwdriver-wrench"></i><span>Sökme-takma / paketleme</span></div>
        </div>
        <div class="nk-card" style="margin-top:18px;">
          <ul class="nk-list nk-list--yes">
{prc}
          </ul>
        </div>
      </div>
    </section>

    <section class="nk-section" style="padding-top:0;">
      <div class="nk-wrap">
        <h2><span class="nk-bar"></span>{n} bölgesinde taşıma — pratik notlar</h2>
{about}
      </div>
    </section>

{form_block}
{form_js}
    <section class="nk-section" style="background:#fff;border-top:1px solid #e3e8ee;border-bottom:1px solid #e3e8ee;">
      <div class="nk-wrap">
        <h2><span class="nk-bar"></span>{n} nakliyat — sık sorulan sorular</h2>
        <p class="nk-lead">En çok sorulan altı soru ve net cevapları.</p>
        <div class="nk-faq">
{faq_html}
        </div>
      </div>
    </section>

    <section class="nk-section">
      <div class="nk-wrap">
        <div class="nk-cta-band">
          <div>
            <h2>{n} içi taşınma için fiyat alın</h2>
            <p>Eşyalarınızın fotoğraflarını ve daire bilgisini WhatsApp ile gönderin; aynı gün net fiyat verelim.</p>
          </div>
          <div class="nk-cta-row">
            <a href="{wl}" target="_blank" rel="noopener" class="nk-btn nk-btn--wa"><i class="fab fa-whatsapp"></i> WhatsApp</a>
            <a href="tel:{TEL}" class="nk-btn nk-btn--gold"><i class="fas fa-phone"></i> {TEL_DISPLAY}</a>
          </div>
        </div>

        <h2 style="margin-top:46px;"><span class="nk-bar"></span>Diğer hizmetlerimiz</h2>
        <ul class="nk-links">
          <li><a href="/evden-eve-nakliyat-{other['slug']}">{other['name']} Evden Eve Nakliyat</a></li>
          <li><a href="/{m['slug']}-ikinci-el-esya-alim-satim">{n} İkinci El Eşya Alım Satım</a></li>
          <li><a href="/">Ana sayfa — tüm hizmet bölgeleri</a></li>
        </ul>

        <p class="nk-address">
          <b><i class="fas fa-map-marker-alt"></i> Mağaza adresimiz:</b> Mehterçeşme, Cumhuriyet Cd No:28, 34515 Esenyurt/İstanbul
        </p>
      </div>
    </section>
  </main>

  <div class="nk-sticky">
    <a href="{wl}" target="_blank" rel="noopener" class="s-wa"><i class="fab fa-whatsapp"></i> WhatsApp</a>
    <a href="tel:{TEL}" class="s-tel"><i class="fas fa-phone"></i> Hemen Ara</a>
  </div>


  <footer>
    <p><strong>SPOTÇU İSTANBUL</strong> — Medine Mobilya | {n} Evden Eve Nakliyat</p>
    <p><i class="fas fa-map-marker-alt"></i> Mehterçeşme, Cumhuriyet Cd No:28, 34515 Esenyurt/İstanbul</p>
    <p>© {datetime.date.today().year} Spotçu İstanbul (Medine Mobilya) | Tel: <a href="tel:{TEL}" style="color: inherit; text-decoration: underline;">{TEL_DISPLAY}</a> | WhatsApp: 05386467971</p>
    <p style="margin-top: 10px;">
      <a href="{FB}" target="_blank" rel="noopener" style="color:#fff;text-decoration:none;font-weight:bold;background:#1877f2;padding:6px 14px;border-radius:15px;display:inline-block;">
        <i class="fab fa-facebook"></i> Medine Mobilya Facebook Sayfası
      </a>
    </p>
  </footer>

  <a href="{wl}" class="floating-whatsapp" target="_blank" rel="noopener" aria-label="WhatsApp İletişim"><i class="fab fa-whatsapp"></i></a>

  <script src="/tracking.js" defer></script>
</body>
</html>
"""

# ---------------------------------------------------------------- ÇIKTI

def main():
    kept = set()
    for a in AREAS:
        fn = f"{a['slug']}-ikinci-el-esya-alim-satim.html"
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(page(a))
        kept.add(a["slug"])
        print("yazıldı:", fn)

    # nakliye sayfaları (yalnızca Esenyurt + Beylikdüzü)
    for m in MOVING:
        fn = f"evden-eve-nakliyat-{m['slug']}.html"
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(moving_page(m))
        print("yazıldı:", fn)

    # sitemap
    urls = [(f"{BASE}/", "1.0")]
    urls += [(f"{BASE}/{a['slug']}-ikinci-el-esya-alim-satim", "0.8") for a in AREAS]
    urls += [(f"{BASE}/evden-eve-nakliyat-{m['slug']}", "0.9") for m in MOVING]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, pr in urls:
        sm += ["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{TODAY}</lastmod>",
               "    <changefreq>monthly</changefreq>", f"    <priority>{pr}</priority>", "  </url>"]
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    print("yazıldı: sitemap.xml", len(urls), "url")

    # 301 hedefleri: hizmet verilmeyen ilçeler + bakirkoy (florya sayfası var)
    all_slugs = ["adalar","arnavutkoy","atasehir","avcilar","bahcelievler","bakirkoy","bayrampasa",
        "bagcilar","basaksehir","beykoz","beylikduzu","beyoglu","besiktas","buyukcekmece","esenler",
        "esenyurt","eyupsultan","fatih","florya","gaziosmanpasa","gungoren","kadikoy","kartal",
        "kagithane","kucukcekmece","maltepe","pendik","sancaktepe","sariyer","silivri","sultanbeyli",
        "sultangazi","tuzla","zeytinburnu","catalca","cekmekoy","umraniye","uskudar","sile","sisli"]
    removed = [s for s in all_slugs if s not in kept]
    lines = ["# Spotçu İstanbul — Netlify yönlendirmeleri",
             "# 1) Kaldırılan bölge sayfaları (hizmet verilmeyen ilçeler) -> ana sayfa",
             "/index.html  /  301!",
             "/index  /  301!"]
    for s in removed:
        lines.append(f"/{s}-ikinci-el-esya-alim-satim  /  301!")
        lines.append(f"/{s}-ikinci-el-esya-alim-satim.html  /  301!")
    lines += ["",
              "# 2) Kalan sayfalarda .html uzantısını kaldır (yinelenen URL sorunu)",
              "#    Netlify splat SONDA olmalı; '/*.html' deseni çalışmıyor -> tek tek yazıldı."]
    for s in kept:
        lines.append(f"/{s}-ikinci-el-esya-alim-satim.html  /{s}-ikinci-el-esya-alim-satim  301!")
    # nakliye sayfalarının .html kopyası -> temiz URL
    for m in MOVING:
        lines.append(f"/evden-eve-nakliyat-{m['slug']}.html  /evden-eve-nakliyat-{m['slug']}  301!")
    lines += ["",
              "# 3) Eski kısa URL biçimleri (/florya, /esenyurt ...) -> ilgili bölge sayfası",
              "#    Bu URL'ler 404 veriyordu (Search Console: \"Not found (404)\")."]
    for s in kept:
        lines.append(f"/{s}  /{s}-ikinci-el-esya-alim-satim  301!")
    lines.append("/catalca  /  301!")
    lines += ["",
              "# 4) Eski \"-alanlar\" URL biçimi -> ilgili bölge sayfası"]
    for s in kept:
        lines.append(f"/{s}-ikinci-el-esya-alanlar  /{s}-ikinci-el-esya-alim-satim  301!")
    open(os.path.join(OUT, "_redirects"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("yazıldı: _redirects (%d kaldırılan bölge)" % len(removed))

    headers = """/*
  Cache-Control: public, max-age=0, must-revalidate
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin

/images/*
  Cache-Control: public, max-age=31536000, immutable

/*.css
  Cache-Control: public, max-age=604800

/*.js
  Cache-Control: public, max-age=604800

/sitemap.xml
  Cache-Control: public, max-age=3600
"""
    open(os.path.join(OUT, "_headers"), "w", encoding="utf-8").write(headers)
    print("yazıldı: _headers")

if __name__ == "__main__":
    main()
