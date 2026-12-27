"""Menu principal de GestBiblio."""

TITRE = "=== GestBiblio : bibliothèque de l'école ==="

# Imports des modules
# (chacun ajoute le sien au-dessus de la ligne « fin »)
import livres
import membres
import emprunts
import stats
import livres
import membres
import emprunts
# fin des imports

MENUS = [
    # (chacun ajoute son menu au-dessus de la ligne « fin »)
    ("Livres", livres.menu_livres),
    ("Membres", membres.menu_membres),
    ("Emprunts", emprunts.menu_emprunts),
    ("Statistiques", stats.menu_stats),
    ("Livres", livres.menu_livres),
    ("Membres", membres.menu_membres),
    ("Emprunts", emprunts.menu_emprunts),
    # fin des menus
]


def afficher_menu():
    print()
    print(TITRE)

    for numero, (nom, _) in enumerate(MENUS, start=1):
        print(f"{numero}. {nom}")

    print("0. Quitter")


def lancer():
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "0":
            print("Au revoir !")
            break

        if choix.isdigit() and 1 <= int(choix) <= len(MENUS):
            MENUS[int(choix) - 1][1]()
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    lancer()
        if choix.isdigit() and 1 <= int(choix) <= len(MENUS):
            MENUS[int(choix) - 1][1]()
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    lancer()
