# Serveur web « Contacts » (sans framework)

Petite application web écrite avec le module standard `http.server` de Python
et mise en forme avec **Bootstrap** (chargé depuis le CDN).

## Fonctionnalités

- Un **GET** renvoie une page HTML (`Content-Type: text/html`) :
  - `/` ou `/contacts` → page **Contacts**
  - `/index` ou `/home` → page d'accueil
  - route inconnue → page **404**
  - erreur interne → page **500**
- Les pages sont lues depuis `templates/` avec un gestionnaire de contexte
  (`with open()`).
- Un **POST** (formulaire de contact) affiche les données reçues dans la
  console.

## Structure

```
main.py              # le serveur
templates/
├── index.html       # accueil
├── contacts.html    # contacts (+ formulaire POST)
├── 404.html
└── 500.html
.gitignore
```

## Lancer

```bash
python main.py
```

Puis ouvrir http://localhost:8000 dans le navigateur.
Remplir le formulaire de la page Contacts et cliquer sur « Envoyer » :
les données s'affichent dans la console.
