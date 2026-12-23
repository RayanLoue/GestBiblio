def prochain_id(liste, prefixe):
    """Exemple : L001, L002, L003..."""
    numeros = [int(element["id"][len(prefixe):]) for element in liste]
    return f"{prefixe}{max(numeros, default=0) + 1:03d}"
