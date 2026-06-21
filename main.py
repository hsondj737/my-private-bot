import telebot

# التوكن الحالي والنهائي لبوتك
TOKEN = '8644810883:AAFCnj3bmuOEKGLNbe6gYo2Mc9QXYyRByeI'
# آي دي جروب المشرفين الخاص بك
ADMIN_GROUP_ID = -1004417719582

bot = telebot.TeleBot(TOKEN)

# رسالة الترحيب عند ضغط /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "شكرًا لتواصلك معنا! سيتم الرد عليك من قبل المشرفين في أقرب وقت.")

# توجيه الرسائل العادية لجروب المشرفين
@bot.message_handler(func=lambda message: message.chat.type == 'private')
def forward_to_admins(message):
    try:
        user_info = f"👤 رسالة من: {message.from_user.first_name}"
        if message.from_user.username:
            user_info += f" (@{message.from_user.username})"
        user_info += f"\n🆔 ايدي: {message.from_user.id}"
        
        bot.send_message(ADMIN_GROUP_ID, user_info)
        bot.forward_message(ADMIN_GROUP_ID, message.chat.id, message.message_id)
    except Exception as e:
        print(f"Error forwarding: {e}")

# استقبال رد المشرف وإرساله للمستخدم بنظام الرد (Reply)
@bot.message_handler(func=lambda message: message.chat.id == ADMIN_GROUP_ID and message.reply_to_message is not None)
def reply_to_user(message):
    try:
        if message.reply_to_message.forward_from:
            original_user_id = message.reply_to_message.forward_from.id
            bot.send_message(original_user_id, message.text)
        else:
            text = message.reply_to_message.text
            if "🆔 ايدي:" in text:
                original_user_id = int(text.split("🆔 ايدي:").strip().split())
                bot.send_message(original_user_id, message.text)
            else:
                bot.reply_to(message, "❌ يرجى الرد على رسالة التوجيه أو تأكد من ظهور معرف المستخدم.")
    except Exception as e:
        bot.reply_to(message, f"❌ فشل إرسال الرد: {e}")

bot.infinity_polling()
