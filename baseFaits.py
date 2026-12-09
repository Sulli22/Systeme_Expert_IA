from regle import Regle
from fait import Fait
from utils import valid
from incoherence import incoherence_ajout_fait
class BaseFaits:
    def __init__(self, fichier):
        self.faits = []

        with open(fichier, 'r') as f:
            lignes = f.readlines()  # Retourne une liste
        
            for ligne in lignes:
                lg=ligne.strip().split()
                        
                       
        
                if lg!=[]:
                                
                    i=0
                    while i<(len(lg)-1):
                                    
                        if(lg[i]!='ET'):
                            a=lg[i]          
                            b=lg[i+1]
                                           
                            c=lg[i+2]
                                            
                            i=i+3
                                      
                            try:
                                self.faits.append(Fait(a, b, c))   
                            except ValueError as e:
                                raise ValueError(f"Fichier de faits, ligne '{ligne.strip()}' : {e}") from e
                        else:
                            i=i+1
                                   

    def __contains__(self, item):     #methode permettant de redéfinir le IN 
        return valid(item, self.faits)
                       

    def ajout_fait(self, item):
        if isinstance(item, Regle):
            if item.verif(self.faits):
                for alors in item.alors:
                    if not(incoherence_ajout_fait(alors,self)):
                        self.faits.append(alors)
        elif isinstance(item, Fait):
            if not(incoherence_ajout_fait(item,self)):
                self.faits.append(item)
        else:
            raise TypeError(f"Impossible d'ajouter {item!r} à la base de faits")

 

    def but_atteint(self,but):
        for i in self.faits:
            if i==but:
                return True

        return False
    

    def __str__(self):
        val = "BF = {"
       
        for fait in self.faits:
            val += "\""+str(fait)+"\" "
        val += "}\n"
        
        return val

    def est_incoherent_avec_but(self, but):
        if but is None:
            return False
        print(but)
        for fait in self.faits:
            if fait.attribut == but.attribut and fait.valeur != but.valeur:
                return incoherence_ajout_fait(but, self)
        return False
