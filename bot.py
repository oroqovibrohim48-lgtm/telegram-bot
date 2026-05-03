import random
import time
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8761281025:AAHzNLmbdfug3DBUOv5wes3OPb1V9lJQMJs"

# =========================
# SAVOLLAR BANKI
# =========================
linux_questions = [
    {"q": "Fayllarni ko‘rish buyrug‘i?", "options": ["ls", "cd", "rm"], "answer": "ls"},
    {"q": "Katalogga kirish buyrug‘i?", "options": ["cd", "ls", "pwd"], "answer": "cd"},
    {"q": "Joriy joyni ko‘rsatish buyrug‘i?", "options": ["pwd", "whoami", "ls"], "answer": "pwd"},
    {"q": "Fayl o‘chirish buyrug‘i?", "options": ["rm", "cp", "mv"], "answer": "rm"},
    {"q": "Fayl ichini ko‘rish buyrug‘i?", "options": ["cat", "mkdir", "touch"], "answer": "cat"},
    {"q": "Yangi papka yaratish buyrug‘i?", "options": ["mkdir", "rmdir", "ls"], "answer": "mkdir"},
    {"q": "Fayl nusxalash buyrug‘i?", "options": ["cp", "mv", "rm"], "answer": "cp"},
    {"q": "Fayl ko‘chirish buyrug‘i?", "options": ["mv", "cp", "ls"], "answer": "mv"},
    {"q": "Kimligingni ko‘rsatish buyrug‘i?", "options": ["whoami", "id", "pwd"], "answer": "whoami"},
    {"q": "Bo‘sh fayl yaratish buyrug‘i?", "options": ["touch", "mkdir", "cat"], "answer": "touch"},

    {"q": "Fayl ruxsatlarini ko‘rish buyrug‘i?", "options": ["ls -l", "cd", "pwd"], "answer": "ls -l"},
    {"q": "Root userga o‘tish buyrug‘i?", "options": ["sudo su", "ls", "cd"], "answer": "sudo su"},
    {"q": "Jarayonlarni ko‘rish buyrug‘i?", "options": ["ps", "ls", "cat"], "answer": "ps"},
    {"q": "Tizimni o‘chirish buyrug‘i?", "options": ["shutdown", "reboot", "rm"], "answer": "shutdown"},
    {"q": "Tizimni qayta ishga tushirish?", "options": ["reboot", "shutdown", "mv"], "answer": "reboot"},

    {"q": "Fayl ichidan matn qidirish?", "options": ["grep", "cat", "ls"], "answer": "grep"},
    {"q": "Fayl topish buyrug‘i?", "options": ["find", "ls", "cd"], "answer": "find"},
    {"q": "Disk joyini ko‘rish?", "options": ["df", "ls", "pwd"], "answer": "df"},
    {"q": "Xotira holatini ko‘rish?", "options": ["free", "ls", "cd"], "answer": "free"},
    {"q": "Arxiv yaratish/ochish?", "options": ["tar", "rm", "mv"], "answer": "tar"},

    {"q": "Fayl ichini sahifalab ko‘rish?", "options": ["less", "cat", "ls"], "answer": "less"},
    {"q": "Tizim versiyasini ko‘rish?", "options": ["uname", "ls", "pwd"], "answer": "uname"},
    {"q": "Foydalanuvchilarni ko‘rish?", "options": ["users", "ls", "cat"], "answer": "users"},
    {"q": "Tizim vaqtini ko‘rish?", "options": ["date", "time", "ls"], "answer": "date"},
    {"q": "Fayl egasini ko‘rish?", "options": ["ls -l", "whoami", "pwd"], "answer": "ls -l"},

    {"q": "Jarayonni to‘xtatish?", "options": ["kill", "stop", "rm"], "answer": "kill"},
    {"q": "IP manzilni ko‘rish?", "options": ["ip a", "ls", "pwd"], "answer": "ip a"},
    {"q": "Tarmoqni tekshirish?", "options": ["ping", "ls", "cd"], "answer": "ping"},
    {"q": "Faylni ko‘chirishdan oldin o‘chirish?", "options": ["mv", "cp", "rm"], "answer": "rm"},
    {"q": "Faylni edit qilish?", "options": ["nano", "cat", "ls"], "answer": "nano"},

    {"q": "Disk foydalanishini ko‘rish?", "options": ["du", "df", "ls"], "answer": "du"},
    {"q": "Jarayon ID ko‘rish?", "options": ["ps", "pid", "ls"], "answer": "ps"},
    {"q": "Kernel versiyasi?", "options": ["uname -r", "ls", "pwd"], "answer": "uname -r"},
    {"q": "Yashirin fayllarni ko‘rish?", "options": ["ls -a", "ls", "cat"], "answer": "ls -a"},
    {"q": "Faylni o‘qish sahifalab?", "options": ["more", "cat", "ls"], "answer": "more"},

    {"q": "Link yaratish?", "options": ["ln", "cp", "mv"], "answer": "ln"},
    {"q": "Faylni qayta nomlash?", "options": ["mv", "cp", "rm"], "answer": "mv"},
    {"q": "Service holatini ko‘rish?", "options": ["systemctl", "ls", "cat"], "answer": "systemctl"},
    {"q": "Loglarni ko‘rish?", "options": ["journalctl", "ls", "pwd"], "answer": "journalctl"},
    {"q": "Faylni siqish?", "options": ["gzip", "rm", "ls"], "answer": "gzip"},

    {"q": "Terminalni tozalash?", "options": ["clear", "cls", "rm"], "answer": "clear"},
    {"q": "Fayl o‘lchamini ko‘rish?", "options": ["stat", "ls", "pwd"], "answer": "stat"},
    {"q": "Foydalanuvchi qo‘shish?", "options": ["useradd", "adduser", "both"], "answer": "both"},
    {"q": "Foydalanuvchi o‘chirish?", "options": ["userdel", "rm", "del"], "answer": "userdel"},
    {"q": "Sudo nima qiladi?", "options": ["admin huquq beradi", "o‘chiradi", "ko‘rsatadi"], "answer": "admin huquq beradi"},
]

