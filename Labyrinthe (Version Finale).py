# -*- coding: utf-8 -*-
"""
Created on Mon Mar 21 18:41:12 2022

@author: jrnot,huarr
"""

#repere = vers le haut // Nord = 0


from random import *
from time import *
from turtle import *

# Exemple de représentation d'un labyrinthe dans un dictionnaire :

ExempleRepresentationLabyrinthe = {'A': [{'B': 180, 'C': 0}, [0, 0]], # le noeud A est relié à B qui se trouve en dessous de lui et à C qui se trouve au dessus de lui ; il a pour coordonnée (0,0) donc A est l'origine
 'B': [{'A': 0, 'D': 90, 'E': 270}, [0, -1]], # le noeud B est relié à A qui se trouve au dessus de lui, à D qui se trouve à droite et à E qui se trouve à gauche ; ses coordonnées sont (0,-1)
 'C': [{'A': 180, 'F': 90}, [0, 1]], # le noeud C est relié à A qui se trouve en dessous de lui et à F qui se trouve à droite ; ses coordonnées sont (0,1)
 'D': [{'B': 270, 'G': 180, 'H': 90}, [1, -1]], # le noeud D est relié à B qui se trouve à gauche de lui, à G qui se trouve au dessous et à H qui se trouve à droite ; ses coordonnées sont (1,-1)
 'E': [{'B': 90}, [-1, -1]], # le noeud E est relié à B qui se trouve à droite de lui ; ses coordonnées sont (-1,-1)
 'F': [{'C': 270, 'I': 180}, [1, 1]], # le noeud F est relié à C qui se trouve à gauche de lui et à I qui se trouve en dessous, ses coordonnées sont (1,1)
 'G': [{'D': 0}, [1, -2]], # le noeud G est relié à D qui se trouve au dessus de lui, ses coordonnées sont (1,-2)
 'H': [{'D': 270}, [2, -1]], # le noeud H est relié à D qui se trouve à gauche de lui, ses coordonnés sont (2,-1)
 'I': [{'F': 0}, [1, 0]]} # le noeud I est relié à F qui se trouve au dessus de lui, ses coordonnées sont (1,0)

# Commandes à écrire dans la console pour différents affichages :
# affichage(graphe_aledatoire(3000),15) ; permet d'afficher un labyrinthe aléatoire avec sa résolution par l'algorithme de Pledge suivant le mur de gauche
# affichage_versus(graphe_aledatoire(3000),15) ; permet d'afficher un labyrinthe aléatoire avec se résolution par l'algorithme de Pledge suivant le mur de gauche et par l'algorithme de Pledge suivant le mur de droite
# affichage_recursif(graphe_aledatoire(3000),15) ;  permet d'afficher un labyrinthe aléatoire avec se résolution par l'algorithme récursif

# Pour chacune de ces commandes l'argument de graphe_aledatoire() correspond au nombres d'intersection maximum dans le labyrinthe, et le 2nd argument des fonctions affichages() correspond au nombre de pixels entre 2 intersections

