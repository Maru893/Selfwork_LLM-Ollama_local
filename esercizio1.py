# Consegna: Scrivi un prompt che traduca un testo dall'italiano all'inglese e viceversa. Usa il prompt per tradurre una breve descrizione di un prodotto.
 

import ollama


input_text = input("Inserisci una descrizione prodotto in italiano o in inglese: ")

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": """
            Sei un traduttore professionale.

            Il tuo compito è tradurre descrizioni di prodotti
            dall'italiano all'inglese e dall'inglese all'italiano.

            Regole:
            Se il testo è in italiano, traducilo in inglese.
            Se il testo è in inglese, traducilo in italiano.
            Mantieni il significato originale.
            Non aggiungere spiegazioni.
            Rispondi solo con la traduzione.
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

translation = response["message"]["content"]

print(translation)