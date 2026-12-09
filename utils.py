
def valid(cond, liste_fait):
    var_cond = cond.attribut
    op_cond = cond.operateur
    val_cond = cond.valeur
    if op_cond in ("=", "!="):
        connu = False
        for fait in liste_fait:  #recherche des fait qui ont soit le meme attribut soit un operateur = 
            if fait.operateur != "=" or fait.attribut != var_cond:
                continue
            connu = True
            if fait.valeur == val_cond:
                return op_cond == "="      

        return op_cond == "!=" and connu
    elif op_cond in ("<", "<=", ">=", ">"):
        for fait in liste_fait:
            if fait.operateur != "=" or fait.attribut != var_cond:
                continue
            try:
                print(fait)
                print(cond)
                v_cond = int(val_cond)
                v_fait = int(fait.valeur)
            except ValueError:
                print("Problème de conversion entre int et string")
                continue
            if op_cond == "<" and v_fait < v_cond: return True
            if op_cond == "<=" and v_fait <= v_cond: return True
            if op_cond == ">" and v_fait > v_cond: return True
            if op_cond == ">=" and v_fait >= v_cond: return True
        return False
    return False


"""
from baseFaits import BaseFaits
from but import But
from lecture_regle import charger_regles  
from strategies import (
    chainage_avant,
    chainage_arriere,
    chainage_avant_paquet,
    chainage_arriere_paquet,
)
"""



# import ici pour éviter une erreurde type ImportError
#from strategies import *
#from lecture_regle import *
from but import But
import os
def questions():
    oui = ["y", "o", "oui", "yes"]
    non = ["n", "non", "no"]
    choix_opti=["aucune","plus_premisse","plus_récent"]
    fichiers_regles = os.listdir("data/regles")

    # Choix du fichier pour obtenir les règles
    question_fichiers = "Choix du fichier pour les règles : \n"
    for i, fichier in enumerate(fichiers_regles):
        question_fichiers += f"{i+1} : {fichier}\n"
    question_fichiers += "Indice fichier règles : "
    indice_fichier_regles = input(question_fichiers)
    while True:
        try:
            int_indice_fichier_regles = int(indice_fichier_regles)
            if int_indice_fichier_regles > 0 and int_indice_fichier_regles<=len(fichiers_regles):
                break
            else :
                indice_fichier_regles = input(f"Veuillez saisir un nombre entier compris entre 1 et {len(fichiers_regles)} : ")
        except ValueError:
            indice_fichier_regles = input(f"Veuillez saisir un nombre entier compris entre 1 et {len(fichiers_regles)} : ")


    fichier_regles = "data/regles/" + fichiers_regles[int_indice_fichier_regles-1]

    # Choix du fichier pour obtenir la base de faits
    fichiers_faits = os.listdir("data/faits")
    question_faits = "Choix du fichier pour la base de faits : \n"
    for i, fichier in enumerate(fichiers_faits):
            question_faits += f"{i+1} : {fichier}\n"

    question_faits += "Indice fichier faits : "
    indice_fichier_faits = input(question_faits)
    while True:
        try:
            int_indice_fichier_faits = int(indice_fichier_faits)
            if int_indice_fichier_regles > 0 and int_indice_fichier_regles<=len(fichiers_faits):
                break
            else:
                indice_fichier_regles = input(f"Veuillez saisir un nombre entier compris entre 1 et {len(fichiers_faits)} : ")
        except ValueError:
            indice_fichier_regles = input(f"Veuillez saisir un nombre entier compris entre 1 et {len(fichiers_faits)} : ")


    fichier_faits = "data/faits/" + fichiers_faits[int_indice_fichier_faits-1]

    chainage = input("Chainage voulu (Avant/Arriere) : ").lower()
    while (chainage not in ["avant", "arriere", "arrière"]):
        chainage = input("Le chainage entré n'est pas valide, veuillez entrer arriere ou avant : ").lower()

    opti=input("l'optimisation souhaiter ?(aucune/plus_premisse/plus_récent) : ").lower()
    while (opti not in choix_opti):
            opti=input("l'optimisation souhaiter ?(aucune/plus_premisse/plus_récent) : ").lower()

    paquets = input("Voulez vous utiliser des paquets ? (y/o/n/oui/non/yes/no) : ").lower()
    while ((paquets not in oui) and (paquets not in non)):
        paquets = input("La réponse n'est pas valide veuillez répondre y/o/n/oui/non/yes/no : ").lower()

    if paquets in oui:
        paquets = "paquets"
    else:
        paquets = "sans_paquets"

    suivi = input("Voulez vous suivre le déroulement ? (y/o/n/oui/non/yes/no) :").lower()
    while ((suivi not in oui) and (suivi not in non)):
        suivi = input("La réponse n'est pas valide veuillez répondre y/o/n/oui/non/yes/no : ").lower()
    but_pre=True
    but = None
    if(chainage=="avant"):
        aux=input("avez-vous un but a donné ? (y/o/n/oui/non/yes/no) : ").lower()
        if aux in oui:

            but_s=input("quel est votre but ? (attribut(présent dans les règles) opérateur(=,!=,<,>,>=,<=) valeur : le tout séparé d'un espace) : ")
            attribut, operateur, valeur = but_s.strip().split()
            but = But(attribut, operateur, valeur)
        else:
            but_pre=False
    else:
        but_s=input("quel est votre but ? (attribut(présent dans les règles) opérateur(=,!=,<,>,>=,<=) valeur le tout séparé d'un espace) : ")
        attribut, operateur, valeur = but_s.strip().split()
        but = But(attribut, operateur, valeur)

    print("---------------------------------------------------------------------------------------------------")

    if suivi in oui:
        suivi = True
    else:
        suivi = False

    return fichier_regles, fichier_faits, chainage, paquets, suivi,opti,but_pre,but



def lancer():
    from baseFaits import BaseFaits
    from but import But
    from incoherence import incoherence_EnsFait
    from lecture_regle import charger_regles
    from strategies import (
        chainage_avant,
        chainage_arriere,
        chainage_avant_paquet,
        chainage_arriere_paquet,
        chainage_avant_sans_but,
        chainage_avant_paquet_sans_but,
    )
    fichier_règles, fichier_faits, chainage, paquets, suivi ,opti,but_pre,but = questions()

    tab = charger_regles(fichier_règles)
    regles = tab[f"regles_{paquets}"]
    baseFaits = BaseFaits(fichier_faits)
    
    if(incoherence_EnsFait(baseFaits)):
        print("incoherence dans la base de fait")
        return 

    but_final = but
    reussi = False
    basefait_r=None
    if paquets == "sans_paquets":
        if chainage == "avant":
            if not(but_pre):
                basefait_r=chainage_avant_sans_but(baseFaits, regles, suivi,opti=opti)
            else:
                reussi = chainage_avant(baseFaits, regles, but_final, suivi,opti=opti)
        else:

            reussi = chainage_arriere(baseFaits, regles, but_final, [], suivi_demande=suivi,opti=opti)

    else:
        if chainage == "avant":
            if not(but_pre):
                basefait_r= chainage_avant_paquet_sans_but(baseFaits, regles,suivi,opti=opti)
            else:
                reussi = chainage_avant_paquet(baseFaits, regles, but_final, suivi,opti=opti)
        else:
            reussi = chainage_arriere_paquet(baseFaits, regles, but_final, [], suivi_demande=suivi,opti=opti)

    if not but_pre and chainage == "avant":
        print("exploration fini")
        print(basefait_r)
    elif reussi:
        print("Le but est atteignable")
    else:
        print("Le but est innatteignable")

    
        
    