def affichage(dico,x):
    """ La fonction permet d'afficher un labyrinthe, et la résolution de celui-ci en suivant l'algorithme de Pledge(suivant le mur de gauche).
    Elle prend comme argument : dico : dictionnaire contenant un graphe représentant le labyrinthe
    x : valeur int représentant la distance en pixels entre 2 intersections du labyrinthe """
    mode("logo")
    tracer(8)
    clear()   
    pendown()
    dico_coord = {"A": (0,0)}
    for cle,values in dico.items():
        penup()
        setx(dico_coord[cle][0])
        sety(dico_coord[cle][1])
        pendown()
        for cle2,values2 in values[0].items():
            if ord(cle2)> ord(cle):
                seth(values2)
                pencolor("black")
                pensize(12)
                forward(x)
                dico_coord[cle2] = (xcor(),ycor())
                backward(x)
    for cle,values in dico.items():
        penup()
        setx(dico_coord[cle][0])
        sety(dico_coord[cle][1])
        pendown()
        for cle2,values2 in values[0].items():
            if ord(cle2)> ord(cle):
                seth(values2)
                pencolor("white")
                pensize(7)
                forward(x)
                dico_coord[cle2] = (xcor(),ycor())
                backward(x)
    tracer(True)
    sortie = ""
    penup()
    while sortie == "":
        cle = list(dico.keys())
        i = randint(0,len(cle))
        if len(list(dico[cle[i]][0].keys())) == 1:
            sortie = cle[i]
            goto(dico_coord[sortie][0],dico_coord[sortie][1])
            pendown()
            if 90 not in list(dico[cle[i]][0].values()):
                pencolor("yellow")
                pensize(5)
                seth(90)
                forward(x/5)
            else:
                pencolor("yellow")
                pensize(5)
                seth(270)
                forward(x/5)
    spawn = cle[randint(0,len(cle))]
    while spawn == sortie:
        spawn = cle[randint(0,len(cle))]
    pencolor("red")
    pensize(2)
    penup()
    liste = Pledge_gauche(spawn,sortie,dico)
    goto(dico_coord[liste[0]][0],dico_coord[liste[0]][1])
    for elt in liste:
        pendown()
        goto(dico_coord[elt][0],dico_coord[elt][1])
    sleep(3)
    bye()
    return

def affichage_recursif(dico,x):
    """ La fonction permet d'afficher un labyrinthe, et la résolution de celui-ci en suivant l'algorithme récursif.
    Elle prend comme argument : dico : dictionnaire contenant un graphe représentant le labyrinthe
    x : valeur int représentant la distance en pixels entre 2 intersections du labyrinthe """
    mode("logo")
    tracer(15)
    clear()   
    pendown()
    dico_coord = {"A": (0,0)}
    for cle,values in dico.items():
        penup()
        setx(dico_coord[cle][0])
        sety(dico_coord[cle][1])
        pendown()
        for cle2,values2 in values[0].items():
            if ord(cle2)> ord(cle):
                seth(values2)
                pencolor("black")
                pensize(12)
                forward(x)
                dico_coord[cle2] = (xcor(),ycor())
                backward(x)
    for cle,values in dico.items():
        penup()
        setx(dico_coord[cle][0])
        sety(dico_coord[cle][1])
        pendown()
        for cle2,values2 in values[0].items():
            if ord(cle2)> ord(cle):
                seth(values2)
                pencolor("white")
                pensize(7)
                forward(x)
                dico_coord[cle2] = (xcor(),ycor())
                backward(x)
    tracer(True)
    sortie = ""
    penup()
    while sortie == "":
        cle = list(dico.keys())
        i = randint(0,len(cle))
        if len(list(dico[cle[i]][0].keys())) == 1:
            sortie = cle[i]
            goto(dico_coord[sortie][0],dico_coord[sortie][1])
            pendown()
            if 90 not in list(dico[cle[i]][0].values()):
                pencolor("yellow")
                pensize(5)
                seth(90)
                forward(x/5)
            else:
                pencolor("yellow")
                pensize(5)
                seth(270)
                forward(x/5)
    spawn = cle[randint(0,len(cle))]
    while spawn == sortie:
        spawn = cle[randint(0,len(cle))]
    pencolor("red")
    pensize(2)
    penup()
    liste = recursif(spawn,sortie,"",dico)
    goto(dico_coord[liste[0]][0],dico_coord[liste[0]][1])
    for elt in liste:
        pendown()
        goto(dico_coord[elt][0],dico_coord[elt][1])
    sleep(3)
    bye()
    return

