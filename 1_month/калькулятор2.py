import math
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, ConversationHandler, filters

# Этапы
CHOOSING, SELECT_TRIG, INPUT_VALUE_1, INPUT_VALUE_2 = range(4)

user_data = {}

# Кнопки главного меню
main_keyboard = ReplyKeyboardMarkup([
    ["Сложение", "Вычитание"],
    ["Умножение", "Деление"],
    ["Сравнение", "Степень"],
    ["Корень", "Логарифм"],
    ["Тригонометрия"]
], resize_keyboard=True)

trig_keyboard = ReplyKeyboardMarkup([
    ["Синус", "Косинус"],
    ["Тангенс", "Котангенс"],
    ["Арксинус", "Арккосинус"],
    ["Арктангенс", "Арккотангенс"]
], resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я кнопочный калькулятор 🤖\nВыбери действие:", reply_markup=main_keyboard)
    return CHOOSING

async def choose_action(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_data["action"] = update.message.text
    action = user_data["action"]

    if action == "Тригонометрия":
        await update.message.reply_text("Выбери тригонометрическую функцию:", reply_markup=trig_keyboard)
        return SELECT_TRIG

    elif action == "Логарифм":
        await update.message.reply_text("Введи число и основание логарифма через пробел (например: 100 10):", reply_markup=ReplyKeyboardRemove())
        return INPUT_VALUE_1

    elif action in ["Корень", "Степень", "Сложение", "Вычитание", "Умножение", "Деление", "Сравнение"]:
        await update.message.reply_text("Введи два числа через пробел:", reply_markup=ReplyKeyboardRemove())
        return INPUT_VALUE_1

    else:
        await update.message.reply_text("Неизвестная операция. Попробуй ещё раз.")
        return CHOOSING

async def calculate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        a, b = map(float, update.message.text.strip().split())
        action = user_data["action"]

        if action == "Сложение":
            result = a + b
        elif action == "Вычитание":
            result = a - b
        elif action == "Умножение":
            result = a * b
        elif action == "Деление":
            result = a / b if b != 0 else "Ошибка: деление на ноль"
        elif action == "Сравнение":
            result = "Числа равны" if a == b else f"{max(a, b)} больше {min(a, b)}"
        elif action == "Степень":
            result = a ** b
        elif action == "Корень":
            result = a ** (1 / b) if b != 0 else "Ошибка: степень корня не может быть 0"
        elif action == "Логарифм":
            result = math.log(a, b) if a > 0 and b > 0 and b != 1 else "Ошибка: логарифм не определён"
        else:
            result = "Ошибка: неизвестная операция"

        await update.message.reply_text(f"Результат: {result}", reply_markup=main_keyboard)
        return CHOOSING

    except Exception as e:
        await update.message.reply_text("Ошибка: введи два числа через пробел (пример: 5 2)", reply_markup=main_keyboard)
        return CHOOSING


async def trig_choose(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_data["trig_func"] = update.message.text.lower()
    func = user_data["trig_func"]

    if "арк" in func:
        await update.message.reply_text("Введи значение (например: 0.5):", reply_markup=ReplyKeyboardRemove())
    else:
        await update.message.reply_text("Введи угол в градусах (например: 30):", reply_markup=ReplyKeyboardRemove())

    return INPUT_VALUE_2


async def trig_calculate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        val = float(update.message.text.strip())
        func = user_data["trig_func"]

        if func == "синус":
            result = math.sin(math.radians(val))
        elif func == "косинус":
            result = math.cos(math.radians(val))
        elif func == "тангенс":
            result = math.tan(math.radians(val))
        elif func == "котангенс":
            rad = math.radians(val)
            result = "Ошибка: деление на 0" if math.tan(rad) == 0 else 1 / math.tan(rad)
        elif func == "арксинус":
            result = math.degrees(math.asin(val)) if -1 <= val <= 1 else "Ошибка: вне диапазона [-1;1]"
        elif func == "арккосинус":
            result = math.degrees(math.acos(val)) if -1 <= val <= 1 else "Ошибка: вне диапазона [-1;1]"
        elif func == "арктангенс":
            result = math.degrees(math.atan(val))
        elif func == "арккотангенс":
            result = "Ошибка: деление на 0" if val == 0 else math.degrees(math.atan(1 / val))
        else:
            result = "Неверная функция"

        await update.message.reply_text(f"Результат: {result}", reply_markup=main_keyboard)
        return CHOOSING

    except:
        await update.message.reply_text("Ошибка ввода. Попробуй снова.", reply_markup=main_keyboard)
        return CHOOSING

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Операция отменена.", reply_markup=main_keyboard)
    return ConversationHandler.END

def main():
    app = ApplicationBuilder().token("8183929422:AAF0iGeZijTAKfF96tvfFi7k5MEBi1GEbVA").build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            CHOOSING: [MessageHandler(filters.TEXT & ~filters.COMMAND, choose_action)],
            SELECT_TRIG: [MessageHandler(filters.TEXT & ~filters.COMMAND, trig_choose)],
            INPUT_VALUE_1: [MessageHandler(filters.TEXT & ~filters.COMMAND, calculate)],
            INPUT_VALUE_2: [MessageHandler(filters.TEXT & ~filters.COMMAND, trig_calculate)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(conv)
    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()



