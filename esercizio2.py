# Consegna: Crea un prompt che estragga i dettagli chiave, nome, età, professione, da un testo descrittivo su una persona.

import ollama


input_text = input("Inserisci un testo descrittivo su una persona: ")

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": """
            Sei un assistente specializzato nell'estrazione di informazioni.

            Il tuo compito è leggere un testo descrittivo su una persona
            ed estrarre solo questi dati:
            - nome
            - eta
            - professione

            Regole:
            Rispondi solo in formato JSON.
            Rispondi solo con un oggetto JSON valido.
            Non usare il markdown.
            Non inserire ```prima o dopo il JSON.
            Non aggiungere spiegazioni.
            Se nel testo è presente un nome proprio, usalo come valore di nome.
            Se un dato non è presente, usa null.
            Usa esattamente queste chiavi:
            nome, eta, professione.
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


data = response["message"]["content"].strip()

data = data.replace("```json", "")
data = data.replace("```", "")
data = data.strip()

print(data)
