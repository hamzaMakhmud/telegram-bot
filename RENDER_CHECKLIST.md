# ⚡ RENDER-DA BOT DEPLOY QILISH - TEZKOR CHECKLIST

## 📋 DEPLOY QILISH QADAMLARI

### 1️⃣ GITHUB REPOSITORY YARATISH
- [ ] GitHub-da akkaunt yaratdim (https://github.com)
- [ ] Yangi repository yaratdim (`telegram-bot` nomi)
- [ ] Repository **PUBLIC** qildim
- [ ] Quyidagi fayllarni yukaldim:
  - [ ] `natija_bot_render.py`
  - [ ] `bot_requirements.txt`
  - [ ] `.gitignore`
  - [ ] `render.yaml`

### 2️⃣ RENDER AKKAUNT YARATISH
- [ ] Render-da akkaunt yaratdim (https://render.com)
- [ ] GitHub bilan ulanish qildim (Connections → Connect GitHub)
- [ ] Ruxsat berdim

### 3️⃣ BOT TOKEN TAYYORLASH
- [ ] BotFather-dan token oldim (@BotFather → /newbot)
- [ ] Token ko'rinishi: `1234567890:ABCDEfghijklmnopqrstuvwxyz...`
- [ ] Token-ni xavfsiz joyda saqladim

### 4️⃣ RENDER-DA DEPLOY QILISH

#### Step 1: Web Service yaratish
1. Render dashboard-ga kirgim
2. **New +** → **Web Service** tanladvim
3. GitHub repository-ni tanladvim (`telegram-bot`)
4. **Connect** bosadvim

#### Step 2: Sozlamalarni kiriting
1. **Name:** `natijalar-boti` (yoki o'zingiz xohlagan nom)
2. **Region:** `Oregon` (yoki qaysi joyda bo'lsa)
3. **Branch:** `main`
4. **Build Command:** 
   ```
   pip install -r bot_requirements.txt
   ```
5. **Start Command:** 
   ```
   python natija_bot_render.py
   ```
6. **Instance Type:** `Free`

#### Step 3: Environment Variable qo'shish (MUHIM! 🔐)
1. **Environment** qismiga oching
2. **Add Environment Variable** bosing
3. **Name:** `BOT_TOKEN`
4. **Value:** `1234567890:ABCDEfghijklmnopqrstuvwxyz...` (sizning token)
5. **Save** bosing

#### Step 4: Deploy qilish
1. **Create Web Service** bosing
2. Render deploy qilishni boshlaydi (2-3 daqiqa)
3. "**Your service is live**" ko'rsatilsa - **MUVAFFAQIYAT!** ✅

---

## ✅ DEPLOY QILINGANDAN SO'NG

### Test qilish:
- [ ] Telegram-da bot username-ni qidirib oldim
- [ ] Bot-ga `/start` yozadvim
- [ ] Tugmalar menyu paydo bo'ldi
- [ ] "Natija qo'shish" sinab ko'radvim

### Logs-ni tekshirish:
- [ ] Render dashboard-da service bosadvim
- [ ] **Logs** qismiga kirgim
- [ ] Bot-ning normal ishlagani ko'radvim (xato yo'q)

### Bot ishlayaptimi:
- [ ] `/start` javob berdi
- [ ] "Natija qo'shish" tugmasi ishlaradi
- [ ] Natija saqlandi
- [ ] Excel hisoboti yaratildi

---

## 🔄 KODNI O'ZGARTIRGANDA

1. **GitHub-da fayl o'zgarting** (or yangi versiya yuklang)
2. **Render avtomatik deploy qiladi** (1-2 daqiqa)
3. Bot yangi kod bilan ishga tushadi

---

## 🐛 MUAMMO BO'LSA

### Bot ishlamayapti:
1. Render logs-da xatolarni ko'ring
2. BOT_TOKEN to'g'ri ekanligini tekshiring
3. `bot_requirements.txt` formatini tekshiring
4. **Restart** bosib qayta ishga tushiring

### "NoneType" xatosi:
- BOT_TOKEN environment variable-ni qaytadan qo'ying
- Render-da Restart bosing

### "Connection refused":
- Internet ulanishingiz yaxshi ekanligini tekshiring
- Token to'g'riligini tekshiring

---

## 📁 GITHUB-DA BO'LISHI KERAK BO'LGAN FAYLLAR

```
telegram-bot/
├── natija_bot_render.py      ← MUHIM! natija_bot.py emas!
├── bot_requirements.txt
├── .gitignore
├── render.yaml
└── README.md (ixtiyoriy)
```

---

## 🎯 TUGADIGAN NARSALAR

✅ Bot 24/7 ishga tushadi
✅ Siz kompyuteringizni o'chira olasiz
✅ Hech pul to'lamasiz
✅ Render avtomatik qayta ishga tushiradi (agar to'xtasa)
✅ Faylni o'zgartirganda avtomatik yangilaniadi

---

## ⚠️ ESLATMA

- **Render Free Plan:**
  - ✅ 24/7 ishga tushadi
  - ✅ Bepul
  - ✅ Har oyda 750 soat ishlaydi
  - ⚠️ Inactivity-dan so'ng sleep rejimiga o'tadi (15 min)

- **Har doim activ bo'lish uchun:**
  - Render Cron jobs qo'llash mumkin
  - Yoki boshqa "keep-alive" xizmatdan foydalanish

---

## 📞 AGAR YORDAMGA KERAK BO'LSA

1. **Render Logs** ko'ring
2. **bot_requirements.txt** to'g'riligini tekshiring
3. **BOT_TOKEN** environment variable-ni qaytadan qo'ying
4. **Restart** bosing
5. **GitHub-da fayllarni qaytadan check** qiling

---

## 🎉 SHUNING BILAN BARCHASI TAYYORLIGANDA:

### BOT 24/7 ISHGA TUSHADI! 🚀

GitHub → Render → Telegram → ✅ MUVAFFAQIYAT!
