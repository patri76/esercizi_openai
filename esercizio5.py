from dotenv import load_dotenv
from openai import OpenAI

# Carica la chiave dal file .env
load_dotenv()

# Inizializza il client OpenAI
client = OpenAI()

# Testo di partenza
testo = """
Leonardo da Vinci nacque nel 1452 in Toscana.
Fu pittore, inventore, scienziato e anatomista.
Tra le sue opere più famose ci sono la Gioconda
e L'Ultima Cena.
"""

# Invia il testo al modello
completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "system",
            "content": (
                "Genera 5 domande di comprensione in italiano "
                "basate esclusivamente sul testo fornito. "
                "Le domande devono essere chiare e numerate."
            )
        },
        {
            "role": "user",
            "content": testo
        }
    ]
)

print("\nDomande di comprensione:")
print(completion.choices[0].message.content)