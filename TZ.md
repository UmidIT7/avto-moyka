# Shine avtomoyka — texnik topshiriq (TZ)

**Holat:** MVP uchun dastlabki loyiha. Narxlar, ish vaqti, bron davomiyligi va ayrim qoidalar buyurtmachi javoblaridan keyin tasdiqlanadi.

## 1. Loyiha maqsadi va muammo

Shine avtomoykada 3 ta boks ishlaydi. Dam olish kunlari navbat uzayib, ayrim mijozlar kutmay ketib qoladi. Tizim mijozlarga oldindan vaqt band qilish, menejerga esa navbat va bokslarni tartibli boshqarish imkonini beradi.

Tizim har bir yuvish va tushumni qayd qiladi, yuvuvchining foiz ulushini hisoblaydi hamda doimiy mijozga har 5 ta pullik yuvishdan keyin bitta bepul yuvish beradi.

## 2. Foydalanuvchi rollari va huquqlari

| Rol | Huquqlar |
| --- | --- |
| **Menejer / egasi** | Tizimga kirish; bron va kelgan mijozni navbatga qo‘shish; bronni tasdiqlash, bekor qilish yoki boshqa vaqtga ko‘chirish; yuvuvchi va boks biriktirish; yuvuvchilar, foizlar va tariflarni boshqarish; kunlik tushum va yuvuvchi ulushini ko‘rish. |
| **Yuvuvchi** | O‘ziga biriktirilgan yuvishlarni ko‘rish; ishni “Yuvilmoqda” va “Yakunlandi” holatiga o‘tkazish. Narx, tarif, boks, foiz yoki boshqa yuvuvchining ishini o‘zgartira olmaydi. |
| **Mijoz** | MVPda akkauntsiz bron shaklini yuborish va bron raqamini olish. Bekor qilish yoki o‘zgartirish uchun menejer ko‘rsatgan aloqa kanalidan foydalanadi. Boshqa mijozlar ma’lumotini ko‘rmaydi. |

Menejer va yuvuvchi shaxsiy login bilan kiradi. Mijozning ochiq bron shakli faqat bron uchun kerakli aloqa va avtomobil ma’lumotlarini oladi.

## 3. Funksional talablar — user storylar

- **Mijoz sifatida** men xizmat, mashina turi va bo‘sh vaqtni tanlab oldindan bron qila olishim kerak, shunda navbatda uzoq kutmayman.
- **Mijoz sifatida** men bron tasdiqlangani haqida bron raqami va ekrandagi xabarni olishim kerak.
- **Menejer sifatida** men telefon, avtomobil raqami, xizmat va vaqt bo‘yicha mijozni navbatga qo‘sha olishim kerak.
- **Menejer sifatida** men tasdiqlangan bronlarni, navbatni va 3 ta boks holatini panelda ko‘rishim kerak.
- **Menejer sifatida** men yuvish uchun yuvuvchi va bo‘sh boksni belgilab, yuvish tugagach buyurtmani yopishim kerak.
- **Menejer sifatida** men yuvuvchilar, foiz ulushi va xizmat/mashina bo‘yicha tariflarni boshqarishim kerak.
- **Menejer sifatida** men kunlik tushum, yakunlangan yuvishlar va har yuvuvchiga hisoblangan ulushni ko‘rishim kerak.
- **Yuvuvchi sifatida** men o‘zimga biriktirilgan mashinalarni ko‘rib, yuvish boshlanganini va tugaganini belgilashim kerak.
- **Yuvuvchi sifatida** men boshqa xodimning buyurtmalarini yoki moliyaviy sozlamalarni o‘zgartira olmasligim kerak.
- **Doimiy mijoz sifatida** men har beshinchi pullik yuvishdan keyin bepul yuvish kreditini olib, keyingi buyurtmada ishlata olishim kerak.

## 4. Ma’lumotlar modeli

| Entity | Muhim maydonlar | Bog‘lanish va cheklovlar |
| --- | --- | --- |
| **User** | login, parol xeshi, rol, faol | Menejer yoki yuvuvchi roli. Yuvuvchi profili bilan 1:1 bog‘lanadi. |
| **Employee** | user, ism, telefon, foiz, faol | Bir yuvuvchiga bitta user. Foiz 0–100 oralig‘ida. |
| **Customer** | ism, normallashtirilgan telefon, yaratilgan vaqt | Bitta mijozda bir nechta avtomobil va buyurtma bo‘lishi mumkin. Telefon bo‘yicha sodiqlik hisobi yuritiladi. |
| **Vehicle** | customer, davlat raqami, mashina toifasi | Mijozga tegishli. Toifalar: yengil, krossover, Damas/Labo. Davlat raqami tekshirilib, dublikatlar ogohlantiriladi. |
| **Service** | nom, faol | Oddiy, kompleks, faqat salon. |
| **Tariff** | service, mashina toifasi, narx, davomiylik, faol | Xizmat + mashina toifasi uchun bitta faol tarif. Narx manfiy bo‘lmaydi. Bron yaratilganda amaldagi narx buyurtmaga nusxalanadi. |
| **WashBox** | boks raqami, faol | Boks raqami 1–3 oralig‘ida va takrorlanmaydi. |
| **WashOrder** | customer, vehicle, service, employee, box, bron vaqti, holat, narx nusxasi, bepul belgisi, yaratilgan/yakunlangan vaqt | Mijoz va xizmat majburiy. Buyurtmada bron vaqtidagi narx hamda yakunlash vaqtidagi foiz nusxasi saqlanadi. Bepul yuvish narxi 0. |
| **LoyaltyAccount** | customer, pullik yuvishlar sanog‘i, mavjud/ishlatilgan bepul kreditlar | Har mijoz uchun bitta hisob. Kreditlar tranzaksiya doirasida yangilanadi. |
| **LoyaltyTransaction** | account, wash order, turi (`earned`, `redeemed`, `restored`), vaqt | Bonus berish, ishlatish yoki bekor qilingan bron uchun tiklash auditi. Bitta buyurtma uchun bir xil amal takrorlanmaydi. |

