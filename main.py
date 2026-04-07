import math

def saisir_matrice():
    print("--- CONFIGURATION DU GRAPHE  ---")
    try:
        n = int(input("Entrez le nombre de sommets : "))
        matrice = []
        for i in range(n):
            ligne = []
            for j in range(n):
                if i == j:
                    ligne.append(0)
                else:
                    val = input(f"Poids de l'arc {i+1} -> {j+1} (ou 'inf') : ").lower()
                    ligne.append(math.inf if val == 'inf' or val == '' else float(val))
            matrice.append(ligne)
        return matrice
    except ValueError:
        print("Erreur de saisie. Fin du programme.")
        return None

def floyd_warshall(D):
    n = len(D)
    # On itère k fois (le pivot)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                # Formule de récurrence matricielle
                D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    return D

def afficher_matrice(matrice, titre):
    print(f"\n{titre}")
    for ligne in matrice:
        # On remplace l'infini par 'INF' pour plus de clarté
        print([v if v != math.inf else "INF" for v in ligne])

if __name__ == "__main__":
    graphe = saisir_matrice()
    if graphe:
        # Affichage de l'état initial
        afficher_matrice(graphe, "MATRICE INITIALE D(0) :")
        
        # Calcul
        resultat = floyd_warshall(graphe)
        
        # Affichage du résultat final (Le plus court chemin entre chaque couple)
        afficher_matrice(resultat, "MATRICE FINALE DES PLUS COURTS CHEMINS D(n) :")
        print("\nCalcul terminé avec succès.")