import ollama

# Chiedo all'utente un testo descrittivo
input_text = input("Descrivi una persona: ")

# poi invio il modello 
response = ollama.chat(
    model="llama3.2",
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
print(response["message"]["content"])