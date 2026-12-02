import requests

BASE_URL = "https://api.frankfurter.dev/v2"


def chercher_taux(base, quote):
    url = f"{BASE_URL}/rate/{base}/{quote}"
    try:
        reponse = requests.get(url, timeout=10)
    except requests.exceptions.RequestException:
        print("  Pas de connexion au reseau.")
        return None
    if reponse.status_code != 200:
        print("  Devise introuvable ou erreur serveur.")
        return None
    return reponse.json()["rate"]


def top_3(base="EUR"):
    url = f"{BASE_URL}/rates"
    try:
        reponse = requests.get(url, params={"base": base}, timeout=10)
    except requests.exceptions.RequestException:
        print("  Pas de connexion au reseau.")
        return None
    if reponse.status_code != 200:
        print("  Erreur serveur.")
        return None
    data = [d for d in reponse.json() if d["rate"] > 0]
    # Plus le taux est petit, plus la devise est forte par rapport à la base
    data.sort(key=lambda d: d["rate"])
    return data[:3]


def choix_1():
    base = input("Devise de départ (ex: EUR) : ").strip().upper()
    quote = input("Devise d'arrivée (ex: TND) : ").strip().upper()
    taux = chercher_taux(base, quote)
    if taux is not None:
        print(f"  1 {base} = {taux} {quote}")


def choix_2():
    base = "EUR"
    resultat = top_3(base)
    if resultat is None:
        return
    print(f"  Top 3 des devises les plus fortes face à {base} :")
    for i, d in enumerate(resultat, start=1):
        valeur = 1 / d["rate"]
        print(f"  {i}. {d['quote']} : 1 {d['quote']} = {valeur:.3f} {base}")


def menu():
    while True:
        print("\n===== MENU =====")
        print("1. Donner deux devises (voir le taux)")
        print("2. Voir le top 3 des devises")
        print("3. Quitter")
        choix = input("Ton choix (1-3) : ").strip()

        if choix == "1":
            choix_1()
        elif choix == "2":
            choix_2()
        elif choix == "3":
            print("Au revoir !")
            break
        else:
            print("  Choix invalide, tape 1, 2 ou 3.")


menu()