def affichage_versus(dico,x):
    """ La fonction permet d'afficher un labyrinthe, la résolution de celui-ci avec une tortue suivant l'algorithme de Pledge(suivant le mur de gauche)
    et une autre tortue suivant l'algorithme de Pledge(suivant le mur de droite).
    Elle prend comme argument : dico : dictionnaire contenant un graphe représentant le labyrinthe
    x : valeur int représentant la distance en pixels entre 2 intersections du labyrinthe """
    t3 = Turtle()
    mode("logo")
    tracer(15)
    t3.hideturtle()
    t3.clear()   
    t3.pendown()
    dico_coord = {"A": (0,0)}
    for cle,values in dico.items():
        t3.penup()
        t3.setx(dico_coord[cle][0])
        t3.sety(dico_coord[cle][1])
        t3.pendown()
        for cle2,values2 in values[0].items():
            if ord(cle2)> ord(cle):
                t3.seth(values2)
                t3.pencolor("black")
                t3.pensize(12)
                t3.forward(x)
                dico_coord[cle2] = (t3.xcor(),t3.ycor())
                t3.backward(x)
    for cle,values in dico.items():
        t3.penup()
        t3.setx(dico_coord[cle][0])
        t3.sety(dico_coord[cle][1])
        t3.pendown()
        for cle2,values2 in values[0].items():
            if ord(cle2)> ord(cle):
                t3.seth(values2)
                t3.pencolor("white")
                t3.pensize(7)
                t3.forward(x)
                dico_coord[cle2] = (t3.xcor(),t3.ycor())
                t3.backward(x)
    sortie = ""
    t3.penup()
    while sortie == "":
        cle = list(dico.keys())
        i = randint(0,len(cle)-1)
        if len(list(dico[cle[i]][0].keys())) == 1:
            sortie = cle[i]
            t3.goto(dico_coord[sortie][0],dico_coord[sortie][1])
            t3.pendown()
            if 90 not in list(dico[cle[i]][0].values()):
                t3.pencolor("yellow")
                t3.pensize(5)
                t3.seth(90)
                t3.forward(x/5)
            else:
                t3.pencolor("yellow")
                t3.pensize(5)
                t3.seth(270)
                t3.forward(x/5)
    tracer(True)
    cle = list(dico.keys())
    spawn1 = cle[randint(0,len(cle)-1)]
    while spawn1 == sortie:
        spawn1 = cle[randint(0,len(cle)-1)]
    spawn2 = cle[randint(0,len(cle)-1)]
    while spawn2 == sortie:
        spawn2 = cle[randint(0,len(cle)-1)]
    t1 = Turtle()
    t1.pencolor("red")
    t2 = Turtle()
    t2.pencolor("green")
    t1.pensize(2)
    t2.pensize(2)
    t1.penup()
    t2.penup()
    liste1 = Pledge_gauche(spawn1,sortie,dico)
    liste2 = Pledge_droite(spawn2,sortie,dico)
    t1.goto(dico_coord[liste1[0]][0],dico_coord[liste1[0]][1])
    t2.goto(dico_coord[liste2[0]][0],dico_coord[liste2[0]][1])
    t1.pendown()
    t2.pendown()
    if len(liste1)>=len(liste2):
        maxi = len(liste1)
    else:
        maxi = len(liste2)
    for k in range(1,maxi):
        if k < len(liste1):
            t1.goto(dico_coord[liste1[k]][0],dico_coord[liste1[k]][1])
        if k < len(liste2):
            t2.goto(dico_coord[liste2[k]][0],dico_coord[liste2[k]][1])
    long_rouge = (len(liste1)-1)*x
    long_vert = (len(liste2)-1)*x
    if long_rouge <= long_vert :
        print("rouge a parcouru :",long_rouge,"pixels")
        print("vert a parcouru :",long_vert,"pixels")
        print("La tortue rouge a été",round(long_vert/long_rouge,3),"fois plus rapide que la verte")
        print("Sur ce Labyrinthe, le parcours Pledge en suivant le mur de gauche est",round((1-long_rouge/long_vert)*100,3),"% plus efficace que le parcours de Pledge en suivant le mur de droite.")
    else:
        print("vert a parcouru :",long_vert,"pixels")
        print("rouge a parcouru :",long_rouge,"pixels")
        print("La tortue verte a été",round(long_rouge/long_vert,3),"fois plus rapide que la rouge")
        print("Sur ce Labyrinthe, le parcours Pledge en suivant le mur de droite est",round((1-long_vert/long_rouge)*100,3),"% plus efficace que le parcours de Pledge en suivant le mur de gauche.")
    sleep(3)
    bye()
    return

