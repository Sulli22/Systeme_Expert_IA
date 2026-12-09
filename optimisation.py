
from utils import valid

class Choix_regle:

   def __init__(self,rgs):
      self.regles=rgs


   def basique(self):
      return self.regles

   def plus_premisse(self):
      rgs=sorted(self.regles,key=lambda x:len(x.si),reverse=True)
      return rgs


   def plus_recent(self, fait):
      rgs = []
      if fait is None:
         return self.regles
      for i in self.regles:
         concernee = any(p.attribut == fait.attribut and valid(p, [fait]) for p in i.si)
         if concernee:
            rgs.insert(0, i)
         else:
            rgs.append(i)
      return rgs    
       

def appliquer_choix(regles, strategie="aucune", fait=None):
    choix = Choix_regle(regles)
    if strategie == "plus_premisse":
        return choix.plus_premisse()
    if strategie == "plus_recent":
        return choix.plus_recent(fait)
    return choix.basique()