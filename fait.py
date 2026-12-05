
OPERATEURS = ("=", "!=", "<", "<=", ">=", ">")

class Condition:
    
    def __init__(self, a, op, v):
        if op not in OPERATEURS:
            raise ValueError(f"Opérateur inconnu : {op!r} dans '{a} {op} {v}'")
        self.attribut = a
        self.operateur = op
        self.valeur = v

    def __eq__(self, other):
        if not isinstance(other, Condition):
            return False
        return (self.attribut == other.attribut
                and self.operateur == other.operateur
                and self.valeur == other.valeur)

    def __hash__(self):
        return hash((self.attribut, self.operateur, self.valeur))

    def __str__(self):
        return self.attribut + " " + self.operateur + " " + self.valeur


class Fait(Condition):
    
    def __init__(self, a, op, v):
        if op != "=":
            raise ValueError(f"Un fait doit utiliser '=' : '{a} {op} {v}' est invalide")
        super().__init__(a, op, v)

"""
class Fait:
   def  __init__(self,a,op,v):
    self.attribut=a
    self.operateur=op
    self.valeur=v


   def __eq__(self, other):
   
    if not isinstance(other, Fait):
      return False
   
    return self.attribut == other.attribut and self.operateur == other.operateur and self.valeur==other.valeur

   def __hash__(self):
     return hash((self.attribut,self.operateur,self.valeur))

   def __str__(self):
     return self.attribut+" "+self.operateur+" "+self.valeur

"""



