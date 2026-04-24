import os
import pandas as pd
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# Logs utiles (Render)
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# Charger Excel
df = pd.read_excel("data.xlsx")
df = df.astype(str)

# Fonction de recherche
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.lower()

    results = df[df.apply(
        lambda row: row.str.lower().str.contains(query).any(),
        axis=1
    )]

    if not results.empty:
        row = results.iloc[0]

        response = "\n".join(
            f"🔹 {col} : {row[col]}"
            for col in df.columns
        )
    else:
        response = "❌ Aucun résultat trouvé"

    await update.message.reply_text(response)

# TOKEN sécurisé (Render Variables)
TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise ValueError("TOKEN manquant dans les variables d'environnement")

# Création du bot
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("🤖 BOT DEMARRÉ")

# IMPORTANT : évite les conflits Telegram + Render
app.run_polling(
    drop_pending_updates=True
)