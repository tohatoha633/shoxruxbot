import os

# BotFather'dan olgan tokeningizni shu yerga yozing
BOT_TOKEN = "7826904685:AAG_XSl98xtDUh3A1aCSw6ePIFLspkIPeHE"

# O'zingizning Telegram ID raqamingiz (Admin bo'lish uchun)
# ID ni bilish uchun @userinfobot ga yozing. Masalan: [12345678, 98765432]
ADMIN_IDS = [7614962801,7924372852 ] 

# Anime tashlanadigan kanal IDsi (Bot u yerda admin bo'lishi shart)
CHANNEL_ID = -100123456789 
CHANNEL_URL = "https://t.me/SizningKanalingiz" # Kanal havolasini shu yerga yozing

# --- WEBHOOK SOZLAMALARI ---
# DIQQAT: Webhook ishlatish uchun sizda ommaviy (public) server va domen bo'lishi kerak.
# Agar botni o'z kompyuteringizda test qilayotgan bo'lsangiz, `ngrok` kabi servislardan foydalanib
# vaqtinchalik ommaviy manzil (URL) olishingiz mumkin.
# Olingan manzilni (masalan, https://abcdef123456.ngrok.io) quyidagi o'zgaruvchiga yozing.
WEBHOOK_HOST = "YOUR_PUBLIC_HTTPS_URL_HERE" # Masalan: "https://your-domain.com" yoki "https://your-ngrok-url.io"
WEBHOOK_PATH = "/webhook"
WEBHOOK_URL = f"{WEBHOOK_HOST}{WEBHOOK_PATH}"

# Webserver sozlamalari
WEBAPP_HOST = "0.0.0.0"
WEBAPP_PORT = 8000