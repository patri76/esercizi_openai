from dotenv import load_dotenv
from openai import OpenAI

# Carica la chiave dal file .env
load_dotenv()

# Inizializza il client OpenAI
client = OpenAI()

# Chiede all'utente un testo descrittivo
input_text = input("Descrivi una persona: ")

# Invia il testo al modello
completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "system",
            "content": (
                "Estrai dal testo il nome, l'età e la professione della persona. "
                "Rispondi solamente nel seguente formato:\n"
                "Nome: ...\n"
                "Età: ...\n"
                "Professione: ..."
            )
        },
        {
            "role": "user",
            "content": input_text
        }
    ]
)

print("\nInformazioni estratte:")
print(completion.choices[0].message.content)