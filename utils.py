def valid(cond, liste_fait):
    var_cond=cond.attribut
    op_cond=cond.operateur
    val_cond=cond.valeur
    if op_cond in ("=", "!="):
        for fait in liste_fait:
            var_fait=fait.attribut
            op_fait=fait.operateur
            val_fait=fait.valeur
                
            if var_cond == var_fait and val_cond == val_fait:
                if op_fait == "=" and op_cond == "!=":
                    return False
                elif op_fait == "=" and op_cond == "=":
                    return True
                        
        
        return op_cond == "!="
            
        
    elif op_cond in ("<", "<=", ">=", ">"):
        for fait in liste_fait:
            var_fait=fait.attribut
            op_fait=fait.operateur
            val_fait=fait.valeur
                
            if var_cond == var_fait:
                try:
                    v_cond = int(val_cond)
                    v_fait = int(val_fait)
                        
                    if op_cond == "<" and v_cond < v_fait: return True
                    if op_cond == "<=" and v_cond <= v_fait: return True
                    if op_cond == ">" and v_cond > v_fait: return True
                    if op_cond == ">=" and v_cond >= v_fait: return True
                except ValueError:                        
                    print("Problème de conversion entre int et string")
                        
        return False
            
    return False

# import ici pour éviter une erreurde type ImportError
from strategies import *
from lecture_regle import *
from but import But

def questions():
    oui = ["y", "o", "oui", "yes"]
    non = ["n", "non", "no"]
    fichier_règles = input("Fichier contenant les règles : ")
    fichier_faits = input("Fichier contenant les faits : ")

    chainage = input("Chainage voulu (Avant/Arriere) : ").lower()
    while (chainage not in ["avant", "arriere", "arrière"]):
        chainage = input("Le chainage entré n'est pas valide, veuillez entrer arriere ou avant : ").lower()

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

    print("---------------------------------------------------------------------------------------------------")

    if suivi in oui:
        suivi = True
    else:
        suivi = False

    return fichier_règles, fichier_faits, chainage, paquets, suivi



def lancer():
    fichier_règles, fichier_faits, chainage, paquets, suivi = questions()

    tab = charger_regles(fichier_règles)
    regles = tab[f"regles_{paquets}"]
    baseFaits = BaseFaits(fichier_faits)

    but_final = But("cause_racine", "=", "panne_alimentation_a_confirmer")
    reussi = False

    if paquets == "sans_paquets":
        if chainage == "avant":
            reussi = chainage_avant(baseFaits, regles, but_final, suivi)
        else:
            reussi = arriere = chainage_arriere(baseFaits, regles, but_final, [], suivi_demande=suivi)
    else:
        if chainage == "avant":
            reussi = chainage_avant_paquet(baseFaits, regles, but_final, suivi)
        else:
            reussi = chainage_arriere_paquet(baseFaits, regles, but_final, [], suivi_demande=suivi)

    if reussi:
        print("Le but est atteignable")
    else:
        print("Le but est innatteignable")

    
        
    