**Bog‘lanishlar:** `Customer 1—N Vehicle`, `Customer 1—N WashOrder`, `Service 1—N Tariff`, `WashBox 1—N WashOrder`, `Employee 1—N WashOrder`, `Customer 1—1 LoyaltyAccount`, `WashOrder 1—N LoyaltyTransaction`.

## 5. Ekranlar va API endpointlar

**Ekranlar:**

1. **Ochiq bron shakli:** ism/telefon, avtomobil raqami va toifasi, xizmat, bo‘sh sana-vaqt; muvaffaqiyatda bron raqami.
2. **Menejer paneli:** bugungi navbat, tasdiqlangan bronlar, 3 boks holati, mijoz qo‘shish, xodim biriktirish va kunlik jamlanma.
3. **Yuvuvchi paneli:** faqat o‘ziga tayinlangan ishlar; holatni “Yuvilmoqda” / “Yakunlandi” qilish.
4. **Hisobot:** sana bo‘yicha tushum, pullik/bepul yuvishlar, yuvuvchi va uning foiz ulushi.
5. **Sozlamalar:** xodimlar, foizlar, xizmatlar va tariflar.

DRF API ishlatilsa, MVP endpointlari:

| Method | Endpoint | Huquq / vazifa |
| --- | --- | --- |
| `GET` | `/api/availability?date=YYYY-MM-DD` | Ochiq; bo‘sh vaqtlarni ko‘rsatadi. |
| `POST` | `/api/bookings` | Ochiq; bron yaratadi va boks-vaqt to‘qnashuvini tekshiradi. |
| `GET` | `/api/manager/dashboard?date=YYYY-MM-DD` | Menejer; navbat, bokslar va kunlik jamlanma. |
| `POST` | `/api/manager/washes` | Menejer; kelgan mijozni navbatga qo‘shadi. |
| `PATCH` | `/api/manager/bookings/{id}` | Menejer; bronni tasdiqlash, ko‘chirish yoki bekor qilish. |
| `PATCH` | `/api/manager/washes/{id}/assignment` | Menejer; yuvuvchi va boksni biriktirish. |
| `GET` | `/api/washer/washes` | Yuvuvchi; faqat o‘ziga biriktirilgan ishlar. |
| `PATCH` | `/api/washer/washes/{id}/status` | Yuvuvchi; ruxsat etilgan holatni yangilash. |
| `GET` | `/api/manager/reports/daily?date=YYYY-MM-DD` | Menejer; tushum va ish haqi ulushlari. |
| `GET/POST/PATCH` | `/api/manager/employees`, `/api/manager/tariffs` | Menejer; xodim va tarif sozlamalari. |

## 6. Biznes qoidalari va cheklovlar

1. Avtomoykada bir vaqtda ko‘pi bilan **3 ta faol boks** ishlaydi.
2. Bir boksda vaqt oralig‘i ustma-ust tushadigan ikkita tasdiqlangan bron bo‘lmaydi. Bron davomiyligi tarifga bog‘lanadi; boshlang‘ich davomiylik buyurtmachi tasdig‘idan keyin belgilanadi.
3. Bron yaratilganda xizmat va mashina toifasiga mos tarif olinib, buyurtmada saqlanadi. Tarif keyin o‘zgarsa, oldingi buyurtma narxi o‘zgarmaydi.
4. Holatlar: `Yangi bron → Tasdiqlandi → Navbatda → Yuvilmoqda → Yakunlandi`. Menejer bronni `Bekor qilindi` yoki `Kelmagan` qilishi mumkin. Rolga mos bo‘lmagan o‘zgarish rad qilinadi.
5. **Sodiqlik:** faqat `Yakunlandi` holatidagi pullik yuvish sanaladi. Har 5 ta pullik yuvishda 1 ta bepul kredit beriladi; bepul yuvish hisobga kirmaydi. Bekor qilingan yuvish sanalmaydi.
6. Bepul yuvishni faqat foydalanilmagan kredit mavjud bo‘lsa bron qilish mumkin. Faol bepul bron krediti band qiladi; bron bekor bo‘lsa kredit qaytariladi, yuvish yakunlanganda sarflanadi. Takroriy status so‘rovi bonusni qayta bermaydi.
7. **Kunlik tushum** — shu kuni yakunlangan pullik buyurtmalar narxlari yig‘indisi. Bepul yuvish tushumi 0.
8. **Yuvuvchi ulushi (taxmin):** pullik, yakunlangan buyurtma narxi × shu buyurtmaga saqlangan foiz / 100. Bepul buyurtmaga foiz yozilmaydi.
9. Telefon raqami saqlashdan oldin normallashtiriladi; har mijozda bitta sodiqlik hisobi bor. Tarif va foizni faqat menejer boshqaradi.
10. Sana-vaqt `Asia/Tashkent` mintaqasida yuritiladi. Shaxsiy telefon va avtomobil ma’lumotlari faqat vakolatli foydalanuvchilarga ko‘rsatiladi.

