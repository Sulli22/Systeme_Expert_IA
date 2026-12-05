
from utils import valid
def faits_demandables(regles):
    list_premisse=[]
    list_cons=[]
    for regle in regles:
        for fait_alors in regle.alors:

            if fait_alors not in list_cons:
                list_cons.append(fait_alors)

        for fait_si in regle.si:
            if fait_si not in list_premisse:
                list_premisse.append(fait_si)

    list_demandable = [x for x in list_premisse if not valid(x, list_cons)]
    return list_demandable


