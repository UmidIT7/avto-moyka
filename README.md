# Shine avtomoyka — ishlaydigan MVP

Shine — 3 boksli avtomoyka uchun mijoz navbati va oldindan yozilishini, yuvuvchilar ishini hamda kunlik hisobni boshqaradigan Django ilovasi.

## Talablar

- Python 3.10 yoki yangiroq
- `requirements.txt` dagi Django

## O‘rnatish

Loyiha papkasida:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Windows PowerShell'da virtual muhitni faollashtirish:

```powershell
.venv\Scripts\Activate.ps1
```

Sayt: <http://127.0.0.1:8000/>  
Admin panel: <http://127.0.0.1:8000/admin/>

Admin hisobini ochish uchun `python manage.py createsuperuser` buyrug‘ini bajaring. Admin paneldan yuvuvchilar va ularning foizlarini boshqarish mumkin.

## PyCharm Run tugmasi

Loyihada `.run/Shine_Django_Server.run.xml` umumiy konfiguratsiyasi bor. PyCharm interpreteriga `requirements.txt` paketlarini o‘rnating, bir marta `python manage.py migrate` bajaring, so‘ng **Shine Django Server** konfiguratsiyasini tanlab **Run** (▶) tugmasini bosing. Server ishga tushadi va boshqaruv paneli brauzerda ochiladi.

## Demo ssenariysi

`python manage.py seed_demo` uchta yuvuvchi, bitta mijozning 4 ta yig‘ilgan pullik yuvishi va ikkita demo navbat yozuvini kiritadi. Buyruqni qayta ishlatish mavjud yozuvlarni ko‘paytirmaydi.

1. Boshqaruv panelida `Demo mijoz` (01 A 001 AA) yozuvini toping.
2. Holatini **Yakunlandi** qilib saqlang. Bu uning 5-chi pullik yuvishi hisoblanadi.
3. Doimiy mijozlar ro‘yxatida unga 1 ta bepul yuvish berilganini ko‘ring.
4. Shu telefon raqami (`+998900000001`) bilan yangi yuvish qo‘shib, **Mijoz bepul yuvishdan foydalanadi** belgisini tanlang.
5. Bepul yuvish yakunlangach tushum va yuvuvchi foizi hisobiga narx qo‘shilmaydi.

## TZ talablari va bajarilishi

- **3 ta boks, mashina va xizmat turlari:** yengil mashina, krossover, Damas/Labo; oddiy, kompleks, salon. Har bir yozuvda mijoz, xizmat, mashina, yuvuvchi, boks, narx, holat va vaqt saqlanadi.
- **Navbat va oldindan yozilish:** mijozni navbatga yoki sana/vaqtga yozish, holatini navbatda/yuvilmoqda/yakunlandi/bekor qilindi qilib yangilash.
- **Kunlik hisob va ish haqi:** yakunlangan yuvishlardan kunlik tushum; yuvuvchi uchun uning sozlangan foiziga ko‘ra ulush.
- **Sodiqlik qoidasi (serverda tekshiriladi):** bepul yuvish faqat mijozda berilgan bepul yuvish krediti bo‘lsa tanlanadi. Har beshinchi yakunlangan pullik yuvish bitta bepul kredit beradi; bepul yuvishlar bu hisobga kirmaydi.
- **Boshqaruv qismi:** navbat paneli va Django admin (`/admin/`) orqali yuvuvchilar, foizlar, mijoz kartalari va yuvishlar boshqariladi.
- **Namuna ma’lumotlari:** `seed_demo` management buyrug‘i bilan qo‘shiladi.

## Narxlar

Buyurtmada aniq tariflar berilmagani uchun MVP quyidagi vaqtinchalik tariflardan foydalanadi (`apps/views.py` dagi `PRICES`):

| Xizmat | Yengil (so‘m) | Krossover (so‘m) | Damas / Labo (so‘m) |
| --- | ---: | ---: | ---: |
| Oddiy | 30 000 | 40 000 | 35 000 |
| Kompleks | 50 000 | 60 000 | 55 000 |
| Faqat salon | 25 000 | 30 000 | 30 000 |

SQLite ishlatiladi (`db.sqlite3`); vaqt mintaqasi `Asia/Tashkent`.
