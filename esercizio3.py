from dotenv import load_dotenv
from openai import OpenAI

# Carica la chiave dal file .env
load_dotenv()

# Inizializza il client OpenAI
client = OpenAI()

# Chiede all'utente di inserire un articolo
input_text = input("Incolla l'articolo da riassumere:\n")

# Invia il testo al modello
completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "system",
            "content": (
                "Riassumi il testo in italiano in un solo paragrafo. "
                "Il riassunto deve contenere al massimo 255 caratteri, "
                "spazi inclusi. Scrivi solo il riassunto."
            )
        },
        {
            "role": "user",
            "content": input_text
        }
    ]
)

summary = completion.choices[0].message.content

print("\nRiassunto:")
print(summary)
print("\nNumero di caratteri:", len(summary))