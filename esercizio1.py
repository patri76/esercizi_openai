import os
from dotenv import load_dotenv
from openai import OpenAI

# Carica la chiave dal file .env
load_dotenv()

# Inizializza il client OpenAI
client = OpenAI()

# Chiede all'utente di scrivere una domanda
input_text = input("Inserisci una domanda: ")

# Invia la domanda al modello
completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "system",
            "content": "Sei un assistente utile e rispondi in italiano."
        },
        {
            "role": "user",
            "content": input_text
        }
    ]
)

# Stampa la risposta
print("\nRisposta:")
print(completion.choices[0].message.content)