def recursif(D,A,P,dico):
    """ La fonction permet de résoudre un labyrinthe en trouvant le chemin de plus rapide d'un point de depart à un point d'arrivée demandé.
    Elle a pour argument : D : valeur str, noeud de depart dans le graphe représentant le labyrinthe,
    A : valeur str, noeud d'arrivée dans le graphe représentant le labyrinthe,
    P : valeur str, noeud précédent qui a été exploré (remplir par valeur str vide lors du 1er appel),
    dico : dictionnaire du graphe représentant le labyrinthe.
    Elle retourne une liste de noeud correspondant au chemin à suivre du départ(D) jusqu'a l'arrivée(A)."""
    noeud = D
    if noeud == A:
        return [noeud]
    else:
        mini = []
        val_mini = len(list(dico.keys()))
        for cle in dico[noeud][0].keys():
            if cle != P:
                temp = recursif(cle,A,D,dico)
            else:
                temp = None
            if temp != None:
                if len(temp)<val_mini:
                    mini = temp
                    val_mini = len(temp)
        if mini != []:
            return [noeud]+mini
        else:
            return None
            

            
def graphe_aledatoire(nb_max):
    """ La fonction permet de générer aléatoirement un dictionnaire contenant le graphe représentant un labyrinthe,
    Elle prend en argument nb_max : valeur int, nombre maximum de noeuds a creer dans le graphe,
    elle retourne le dictionnaire du graphe représentant un labyrinthe générer aléatoirement."""
    dico_graphe = {"A":[{},[0,0]]}
    max_noeud = 3
    nb = 1
    degre_save = [0,90,180,270]
    etude = 0
    noeud = "A"
    while nb < nb_max:
        if nb_max-nb<3:
           nb_enfant = randint(1,nb_max-nb)
        elif nb_max - nb > nb_max/2:
           nb_enfant = randint(2,3)
        else:
           nb_enfant = randint(1,3)
        degre_rest = []
        if noeud not in dico_graphe.keys():    
           return dico_graphe
        for elt in degre_save:
           if elt not in dico_graphe[noeud][0].values():
               degre_rest.append(elt)
        lettre = 1
        if nb_enfant > len(dico_graphe[noeud][0].keys()):
           nb_enfant = nb_enfant - len(dico_graphe[noeud][0].keys())
           for i in range(lettre,nb_enfant+1):
               if len(degre_rest)>=0 :
                   liste_coord = []
                   for elt in dico_graphe.keys():
                       liste_coord.append(dico_graphe[elt][1])
                   ajout = chr(ord(list(dico_graphe.keys())[-1])+1)
                   degre = randint(0,len(degre_rest)-1)
                   coord = [0,0]
                   if degre_rest[degre] == 0:
                       coord[0] = dico_graphe[noeud][1][0]
                       coord[1] += dico_graphe[noeud][1][1] +1
                   elif degre_rest[degre] == 90:
                       coord[0] += dico_graphe[noeud][1][0] +1
                       coord[1] = dico_graphe[noeud][1][1]
                   elif degre_rest[degre] == 180:
                       coord[0] = dico_graphe[noeud][1][0]
                       coord[1] += dico_graphe[noeud][1][1] -1
                   elif degre_rest[degre] == 270:
                       coord[0] += dico_graphe[noeud][1][0] -1
                       coord[1] = dico_graphe[noeud][1][1]
                   if coord not in liste_coord:
                       dico_graphe[noeud][0][ajout] = degre_rest[degre]
                       dico_graphe[ajout] = [{},coord]
                       dico_graphe[ajout][0][noeud] = (degre_rest[degre]+180)%360
                       del degre_rest[degre]
               lettre += nb_enfant
        else:
           nb_enfant = 0
        nb += nb_enfant
        etude += 1
        if len(list(dico_graphe.keys())) > etude:
           noeud = list(dico_graphe.keys())[etude]
        else:
            noeud = chr(ord(list(dico_graphe.keys())[-1])+1)
            nb += 1
    return dico_graphe


