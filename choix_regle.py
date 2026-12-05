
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
      for i in self.regles:
         concernee = any(p.attribut == fait.attribut and valid(p, [fait]) for p in i.si)
         if concernee:
            rgs.insert(0, i)
         else:
            rgs.append(i)
      return rgs    
       
          

             
          

       
         
      
      
   
      
         
         
      

