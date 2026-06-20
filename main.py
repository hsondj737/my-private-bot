import telebot

# ضع توكن بوتك هنا بين العلامتين
TOKEN = '8644810883:AAGlBxKv2EMgWzw8c4B4XJsQdOckjM1ErdQ'
# ضع آي دي (ID) جروب المشرفين هنا (يجب أن يبدأ بسالب، مثل: -100xxxxxxxxx)
ADMIN_GROUP_ID = -1004417719582

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: message.chat.type == 'private')
def forward_to_admins(message):
    try:
        # إرسال رسالة للمشرفين تحتوي على نص المستخدم ومعرفاته
        user_info = f"👤 رسالة من: {message.from_user.first_name}"
        if message.from_user.username:
            user_info += f" (@{message.from_user.username})"
        user_info += f"\n🆔 ايدي: {message.from_user.id}"
        
        bot.send_message(ADMIN_GROUP_ID, user_info)
        # توجيه الرسالة الأصلية لسهولة الرد المباشر عليها
        bot.forward_message(ADMIN_GROUP_ID, message.chat.id, message.message_id)
    except Exception as e:
        print(f"Error forwarding: {e}")

@bot.message_handler(func=lambda message: message.chat.id == ADMIN_GROUP_ID and message.reply_to_message is not None)
def reply_to_user(message):
    try:
        # استخراج ايدي المستخدم من الرسالة الموجهة
        if message.reply_to_message.forward_from:
            original_user_id = message.reply_to_message.forward_from.id
            bot.send_message(original_user_id, message.text)
        else:
            # حل بديل إذا كان المستخدم يخفي خاصية التوجيه في حسابة الشخصي
            # يبحث الكود عن الآيدي المكتوب في نص رسالة معلومات المستخدم
            text = message.reply_to_message.text
            if "🆔 ايدي:" in text:
                original_user_id = int(text.split("🆔 ايدي:")[1].strip().split()[0])
                bot.send_message(original_user_id, message.text)
            else:
                bot.reply_to(message, "❌ ارفع الحظر عن التوجيه أو رد على رسالة التوجيه الأصلية.")
    except Exception as e:
        bot.reply_to(message, f"❌ فشل إرسال الرد: {e}")

bot.infinity_polling()