## 7. MVP chegarasi

**MVPda:** ochiq bron shakli va bo‘sh vaqtlarni ko‘rish; menejerning bronni tasdiqlashi va kelgan mijozni navbatga qo‘shishi; boks to‘qnashuvini tekshirish; yuvuvchiga topshiriq berish; statuslar; tarif asosida narx; kunlik tushum va foiz ulushi; 5 pullik yuvishdan keyingi bepul kredit; rollar; demo ma’lumot.

**Keyingi bosqichda:** SMS/Telegram tasdiq va eslatma; online to‘lov; mijoz profili va bronni o‘zi tahrirlashi; Excel/PDF eksport; ko‘p filial; mobil ilova; batafsil o‘zgarishlar auditi.

**MVPdan tashqari:** buxgalteriya va soliq hujjatlari, kimyoviy vositalar ombori, ish haqi to‘lash, kassa integratsiyasi.

## 8. Texnologiya steki va tanlov sababi

- **Django:** loyiha allaqachon Django’da; autentifikatsiya, ORM va admin paneli bor. MVPni bitta server ilovasida tez qurish mumkin.
- **Django Templates + HTML/CSS:** boshqaruv ekranlari uchun alohida frontend serverini talab qilmaydi. Mobilga mos web ko‘rinish yaratiladi.
- **Django REST Framework:** mobil ilova yoki mustaqil frontend kerak bo‘lganda API qo‘shish uchun; MVPning birinchi versiyasida majburiy emas.
- **SQLite lokal/demo, PostgreSQL ishga chiqarishda:** SQLite boshlashni soddalashtiradi; parallel bron va bir nechta xodim uchun PostgreSQL tavsiya etiladi.
- **Django ORM va migratsiyalar:** entity bog‘lanishlarini va model o‘zgarishlarini boshqaradi.
- **Asia/Tashkent:** mahalliy bron va kunlik hisobot sanalariga mos.

## 9. Buyurtmachiga aniqlashtiruvchi savollar

1. Har xizmat va mashina toifasi uchun aniq narx qancha? Tariflarni kim o‘zgartiradi?
2. Har bir xizmat/mashina toifasi o‘rtacha necha daqiqa oladi? Bronlar necha daqiqalik qadam bilan ochiladi?
3. Ish kunlari va soatlari qanday? Tanaffus va dam olish kuni bormi?
4. Ochiq bron avtomatik tasdiqlansinmi yoki menejer tasdiqlaydimi? Bekor qilish muddati qanday?
5. Bron tasdig‘i va eslatma SMS, Telegram yoki boshqa kanal orqali yuborilsinmi?
6. Har 5 ta yuvish sanog‘iga chegirmali yuvish ham kiradimi yoki faqat to‘liq to‘langan yuvishlarmi?
7. Bepul yuvish qaysi xizmat va mashina toifasiga amal qiladi?
8. Yuvuvchi ulushi faqat xizmat narxidan hisoblanadimi? Chegirmali va bepul yuvishga foiz beriladimi?
9. Boks va yuvuvchini menejer tanlaydimi yoki tizim bo‘sh joyni avtomatik belgilaydimi?
10. Yuvuvchi faqat o‘ziga biriktirilgan ishlarni ko‘rsinmi? Egasi va menejer huquqlarini ajratish kerakmi?
11. Bron berishda telefon raqamini SMS kod bilan tasdiqlash kerakmi? Avtomobil raqami majburiymi?
12. Kunlik hisobotdan tashqari hafta/oy hisoboti va Excel/PDF eksport kerakmi?

## Qabul mezonlari

- Menejer mijozni mashina va xizmat tarifiga mos narxda navbatga qo‘sha oladi.
- Mijoz bo‘sh vaqtga bron yuboradi; band boks-vaqt oralig‘idagi takroriy tasdiqlangan bron rad etiladi.
- Yuvuvchi faqat o‘ziga biriktirilgan yuvishni yakunlay oladi.
- Beshinchi pullik yuvish yakunlanganda bitta bepul kredit beriladi; takroriy status yuborish kreditni ko‘paytirmaydi.
- Kredit bo‘lmasa bepul yuvish bron qilinmaydi; bekor qilishda band kredit qaytariladi.
- Kunlik tushum va yuvuvchi ulushi yakunlangan buyurtmadagi narx/foiz nusxalari asosida chiqadi.
