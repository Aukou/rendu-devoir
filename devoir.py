import random

import json

import os

from datetime import datetime
 
SAVE_FILE = "historique_shifumi.json"

MOVES = ["pierre", "feuille", "ciseau"]
 
BEATS = {

    "pierre": "ciseau",

    "feuille": "pierre",

    "ciseau": "feuille"

}
 
def charger_historique():

    if not os.path.exists(SAVE_FILE):

        return []

    try:

        with open(SAVE_FILE, "r", encoding="utf-8") as f:

            return json.load(f)

    except:

        return []
 
def sauvegarder_historique(historique):

    with open(SAVE_FILE, "w", encoding="utf-8") as f:

        json.dump(historique, f, indent=2, ensure_ascii=False)
 
def determiner_resultat(joueur, cpu):

    if joueur == cpu:

        return "égalité"

    if BEATS[joueur] == cpu:

        return "victoire"

    return "défaite"
 
def jouer_partie(historique):

    print("\nNouvelle partie – 'annuler' pour revenir au menu\n")

    while True:

        choix = input("Pierre, Feuille, Ciseau ? ").strip().lower()

        if choix == "annuler":

            print("Partie annulée.\n")

            return

        if choix not in MOVES:

            print("Choix invalide.\n")

            continue

        cpu = random.choice(MOVES)

        resultat = determiner_resultat(choix, cpu)

        print(f"\nVous      : {choix}")

        print(f"Ordinateur : {cpu}")

        if resultat == "victoire":

            print("→ VICTOIRE !")

        elif resultat == "défaite":

            print("→ Défaite")

        else:

            print("→ Égalité")

        print()

        historique.append({

            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

            "joueur": choix,

            "cpu": cpu,

            "resultat": resultat

        })

        sauvegarder_historique(historique)

        while True:

            print("[1] Rejouer    [2] Menu")

            action = input("→ ").strip()

            if action == "1":

                break

            if action == "2":

                return

            print("Choix invalide.\n")
 
def afficher_historique(historique):

    if not historique:

        print("\nAucune partie enregistrée.\n")

        input("Entrée pour revenir...")

        return
 
    historique = historique[::-1]

    page = 0

    par_page = 8
 
    while True:

        debut = page * par_page

        fin = debut + par_page

        page_actuelle = historique[debut:fin]
 
        print(f"\nHistorique (page {page+1})")

        print("═" * 68)

        print(f"{'Date':<20} {'Joueur':<10} {'CPU':<10} {'Résultat':<12}")

        print("─" * 68)

        for p in page_actuelle:

            print(f"{p['date']:<20} {p['joueur']:<10} {p['cpu']:<10} {p['resultat']:<12}")

        print("═" * 68)

        print("\n[n] suivante   [p] précédente   [r] retour")

        cmd = input("→ ").strip().lower()

        if cmd == "n" and fin < len(historique):

            page += 1

        elif cmd == "p" and page > 0:

            page -= 1

        elif cmd == "r":

            return
 
def afficher_statistiques(historique):

    if not historique:

        print("\nAucune partie jouée.\n")

        input("Entrée pour revenir...")

        return
 
    total = len(historique)

    victoires = sum(1 for p in historique if p["resultat"] == "victoire")

    defaites = sum(1 for p in historique if p["resultat"] == "défaite")

    decisives = victoires + defaites

    taux = (victoires / decisives * 100) if decisives > 0 else 0
 
    stats = {m: {"joue": 0, "gagne": 0} for m in MOVES}

    for p in historique:

        m = p["joueur"]

        stats[m]["joue"] += 1

        if p["resultat"] == "victoire":

            stats[m]["gagne"] += 1
 
    meilleur = max(

        ((s["gagne"] / s["joue"] if s["joue"] > 0 else 0, m) for m, s in stats.items()),

        key=lambda x: x[0],

        default=(0, "—")

    )

    meilleure_main = meilleur[1]
 
    print("\n" + "═" * 45)

    print("         STATISTIQUES")

    print("═" * 45)

    print(f"Parties jouées      : {total}")

    print(f"Victoires           : {victoires} ({taux:.1f}%)")

    print(f"Défaites            : {defaites}")

    print(f"Égalités            : {total - victoires - defaites}")

    print(f"Meilleure main      : {meilleure_main}")

    print("\nDétail :")

    for m in MOVES:

        s = stats[m]

        t = (s["gagne"] / s["joue"] * 100) if s["joue"] > 0 else 0

        print(f"  {m:<10} {s['gagne']:2d}/{s['joue']:2d} → {t:5.1f}%")

    print("═" * 45 + "\n")

    input("Entrée pour revenir...")
 
def main():

    hist = charger_historique()

    while True:

        print("\n" + "═" * 35)

        print("          SHIFUMI")

        print("═" * 35)

        print("1. Nouvelle partie")

        print("2. Historique")

        print("3. Statistiques")

        print("4. Quitter")

        print("═" * 35)

        choix = input("Choix (1-4) : ").strip()

        if choix == "1":

            jouer_partie(hist)

        elif choix == "2":

            afficher_historique(hist)

        elif choix == "3":

            afficher_statistiques(hist)

        elif choix == "4":

            print("\nÀ bientôt !\n")

            break

        else:

            print("Choix invalide.\n")
 
if __name__ == "__main__":

    main()
 