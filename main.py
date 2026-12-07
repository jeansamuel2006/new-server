"""Serveur web simple (sans framework) qui renvoie des pages HTML.

Il utilise le module standard http.server :
- tout GET renvoie une page HTML (Contacts par défaut, 404 si la route
  est inconnue, 500 en cas d'erreur) ;
- tout POST affiche dans la console les données reçues du formulaire.
"""
import os
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "localhost"
PORT = 8000
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")

# Association route GET -> fichier HTML
ROUTES = {
    "/": "contacts.html",
    "/contacts": "contacts.html",
    "/index": "index.html",
    "/home": "index.html",
    "/catalog": "catalog.html",
    "/category": "category.html",
}


def render(filename):
    """Lit un fichier du dossier templates via un gestionnaire de contexte."""
    path = os.path.join(TEMPLATES_DIR, filename)
    with open(path, encoding="utf-8") as file:
        return file.read()


class SimpleHandler(BaseHTTPRequestHandler):
    """Gère les requêtes GET et POST et renvoie du HTML."""

    def _send_html(self, content, status=200):
        """Envoie une réponse HTML avec le bon Content-Type."""
        body = content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        """Renvoie la page demandée (Contacts par défaut), sinon 404 / 500."""
        try:
            filename = ROUTES.get(self.path)
            if filename is None:
                self._send_html(render("404.html"), status=404)
            else:
                self._send_html(render(filename), status=200)
        except Exception as exc:
            print(f"Erreur serveur : {exc}")
            self._send_html(render("500.html"), status=500)

    def do_POST(self):
        """Lit les données du formulaire et les affiche dans la console."""
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8")
        data = urllib.parse.parse_qs(raw)

        print("=== Données reçues (POST) ===", flush=True)
        for key, values in data.items():
            print(f"  {key} : {', '.join(values)}", flush=True)

        # On réaffiche la page Contacts après l'envoi du formulaire.
        self._send_html(render("contacts.html"), status=200)


def main():
    """Démarre le serveur HTTP."""
    server = HTTPServer((HOST, PORT), SimpleHandler)
    print(f"Serveur démarré sur http://{HOST}:{PORT}  (Ctrl+C pour arrêter)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt du serveur.")
        server.server_close()


if __name__ == "__main__":
    main()
