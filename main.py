import telebot

TOKEN = '7801820608:AAHxBGeZepe7D3QUodBPFBCiibepew10Azc'
TARGET_CHAT_ID = -5230606203

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['document', 'photo', 'text'])
def handle_docs(message):
    # Игнорируем сообщения не из приватного чата
    if message.chat.type != 'private':
        return

    if message.document:
        bot.forward_message(TARGET_CHAT_ID, message.chat.id, message.message_id)
        bot.reply_to(message, 'Документ отправлен на печать.')
    elif message.photo:
        # Берем фото наибольшего размера
        file_id = message.photo[-1].file_id
        bot.send_photo(TARGET_CHAT_ID, file_id, caption='Фото на печать')
        bot.reply_to(message, 'Фото отправлено на печать.')
    else:
        bot.reply_to(message, 'Отправьте, пожалуйста, файл или фото для печати.')


bot.polling()