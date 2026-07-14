import ollama

testo = """
Leonardo da Vinci nacque nel 1452 in Toscana.
Fu pittore, inventore, scienziato e anatomista.
Tra le sue opere più famose ci sono la Gioconda
e L'Ultima Cena.
"""

response = ollama.chat(
    model="llama3.2",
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
print(response["message"]["content"])