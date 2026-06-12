# Consegna: Scrivi un prompt che generi domande di comprensione su un breve testo.
import ollama


input_text = input("Inserisci un breve testo: ")

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": """
            Sei un assistente specializzato nella creazione di domande educative.

            Il tuo compito è leggere un breve testo
            e generare domande di comprensione basate solo sul contenuto fornito.

            Regole:
            Crea 5 domande di comprensione.
            Le domande devono essere chiare e semplici.
            Le domande devono essere formulate in italiano naturale.
            Le domande devono aiutare a verificare se il lettore ha capito il testo.
            Non aggiungere risposte.
            Non inventare informazioni non presenti nel testo.
            Non scrivere frasi introduttive.
            Rispondi solo con le 5 domande numerate.
            Scrivi in italiano.
            Usa un elenco numerato.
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

questions = response["message"]["content"].strip()

intro = "Ecco 5 domande di comprensione basate sul testo:"
questions = questions.replace(intro, "").strip()

print(questions)