import telebot
from telebot import types
import sqlite3
from datetime import datetime
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import os

# Bot token - Render-da environment variable-dan o'qish
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    print("❌ BOT_TOKEN environment variable o'rnatilmagan!")
    exit()

bot = telebot.TeleBot(BOT_TOKEN)

# Database sozlamasi
DB_FILE = "results_database.db"

def init_database():
    """Database va jadvallarni yaratish"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Natijalar jadvali
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            student_name TEXT,
            math INTEGER,
            english INTEGER,
            education INTEGER,
            average REAL,
            percentage REAL,
            created_date TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

def add_result(user_id, student_name, math, english, education):
    """Natija qo'shish"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    try:
        math = int(math)
        english = int(english)
        education = int(education)
        
        # Validate qimmatlar 0-100 oralig'ida bo'lishi kerak
        if not (0 <= math <= 100 and 0 <= english <= 100 and 0 <= education <= 100):
            return False, "❌ Baholar 0-100 oralig'ida bo'lishi kerak!"
        
        # O'rtacha hisobla
        average = (math + english + education) / 3
        
        # Foiz hisobla
        percentage = average
        
        cursor.execute('''
            INSERT INTO results (user_id, student_name, math, english, education, average, percentage, created_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (user_id, student_name, math, english, education, average, percentage, 
              datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
        
        conn.commit()
        conn.close()
        
        return True, f"✅ {student_name} natijasi saqlandi!\n\nMatematika: {math}\nIngliz tili: {english}\nTarbiya: {education}\n\n📊 O'rtacha: {average:.2f}\n📈 Foiz: {percentage:.2f}%"
    
    except ValueError:
        return False, "❌ Baholar raqam bo'lishi kerak!"
    except Exception as e:
        return False, f"❌ Xato: {str(e)}"

def get_user_results(user_id):
    """Foydalanuvchining barcha natijalarini olish"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, student_name, math, english, education, average, percentage, created_date 
        FROM results 
        WHERE user_id = ? 
        ORDER BY created_date DESC
    ''', (user_id,))
    
    results = cursor.fetchall()
    conn.close()
    
    return results

def delete_result(result_id):
    """Natijani o'chirish"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM results WHERE id = ?', (result_id,))
    conn.commit()
    conn.close()

def create_excel_report(user_id):
    """Excel hisobot yaratish"""
    results = get_user_results(user_id)
    
    if not results:
        return None
    
    wb = Workbook()
    sheet = wb.active
    sheet.title = "Natijalar"
    
    # Stil sozlamasi
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    result_fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
    result_font = Font(bold=True, color="FFFFFF", size=11)
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # Sarlavha
    sheet['A1'] = "O'QUVCHI NATIJALARINING HISOBOTI"
    sheet['A1'].font = Font(bold=True, size=14, color="0066CC")
    sheet.merge_cells('A1:G1')
    sheet['A1'].alignment = Alignment(horizontal='center', vertical='center')
    sheet.row_dimensions[1].height = 25
    
    # Jadval sarlavhalari
    headers = ['#', "O'quvchi F.I.O", "Matematika", "Ingliz tili", "Tarbiya", "O'rtacha", "Foiz (%)"]
    for col, header in enumerate(headers, 1):
        cell = sheet.cell(row=3, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', vertical='center')
        cell.border = border
    
    # Ma'lumotlarni qo'shish
    for idx, result in enumerate(results, 1):
        row = 3 + idx
        sheet.cell(row=row, column=1).value = idx
        sheet.cell(row=row, column=2).value = result[1]  # student_name
        sheet.cell(row=row, column=3).value = result[2]  # math
        sheet.cell(row=row, column=4).value = result[3]  # english
        sheet.cell(row=row, column=5).value = result[4]  # education
        sheet.cell(row=row, column=6).value = result[5]  # average
        sheet.cell(row=row, column=7).value = f"{result[6]:.2f}%"
        
        # Formatlash
        for col in range(1, 8):
            cell = sheet.cell(row=row, column=col)
            cell.border = border
            cell.alignment = Alignment(horizontal='center', vertical='center')
            
            if col == 7:  # Foiz ustuni
                cell.fill = result_fill
                cell.font = result_font
            
            if col >= 3 and col <= 5:  # Baholar
                cell.number_format = '0'
            elif col == 6:  # O'rtacha
                cell.number_format = '0.00'
    
    # Ustun kengligi
    sheet.column_dimensions['A'].width = 5
    sheet.column_dimensions['B'].width = 20
    sheet.column_dimensions['C'].width = 15
    sheet.column_dimensions['D'].width = 15
    sheet.column_dimensions['E'].width = 15
    sheet.column_dimensions['F'].width = 15
    sheet.column_dimensions['G'].width = 15
    
    # Faylni saqlash
    file_path = f"natija_hisoboti_{user_id}.xlsx"
    wb.save(file_path)
    
    return file_path

# /start komandasi
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    init_database()
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("➕ Natija qo'shish")
    btn2 = types.KeyboardButton("📋 Barcha natijalar")
    btn3 = types.KeyboardButton("📊 Excel hisoboti")
    btn4 = types.KeyboardButton("ℹ️ Bot haqida")
    
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    
    welcome_text = """
