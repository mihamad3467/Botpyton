import telebot

# بيانات البوت الخاصة بك
TOKEN = "8503161138:AAEALqNbn0v2f14lQ6jojYvPVUp-cL_3K70"
bot = telebot.TeleBot(TOKEN)

# قاموس لتخزين عدد إنذارات المستخدمين
user_warnings = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "البوت شغال وجاهز لحماية القروب ✅")

# --- ميزة كلمة 'وسيط' ---
@bot.message_handler(func=lambda message: message.text == "وسيط")
def wesit(message):
    response = """━━━━━━━━━━━━━━━━━━━━
🌟 تفضل يا حلو الوسطاء المعتمدين في القروب
━━━━━━━━━━━━━━━━━━━━

💼 الوسطاء بدون عمولة حالياً:

🔥 قائمة الوسطاء:
• 👤 @r4yio
• 👤 @R7xQn

━━━━━━━━━━━━━━━━━━━━
⚠️ تنبيه مهم:
يرجى التأكد من اليوزر والايدي قبل التعامل
ولا تتعامل مع أي شخص منتحل 🚫

🛡 نظام الوساطة الآمن داخل القروب
━━━━━━━━━━━━━━━━━━━━"""
    bot.reply_to(message, response)

# --- ميزة الطرد والإنذار ---

@bot.message_handler(func=lambda message: message.text in ["طرد", "انذار"])
def admin_actions(message):
    # التأكد أن الرسالة عبارة عن 'رد' على شخص
    if not message.reply_to_message:
        bot.reply_to(message, "⚠️ يرجى الرد على رسالة الشخص الذي تريد اتخاذ إجراء ضده.")
        return

    target_user = message.reply_to_message.from_user
    chat_id = message.chat.id

    if message.text == "طرد":
        try:
            bot.ban_chat_member(chat_id, target_user.id)
            bot.send_message(chat_id, f"👤 المستخدم {target_user.first_name} تم طرده من القروب بنجاح ⛔")
        except Exception as e:
            bot.reply_to(message, "❌ فشل الطرد. تأكد أنني مشرف وأملك صلاحية الحظر.")

    elif message.text == "انذار":
        user_id = target_user.id
        # زيادة عدد الإنذارات
        count = user_warnings.get(user_id, 0) + 1
        user_warnings[user_id] = count

        if count >= 3:
            try:
                bot.ban_chat_member(chat_id, user_id)
                bot.send_message(chat_id, f"🚫 المستخدم {target_user.first_name} وصل لـ 3 إنذارات وتم طرده تلقائياً.")
                user_warnings[user_id] = 0 # تصفير الإنذارات بعد الطرد
            except:
                bot.reply_to(message, "❌ لا يمكنني طرد هذا المستخدم (قد يكون مشرفاً).")
        else:
            bot.reply_to(message.reply_to_message, f"⚠️ إنذار للمستخدم! ({count}/3)")

print("البوت يعمل الآن...")
bot.polling(none_stop=True)
