import requests

def chercher_taux(base, quote):
    url = f"https://api.frankfurter.dev/v2/rate/{base}/{quote}"
    try:
        reponse = requests.get(url, timeout=10)
    except requests.exceptions.RequestException:
        print("  Pas de connexion au reseau.")
        return None
    if reponse.status_code != 200:
        print("  Devise introuvable ou erreur serveur.")
        return None
    data = reponse.json()
    return data["rate"]



    