👋 Assalomu alaykum!

Ben sizning o'quvchi natijalarini hisoblaydigan botingizman! 📊

Mening imkoniyatlarim:
✅ O'quvchi natijalarini kiritish
✅ Avtomatik foiz hisoblash
✅ Barcha natijalarni ko'rish
✅ Excel hisoboti yaratish

Quyidagi tugmalardan foydalaning:
    """
    
    bot.send_message(user_id, welcome_text, reply_markup=markup)

# Natija qo'shish
@bot.message_handler(func=lambda message: message.text == "➕ Natija qo'shish")
def add_result_start(message):
    msg = bot.send_message(
        message.chat.id,
        "👨‍🎓 O'quvchining F.I.O-ni kiriting:\n(Masalan: Aliyev Ali)"
    )
    bot.register_next_step_handler(msg, get_student_name)

def get_student_name(message):
    student_name = message.text
    user_id = message.from_user.id
    
    msg = bot.send_message(
        message.chat.id,
        f"📐 Matematika bahosini kiriting (0-100):"
    )
    bot.register_next_step_handler(msg, lambda m: get_math(m, user_id, student_name))

def get_math(message, user_id, student_name):
    math = message.text
    
    msg = bot.send_message(
        message.chat.id,
        f"🇬🇧 Ingliz tili bahosini kiriting (0-100):"
    )
    bot.register_next_step_handler(msg, lambda m: get_english(m, user_id, student_name, math))

def get_english(message, user_id, student_name, math):
    english = message.text
    
    msg = bot.send_message(
        message.chat.id,
        f"🎓 Tarbiya bahosini kiriting (0-100):"
    )
    bot.register_next_step_handler(msg, lambda m: get_education(m, user_id, student_name, math, english))

def get_education(message, user_id, student_name, math, english):
    education = message.text
    
    success, response_msg = add_result(user_id, student_name, math, english, education)
    bot.send_message(message.chat.id, response_msg)

# Barcha natijalarni ko'rish
@bot.message_handler(func=lambda message: message.text == "📋 Barcha natijalar")
def show_results(message):
    user_id = message.from_user.id
    results = get_user_results(user_id)
    
    if not results:
        bot.send_message(message.chat.id, "📭 Sizda hali natija yo'q. Birinchi natijani qo'shing!")
        return
    
    result_text = "📊 **SIZNING BARCHA NATIJALARINGIZ:**\n\n"
    
    for idx, result in enumerate(results, 1):
        result_id, student_name, math, english, education, average, percentage, created_date = result
        result_text += f"{idx}. **{student_name}**\n"
        result_text += f"   📐 Matematika: {math}\n"
        result_text += f"   🇬🇧 Ingliz tili: {english}\n"
        result_text += f"   🎓 Tarbiya: {education}\n"
        result_text += f"   📈 O'rtacha: {average:.2f}\n"
        result_text += f"   📊 Foiz: {percentage:.2f}%\n"
        result_text += f"   📅 {created_date}\n\n"
    
    bot.send_message(message.chat.id, result_text, parse_mode='Markdown')

# Excel hisoboti
@bot.message_handler(func=lambda message: message.text == "📊 Excel hisoboti")
def send_excel_report(message):
    user_id = message.from_user.id
    results = get_user_results(user_id)
    
    if not results:
        bot.send_message(message.chat.id, "📭 Sizda hali natija yo'q. Birinchi natijani qo'shing!")
        return
    
    file_path = create_excel_report(user_id)
    
    if file_path:
        with open(file_path, 'rb') as excel_file:
            bot.send_document(
                message.chat.id,
                excel_file,
                caption="📊 Sizning natijalaringizning Excel hisoboti"
            )
        
        # Faylni o'chirish
        if os.path.exists(file_path):
            os.remove(file_path)
    else:
        bot.send_message(message.chat.id, "❌ Hisoboti yaratishda xato!")

# Bot haqida
@bot.message_handler(func=lambda message: message.text == "ℹ️ Bot haqida")
def about_bot(message):
    about_text = """
