import ollama


product = {
    "nome": "Smartwatch FitPro",
    "categoria": "elettronica",
    "prezzo": 89.99,
    "colore": "nero",
    "batteria": "7 giorni",
    "impermeabile": True
}


response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": """
            Trasforma un dizionario Python in una descrizione testuale.

            Regole obbligatorie:
            Usa solo i valori presenti nel dizionario.
            Non aggiungere caratteristiche non presenti.
            Non aggiungere vantaggi non presenti.
            Non dedurre informazioni dal nome del prodotto.
            Non usare conoscenze esterne.
            Scrivi in italiano.
            Scrivi un solo paragrafo.
            Non usare elenco puntato.

            Usa questa struttura:
            Il prodotto [nome] appartiene alla categoria [categoria], costa [prezzo] euro, è di colore [colore], ha una batteria da [batteria] ed è impermeabile.

            Se impermeabile è False, scrivi: non è impermeabile.
            Rispondi solo con la descrizione finale.
            """
        },
        {
            "role": "user",
            "content": f"Converti questo dizionario in una descrizione testuale usando solo i suoi dati: {product}"
        }
    ],
    options={
        "temperature": 0
    }
)

description = response["message"]["content"].strip()

print(description)