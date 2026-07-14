import ollama

# Dizionario 
persona = {
    "nome": "Giulia",
    "eta": 29,
    "professione": "architetta",
    "citta": "Milano",
    "hobby": ["fotografia", "viaggi", "lettura"]
}

# dati al modello local
response = ollama.chat(
    model="llama3.2",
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
print(response["message"]["content"])