def Pledge_gauche(D,F,graphe):
    """ Alglorithme de résolution d'un labyrinthe en suivant l'algorithme de Pledge suivant le mur de gauche.
    Elle prend comme argument : D : valeur str, noeud de départ
    F : valeur str, noeud d'arrivée
    graphe : dictionnaire du graphe représentant un labyrinthe.
    Elle retourne une liste de noeuds représentant le chemin à suivre du départ(D) à l'arrivée(F)."""
    orientation = 0
    compteur = 0
    noeud = D
    chemin = [D]
    mur = False
    while noeud != F:
        if compteur == 0:
            mur = False
            
        if mur == False:
            for elt in graphe[noeud][0].keys():
                if graphe[noeud][0][elt] == orientation:
                    noeud = elt
                    break
            if noeud == chemin[-1]:
                mur = True
                compteur += 90
                orientation = (orientation+90)%360
        if mur == True:
            for elt in graphe[noeud][0].keys():
                if graphe[noeud][0][elt] == (orientation+270)%360:
                    orientation = (orientation+270)%360
                    noeud = elt
                    compteur -= 90
                    break
            if noeud == chemin[-1]:
                for elt in graphe[noeud][0].keys():
                    if graphe[noeud][0][elt] == orientation:
                        noeud = elt
                        break
            if noeud == chemin[-1]:
                for elt in graphe[noeud][0].keys():
                    if graphe[noeud][0][elt] == (orientation+90)%360 :
                        orientation = (orientation+90)%360
                        noeud = elt
                        compteur += 90
                        break
            if noeud == chemin[-1]:
                for elt in graphe[noeud][0].keys():
                    if graphe[noeud][0][elt] == (orientation+180)%360:
                        orientation = (orientation+180)%360
                        noeud = elt
                        compteur += 180
                        break
        chemin.append(noeud)
    return chemin

def Pledge_droite(D,F,graphe):
    """ Alglorithme de résolution d'un labyrinthe en suivant l'algorithme de Pledge suivant le mur de droite.
    Elle prend comme argument : D : valeur str, noeud de départ
    F : valeur str, noeud d'arrivée
    graphe : dictionnaire du graphe représentant un labyrinthe.
    Elle retourne une liste de noeuds représentant le chemin à suivre du départ(D) à l'arrivée(F)."""
    orientation = 0
    compteur = 0
    noeud = D
    chemin = [D]
    mur = False
    while noeud != F:
        if compteur == 0:
            mur = False
            
        if mur == False:
            for elt in graphe[noeud][0].keys():
                if graphe[noeud][0][elt] == orientation:
                    noeud = elt
                    break
            if noeud == chemin[-1]:
                mur = True
                compteur -= 90
                orientation = (orientation+270)%360
        if mur == True:
            for elt in graphe[noeud][0].keys():
                if graphe[noeud][0][elt] == (orientation+90)%360:
                    orientation = (orientation+90)%360
                    noeud = elt
                    compteur += 90
                    break
            if noeud == chemin[-1]:
                for elt in graphe[noeud][0].keys():
                    if graphe[noeud][0][elt] == orientation:
                        noeud = elt
                        break
            if noeud == chemin[-1]:
                for elt in graphe[noeud][0].keys():
                    if graphe[noeud][0][elt] == (orientation+270)%360 :
                        orientation = (orientation+270)%360
                        noeud = elt
                        compteur -= 90
                        break
            if noeud == chemin[-1]:
                for elt in graphe[noeud][0].keys():
                    if graphe[noeud][0][elt] == (orientation+180)%360:
                        orientation = (orientation+180)%360
                        noeud = elt
                        compteur -= 180
                        break
        chemin.append(noeud)
    return chemin