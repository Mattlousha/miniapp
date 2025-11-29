from aiogram import Bot, Dispatcher, types, executor

TOKEN = "TON_TOKEN_BOT"
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# URL de ta mini app (GitHub Pages, Netlify, Vercel)
APP_URL = "https://tonpseudo.github.io/miniapp/"

@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    kb = types.InlineKeyboardMarkup()
    kb.add(
        types.InlineKeyboardButton(
            text="🎵 Ouvrir l'app musique",
            web_app=types.WebAppInfo(url=APP_URL)
        )
    )
    await msg.reply("Clique pour ouvrir ta Mini App :", reply_markup=kb)

executor.start_polling(dp)
