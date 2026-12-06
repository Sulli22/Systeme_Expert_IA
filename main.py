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

bf1 = BaseFaits(FICHIER_FAITS)
if not incoherence_EnsFait(bf1):
    print("Avant :", chainage_avant(bf1, list(regles_sans_paquets), but_final, suivi_demande=True, opti="plus_recent"))

bf2 = BaseFaits(FICHIER_FAITS)
if not incoherence_EnsFait(bf2):
    print("Avant paquet :", chainage_avant_paquet(bf2, list(regles_paquets), but_final, suivi_demande=True, opti="plus_recent"))

bf3 = BaseFaits(FICHIER_FAITS)
if not incoherence_EnsFait(bf3):
    print("Arrière :", chainage_arriere(bf3, list(regles_sans_paquets), but_final, set(), suivi_demande=True, opti="plus_recent"))

bf4 = BaseFaits(FICHIER_FAITS)
if not incoherence_EnsFait(bf4):
    print("Arrière paquet :", chainage_arriere_paquet(bf4, list(regles_paquets), but_final, set(), suivi_demande=True, opti="plus_recent"))
"""         
from utils import lancer

if __name__ == "__main__":
    lancer()

"""
"""


FICHIER_REGLES = "data/regles_diag_ordi.txt"
FICHIER_FAITS = "data/fait.txt"


def test_chainage_avant():
    print("=== Test chaînage avant ===")
    bf = BaseFaits(FICHIER_FAITS)
    data = charger_regles(FICHIER_REGLES)
    regles = data["regles_sans_paquets"]
    but = Fait("cause_racine", "=", "surchauffe_processeur_probable")

    resultat = chainage_avant(bf, regles, but, suivi_demande=True)
    print("But atteint :", resultat)
    print(bf)


def test_chainage_arriere():
    print("=== Test chaînage arrière ===")
    bf = BaseFaits(FICHIER_FAITS)
    data = charger_regles(FICHIER_REGLES)
    regles = data["regles_sans_paquets"]
    but = Fait("cause_racine", "=", "batterie_hs")

    # Faits que le moteur a le droit de demander à l'utilisateur si non déduits
    demandable = {
        Fait("alimentation_sur_secteur", "=", "faux"),
        Fait("batterie_presente", "=", "vrai"),
        Fait("pc_fonctionne_sur_batterie", "=", "faux"),
    }

    resultat = chainage_arriere(bf, regles, but, demandable, suivi_demande=True)
    print("But atteint :", resultat)
    print(bf)


def test_chainage_avant_paquet():
    print("=== Test chaînage avant par paquets ===")
    bf = BaseFaits(FICHIER_FAITS)
    data = charger_regles(FICHIER_REGLES)
    paquets = list(data["regles_paquets"])  # copie car .remove() modifie la liste
    but = Fait("cause_racine", "=", "erreur_configuration_dns_probable")

    resultat = chainage_avant_paquet(bf, paquets, but, suivi_demande=True)
    print("But atteint :", resultat)
    print(bf)


def test_chainage_arriere_paquet():
    print("=== Test chaînage arrière par paquets ===")
    bf = BaseFaits(FICHIER_FAITS)
    data = charger_regles(FICHIER_REGLES)
    paquets = list(data["regles_paquets"])
    but = Fait("cause_racine", "=", "surchauffe_carte_graphique_a_verifier")

    demandable = {
        Fait("affichage_ecran", "=", "artefacts_visuels"),
        Fait("ventilateur_gpu", "=", "bruyant"),
    }

    resultat = chainage_arriere_paquet(bf, paquets, but, demandable, suivi_demande=True)
    print("But atteint :", resultat)
    print(bf)


if __name__ == "__main__":
    test_chainage_avant()
    test_chainage_arriere()
    test_chainage_avant_paquet()
    test_chainage_arriere_paquet()
"""