
###########################
#   PEG SOLITAIRE - TIPE  #
###########################

# La première partie du code (jusque ligne 350) implémente une interface interactive et jouable manuellement avec Tkinter.
# La suite se concentre sur le coeur du TIPE (test de Klein ligne 422, fonctions Pagoda ligne 457) suivi du backtracking.



#######################################################################################################################################
# Bibliothèques 

import tkinter as tk
from tkinter import messagebox
import time
import random
#######################################################################################################################################
# Choix du plateau

def choix_plateau():
    global plateau_initial, plateau_final, module, etapes_inverses
    options = {1: " Plateau en croix",
               2: " Plateau en octogonal [insoluble]",
               3: " Module sommet ∇",
               4: " Module sommet Δ",
               5: " Graphe"}
                                                                                                        # choix interactif
    print("_____________________________________________\n")
    for key, description in options.items():
        print(f"{key}. {description}")
    print("_____________________________________________\n")
    choix = int(input("Choix du plateau : "))
    if 1 > choix or 5 < choix:
        choix = 1
    print("Vous avez choisi :" + str(options[choix]))
                                                                                                        # contient les informations pour chaque plateau
    dico_param = {1:([[0,0,1,1,1,0,0],
                      [0,0,1,1,1,0,0],
                      [1,1,1,1,1,1,1],
                      [1,1,1,2,1,1,1],
                      [1,1,1,1,1,1,1],
                      [0,0,1,1,1,0,0],
                      [0,0,1,1,1,0,0]], 
                     '0022200002220022222222221222222222200222000022200',
                     False,
                     8),
                  2:([[0,0,1,1,1,0,0],
                      [0,1,1,1,1,1,0],
                      [1,1,1,1,1,1,1],
                      [1,1,1,2,1,1,1],
                      [1,1,1,1,1,1,1],
                      [0,1,1,1,1,1,0],
                      [0,0,1,1,1,0,0]], 
                     '0022200002220022222222221222222222200222000022200',
                     False,
                     5),
                  3:([[0,0,0,0,0,0,0,0,0,0,0,0,0],
                      [0,0,2,2,2,2,1,2,2,2,2,0,0],
                      [0,0,2,1,2,1,2,1,2,1,1,0,0],
                      [0,0,2,2,2,2,2,2,2,2,2,0,0],
                      [0,0,2,2,2,2,2,2,2,2,2,0,0],
                      [0,0,2,2,2,2,1,2,2,2,2,0,0],
                      [0,0,2,2,2,2,2,2,1,2,2,0,0],
                      [0,0,2,2,2,2,2,1,2,2,2,0,0],
                      [0,0,2,2,2,1,2,2,2,2,2,0,0],
                      [0,0,2,2,2,2,1,2,2,2,2,0,0],
                      [0,0,2,2,2,2,2,2,2,2,2,0,0],
                      [0,0,2,2,2,2,1,2,2,2,2,0,0],
                      [0,0,2,2,2,2,1,2,2,2,2,0,0]],
                     '0'*15+'2'*9+'000012222222200'+'0022222222200'*10,
                     True,
                     0),
                  4:([[0,2,2,2,2,2,2,2,2,2,2,2,0],
                      [0,2,2,2,2,1,2,2,2,2,2,2,0],
                      [0,2,2,2,2,2,2,2,2,2,2,2,0],
                      [0,2,2,2,2,1,2,2,2,2,2,2,0],
                      [0,2,2,2,2,2,2,1,2,2,2,2,0],
                      [0,2,2,2,2,2,1,2,2,2,2,2,0],
                      [0,2,2,2,2,2,2,2,2,2,2,2,0],
                      [0,2,2,2,2,2,1,2,2,2,2,2,0],
                      [0,2,2,2,1,2,2,2,1,2,2,2,0],
                      [0,2,2,2,2,2,2,2,2,2,2,2,0],
                      [0,1,1,2,1,1,2,1,1,2,1,2,0],
                      [0,2,2,2,2,1,1,1,2,2,2,2,0],
                      [0,2,2,2,2,2,2,2,2,2,2,2,0]],
                     '0222212222220' + '0222222222220'*9 + '0222222222210'+'0222222222220'*2,
                     True,
                     0),
                  5:([[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,2,2,2,1,2,1,2,1,2,1,2,1,2,2,2,2,2,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,1,2,2,2,2,2,2,2,1,2,2,2,2,2,2],
                      [2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,1,2,2,2,2,2],
                      [2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,1,2,2,2,2],
                      [2,2,2,2,2,2,1,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,1,2,2,2,2],
                      [2,2,2,2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [2,2,2,1,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,1,2,2,2,2],
                      [2,2,1,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,1,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,1,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,1,2,2,2],
                      [2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,1,2,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2],
                      [2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,1,2,2,2,2],
                      [2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,1,2,2,2,2,2,2,2,2,2,2,2],
                      [2,1,2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [1,1,2,2,2,2,2,2,1,2,1,2,1,2,1,1,2,1,1,2,1,2,1,2,1,2,1,2,1,2],
                      [1,2,2,2,1,2,1,2,2,2,2,2,2,2,2,1,1,1,2,2,2,2,2,2,2,1,2,2,2,1],
                      [1,1,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [2,1,2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1],
                      [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
                      [2,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1],
                      [2,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2],
                      [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]],
                     '2' * 375 + '1' + '2' * 524,
                     True,
                     0)}
    plateau_initial, plateau_final, module, etapes_inverses = dico_param[choix]
                   
choix_plateau()

#######################################################################################################################################
# Initialisation variables globales

taille_plateau = len(plateau_initial)

plateau = [ligne[:] for ligne in plateau_initial]

coups = []                                                                                              # coups joués manuellement
                    
pion_select = None

gagne = False

mode_manuel = True

deplacement_vertical = {'G': 0, 'D': 0, 'H': -1, 'B': 1}

deplacement_horizontal = {'G': -1, 'D': 1, 'H': 0, 'B': 0}

win = tk.Tk()
win.title("TIPE - Peg Solitaire")

can = tk.Canvas(win, width=500, height=500)
can.pack()

#######################################################################################################################################
# Fonctions utilitaires

def compter_pions(num_plateau):
    cpt = 0
    for i in range(len(num_plateau)):
        if num_plateau[i] == '1':
            cpt += 1
    return cpt



def associer_numero(plateau):
    n = len(plateau)
    s = ''
    for i in range(n):
        for j in range(n):
            s += str(plateau[i][j])
    return s 

#######################################################################################################################################
# Création de plateaux

def plateau_aleatoire():
    global plateau, mode_manuel
    mode_manuel = True
    plateau = [ligne[:] for ligne in plateau_initial]
    nb_emplacements = random.randint(1, min(15, compter_pions(associer_numero(plateau))-1))
    coord_2 = [(i, j) for i in range(taille_plateau) for j in range(taille_plateau) if plateau_initial[i][j] == 1]
    random.shuffle(coord_2)
    for i in range(nb_emplacements):
        if coord_2:
            x, y = coord_2[i]
            plateau[x][y] = 2
    dessiner(plateau)

#######################################################################################################################################
# Fonctions d'affichage

def dessiner(plateau):
    can.delete("all")
    taille_cellules = 500 // taille_plateau
    can.create_rectangle(0, 0, 500, 500, fill='white', outline="")
    type_cellule = {1: lambda k: "#" + format(140 + k, '02x') + "0000",
                    2: lambda k: "#" + format(220 - 2*k, '02x') + format(220 - 2*k, '02x') + format(220 - 2*k, '02x'),
                    3: lambda k: "#" + format(140 + 2*k, '02x') + format(100 + 2*k, '02x') + format(100 + 2*k, '02x')}
    for i in range(taille_plateau):
        for j in range(taille_plateau):
            degrad_x = (1/2)*taille_cellules*(2*j + 1)
            degrad_y = (1/2)*taille_cellules*(2*i + 1)
            degrad_r = (taille_cellules - 4) // 2 * 17 // 20
            if plateau[i][j] > 0:
                couleur = type_cellule[plateau[i][j]]
                for k in range(degrad_r, 0, -1):
                    c = couleur(k)
                    can.create_oval(degrad_x - k, degrad_y - k, degrad_x + k, degrad_y + k, fill = c, outline="")



def jouer_coup(plateau, coup):
    i, j, d = coup
    plateau[i][j] = 2 
    directions = {'D': ((i, j+1), (i, j+2)),                                                            # évite les successions de conditions
                  'B': ((i+1, j), (i+2, j)),
                  'G': ((i, j-1), (i, j-2)),
                  'H': ((i-1, j), (i-2, j))}
    coord1, coord2 = directions[d]
    plateau[coord1[0]][coord1[1]] = 2
    plateau[coord2[0]][coord2[1]] = 1



def afficher_deplacement_suivant(deplacement, taille, liste_fleches):
    if deplacement != []:
        taille_case = 500 // taille_plateau
        i, j, d = deplacement.pop(0)
        x_i, y_i = (j + 0.5) * taille_case, (i + 0.5) * taille_case
        x_f, y_f = (j + 2 * deplacement_horizontal[d] + 0.5) * taille_case, (i + 2 * deplacement_vertical[d] + 0.5) * taille_case
        dessiner(plateau)
        can.update()
        time.sleep(0.001)
        plateau[i][j] = 3
        dessiner(plateau)
        can.update()
        couleur = '#' + format(int(len(liste_fleches)*255/taille), '02x') + '0000'
        can.create_line(x_i, y_i, x_f, y_f, fill=couleur, arrow=tk.LAST, width=4)
        liste_fleches.append((x_i, y_i, x_f, y_f, couleur))
        can.update()
        time.sleep(0.0005)
        plateau[i][j] = 1
        jouer_coup(plateau, (i, j, d))
        dessiner(plateau)
        time.sleep(0.001)
        afficher_deplacement_suivant(deplacement, taille, liste_fleches)
    else:
        dessiner(plateau)
        for e in liste_fleches:
            can.create_line(e[0], e[1], e[2], e[3], fill=e[4], arrow=tk.LAST, width=4)
            can.update()


def affichage0():
    print("_____________________________________________")
    print("\nConfiguration non résoluble par test du groupe de Klein.")
    print("_____________________________________________")



def affichage1(etapes_inverses):
    print("_____________________________________________")
    print()
    print("Nombre d'étapes inverses : " + str(etapes_inverses) + ".")



def affichage2(plateaux_inv):
    print('Backtracking inverse terminé.')
    print('Nombre de plateaux explorés via inverse : ' + str(len(plateaux_inv)) + ".")
    print('Exploration dans le sens direct :')



def affichage3(cpt1, cpt2, non_resolubles, coups_prec, solution):
    print(str(cpt1) + " appels récursifs ont été exécutés.")
    print(str(cpt2) + " appels éliminés par fonctions Pagoda.")
    print(str(len(non_resolubles)) + " (× 8)  plateaux mémorisés. \n")
    if solution:
        print("Solution trouvée : ")
        print(coups_prec[::-1])
    else:
        print("Plateau non résoluble.")
    print("_____________________________________________")

#######################################################################################################################################               
# Fonctions auxiliaires
                  
def mouvement_valide(i, j, i_select, j_select):
    return (((abs(i_select - i) == 2 and j_select == j) or
            (abs(j_select - j) == 2 and i_select == i)) and 
            plateau[i][j] == 2 and plateau[i_select][j_select] == 3 and plateau[(i + i_select) // 2][(j + j_select) // 2] == 1)



def annuler_coup():
    global mode_manuel
    mode_manuel = True
    if len(coups) != 0:
        coup_prec = coups.pop()
        for k in range(3):
            plateau[coup_prec[2*k]][coup_prec[2*k+1]] = 1 + (k % 2) 
        dessiner(plateau)
        win.update()                
    
                
                    
def reinit_plateau():
    global pion_select, gagne, coups, plateau, mode_manuel
    pion_select = None
    gagne = False
    mode_manuel = True
    coups = []
    plateau = [ligne[:] for ligne in plateau_initial]
    dessiner(plateau)
    win.update()            


                 
#######################################################################################################################################
# Fonction principale de jeu manuel 

def peg_solitaire(clic):
    global pion_select, gagne
    j = clic.x // (500 // taille_plateau)                                                               # récuperation des coordonnées du 
    i = clic.y // (500 // taille_plateau)                                                               # pion concerné par le clic
    if gagne or i >= taille_plateau or j >= taille_plateau:
        return
    if pion_select == None:                                                                             # selection du pion à déplacer
        if plateau[i][j] == 1:
            pion_select = (i, j)
            plateau[i][j] = 3
    else:                                                                                               # si on a déjà selectionné un pion
        i_select, j_select = pion_select
        if mouvement_valide(i, j, i_select, j_select):
            saut_i = (i + i_select) // 2
            saut_j = (j + j_select) // 2
            coups.append((i_select, j_select, i, j, saut_i, saut_j))
            plateau[i_select][j_select] = 2
            plateau[i][j] = 1
            plateau[saut_i][saut_j] = 2
        else:
            plateau[i_select][j_select] = 1
        pion_select = None
    dessiner(plateau)
    if associer_numero(plateau) == plateau_final:                                                       # condition de fin de jeu
        gagne = True
        messagebox.showinfo("Fin de partie", "Vous avez gagné !")

#######################################################################################################################################   
# Fonctions auxiliaires de jeu automatique

def numero_min(num_plateau):                                                                            # associe a un groupe de huit plateaux                                                                         
    dict_num = {}                                                                                       # égaux à symetries / rotations près un
    for _ in range(4):                                                                                  # identifiant unique 
        dict_num[int(num_plateau)] = num_plateau
        num0 = ''.join([num_plateau[taille_plateau * i + taille_plateau-1-j] for i in range(taille_plateau) for j in range(taille_plateau)])
        dict_num[int(num0)] = num0
        num1 = ''.join([num_plateau[taille_plateau * j + taille_plateau-1-i] for i in range(taille_plateau) for j in range(taille_plateau)])
        num_plateau = num1
    return dict_num[min(dict_num.keys())]



def liste_coups_str(num_plateau, inv):
    coups = []
    
    def test_direction(i, j, di, dj, d, d_opp):                                                         # évite les successions de conditions
        i_final = i + di ; i_inter = i + di//2
        j_final = j + dj ; j_inter = j + dj//2
        if 0 <= i_final < taille_plateau and 0 <= j_final < taille_plateau and num_plateau[taille_plateau * i_final + j_final] == '2' and num_plateau[taille_plateau * i_inter + j_inter] == str(1 + inv):
            if inv == 0:
                coups.append((i, j, d))
            else:
                coups.append((i_final, j_final, d_opp))

    for i in range(taille_plateau):
        for j in range(taille_plateau):
            if num_plateau[taille_plateau * i + j] == '1':
                test_direction(i, j, -2, 0, 'H', 'B')
                test_direction(i, j, 0, 2, 'D', 'G')
                test_direction(i, j, 2, 0, 'B', 'H')
                test_direction(i, j, 0, -2, 'G', 'D')
    return coups



def jouer_coup_str(num_plateau, coup, inv):
    i, j, d = coup
    s2 = ''
    directions = {'D': ((i, j+1), (i, j+2)),                                                            # évite les successions de conditions
                  'B': ((i+1, j), (i+2, j)),
                  'G': ((i, j-1), (i, j-2)),
                  'H': ((i-1, j), (i-2, j))}
    for k1 in range(taille_plateau):
        for k2 in range(taille_plateau):
            if (k1, k2) == (i,j) or (k1, k2) == directions[d][0]:
                    s2 += str(2 - inv)
            elif (k1, k2) == directions[d][1]:
                s2 += str(1 + inv)
            else:
                s2 += num_plateau[taille_plateau * k1 + k2]
    return s2



def construire_sol(num_plateau, plateaux_inv):                                                          # construit une liste de coups menant a la 
    solution = []                                                                                       # victoire grâce a plateaux_inv
    while compter_pions(num_plateau) > 1:
        coups = liste_coups_str(num_plateau, 0)
        i = 0
        id1 = numero_min(jouer_coup_str(num_plateau, coups[i], 0))
        while not id1 in plateaux_inv:
            i += 1
            id1 = numero_min(jouer_coup_str(num_plateau, coups[i], 0))
        num_plateau = jouer_coup_str(num_plateau, coups[i], 0)
        solution.append(coups[i])
    return solution[::-1]

#######################################################################################################################################
# Klein & Pagoda

klein = [[   0,       0,    (-1, 1), ( 1,-1), (-1,-1),    0,       0   ],                              # groupe de Klein représenté par (Z/2Z)²
         [   0,    (-1, 1), ( 1,-1), (-1,-1), (-1, 1), ( 1,-1),    0   ],
         [(-1, 1), ( 1,-1), (-1,-1), (-1, 1), ( 1,-1), (-1,-1), (-1, 1)],
         [( 1,-1), (-1,-1), (-1, 1), ( 1,-1), (-1,-1), (-1, 1), ( 1,-1)],
         [(-1,-1), (-1, 1), ( 1,-1), (-1,-1), (-1, 1), ( 1,-1), (-1,-1)],
         [   0,    ( 1,-1), (-1,-1), (-1, 1), ( 1,-1), (-1,-1),    0   ],
         [   0,       0,    (-1, 1), ( 1,-1), (-1,-1),    0,       0   ]] 



def op_klein(elem1, elem2):                                                                             # opérations sur le groupe de Klein
    e11, e12 = elem1
    e21, e22 = elem2
    return e11 * e21, e12 * e22


    
def eval_klein(num_plateau):
    eval1 = (1, 1)
    eval2 = (1, 1)
    for k in range(len(num_plateau)):
        if num_plateau[k] == '1':
            j = k % taille_plateau
            i = (k - j) // taille_plateau
            eval1 = op_klein(eval1, klein[i][j])
            eval2 = op_klein(eval2, klein[taille_plateau-1-j][i])
    return eval1, eval2



def test_klein(num_plateau):
    return eval_klein(num_plateau) == eval_klein(plateau_final)



fonctions_pag = [[[ 0, 0, 0, 1, 0, 0, 0],                                                               # cinq fonctions Pagoda (3 + 2 à rotation près)
                  [ 0, 0, 0, 0, 0, 0, 0],
                  [-1, 1, 0, 1, 0, 1,-1],
                  [ 0, 0, 0, 0, 0, 0, 0],
                  [-1, 1, 0, 1, 0, 1,-1],
                  [ 0, 0, 0, 0, 0, 0, 0],
                  [ 0, 0, 0, 1, 0, 0, 0]],
                 
                 [[ 0, 0, 0, 0, 0, 0, 0],
                  [ 0, 0, 0, 1, 0, 0, 0],
                  [-1, 1, 0, 1, 0, 1,-1],
                  [ 0, 0, 0, 0, 0, 0, 0],
                  [-1, 1, 0, 1, 0, 1,-1],
                  [ 0, 0, 0, 1, 0, 0, 0],
                  [ 0, 0, 0, 0, 0, 0, 0]],
                 
                 [[ 0, 0,-1, 0,-1, 0, 0],
                  [ 0, 0, 1, 1, 1, 0, 0],
                  [-1, 1, 0, 1, 0, 1,-1],
                  [ 0, 1, 1, 0, 1, 1, 0],
                  [-1, 1, 0, 1, 0, 1,-1],
                  [ 0, 0, 1, 1, 1, 0, 0],
                  [ 0, 0,-1, 0,-1, 0, 0]]]


def eval_pagoda(num_plateau):
    eval1 = 0; eval2 = 0; eval3 = 0; eval4 = 0; eval5 = 0
    for k in range(len(num_plateau)):
        if num_plateau[k] == '1':
            j = k % taille_plateau
            i = (k - j) // taille_plateau
            eval1 += fonctions_pag[0][i][j]
            eval2 += fonctions_pag[0][taille_plateau-1-j][i]
            eval3 += fonctions_pag[1][i][j]
            eval4 += fonctions_pag[1][taille_plateau-1-j][i]
            eval5 += fonctions_pag[2][i][j]
    return eval1, eval2, eval3, eval4, eval5



def test_pagoda(num_plateau, eval_plateau_final):
    eval_num_plateau = eval_pagoda(num_plateau)
    for i in range(5):
        if eval_num_plateau[i] < eval_plateau_final[i]:
            return False
    return True
    
#######################################################################################################################################
# Backtracking inverse

def backtrack_inv(plateaux_explores, nb_pions, stop):                                                   # part de la configuration finale
    if nb_pions > stop:
        return plateaux_explores
    else:
        plateaux_explores2 = set()
        for num_plateau in plateaux_explores:
            coups_possibles = liste_coups_str(num_plateau, 1)
            for coup in coups_possibles:
                num_plateau2 = numero_min(jouer_coup_str(num_plateau, coup, 1))
                if not num_plateau2 in plateaux_explores2:
                    plateaux_explores2.add(num_plateau2)
        plateaux_explores = plateaux_explores | plateaux_explores2
        return backtrack_inv(plateaux_explores, nb_pions + 1, stop)

#######################################################################################################################################  
# Résolution par backtracking

def resol_backtrack(num_plateau):
    
    if not(module) and not(test_klein(num_plateau)):                                                    # profiter de l'évaluation paresseuse
        affichage0()
        return None, 0
    
    if not(module):
        eval_plateau_final = eval_pagoda(plateau_final)
    coups_prec = [] ; non_resolubles = set() 
    cpt1 = 0 ; cpt2 = 0
    affichage1(etapes_inverses)
    plateaux_inv = backtrack_inv({plateau_final}, 1, etapes_inverses)
    affichage2(plateaux_inv)

    def aux(num_plateau1, nb_pions):                                                                    # fonction effectuant le backtracking principal
        nonlocal cpt1, cpt2, coups_prec
        identifiant = numero_min(num_plateau1)
        cpt1 += 1
        if cpt1 % 20000 == 0:                                                                           # connaître le nombre de plateaux explorés
            print(cpt1)
        if identifiant in non_resolubles:                                                               # memorisation (élagage de l'arbre d'appels)
            return None
        elif not(module) and not(test_pagoda(num_plateau1, eval_plateau_final)):                        # pagoda (élagage)
            cpt2 += 1
            return None
        elif not(module) and nb_pions <= etapes_inverses:                                               # backtracking inverse (élagage)
            if identifiant in plateaux_inv:
                coups2 = construire_sol(num_plateau1, plateaux_inv)
                coups_prec = coups2 + coups_prec
                return 'Solution'
            else:
                return None
        elif module and identifiant == numero_min(plateau_final):                                                              
            return 'Solution'
        else:                                                                                           # sinon, on effectue des appels récursifs
            coups_possibles = liste_coups_str(num_plateau1, 0)
            for coup in coups_possibles:                                                                # appel récursif sur chacun des plateaux accessibles 
                num2 = jouer_coup_str(num_plateau1, coup, 0)
                appl_rec = aux(num2, nb_pions - 1)
                if appl_rec != None:                                                                    # une solution a ete trouvée                                                                   
                    coups_prec.append(coup)
                    return 'Solution'
            non_resolubles.add(identifiant)                                                             # mémorisation
            return None

    resultat = aux(num_plateau, compter_pions(num_plateau))
    if resultat == None:                                                                                # pas de solution
        affichage3(cpt1, cpt2, non_resolubles, coups_prec, False)
        return None, cpt1
    else:                                                                                               # solution
        affichage3(cpt1, cpt2, non_resolubles, coups_prec, True)
        return coups_prec[::-1], cpt1

#######################################################################################################################################
# Gestion des deux modes de jeu

def changer_mode():                                                                                     # permet de passer de résolution automatique à manuelle
    global mode_manuel
    mode_manuel = not mode_manuel
    if mode_manuel:
        can.bind("<Button-1>", peg_solitaire)
        dessiner(plateau)
        win.mainloop()
    else:
        resoudre_et_afficher()
    


def gerer_temps(temps):                                                                                 # affichage du temps de calcul
    minutes, secondes = divmod(temps, 60)
    millisecondes = int((temps - int(temps)) * 1000)
    return "Temps de calcul : {:02.0f}:{:02.0f}.{:03d}".format(minutes, secondes, millisecondes)    
  
  

def resoudre_et_afficher():                                                                             # affiche la solution trouvée par backtracking
    global coups    
    plateau2 = [ligne[:] for ligne in plateau]
    t1 = time.time()
    resolution, cpt = resol_backtrack(associer_numero(plateau2))
    t2 = time.time()
    temps_ecoule = t2 - t1
    temps = gerer_temps(temps_ecoule)
    temps_label.config(text=temps)
    nombre_noeuds_label.config(text="Nombre de noeuds explorés : {}".format(cpt))
    if resolution != None:
        coups = []
        afficher_deplacement_suivant(resolution, len(resolution), [])
    else:
        messagebox.showinfo("Erreur", "Plateau non résoluble.")
    
#######################################################################################################################################
# Boutons de la fenêtre et fermeture

cadre_boutons = tk.Frame(win)
cadre_boutons.pack(side="bottom", pady=15) 

cadre_boutons = tk.Frame(win)
cadre_boutons.pack(side="bottom", pady=10, fill="x") 

reinitialiser = tk.Button(cadre_boutons, text="Réinitialiser", command=reinit_plateau)
reinitialiser.pack(side="left", padx=5)  

annuler = tk.Button(cadre_boutons, text="Annuler", command=annuler_coup)
annuler.pack(side="left", padx=5) 

changer_mode_button = tk.Button(cadre_boutons, text="Solution automatique", command=changer_mode)
changer_mode_button.pack(side="left", padx=5) 

plateau_aleatoire_button = tk.Button(cadre_boutons, text="Plateau aléatoire", command=plateau_aleatoire)
plateau_aleatoire_button.pack(side="left", padx=5)

cadre_boutons.place(relx=0.5, rely=1.0, anchor=tk.S)

temps_label = tk.Label(win, text="", font=("Arial", 9), pady=3)
temps_label.pack(side = "right")

nombre_noeuds_label = tk.Label(win, text="", font=("Arial", 9), pady=3)
nombre_noeuds_label.pack(side="left")


#######################################################################################################################################
# Lancement

can.bind("<Button-1>", peg_solitaire)
dessiner(plateau)
win.mainloop()







































