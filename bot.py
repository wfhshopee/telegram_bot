import os
import telebot
from flask import Flask, request

TOKEN = os.getenv("BOT_TOKEN")
RAILWAY_URL = os.getenv("RAILWAY_URL")  # URL Railway Anda

if not TOKEN or not RAILWAY_URL:
    raise ValueError("BOT_TOKEN atau RAILWAY_URL belum diatur!")

bot = telebot.TeleBot(TOKEN)

# ===== Contoh Perintah =====
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Halo! Bot berhasil dijalankan di Railway 🚀")

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message, "Ketik /start untuk memulai bot ini.")

# ===== Setup Flask webhook =====
app = Flask(__name__)

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    json_str = request.get_data().decode("utf-8")
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "OK", 200

@app.route("/")
def index():
    return "Bot aktif di Railway ✅", 200

# ===== Jalankan server dev jika dijalankan lokal =====
if __name__ == "__main__":
    bot.remove_webhook()
    bot.set_webhook(url=f"{RAILWAY_URL}/{TOKEN}")
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
