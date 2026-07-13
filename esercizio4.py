from dotenv import load_dotenv
from openai import OpenAI

# Carica la chiave dal file .env
load_dotenv()

# Inizializza il client OpenAI
client = OpenAI()

# Dizionario con dati strutturati
persona = {
    "nome": "Giulia",
    "eta": 29,
    "professione": "architetta",
    "citta": "Milano",
    "hobby": ["fotografia", "viaggi", "lettura"]
}

# Invia i dati al modello
completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "system",
            "content": (
                "Trasforma i dati strutturati forniti dall'utente "
                "in una descrizione completa, naturale e leggibile in italiano."
            )
        },
        {
            "role": "user",
            "content": str(persona)
        }
    ]
)

print("\nDescrizione:")
print(completion.choices[0].message.content)