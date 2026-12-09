from baseFaits import BaseFaits
from regle import Regle
from utils import valid
from fait import Fait
from incoherence import incoherence_ajout_fait,incoherence_EnsFait
from optimisation import appliquer_choix

OUI = ["y", "o", "oui", "yes"]
NON = ["n", "non", "no"]
def ajouter_reponse(baseFaits, cond):

    if cond.operateur == "=":
        fait = Fait(cond.attribut, "=", cond.valeur)
        baseFaits.ajout_fait(fait)
        return fait
    while True:
        valeur = input(f"Quelle est la valeur de '{cond.attribut}' ? ").strip()
        fait = Fait(cond.attribut, "=", valeur)
        if valeur and valid(cond, [fait]):
            baseFaits.ajout_fait(fait)
            return fait
        print(f"La valeur '{valeur}' ne vérifie pas '{cond}', réessayez.")

def chainage_avant(baseFaits, regles, but, suivi_demande=False, opti="basique"):

    deja_demande = set()
    demandable = set()
    regles_non_util = appliquer_choix(list(regles), opti, None)
    dernier_fait = None

    while not (baseFaits.but_atteint(but)):
        regles_non_util = appliquer_choix(regles_non_util, opti, dernier_fait)
        i = 0
        while not (baseFaits.but_atteint(but)) and i < len(regles_non_util):
            if regles_non_util[i].verif(baseFaits.faits):

                baseFaits.ajout_fait(regles_non_util[i])

                for consequence in regles_non_util[i].alors:
                    demandable.discard(consequence)
                    dernier_fait = consequence
                
                if baseFaits.est_incoherent_avec_but(but):
                    return False

                if (suivi_demande):
                    print(f"Règle déclenchée : '{regles_non_util[i]}'")
                    print(baseFaits)

                regles_non_util.pop(i)
                regles_non_util = appliquer_choix(regles_non_util, opti, dernier_fait)
                i = 0
            else:
                for premisse in regles_non_util[i].si:
                    if not(incoherence_ajout_fait(premisse, baseFaits)) and premisse not in deja_demande:
                        demandable.add(premisse)
                i += 1

        if not(baseFaits.but_atteint(but)):
            j = 0
            
            
            reponse = "non"
            faits_a_demander = list(demandable)

            while j < len(faits_a_demander) and reponse not in OUI:
                fait = faits_a_demander[j]
                
                if (not(incoherence_ajout_fait(fait, baseFaits))):
                    reponse = input(f"Le fait '{fait}' est-il vrai ? (y/o/n/oui/non/yes/no) : ").lower()
                    while ((reponse not in OUI) and (reponse not in NON)):
                        reponse = input(f"Le fait '{fait}' est-il vrai ? (y/o/n/oui/non/yes/no) : ").lower()

                    if reponse in OUI:
                        dernier_fait = ajouter_reponse(baseFaits, fait)
                        if baseFaits.est_incoherent_avec_but(but):
                            return False
                    else:
                        j += 1
                else:
                   j += 1
                demandable.discard(fait)
                deja_demande.add(fait)
            if reponse not in OUI:
                return False
    return True


def chainage_arriere(BaseFaits, Regles, but, demandable, en_cours=None, deja_demandes=None, suivi_demande=False, opti="basique"):
    if (en_cours is None):
        en_cours = set()

    if deja_demandes is None:
        deja_demandes = set()

    if (but in BaseFaits):
        return True

    if incoherence_ajout_fait(but, BaseFaits):
        return False

    if (but in en_cours):
        return False

    if but in deja_demandes:
        return False

    en_cours.add(but)

    r_cand = appliquer_choix([k for k in Regles if k.verif_alors(but)],opti,but)

    for k in r_cand:
        aux = True
        for i in k.si:
            if aux:
                aux = aux and chainage_arriere(BaseFaits, Regles, i, demandable, en_cours, deja_demandes, suivi_demande, opti)
        if aux:
            en_cours.remove(but)
            if (suivi_demande):
                print(f"Succès : {k}")
            return True
        else:
            if (suivi_demande):
                print(f"Echec : {k}")

    if but in demandable and not incoherence_ajout_fait(but, BaseFaits):
        deja_demandes.add(but)
        reponse = input(f"Le fait '{but}' est-il vrai ? (y/o/n/oui/non/yes/no) : ").lower()
        while ((reponse not in OUI) and (reponse not in NON)):
            reponse = input(f"Le fait '{but}' est-il vrai ? (y/o/n/oui/non/yes/no) : ").lower()

        if reponse in OUI:
            ajouter_reponse(BaseFaits, but)
            if BaseFaits.est_incoherent_avec_but(but):
                return False
            en_cours.remove(but)
            return True

    en_cours.remove(but)
    return (False)

def chainage_avant_paquet(baseFaits, paquets, but, suivi_demande=False, opti="basique"):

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
        print(f"Paquet activé : '{paquet.nom}'")
      paquets.remove(paquet)

    if chainage_avant(baseFaits, regles, but, suivi_demande, opti):
      return True
    
    if baseFaits.est_incoherent_avec_but(but):
      return False

  return False