cyber_questions = [
    {"q": "Phishing nima?", "options": ["Aldov orqali ma'lumot o‘g‘irlash", "Virus", "Firewall"], "answer": "Aldov orqali ma'lumot o‘g‘irlash"},
    {"q": "Firewall nima vazifa bajaradi?", "options": ["Tarmoqni himoya qiladi", "Fayl o‘chiradi", "Internetni tezlashtiradi"], "answer": "Tarmoqni himoya qiladi"},
    {"q": "Malware bu nima?", "options": ["Zararli dastur", "Antivirus", "Operatsion tizim"], "answer": "Zararli dastur"},
    {"q": "Antivirus nima qiladi?", "options": ["Viruslarni aniqlaydi va yo‘q qiladi", "Internet beradi", "Fayl yaratadi"], "answer": "Viruslarni aniqlaydi va yo‘q qiladi"},
    {"q": "2FA nima?", "options": ["Ikki faktorli autentifikatsiya", "Virus turi", "Parol o‘chirish"], "answer": "Ikki faktorli autentifikatsiya"},

    {"q": "Brute force attack nima?", "options": ["Parolni sinab topish hujumi", "Firewall", "Backup"], "answer": "Parolni sinab topish hujumi"},
    {"q": "DDoS hujum nima?", "options": ["Serverni ko‘p so‘rov bilan ishdan chiqarish", "Virus o‘rnatish", "Email yuborish"], "answer": "Serverni ko‘p so‘rov bilan ishdan chiqarish"},
    {"q": "Encryption nima?", "options": ["Ma'lumotni shifrlash", "O‘chirish", "Kopiya qilish"], "answer": "Ma'lumotni shifrlash"},
    {"q": "Decryption nima?", "options": ["Shifrlangan ma'lumotni ochish", "Virus yaratish", "Backup qilish"], "answer": "Shifrlangan ma'lumotni ochish"},
    {"q": "VPN nima uchun ishlatiladi?", "options": ["Xavfsiz ulanish uchun", "O‘yin uchun", "Video uchun"], "answer": "Xavfsiz ulanish uchun"},

    {"q": "Trojan nima?", "options": ["Yashirin zararli dastur", "Firewall", "Antivirus"], "answer": "Yashirin zararli dastur"},
    {"q": "Spyware nima qiladi?", "options": ["Foydalanuvchini kuzatadi", "Internet tezlashtiradi", "Fayl yaratadi"], "answer": "Foydalanuvchini kuzatadi"},
    {"q": "Ransomware nima?", "options": ["Ma'lumotni bloklab pul talab qiladi", "Virusni o‘chiradi", "Firewall"], "answer": "Ma'lumotni bloklab pul talab qiladi"},
    {"q": "Keylogger nima?", "options": ["Tugma bosishlarni yozib boradi", "Antivirus", "Server"], "answer": "Tugma bosishlarni yozib boradi"},
    {"q": "Social engineering nima?", "options": ["Insonni aldab ma'lumot olish", "Kod yozish", "Tarmoq"], "answer": "Insonni aldab ma'lumot olish"},

    {"q": "Hashing nima?", "options": ["Ma'lumotni bir tomonlama kodlash", "O‘chirish", "Kopiya"], "answer": "Ma'lumotni bir tomonlama kodlash"},
    {"q": "Salt nima?", "options": ["Hashga qo‘shiladigan qo‘shimcha ma'lumot", "Virus", "Firewall"], "answer": "Hashga qo‘shiladigan qo‘shimcha ma'lumot"},
    {"q": "SQL injection nima?", "options": ["Databasega hujum", "Virus", "Email"], "answer": "Databasega hujum"},
    {"q": "XSS nima?", "options": ["Web hujum turi", "Antivirus", "OS"], "answer": "Web hujum turi"},
    {"q": "Authentication nima?", "options": ["Foydalanuvchini tekshirish", "O‘chirish", "Shifrlash"], "answer": "Foydalanuvchini tekshirish"},

    {"q": "Authorization nima?", "options": ["Ruxsat berish darajasi", "Login", "Virus"], "answer": "Ruxsat berish darajasi"},
    {"q": "Zero-day exploit nima?", "options": ["Yangi topilgan zaiflik hujumi", "Firewall", "Backup"], "answer": "Yangi topilgan zaiflik hujumi"},
    {"q": "Botnet nima?", "options": ["Zombi kompyuterlar tarmog‘i", "Antivirus", "VPN"], "answer": "Zombi kompyuterlar tarmog‘i"},
    {"q": "Pharming nima?", "options": ["Soxta saytga yo‘naltirish", "Virus", "Encryption"], "answer": "Soxta saytga yo‘naltirish"},
    {"q": "Spam nima?", "options": ["Keraksiz email/xabarlar", "Virus", "Firewall"], "answer": "Keraksiz email/xabarlar"},

    {"q": "Firewall turlari nechta asosiy?", "options": ["2 ta", "5 ta", "10 ta"], "answer": "2 ta"},
    {"q": "HTTPS nima?", "options": ["Xavfsiz HTTP protokol", "Virus", "Email"], "answer": "Xavfsiz HTTP protokol"},
    {"q": "HTTP va HTTPS farqi nima?", "options": ["Shifrlash bor / yo‘q", "Tezlik", "Server"], "answer": "Shifrlash bor / yo‘q"},
    {"q": "Public key cryptography nima?", "options": ["Ochiq va yopiq kalit tizimi", "Virus", "Firewall"], "answer": "Ochiq va yopiq kalit tizimi"},
    {"q": "Private key nima?", "options": ["Maxfiy kalit", "Ochiq kalit", "Server"], "answer": "Maxfiy kalit"},

    {"q": "Man-in-the-middle attack nima?", "options": ["O‘rtada turib ma'lumot o‘g‘irlash", "Virus", "Backup"], "answer": "O‘rtada turib ma'lumot o‘g‘irlash"},
    {"q": "Security patch nima?", "options": ["Xatolarni tuzatish yangilanishi", "Virus", "Firewall"], "answer": "Xatolarni tuzatish yangilanishi"},
    {"q": "Backup nima?", "options": ["Zaxira nusxa", "Virus", "Encrypt"], "answer": "Zaxira nusxa"},
    {"q": "Dark web nima?", "options": ["Yashirin internet qismi", "Google", "VPN"], "answer": "Yashirin internet qismi"},
    {"q": "Exploit nima?", "options": ["Zaiflikdan foydalanish", "Firewall", "Antivirus"], "answer": "Zaiflikdan foydalanish"},

    {"q": "Cyber attack nima?", "options": ["Raqamli hujum", "O‘yin", "App"], "answer": "Raqamli hujum"},
    {"q": "Security policy nima?", "options": ["Xavfsizlik qoidalari", "Virus", "Email"], "answer": "Xavfsizlik qoidalari"},
    {"q": "Threat nima?", "options": ["Xavf", "Antivirus", "Firewall"], "answer": "Xavf"},
    {"q": "Vulnerability nima?", "options": ["Zaiflik", "Virus", "Patch"], "answer": "Zaiflik"},
    {"q": "Incident response nima?", "options": ["Hujumga javob berish jarayoni", "O‘yin", "Backup"], "answer": "Hujumga javob berish jarayoni"},

    {"q": "Cybersecurity maqsadi nima?", "options": ["Tizimni himoya qilish", "O‘yin qilish", "Internet tezlashtirish"], "answer": "Tizimni himoya qilish"}
]


