import psycopg2
conn = psycopg2.connect(dbname="postgres", user="postgres", password="12345", host = "127.0.0.1", port="5432")
cursor = conn.cursor()




from telebot import TeleBot

token = "8710712290:AAEsmD3W09IFLDiUBZ2gl1CmHJptHsObybY"
bot = TeleBot(token)
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Добро пожаловать в мой ТГ бот, нажмите 1\n1 для регистрации или 2\n2 что бы войти ")

@bot.message_handler(func = lambda message: True)
def handler_message(message):
    text = f"Приветстыую вас"
    id = message.chat.id
    if message.text == "1":
        bot.reply_to(message, text)
        bot.send_message(id, "Введите ФИО, возраст и ваш курс в виде ФИО - 19 - бэкенд")
    elif  "-" in message.text:
        name = message.text.split("-")[0]
        age = message.text.split("-")[1]
        cours = message.text.split("-")[2]
        print(name, age)
        sql = """
        INSERT INTO People(name, age)
        VALUES(%s,%s);
        """
        res = cursor.execute(sql, (name, int(age), cours))
        print("done", res)
        conn.commit()
        conn.close()
        bot.reply_to(message, "Вы успешно зарегестрировались, введите table что бы посмотреть таблицу")
    elif message.text == "table":
        bot.reply_to(message, "")
    elif message.text == "пока":
        bot.reply_to (message, "До скорых встреч ")
    elif message.text == "привет":
        bot.reply_to(message, "Здравствуйте")


print("Бот запустился")
bot.infinity_polling()

print("Бот остановился")

