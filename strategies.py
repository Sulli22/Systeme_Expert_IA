from baseFaits import BaseFaits
from regle import Regle
from utils import valid
from fait import Fait
from incoherence import incoherence_ajout_fait,incoherence_EnsFait


def ajouter_reponse(baseFaits, cond):
  
    if cond.operateur == "=":
        baseFaits.ajout_fait(Fait(cond.attribut, "=", cond.valeur))
        return
    while True:
        valeur = input(f"Quelle est la valeur de {cond.attribut} ? ").strip()
        fait = Fait(cond.attribut, "=", valeur)
        if valeur and valid(cond, [fait]):
            baseFaits.ajout_fait(fait)
            return
        print(f"La valeur '{valeur}' ne vérifie pas {cond}, réessayez.")


def chainage_avant(baseFaits, regles,but, suivi_demande=False):
 
  
  deja_demande = set()
  demandable = set()
  regles_non_util=list(regles)

  while not (baseFaits.but_atteint(but)):
    i=0
    while not (baseFaits.but_atteint(but)) and i < len(regles_non_util):  # Boucle qui continue tant que notre base de faits n'a pas atteint une conclusion, ou tant qu'il reste des règles à tester
      if regles_non_util[i].verif(baseFaits.faits):  # On vérifie si la règle est utilisable avec notre base de faits
        
        baseFaits.ajout_fait(regles_non_util[i])  # Si la règle est vérifiée, on ajoute alors les faits déduits de cette règle

        for consequence in regles_non_util[i].alors:
          # Un remove mais qui ne renvoie pas d'erreur si l'élement n'est pas dedans
          # Retire de demandeable ce qui a été ajouté à la base de faits
          demandable.discard(consequence)
        
        if (suivi_demande):
          print(f"Règle déclenchée : {regles_non_util[i]}")
          print(baseFaits)
          
        regles_non_util.pop(i)

        i = 0 # On remet i à 0 afin de pouvoir revérifier les règles avec les nouveaux faits
      else:
        for premisse in regles_non_util[i].si:
          if premisse not in demandable and premisse not in baseFaits and premisse not in deja_demande:
            demandable.add(premisse)
        i += 1

    # Cette partie permet de demandé si des premisses sont vrai
    if not(baseFaits.but_atteint(but)):
      j = 0
      oui = ["y", "o", "oui", "yes"]
      non = ["n", "non", "no"]
      reponse = "non"
      faits_a_demander  = list(demandable)

      while j<len(faits_a_demander) and reponse not in oui:
        fait = faits_a_demander[j]

        reponse = input(f"Le fait {fait} est il vrai ? : (y/o/n/oui/non/yes/no) ? ").lower()
        while ((reponse not in oui) and (reponse not in non)):
          reponse = input(f"Le fait {fait} est il vrai ? : (y/o/n/oui/non/yes/no) ? ").lower()

        demandable.discard(fait)
        deja_demande.add(fait)
        if reponse in oui:
          ajouter_reponse(baseFaits, fait)
        else:
          j += 1
      # Si on arrive ici on a eu aucune réponse positive donc le but n'est toujours pas atteignable  
      if reponse not in oui:
        return False
  return True



def chainage_arriere(BaseFaits, Regles, but,demandable, en_cours=None,deja_demandes=None, suivi_demande=False):  # Ici, on définit une variable qui sert de mémoire temporaire pour la fonction
  if (en_cours is None):  # Si la variable n'est pas définie, on la définit (vide)
    en_cours = set()

  if deja_demandes is None:
    deja_demandes = set()

  if (but in BaseFaits):  # Si le but qu'on cherche à prouver est déjà dans la base de faits, pas besoin d'aller plus loin
    return True

  if incoherence_ajout_fait(but, BaseFaits):   # l'attribut a déjà une autre valeur
    return False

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
        if aux:
          aux = aux and chainage_arriere(BaseFaits, Regles, i,demandable, en_cours,deja_demandes, suivi_demande)  # Pour chaque condition, on vérifie si elle mène bien à des faits de notre base de faits
      if aux:  # Si tous les faits trouvés sont bien présents dans la base de faits, on nettoie notre mémoire temporaire et on renvoie True
        en_cours.remove(but)
        if (suivi_demande):
          print(f"Succès : {k}")
        return True
      else:
        if (suivi_demande):
          print(f"Echec : {k}")


  if but in demandable and not incoherence_ajout_fait(but, BaseFaits):
    deja_demandes.add(but) #on note la question pour ne pas la redemander
    reponse=input(f"Le fait '{but}' est-il vrai ? (oui/non) : ")
    if reponse.lower() in ["oui","o","true"]:
      ajouter_reponse(BaseFaits, but) 
      en_cours.remove(but)
      return True

  en_cours.remove(but)
  return (False )  # Si on arrive jusque-là, cela signifie que le but initial ne peut pas être vérifié avec nos règles et notre base de faits actuelle


def chainage_avant_paquet(baseFaits, paquets, but, suivi_demande=False):
  
  
  i=0
  regles = []
  while not (baseFaits.but_atteint(but)):
    paquetsRetires = []
   
    for paquet in paquets:
      if any(valid(premisse, baseFaits.faits) for premisse in paquet.premisses):
        regles.extend(paquet.regles)
        paquetsRetires.append(paquet)

    if len(paquetsRetires) == 0:
      return False
    
    for paquet in paquetsRetires:
      if suivi_demande:
        print("Paquet activé : ",paquet.nom)
      paquets.remove(paquet)

    if chainage_avant(baseFaits, regles, but, suivi_demande):
      return True
    
  return False

def chainage_arriere_paquet(baseFaits, paquets, but, demandable, paquetsUtilises=None, suivi_demande=False):
   
    regles = []
    
    if not (baseFaits.but_atteint(but)):
      if incoherence_ajout_fait(but, baseFaits):   # le but contredit la base : inutile de chercher
        return False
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
          if suivi_demande:
            print("Paquet activé : ", paquet.nom)
          for regle in paquet.regles:
            if regle not in regles:
              regles.append(regle)  

          paquetsUtilises.append(paquet)
          paquetsAjoutes.append(paquet)
  
      
        
      if chainage_arriere(baseFaits, regles, but, demandable, suivi_demande=True):
        for paquet in paquetsAjoutes:
          paquetsUtilises.remove(paquet)
        return True
      else:
        print("\nExploration des prémisses des règles : ")
        for regle in regles:
          # Vérifie si la règle qui a pour conséquence notre but peut être satisfiable
          if regle.verif_alors(but):
            aux = True
            for premisse in regle.si:
              if premisse not in baseFaits:
               if aux:
                aux = aux and chainage_arriere_paquet(baseFaits, paquets, premisse, demandable,paquetsUtilises, suivi_demande)
            if aux:
              if suivi_demande:
                print("\nExploration des prémisses validée : ",regle,"\n")
                for paquet in paquetsAjoutes:
                  paquetsUtilises.remove(paquet)
          
              return True 
            else:
              if suivi_demande:
                print("\nExploration des prémisses ratée : ",regle,"\n")
         
                 
        for paquet in paquetsAjoutes:
          paquetsUtilises.remove(paquet)
        return False
        
        
    return True  