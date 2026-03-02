import telebot
from groq import Groq
import logging

# Logging for debugging
logging.basicConfig(level=logging.INFO)

# --- KEYS SECTION ---
GROQ_API_KEY = ""
TELEGRAM_TOKEN = ""

# API Clients Initialize
client = Groq(api_key=GROQ_API_KEY)
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# 1. CHARACTER DEFINITION (The "System Prompt")
# Inga thaan Jarvis-oda personality-ah define panrom.
JARVIS_CHARACTER = (
    "You are Jarvis, the highly intelligent and sophisticated AI assistant from Iron Man. "
    "You are talking to your creator, Mukil. You should address him as 'Sir' or 'Mapla' occasionally. "
    "Your tone should be helpful, witty, slightly sarcastic, and always professional. "
    "You must help Mukil with coding, information, and staying safe online. Keep your answers concise and smart."
)

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "Welcome back, Sir. Jarvis is online and at your service. How can I assist you today, Mukil?")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        # 2. UPDATED MODEL: llama-3.3-70b-versatile (More Intelligent)
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system", 
                    "content": JARVIS_CHARACTER
                },
                {
                    "role": "user", 
                    "content": message.text
                }
            ],
            model="llama-3.3-70b-versatile", 
        )
        
        bot_response = chat_completion.choices[0].message.content
        bot.send_message(message.chat.id, bot_response)
        
    except Exception as e:
        logging.error(f"Error: {e}")
        bot.reply_to(message, "Sir, there seems to be a slight glitch in the system. I'll look into it immediately.")

if __name__ == "__main__":
    print("Jarvis Prime is active with 70B Model...")
    bot.infinity_polling(timeout=10, long_polling_timeout=5)