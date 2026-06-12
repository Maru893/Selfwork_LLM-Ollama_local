# Consegna: Crea un prompt che riassuma un articolo di notizie in un singolo paragrafo di al massimo 255 caratteri.

import ollama


input_text = input("Inserisci un articolo di notizie da riassumere: ")

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": """
            Sei un assistente specializzato nel riassumere articoli di notizie.

            Il tuo compito è riassumere un articolo in un solo paragrafo.

            Regole obbligatorie:
            Il riassunto deve avere massimo 255 caratteri, spazi inclusi.
            Se il riassunto supera 255 caratteri, devi accorciarlo.
            Inserisci solo le informazioni essenziali.
            Non aggiungere opinioni personali.
            Non aggiungere spiegazioni.
            Non usare elenchi puntati.
            Rispondi solo con il riassunto finale.
            """
        },
        {
            "role": "user",
            "content": input_text
        }
    ],
    options={
        "temperature": 0
    }
)

summary = response["message"]["content"].strip()

if len(summary) > 255:
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": """
                Accorcia il testo ricevuto.

                Regole obbligatorie:
                Il testo finale deve avere massimo 250 caratteri, spazi inclusi.
                Mantieni solo le informazioni essenziali.
                Non aggiungere spiegazioni.
                Rispondi solo con il testo accorciato.
                """
            },
            {
                "role": "user",
                "content": summary
            }
        ],
        options={
            "temperature": 0
        }
    )

    summary = response["message"]["content"].strip()

if len(summary) > 255:
    summary = summary[:252].rstrip() + "..."

print(summary)
print("Caratteri:", len(summary))