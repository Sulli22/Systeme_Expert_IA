from baseFaits import BaseFaits
from regle import Regle
from lecture_regle import charger_regles
from strategies import chainage_avant,chainage_arriere, chainage_avant_paquet, chainage_arriere_paquet
from optimisation import plus_de_premisses
from but import But

"""regle = Regle()
regle.ajout_si("a", 1)

regle.ajout_alors("c", 3)

baseFaits = BaseFaits([("a",1), ("b",2)])
print(baseFaits.faits)
baseFaits.ajout_fait(regle)

print(baseFaits.faits)

print(baseFaits.faits)"""

tab=charger_regles('data/regle_diag_ordi.txt')
tabSansPaquets = tab["regles_sans_paquets"]
tabPaquets = tab["regles_paquets"]
tabSansPaquets = plus_de_premisses(tabSansPaquets)
base=BaseFaits([])
base.charger_fait('data/fait.txt')






but_final = But("cause_racine", "=", "panne_alimentation_a_confirmer")
#chainage_avant(base,tabSansPaquets,but_final)
chainage_arriere(base, tabSansPaquets, but_final)
#chainage_avant_paquet(base, tabPaquets, but_final)
'''
if chainage_arriere_paquet(base, tabPaquets, but_final):
  print("test accomplie")
else:
  print("Non")
'''

if base.but_atteint(but_final):
    print("test accomplie")
else:
    print("Le but n'est pas atteignable")
"""
but_final = ("cause_racine", "=", "panne_alimentation_a_confirmer")

succes = chainage_arriere(base, tab, but_final)

if succes:
  print("Diagnostic réussi : La cause racine a été prouvée !")
else:
  print("Impossible de prouver cette cause avec les faits fournis.")
"""