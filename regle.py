from fait import Fait,Condition
from utils import valid

class Regle:
   
    def __init__(self):

        self.nom=''
        self.si = []
        self.alors = []

                    
    def verif(self, liste_fait):
        i = 0
        j = 0
        while(j<len(self.alors) and (valid(self.alors[j],liste_fait))):
            j+=1

        if(j<len(self.alors)):
            while(i<len(self.si) and (valid(self.si[i],liste_fait))):
                i += 1
        else:
            return False

        return i>=len(self.si)

    def verif_alors(self,but):
        return valid(but,self.alors)

    

    

    def ajout_si(self, attribut, operateur, etat):
        if ((attribut is not None) and (etat is not None) and (operateur is not None)):
            self.si.append(Condition(attribut, operateur, etat))   
        else:
            print("Problème sur l'attribut ou l'état")

   

    def ajout_alors(self, attribut,operateur, etat):
            if ((attribut is not None) and (etat is not None) and (operateur is not None)):
                self.alors.append(Fait(attribut,operateur, etat))
    
            else:
                print("Problème sur l'attribut ou l'état")

    def __str__(self):
        resultat =  self.nom + ": SI "
        for premisse in self.si:
            resultat += str(premisse)+" "
            
        resultat += " ALORS "
        for a in self.alors:
            resultat += str(a)+" "

        return resultat
    