# Gruppo 6 – API, Sicurezza e Deployment

Sito didattico Flask che spiega i concetti del Gruppo 6.

## Come avviare

```bash
# 1. Crea un ambiente virtuale
python -m venv .venv
source .venv/bin/activate  # su Windows: .venv\Scripts\activate

# 2. Installa Flask
pip install flask

# 3. Avvia il server
python app.py

# 4. Apri il browser su http://127.0.0.1:5000
```

## Struttura

```
gruppo6/
├── app.py              ← Entry point Flask (con demo hashing e API endpoints)
├── templates/
│   └── index.html      ← Template Jinja2 con tutti i contenuti
└── README.md
```

## Contenuti

1. **API & REST** – Analogia del ristorante, principi REST, schema richiesta/risposta
2. **Endpoint** – Struttura (URL + Metodo), esempi pratici, codice Flask
3. **Sicurezza** – Autenticazione vs Autorizzazione vs Audit, hashing password (demo live)
4. **Deployment** – Sviluppo vs Produzione, Gunicorn (WSGI), dati effimeri su Render
5. **Difesa Critica** – Risposte preparate alle domande del prof