📌 **BOT HAQIDA**

Bu bot o'quvchi natijalarini hisoblaydigan tizimdir.

✨ **Funksiyalari:**
• O'quvchi natijalarini kiritish
• Avtomatik o'rtacha ball hisoblash
• Avtomatik foiz hisoblash
• Barcha natijalarni ko'rish
• Excel hisobot yaratish

📊 **Hisoblash Formulasi:**
• O'rtacha = (Matematika + Ingliz + Tarbiya) / 3
• Foiz = O'rtacha ball

💾 **Ma'lumotlar:**
Barcha natijalar databaseda saqlangan bo'ladi

👨‍💻 **Dasturchi:** Siz yoki sizning jamangiz

/help - Komandalarni ko'rish
    """
    bot.send_message(message.chat.id, about_text, parse_mode='Markdown')

# Help komandasi
@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = """
🤖 **BOT KOMANDALAR LISTI**

/start - Botni ishga tushirish
/help - Bu yordam habarlamesi

**TUGMALAR:**
➕ Natija qo'shish - Yangi o'quvchi natijasini kiritish
📋 Barcha natijalar - Kiritilgan barcha natijalarni ko'rish
📊 Excel hisoboti - Excel formatida hisobot yuborish
ℹ️ Bot haqida - Bot haqida ma'lumot

**MISOL:**
1. "Natija qo'shish" tugmasini bosing
2. O'quvchining nomini kiriting: "Aliyev Ali"
3. Matematika bahosini kiriting: "70"
4. Ingliz tili bahosini kiriting: "65"
5. Tarbiya bahosini kiriting: "80"

Natija avtomatik hisoblanadi va ko'rsatiladi!
    """
    bot.send_message(message.chat.id, help_text, parse_mode='Markdown')

# Boshqa xabarlarni qayta ishlash
@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    bot.send_message(
        message.chat.id,
        "🤔 Sizning buyrug'ingni tushundim emas.\n\n"
        "Iltimos, /help deb yozib yoki quyidagi tugmalardan foydalaning."
    )

# Botni ishga tushirish
if __name__ == '__main__':
    print("🤖 O'QUVCHI NATIJALARINI HISOBLAYDIGAN BOT ISHGA TUSHIRILMOQDA...")
    print("✅ Render-da 24/7 ishga tushadi!")
    
    try:
        bot.infinity_polling()
    except Exception as e:
        print(f"❌ Xato: {e}")