# =========================
# START
# =========================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🐧 Kali Linux", callback_data="linux")],
        [InlineKeyboardButton("🔐 Kiberxavfsizlik", callback_data="cyber")]
    ]

    await update.message.reply_text(
        "Fan tanlang:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# =========================
# FAN TANLASH
# =========================
async def choose_subject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    context.user_data["subject"] = query.data

    keyboard = [
        [InlineKeyboardButton("5 ta", callback_data="5")],
        [InlineKeyboardButton("10 ta", callback_data="10")],
        [InlineKeyboardButton("20 ta", callback_data="20")]
    ]

    await query.message.reply_text(
        "Nechta test ishlaysiz?",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# =========================
# TEST BOSHLASH
# =========================
async def choose_count(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    count = int(query.data)
    subject = context.user_data["subject"]

    pool = linux_questions if subject == "linux" else cyber_questions

    context.user_data["questions"] = random.sample(pool, count)
    context.user_data["index"] = 0
    context.user_data["score"] = 0
    context.user_data["start_time"] = time.time()

    await send_question(query, context)


# =========================
# SAVOL YUBORISH
# =========================
async def send_question(query, context):
    i = context.user_data["index"]
    questions = context.user_data["questions"]

    # TEST TUGASA
    if i >= len(questions):
        end = time.time()
        start = context.user_data["start_time"]

        score = context.user_data["score"]
        total = len(questions)
        percent = int(score / total * 100)

        await query.message.reply_text(
            f"📊 NATIJA\n\n"
            f"Ball: {score}/{total}\n"
            f"Foiz: {percent}%\n"
            f"⏱ Vaqt: {int(end - start)} sekund\n\n"
            f"{int(end - start)} sekund vaqtingizni ayamay testni ishlaganingiz uchun bot egasi @ibrohim_oroqov dan raxmat \n"

        )

        context.user_data.clear()
        return

    q = questions[i]

    # VARIANTLARNI ARALASHTIRISH
    options = q["options"].copy()
    random.shuffle(options)

    context.user_data["correct_answer"] = q["answer"]

    keyboard = [
        [InlineKeyboardButton(opt, callback_data=opt)]
        for opt in options
    ]

    await query.message.reply_text(
        f"🧠 Savol {i+1}/{len(questions)}\n\n{q['q']}",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# =========================
# JAVOB TEKSHIRISH
# =========================
async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    correct = context.user_data["correct_answer"]

    if query.data == correct:
        context.user_data["score"] += 1
        await query.message.reply_text("🟢 To‘g‘ri!")
    else:
        await query.message.reply_text(f"🔴 Noto‘g‘ri! Javob: {correct}")

    context.user_data["index"] += 1

    await send_question(query, context)


# =========================
# BOT RUN
# =========================
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(choose_subject, pattern="^(linux|cyber)$"))
app.add_handler(CallbackQueryHandler(choose_count, pattern="^(5|10|20)$"))
app.add_handler(CallbackQueryHandler(answer))

if __name__ == "__main__":
    app.run_polling()