from fait import Fait
class But(Fait):
    def __int__(self,a,op,v):
        if(op=="="):
            super().__init__(a,op,v)
        else:
            print("But non valide(pas le bon opérateur)")
            
    def __hash__(self):
        return hash(self.attribut)
        
