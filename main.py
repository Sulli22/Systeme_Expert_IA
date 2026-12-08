from baseFaits import BaseFaits
from but import But
from lecture_regle import charger_regles
from incoherence import incoherence_EnsFait
from strategies import (
    chainage_avant,
    chainage_arriere,
    chainage_avant_paquet,
    chainage_arriere_paquet,
)

FICHIER_REGLES = "data/regle_diag_ordi.txt"
FICHIER_FAITS = "data/fait.txt"
but_final = But("cause_racine", "=", "panne_alimentation_a_confirmer")

tab = charger_regles(FICHIER_REGLES)
regles_sans_paquets = tab["regles_sans_paquets"]
regles_paquets = tab["regles_paquets"]
"""
bf1 = BaseFaits(FICHIER_FAITS)
if not incoherence_EnsFait(bf1):
    print("---------------------------Chainage avant---------------------------")
    print("Avant :", chainage_avant(bf1, list(regles_sans_paquets), but_final, suivi_demande=True, opti="plus_recent"))
    print("==============================================================================================")

bf2 = BaseFaits(FICHIER_FAITS)
if not incoherence_EnsFait(bf2):
    print("---------------------------Chainage avant paquet---------------------------")
    print("Avant paquet :", chainage_avant_paquet(bf2, list(regles_paquets), but_final, suivi_demande=True, opti="plus_recent"))
    print("==============================================================================================")
"""
bf3 = BaseFaits(FICHIER_FAITS)
if not incoherence_EnsFait(bf3):
    print("---------------------------Chainage arrière---------------------------")
    print("Arrière :", chainage_arriere(bf3, list(regles_sans_paquets), but_final, set(), suivi_demande=True, opti="plus_recent"))
    print("==============================================================================================")
    
bf4 = BaseFaits(FICHIER_FAITS)
if not incoherence_EnsFait(bf4):
    print("---------------------------Chainage arriere paquet--------------------------")
    print("Arrière paquet :", chainage_arriere_paquet(bf4, list(regles_paquets), but_final, set(), suivi_demande=True, opti="plus_recent"))
    print("==============================================================================================")
"""         
from utils import lancer


if __name__ == "__main__":
    lancer()
"""