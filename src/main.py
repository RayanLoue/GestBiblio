"""Menu principal de GestBiblio."""

TITRE = "=== GestBiblio ==="

# Imports des modules
# (chacun ajoute le sien au-dessus de la ligne « fin »)
# fin des imports

MENUS = [
    # (chacun ajoute son menu au-dessus de la ligne « fin »)
    # fin des menus
]


def afficher_menu():
    print()
    print(TITRE)
    for numero, (nom, _) in enumerate(MENUS, start=1):
        print(f"{numero}. {nom}")
    print("0. Quitter")

def lancer_menu():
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

def lancer():
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "0":
            print("Au revoir !")
            break
        MENUS[int(choix) - 1][1]()

if __name__ == "__main__":
    afficher_menu()

