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


if __name__ == "__main__":
    afficher_menu()

