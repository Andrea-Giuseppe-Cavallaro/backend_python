# Programmazione 2 – Progetti in Python

Questo repository contiene tre progetti sviluppati in Python nell’ambito del corso di Programmazione 2.  
I progetti sono progressivi e mostrano l’evoluzione da programmazione orientata agli oggetti, alla gestione di dati via HTTP e JSON, fino allo sviluppo di una semplice applicazione web con Flask e database SQLite.

---

## Progetto 1 – Gestione di una Libreria (OOP)

### Descrizione
Il primo progetto ha come obiettivo la realizzazione di un semplice sistema di gestione di una collezione di libri utilizzando la programmazione orientata agli oggetti.

Sono state implementate:
- una classe `Book` che rappresenta un libro
- una classe `Catalog` che rappresenta un catalogo di libri

Il progetto mette in pratica concetti fondamentali come:
- incapsulamento
- getter e setter
- metodi speciali (`__eq__`, `__add__`)
- gestione di collezioni di oggetti

### Funzionalità principali
- creazione di libri con titolo, autore, casa editrice e prezzo
- aggiunta e rimozione di libri da un catalogo
- calcolo automatico del valore totale del catalogo
- confronto tra cataloghi
- unione di due cataloghi

### Tecnologie utilizzate
- Python
- Programmazione orientata agli oggetti

---

## Progetto 2 – Creature Loader (HTTP, JSON, OOP)

### Descrizione
Il secondo progetto introduce l’interazione con servizi HTTP esterni e la gestione della serializzazione/deserializzazione dei dati in formato JSON.

Il programma utilizza la PokeAPI per recuperare informazioni sui Pokémon e ricostruire oggetti Python a partire dai dati ricevuti.

### Flusso logico
1. richiesta HTTP alla PokeAPI
2. gestione degli errori di rete e HTTP
3. normalizzazione dei dati in un dizionario
4. salvataggio dei dati su file JSON
5. lettura dei dati dal file JSON
6. ricostruzione dell’oggetto tramite costruttore con `**kwargs`

### Classi principali
- `Creature`: modello dati che rappresenta una creatura
- `Reader`: responsabile delle richieste HTTP e della normalizzazione dei dati
- `JSON_Manager`: responsabile della gestione dei file JSON

### Concetti affrontati
- richieste HTTP con `requests`
- gestione delle eccezioni (`try / except`)
- serializzazione e deserializzazione JSON
- separazione delle responsabilità
- utilizzo di costruttori con `**kwargs`

### Tecnologie utilizzate
- Python
- requests
- JSON

---

## Progetto 3 – Creature Loader Web (Flask, SQLite, MVT)

### Descrizione
Il terzo progetto porta la logica del Creature Loader in un contesto web, utilizzando Flask e SQLite e seguendo un’architettura MVT (Model–View–Template).

L’applicazione consente di salvare, visualizzare e modificare le creature all’interno di un database.

### Architettura MVT
- Model: rappresentazione dei dati e accesso al database tramite SQLAlchemy
- View: gestione delle route Flask e della logica applicativa
- Template: rendering HTML tramite Jinja2

### Funzionalità principali
- visualizzazione della lista delle creature salvate
- aggiunta di una nuova creatura tramite nome o ID
- recupero automatico dei dati dalla PokeAPI
- salvataggio dei dati su database SQLite
- modifica e cancellazione delle creature
- gestione degli errori HTTP (404, 500)

### Concetti affrontati
- sviluppo di applicazioni web con Flask
- ORM tramite SQLAlchemy
- migrazioni del database con Flask-Migrate
- separazione delle responsabilità
- gestione degli errori HTTP
- integrazione API esterne

### Tecnologie utilizzate
- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- SQLite
- Jinja2
- requests

---

## Note finali
I progetti sono stati sviluppati con particolare attenzione alla chiarezza del codice, alla separazione delle responsabilità e all’uso corretto dei concetti teorici affrontati durante il corso.

L’obiettivo non è stato l’aspetto grafico, ma la correttezza logica e architetturale delle soluzioni adottate.