def chainage_arriere_paquet(baseFaits, paquets, but, demandable, paquetsUtilises=None, suivi_demande=False, opti="basique"):

    regles = []

    if not (baseFaits.but_atteint(but)):
      if incoherence_ajout_fait(but, baseFaits):
        return False
      if paquetsUtilises is None:
        paquetsUtilises = []

      for paquet in paquetsUtilises:
          for regle in paquet.regles:
            if regle not in regles:
              regles.append(regle)

      paquetsAux = [paquet for paquet in paquets if paquet not in paquetsUtilises]
      paquetsAjoutes = []
      for paquet in paquetsAux:
        if valid(but, paquet.consequences):
          if suivi_demande:
            print(f"Paquet activé : '{paquet.nom}'")
          for regle in paquet.regles:
            if regle not in regles:
              regles.append(regle)

          paquetsUtilises.append(paquet)
          paquetsAjoutes.append(paquet)

      
def chainage_arriere_paquet(baseFaits, paquets, but, demandable, paquetsUtilises=None, suivi_demande=False,en_cours=None, opti="basique"):
    if (en_cours is None):
        en_cours = set()
    if but in en_cours: 
        return False

    regles = []
    en_cours.add(but)
    if not (baseFaits.but_atteint(but)):
      if incoherence_ajout_fait(but, baseFaits):
        return False
      if paquetsUtilises is None:
        paquetsUtilises = []

      for paquet in paquetsUtilises:
          for regle in paquet.regles:
            if regle not in regles:
              regles.append(regle)

      paquetsAux = [paquet for paquet in paquets if paquet not in paquetsUtilises]
      paquetsAjoutes = []
      for paquet in paquetsAux:
        if valid(but, paquet.consequences):
          if suivi_demande:
            print(f"Paquet activé : '{paquet.nom}'")
          for regle in paquet.regles:
            if regle not in regles:
              regles.append(regle)

          paquetsUtilises.append(paquet)
          paquetsAjoutes.append(paquet)

      if chainage_arriere(baseFaits, regles, but, demandable, suivi_demande=suivi_demande,en_cours=en_cours, opti=opti):
        for paquet in paquetsAjoutes:
          paquetsUtilises.remove(paquet)
        en_cours.remove(but)
        return True
        
      else:
        if suivi_demande:
            print(f"\nDébut exploration des prémisses des règles ayant pour conséquence '{but}': ")

        for regle in regles:
          if regle.verif_alors(but):
            aux = True
            for premisse in regle.si:
              if premisse not in baseFaits:
               if aux:
                
                aux = aux and chainage_arriere_paquet(baseFaits, paquets, premisse, demandable, paquetsUtilises,suivi_demande,en_cours=en_cours, opti=opti)
            if aux:

              if suivi_demande:

                print("\nExploration des prémisses validée : ",regle,"\n")
                for paquet in paquetsAjoutes:
                  paquetsUtilises.remove(paquet)
              en_cours.remove(but)

              return True
            else:
              if suivi_demande:
                print(f"Fin exploration des prémisses des règles ayant pour conséquence '{but}': '{but}' n'est pas validé")  

        for paquet in paquetsAjoutes:
          paquetsUtilises.remove(paquet)

        en_cours.remove(but)

        return False
    en_cours.remove(but)
    return True







def chainage_avant_sans_but(baseFaits, regles, suivi_demande=False, opti="basique"):

    deja_demande = set()
    demandable = set()
    regles_non_util = appliquer_choix(list(regles), opti, None)
    dernier_fait = None

    while len(regles_non_util) > 0:
        regles_non_util = appliquer_choix(regles_non_util, opti, dernier_fait)
        i = 0
        while i < len(regles_non_util):
            if regles_non_util[i].verif(baseFaits.faits):

                baseFaits.ajout_fait(regles_non_util[i])

                for consequence in regles_non_util[i].alors:
                    demandable.discard(consequence)
                    dernier_fait = consequence

                if (suivi_demande):
                    print(f"Règle déclenchée : '{regles_non_util[i]}'")
                    print(baseFaits)

                regles_non_util.pop(i)
                regles_non_util = appliquer_choix(regles_non_util, opti, dernier_fait)
                i = 0
            else:
                for premisse in regles_non_util[i].si:
                    if not(incoherence_ajout_fait(premisse, baseFaits)) and premisse not in deja_demande:
                        demandable.add(premisse)
                i += 1

        if len(regles_non_util) > 0:
            j = 0
            reponse = "non"
            faits_a_demander = list(demandable)

            while j < len(faits_a_demander) and reponse not in OUI:
                fait = faits_a_demander[j]

                if (not(incoherence_ajout_fait(fait, baseFaits))):
                    reponse = input(f"Le fait '{fait}' est-il vrai ? (y/o/n/oui/non/yes/no) : ").lower()
                    while ((reponse not in OUI) and (reponse not in NON)):
                        reponse = input(f"Le fait '{fait}' est-il vrai ? (y/o/n/oui/non/yes/no) : ").lower()

                    if reponse in OUI:
                        dernier_fait = ajouter_reponse(baseFaits, fait)
                    else:
                        j += 1
                else:
                    j += 1
                demandable.discard(fait)
                deja_demande.add(fait)

            if reponse not in OUI and len(demandable) == 0 and j >= len(faits_a_demander):
                break

    return baseFaits


def chainage_avant_paquet_sans_but(baseFaits, paquets, suivi_demande=False, opti="basique"):

  regles = []
  while len(paquets) > 0:
    paquetsRetires = []

    for paquet in paquets:
      if any(valid(premisse, baseFaits.faits) for premisse in paquet.premisses):
        regles.extend(paquet.regles)
        paquetsRetires.append(paquet)

    if len(paquetsRetires) == 0:
      break

    for paquet in paquetsRetires:
      if suivi_demande:
        print(f"Paquet activé : '{paquet.nom}'")
      paquets.remove(paquet)

    chainage_avant_sans_but(baseFaits, regles, suivi_demande, opti)

  return baseFaits


