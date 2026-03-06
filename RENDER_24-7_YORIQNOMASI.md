# 🚀 RENDER-DA TELEGRAM BOT-NI 24/7 ISHGA TUSHIRISH

## RENDER NIMA?

Render - **Bepul** server platforma bo'lib:
- ✅ Bot 24/7 ishga tushadi
- ✅ Internet ulanish kerak emas (server u ishini boshqaradi)
- ✅ Bepul (hech pul to'lamasiz)
- ✅ GitHub bilan integratsiya

---

## 📋 KERAKLI NARSALAR

1. **GitHub akkaunt** (bepul) - https://github.com
2. **Render akkaunt** (bepul) - https://render.com
3. Sizning **Telegram Bot Token** (BotFather-dan)
4. 3 ta fayl:
   - `natija_bot.py`
   - `bot_requirements.txt`
   - `.gitignore` (ixtiyoriy)

---

## 🔑 1-QADAM: GITHUB REPOSITORY YARATISH

### 1.1 GitHub-ga kirsiz
1. https://github.com ga oching
2. Sign up (ro'yxatdan o'tasiz yoki login)
3. Email tasdiqlaysiz

### 1.2 Yangi Repository yaratish
1. GitHub-da **Create repository** (yoki **+** tugmasi)
2. Repository nomini kiritasiz: `telegram-bot` (yoki boshqa nom)
3. **Public** tanlaysiz
4. **Create repository** bosasiz

### 1.3 Fayllarni yuklash

**Usuli 1: GitHub Web-saytida**
1. Repository-ga kirsiz
2. **Add file** → **Upload files** bosasiz
3. Shunday fayllarni yuklaysiz:
   - `natija_bot.py`
   - `bot_requirements.txt`

**Usuli 2: Git orqali (Advanced)**
```bash
# Git o'rnatib bo'lgan bo'lsa
git clone https://github.com/YOUR_USERNAME/telegram-bot.git
cd telegram-bot

# Fayllarni o'tkazasiz (natija_bot.py, bot_requirements.txt)

git add .
git commit -m "Initial commit"
git push origin main
```

---

## 🌐 2-QADAM: RENDER-GA KIRSIZ

### 2.1 Render akkaunt yaratish
1. https://render.com ga oching
2. **Sign up** bosasiz
3. GitHub bilan login qilsangiz sodda (yoki email bilan)
4. Email tasdiqlaysiz

### 2.2 GitHub bilan ulanish
1. Render dashboard-da kirging
2. Sozlamalar (Settings) → **Connections**
3. **Connect GitHub** bosasiz
4. Ruxsat bersiz (Authorize)

---

## ⚙️ 3-QADAM: BOT-NI RENDER-DA DEPLOY QILISH

### 3.1 Yangi Service yaratish
1. Render dashboard-da **New +** bosasiz
2. **Web Service** tanlaysiz
3. GitHub repository-ni tanlaysiz (`telegram-bot`)
4. **Next** bosasiz

### 3.2 Sozlamalarni to'ldirish

**Service nomini kiritasiz:**
```
natijalar-boti
```

**Build Command:**
```bash
pip install -r bot_requirements.txt
```

**Start Command:**
```bash
python natija_bot.py
```

**Instance Type:**
- Bepul: `Free` tanlaysiz

### 3.3 Environment Variables qo'shish (MUHIM! 🔑)

1. **Environment** qismiga kirsiz
2. **Add Environment Variable** bosasiz

**Variable 1:**
- **Name:** `BOT_TOKEN`
- **Value:** `7894567123:AAHk1234567890abcdefghijklmnopqrst` (sizning token)

**Save** bosasiz

### 3.4 Deploy qilish
1. **Create Web Service** bosasiz
2. Render deploy qilishni boshlaydi (1-2 daqiqa)
3. **"Your service is live"** ko'rsatilsa - **TAYYOR!** ✅

---

## 🔐 KERAKLI O'ZGARTIRISHLAR `natija_bot.py` DA

GitHub-ga yuklashdan oldin, `natija_bot.py` faylida token-ni **environment variable** qilib o'zgarting:

### ESKI VERSIYA (❌ XATO):
```python
BOT_TOKEN = "7894567123:AAHk1234567890abcdefghijklmnopqrst"
```

### YANGI VERSIYA (✅ TO'G'RI):
```python
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
```

Shunday o'zgarish qilib, GitHub-ga yuklang va qayta deploy qiling.

---

## 📊 4-QADAM: TEST QILISH

### Bot ishlayaptimi tekshirish:
1. Telegram-da bot username-ni qidirsiz
2. `/start` yozasiz
3. Tugmalar menyu paydo bo'lsa - **MUVAFFAQIYAT!** 🎉

### Render-da logs ko'rish:
1. Render dashboard-da service-ni bosasiz
2. **Logs** qismiga kirsiz
3. Bot-ning harakatlarini ko'rasiz (xatolar yoki muvaffaqiyat)

---

## 🔄 5-QADAM: BOT KODINI O'ZGARTIRGANDA

Agar `natija_bot.py` yoki boshqa fayllarni o'zgartirsangiz:

1. **GitHub-da faylni o'zgarting** (yoki yangi versiya yuklang)
2. Render **avtomatik** deploy qiladi (1-2 daqiqa)
3. Bot yangi kod bilan ishga tushadi

---

## ✅ COMPLETE FAYLLAR STRUKTURA

```
telegram-bot/
├── natija_bot.py
├── bot_requirements.txt
└── README.md (ixtiyoriy)
```

### `natija_bot.py` (RANG OCHANGLARI):
```python
import os  # ← QOSHING

BOT_TOKEN = os.getenv("BOT_TOKEN")  # ← SHUNDAY QILING

# QOLGAN KOD SHUNGA O'XSHASH
```

### `bot_requirements.txt`:
```
pyTelegramBotAPI==4.14.0
openpyxl==3.10.1
```

---

## 🐛 MUAMMOLARNI HAL QILISH

### Bot ishlamayapti (logs-da xatolar):

**Agar "NoneType" xatosi bo'lsa:**
- BOT_TOKEN environment variable-ni to'g'ri qo'yganligingizni tekshiring
- Render-da qayta deploy qiling

**Agar "Connection refused" bo'lsa:**
- Internet ulanishingiz yaxshi ekanligini tekshiring
- Token to'g'riligini tekshiring

**Agar "ModuleNotFoundError" bo'lsa:**
- `bot_requirements.txt` to'g'ri formatda ekanligini tekshiring
- Build Command to'g'ri ekanligini tekshiring

---

## 💡 MASLAHAT

### Render free plan:
- ✅ 24/7 ishga tushadi
- ✅ Har 15 daqiqada "ping" qiladi (har doim yashinda)
- ⚠️ Agar 15 daqiqa ishlatilmasa - "sleep" rejimiga o'tadi
- ⚠️ Har oyda 750 soat ishlaydi (free plan uchun yetarli)

### Bot har doim activ bo'lishi uchun:
- Bot activity ko'rish uchun Render Cron jobs ishlatib bo'ladi
- Yoki boshqa "keep-alive" xizmatdan foydalanish

---

## 🔗 FOYDALANUVCHI LINKS

- **Render**: https://render.com
- **GitHub**: https://github.com
- **BotFather**: `@BotFather` (Telegram)

---

## 📌 XULOSA

**QADAMLAR:**
1. ✅ GitHub akkaunt yaratish
2. ✅ Repository yaratib fayllarni yuklash
3. ✅ Render akkaunt yaratish
4. ✅ GitHub bilan ulanish
5. ✅ Web Service yaratish
6. ✅ BOT_TOKEN environment variable qo'shish
7. ✅ Deploy qilish
8. ✅ Telegram-da test qilish

**BARCHASI TAYYORLIGANDA:**
- Bot **24/7 ishga tushadi** 🚀
- Siz hech narsa qilmasangiz ham ishlaydi
- Faylni o'zgartirganda avtomatik yangilaniadi

---

## ⚡ TEZKOR CHECKLIST

- [ ] GitHub-da repo yaratdim
- [ ] Fayllarni GitHub-ga yukladim
- [ ] `natija_bot.py` da `os.getenv("BOT_TOKEN")` qildim
- [ ] Render-da Web Service yaratdim
- [ ] BOT_TOKEN environment variable qo'shdim
- [ ] Deploy qildim
- [ ] Telegram-da bot `/start` bilan sinab ko'rdim
- [ ] Logs-da xatolar yo'qligini tekshirdim

✅ **HAMMASI TAYYOR!**

---

## 📞 QOSHIMCHA YORDAM

Agar qandaydir muammo bo'lsa:

1. **Render Logs** ko'ring (xatoning sababi ko'rinadi)
2. **bot_requirements.txt** to'g'riligini tekshiring
3. **BOT_TOKEN** environment variable-ni qayta qo'ying
4. **Restart** bosib qayta ishga tushiring

**🎉 Siz tayyor! Bot 24/7 ishlayapti!**
