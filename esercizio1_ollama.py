import ollama

input_text = input("Inserisci una domanda: ")

response = ollama.chat(
    model="llama3.2",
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

print("\nRisposta:")
print(response["message"]["content"])