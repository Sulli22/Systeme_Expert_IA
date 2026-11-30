from baseFaits import BaseFaits
from regle import Regle
from utils import valid

def chainage_avant(BaseFaits, Regles,but):
  i = 0

  regles_non_util=list(Regles)
  regleUtilisees = []
  while not (BaseFaits.but_atteint(but)) and i < len(regles_non_util):  # Boucle qui continue tant que notre base de faits n'a pas atteint une conclusion, ou tant qu'il reste des règles à tester
    if regles_non_util[i].verif(BaseFaits.faits):  # On vérifie si la règle est utilisable avec notre base de faits
      BaseFaits.ajout_fait(regles_non_util[i])  # Si la règle est vérifiée, on ajoute alors les faits déduits de cette règle
      regleUtilisees.append(regles_non_util.pop(i))

      i = 0 # On remet i à 0 afin de pouvoir revérifier les règles avec les nouveaux faits
    else:
      i += 1
  return BaseFaits.but_atteint(but), regleUtilisees


def chainage_arriere(BaseFaits, Regles, but,demandable, en_cours=None,deja_demandes=None):  # Ici, on définit une variable qui sert de mémoire temporaire pour la fonction
  if (en_cours is None):  # Si la variable n'est pas définie, on la définit (vide)
    en_cours = set()

  if deja_demandes is None:
    deja_demandes = set()

  if (but in BaseFaits):  # Si le but qu'on cherche à prouver est déjà dans la base de faits, pas besoin d'aller plus loin
    return True

  if (but in en_cours):  # Si le but est dans notre mémoire temporaire, alors on coupe direct cette branche de recherche pour eviter une boucle infinie
    return False

  # Si on a déjà posé la question pour ce but avant, on ne redemande pas !
  if but in deja_demandes:
    return False

  en_cours.add(but)  # On ajoute le but à notre mémoire temporaire

  for k in Regles:  # On parcourt les règles
    if (k.verif_alors(but)):  # On cherche les règles telles que notre but est une conclusion de celle-ci
      aux = True
      for i in k.si:  # On parcourt les conditions de la règle
        aux = aux and chainage_arriere(BaseFaits, Regles, i,demandable, en_cours,deja_demandes)  # Pour chaque condition, on vérifie si elle mène bien à des faits de notre base de faits
      if aux:  # Si tous les faits trouvés sont bien présents dans la base de faits, on nettoie notre mémoire temporaire et on renvoie True
        en_cours.remove(but)
        return True


  if but in demandable:
    deja_demandes.add(but) #on note la question pour ne pas la redemander
    reponse=input(f"Le fait '{but}' est-il vrai ? (oui/non) : ")
    if reponse.lower() in ["oui","o","true"]:
      BaseFaits.ajout_but(but)
      en_cours.remove(but)
      return True

  en_cours.remove(but)
  return (False )  # Si on arrive jusque-là, cela signifie que le but initial ne peut pas être vérifié avec nos règles et notre base de faits actuelle


def chainage_arriere_paquet(baseFaits, paquets, but, paquetsUtilises=None):
    regles = []
    
    if not (baseFaits.but_atteint(but)):
      if paquetsUtilises is None:
        paquetsUtilises = []

      # Permet de récupérer les règles des paquets qui ont déja été utilisés
      for paquet in paquetsUtilises:
          for regle in paquet.regles:
            if regle not in regles:
              regles.append(regle)

      paquetsAux = [paquet for paquet in paquets if paquet not in paquetsUtilises] 
      paquetsAjoutes = []
      for paquet in paquetsAux:
        if valid(but, paquet.consequences):  
          for regle in paquet.regles:
            if regle not in regles:
              regles.append(regle)  

          paquetsUtilises.append(paquet)
          paquetsAjoutes.append(paquet)
  
      
        
      if chainage_arriere(baseFaits, regles, but):
        for paquet in paquetsAjoutes:
          paquetsUtilises.remove(paquet)
        return True
      else:
        
        for regle in regles:
          # Vérifie si la règle qui pour conséquence notre but peut être satisfiable
          if regle.verif_alors(but):
            aux = True
            for premisse in regle.si:
              if premisse not in baseFaits:
               aux = aux and chainage_arriere_paquet(baseFaits, paquets, premisse, paquetsUtilises)
           
          else:
            aux = False 
          if aux:
            for paquet in paquetsAjoutes:
              paquetsUtilises.remove(paquet)
          
            return True 
                 
        for paquet in paquetsAjoutes:
          paquetsUtilises.remove(paquet)
        return False
        
        
    return True  