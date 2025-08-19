import telebot

bot = telebot.TeleBot("8270768652:AAFzvhA4uJJtldORE80UeziJhxC592vitO0")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот ТИХООКЕАНСКИЙБОТ.Ты можешь использовать такие команды /info которая даёт информацию о загрязнённых морских местах нашей планеты")

@bot.message_handler(commands=['info'])
def send_welcome(message):
    bot.reply_to(message, "Мексиканский залив. Считается одним из самых грязных мест в Мировом океане. Причины загрязнения — сточные воды США, Мексики и Кубы, а также многочисленные утечки с нефтяных танкеров. Средиземное море. В эту экосистему ежегодно поступает около 430 млрд тонн отходов. Наиболее загрязнены морские побережья Испании, Франции и Италии, что объясняется наплывом туристов и работой предприятий тяжёлой промышленности. Страны Азии. Среди лидеров антирейтинга грязных стран — Китай, Индонезия, Филиппины, Таиланд и Вьетнам")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()
