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


def main():
    grille = [" "] * 9
    joueur = 1

    afficher_explication()

    while True:
        afficher_grille(grille)

        selection = input("Joueur " + str(joueur) + " entrez un numéro de case de 1 à 9 : ")

        print("Vous avez sélectionné", selection)

        # on change de joueur pour le prochain tour
        if joueur == 1:
            joueur = 2
        else:
            joueur = 1


if __name__ == "__main__":
    main()