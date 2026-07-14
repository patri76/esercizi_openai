import ollama

input_text = input("Incolla l'articolo da riassumere:\n")

response = ollama.chat(
    model="llama3.2",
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

summary = response["message"]["content"].strip()

# Garantisce il limite massimo di 255 caratteri
if len(summary) > 255:
    summary = summary[:252].rstrip() + "..."

print("\nRiassunto:")
print(summary)
print("\nNumero di caratteri:", len(summary))