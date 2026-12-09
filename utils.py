from but import But
import os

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

oui = ["y", "o", "oui", "yes"]
non = ["n", "non", "no"]

def verif_reponse_oui_non(reponse):
    while ((reponse not in oui) and (reponse not in non)):
        reponse = input("La réponse n'est pas valide, veuillez répondre (y/o/n/oui/non/yes/no) : ").lower()
    return reponse

def question_fichiers(fichiers, question):
    for i, fichier in enumerate(fichiers):
        question += f"{i+1} : {fichier}\n"
    question += "Indice fichier règles : "
    indice_fichier = input(question)
    while True:
        try:
            int_indice_fichier = int(indice_fichier)
            if int_indice_fichier > 0 and int_indice_fichier<=len(fichiers):
                break
            else :
                indice_fichier = input(f"Veuillez saisir un nombre entier compris entre 1 et {len(fichiers)} : ")
        except ValueError:
            indice_fichier= input(f"Veuillez saisir un nombre entier compris entre 1 et {len(fichiers)} : ")
    
    return int_indice_fichier-1

def questions():
    choix_opti=["aucune","plus_premisse","plus_recent"]
    fichiers_regles = os.listdir("data/regles")

    # Choix du fichier pour obtenir les règles
    question_fichiers_regles = "Choix du fichier pour les règles : \n"
    fichier_regles = "data/regles/" + fichiers_regles[question_fichiers(fichiers_regles, question_fichiers_regles)]

    # Choix du fichier pour obtenir la base de faits
    fichiers_faits = os.listdir("data/faits")
    question_fichiers_faits = "Choix du fichier pour la base de faits : \n"
    fichier_faits = "data/faits/" + fichiers_faits[question_fichiers(fichiers_faits, question_fichiers_faits)]

    chainage = input("Chaînage voulu (Avant/Arriere) : ").lower()
    while (chainage not in ["avant", "arriere", "arrière"]):
        chainage = input("Le chaînage entré n'est pas valide, veuillez entrer arriere ou avant : ").lower()

    opti=input("Optimisation souhaitée ?(aucune/plus_premisse/plus_recent) : ").lower()
    while (opti not in choix_opti):
            opti=input("Optimisation souhaitée ?(aucune/plus_premisse/plus_recent) : ").lower()

    paquets = input("Voulez-vous utiliser des paquets ? (y/o/n/oui/non/yes/no) : ").lower()
    paquets = verif_reponse_oui_non(paquets)

    if paquets in oui:
        paquets = "paquets"
    else:
        paquets = "sans_paquets"

    suivi = input("Voulez-vous suivre le déroulement ? (y/o/n/oui/non/yes/no) :").lower()
    suivi = verif_reponse_oui_non(suivi)

    but_pre=True
    but = None
    if(chainage=="avant"):
        aux=input("Avez-vous un but à donner ? (y/o/n/oui/non/yes/no) : ").lower()
        aux = verif_reponse_oui_non(aux)
        if aux in oui:

            but_s=input("Quel est votre but ? (attribut(présent dans les règles) opérateur(=,!=,<,>,>=,<=) valeur : le tout séparé d'un espace) : ")
            attribut, operateur, valeur = but_s.strip().split()
            but = But(attribut, operateur, valeur)
        else:
            but_pre=False
    else:
        but_s=input("Quel est votre but ? (attribut(présent dans les règles) opérateur(=,!=,<,>,>=,<=) valeur le tout séparé d'un espace) : ")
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
        print("Incohérence dans la base de faits")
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
        print("Exploration fini")
        print(basefait_r)
    elif reussi:
        print("Le but est atteignable")
    else:
        print("Le but est inatteignable")

    
        
    

