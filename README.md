# English for Medical Students 🏥📚

Tibbiyot talabalari uchun maxsus ishlab chiqilgan interaktiv ingliz tili o'rganish platformasi.

![Platform Preview](https://via.placeholder.com/800x400/2aa3ff/ffffff?text=English+for+Medical+Students)

## 🌟 Xususiyatlar

### 📖 O'quv tarkibi
- **15 ta mavzu** - To'liq tuzilgan o'quv dasturi
- **100+ topshiriq** - Turli xil interaktiv mashqlar
- **500+ so'z** - Tibbiy lug'at
- **Video darslar** - QR-kod orqali video materiallar

### 🤖 AI Baholash
- Tarjimani tekshirish
- Speaking baholash (Whisper + GPT-4)
- Writing baholash
- Sinonimlarni tekshirish
- Savol-javob baholash

### 🎮 Gamifikatsiya
- **Ballar (XP)** - Har bir topshiriq uchun ball
- **Darajalar** - 500 XP = 1 daraja
- **Streaklar** - Har kunlik o'rganish uchun bonus
- **Yutuqlar (Badges)** - Turli maqsadlarga erishish
- **Reyting** - Boshqa talabalar bilan raqobat

### 📱 Adaptiv dizayn
- Barcha qurilmalarda ishlaydi
- Zamonaviy UI/UX
- Tez va responsive

## 🛠 Texnologiyalar

### Backend
- Django 5.0
- Django REST Framework
- JWT Authentication
- OpenAI API (GPT-4, Whisper)
- SQLite / PostgreSQL

### Frontend
- React 18
- Vite
- Tailwind CSS
- Framer Motion
- Zustand (State Management)
- React Router DOM

## 🚀 O'rnatish

### Backend

```bash
cd backend

# Virtual environment yaratish
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows

# Kutubxonalarni o'rnatish
pip install -r requirements.txt

# .env faylini sozlash
cp .env.example .env
# .env faylini tahrirlang va OPENAI_API_KEY ni qo'shing

# Migratsiyalar
python manage.py makemigrations
python manage.py migrate

# Superuser yaratish
python manage.py createsuperuser

# Boshlang'ich ma'lumotlarni yuklash
python manage.py shell < seed_data.py

# Serverni ishga tushirish
python manage.py runserver
```

### Frontend

```bash
cd frontend

# Kutubxonalarni o'rnatish
npm install

# Development serverni ishga tushirish
npm run dev

# Production build
npm run build
```

## 📁 Loyiha strukturasi

```
english-medical-platform/
├── backend/
│   ├── api/
│   │   ├── models.py      # Ma'lumotlar modellari
│   │   ├── views.py       # API endpoints
│   │   ├── serializers.py # Ma'lumot serializatsiyasi
│   │   ├── services.py    # AI baholash servislari
│   │   ├── urls.py        # URL marshrutlari
│   │   └── admin.py       # Admin panel sozlamalari
│   ├── config/
│   │   ├── settings.py    # Django sozlamalari
│   │   └── urls.py        # Asosiy URL'lar
│   ├── manage.py
│   ├── requirements.txt
│   └── seed_data.py       # Boshlang'ich ma'lumotlar
│
└── frontend/
    ├── src/
    │   ├── components/    # React komponentlar
    │   ├── pages/         # Sahifalar
    │   ├── store/         # Zustand store
    │   ├── services/      # API servislar
    │   ├── App.jsx
    │   └── main.jsx
    ├── public/
    ├── index.html
    ├── package.json
    ├── vite.config.js
    └── tailwind.config.js
```

## 📚 API Endpoints

### Authentication
- `POST /api/token/` - JWT token olish
- `POST /api/token/refresh/` - Token yangilash
- `POST /api/register/` - Ro'yxatdan o'tish

### Users
- `GET /api/profile/` - Profil ma'lumotlari
- `PATCH /api/profile/` - Profil yangilash
- `GET /api/dashboard/` - Dashboard statistikasi

### Units & Tasks
- `GET /api/units/` - Mavzular ro'yxati
- `GET /api/units/:id/` - Mavzu tafsilotlari
- `POST /api/units/:id/start/` - Mavzuni boshlash
- `POST /api/units/:id/complete/` - Mavzuni tugatish
- `GET /api/tasks/` - Topshiriqlar
- `GET /api/tasks/:id/` - Topshiriq tafsilotlari
- `POST /api/tasks/:id/submit/` - Javoblarni yuborish

### Other
- `GET /api/vocabulary/` - Lug'at
- `GET /api/idioms/` - Idiomalar
- `GET /api/leaderboard/` - Reyting
- `GET /api/news/` - Yangiliklar
- `POST /api/contact/` - Bog'lanish formasi
- `POST /api/ai-evaluate/` - AI baholash

## 🎯 Topshiriq turlari

1. **Fill in the blanks** - Gap to'ldirish
2. **Identify tense** - Zamonni aniqlash
3. **Crossword** - Krossvord
4. **Verb forms** - Fe'l shakllari
5. **Translation** (AI) - Tarjima
6. **Vocabulary** - Lug'at
7. **Matching** - Moslashtirish
8. **Insert words** - So'z qo'yish
9. **Synonyms** (AI) - Sinonimlar
10. **Conversation** (AI) - Suhbat savollari
11. **Speaking** (AI) - 2 daqiqa gapirish
12. **Writing** (AI) - Yozuv
13. **Video retelling** (AI) - Video qayta hikoya

## 👤 Muallif

**S.Dj.Mukhamedjanova**
- Ingliz tili o'qituvchisi
- Buxoro Davlat Texnika Universiteti tomonidan tasdiqlangan (30.03.2024, №11)

## 📄 Litsenziya

MIT License

---

Savollar yoki takliflar uchun: info@efms.uz
