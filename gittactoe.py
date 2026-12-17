#!/usr/bin/env python3
"""
Description : Ce code sert de structure de base pour un programme Python. Il permet d'organiser le code autour d'une fonction principale qui pourra être complétée par la suite.
Auteurs : Leandro Mendes Graça 
 Mauro Sfregola
Date : 2026-12-03
Version : 0.1.0
"""
def main():
 pass
if __name__ == "__main__":
 main()

# tic tac toe (Partie 4)
# 1. Afficher le principe du jeu (2 joueurs)
#
# 2. Afficher la grille de jeu
#
# 3. Demander au joueur actuel (1 ou 2) une position de 1 à 9
#    - Vérifier que c'est bien un chiffre entre 1 et 9
#    - Vérifier que la case est vide
#    - Si une des conditions est fausse :
#         afficher un message d'erreur
#         recommencer le point 3
#
# 4. Vérifier s'il y a un gagnant
#    - Si oui :
#         afficher la grille
#         arrêter le programme
#    - Si non :
#         vérifier si toutes les cases sont remplies
#         - Si non : changer de joueur, retourner au point 2
#         - Si oui : afficher "Match nul", arrêter le programme

def afficher_explication():
    print("Bienvenue dans le jeu du tic tac toe !")
    print("Le jeu se joue à 2 joueurs, chacun entre son tour.")
    print("Pour jouer, entrez un numéro de case de 1 à 9.")
    print()

def afficher_grille(grille):
    print(grille[0], "|", grille[1], "|", grille[2])
    print("--+---+--")
    print(grille[3], "|", grille[4], "|", grille[5])
    print("--+---+--")
    print(grille[6], "|", grille[7], "|", grille[8])
    print()

def demande_position(grille, joueur):
    while True:
        saisie = input("Joueur " + str(joueur) + " entrez un numéro de case de 1 à 9 : ")

        saisie = saisie.rstrip()
        saisie = saisie.lstrip()

        if not saisie.isdigit():
            print("Erreur : vous devez entrer un chiffre.")
            continue

        position = int(saisie)

        if position < 1 or position > 9:
            print("Erreur : le chiffre doit être entre 1 et 9.")
            continue

        if grille[position - 1] != " ":
            print("Erreur : cette case est déjà prise.")
            continue

        return position

def verifie_victoire(grille, symbole):

    # toutes les combinaisons de 3 cases alignées (index de 0 à 8)
    combinaisons = [

        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # lignes
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # colonnes
        (0, 4, 8), (2, 4, 6)              # diagonales
    ]

    for a, b, c in combinaisons:

        if grille[a] == symbole and grille[b] == symbole and grille[c] == symbole:
            return True
    return False
 
def grille_pleine(grille):

    for case in grille:

        if case == " ":
            return False
    return True

def main():

    grille = [" "] * 9
    joueur = 1
    afficher_explication()
 
    while True:

        afficher_grille(grille)
 
        position = demande_position(grille, joueur)
 
        if joueur == 1:
            symbole = "X"

        else:
            symbole = "O"
 
        grille[position - 1] = symbole
 
        if verifie_victoire(grille, symbole):

            afficher_grille(grille)
<<<<<<< Updated upstream
=======
            print("Match nul!")
            break
>>>>>>> Stashed changes

            print("Le joueur", joueur, "a gagné !")

            break
 
        if grille_pleine(grille):

            print("Match nul")

            break
 
        # on change de joueur pour le prochain tour
        if joueur == 1:
            joueur = 2

        else:
            joueur = 1

if __name__ == "__main__":

    main()