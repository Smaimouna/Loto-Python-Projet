import random

def generer_tirage():
    """Génère 10 numéros uniques entre 1 et 49."""
    return sorted(random.sample(range(1, 50), 10))

def saisir_numeros():
    """Demande à l'utilisateur 10 numéros valides."""
    numeros = set()

    print("Saisissez 10 numéros entre 1 et 49 :")

    while len(numeros) < 10:
        try:
            n = int(input(f"Numéro {len(numeros)+1} : "))
            if n < 1 or n > 49:
                print("❌ Le numéro doit être entre 1 et 49.")
            elif n in numeros:
                print("❌ Vous avez déjà saisi ce numéro.")
            else:
                numeros.add(n)
        except ValueError:
            print("❌ Veuillez entrer un nombre valide.")

    return sorted(numeros)

def comparer(tirage, choix):
    """Retourne une liste indiquant si chaque numéro est gagnant."""
    return [num in tirage for num in choix]

def compter_gagnants(resultats):
    """Compte le nombre de True dans la liste."""
    return sum(resultats)

def recompense(nb):
    """Retourne une récompense selon le nombre de bons numéros."""
    if nb <= 2:
        return "Aucune récompense"
    elif nb <= 4:
        return "Petit lot"
    elif nb <= 6:
        return "Lot moyen"
    elif nb <= 8:
        return "Gros lot"
    elif nb <= 9:
        return "Super lot"
    else:
        return "JACKPOT !!!"

def main():
    print(" Bienvenue dans le jeu du Loto !\n")

    tirage = generer_tirage()
    print("Tirage :", tirage)

    choix = saisir_numeros()
    print("Vos numéros :", choix)

    resultats = comparer(tirage, choix)

    print("\nRésultats :")
    for num, ok in zip(choix, resultats):
        print(f"{num} → {'Gagnant' if ok else 'Perdu'}")

    nb_gagnants = compter_gagnants(resultats)
    print(f"\nVous avez {nb_gagnants} numéro(s) gagnant(s).")

    print(" Récompense :", recompense(nb_gagnants))

if __name__ == "__main__":
    main()