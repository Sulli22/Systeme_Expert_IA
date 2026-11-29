def valid(cond, liste_fait):
    var_cond=cond.attribut
    op_cond=cond.operateur
    val_cond=cond.valeur
    if op_cond in ("=", "!="):
        for fait in liste_fait:
            var_fait=fait.attribut
            op_fait=fait.operateur
            val_fait=fait.valeur
                
            if var_cond == var_fait and val_cond == val_fait:
                if op_fait == "=" and op_cond == "!=":
                    return False
                elif op_fait == "=" and op_cond == "=":
                    return True
                        
        
        return op_cond == "!="
            
        
    elif op_cond in ("<", "<=", ">=", ">"):
        for fait in liste_fait:
            var_fait=fait.attribut
            op_fait=fait.operateur
            val_fait=fait.valeur
                
            if var_cond == var_fait:
                try:
                    v_cond = int(val_cond)
                    v_fait = int(val_fait)
                        
                    if op_cond == "<" and v_cond < v_fait: return True
                    if op_cond == "<=" and v_cond <= v_fait: return True
                    if op_cond == ">" and v_cond > v_fait: return True
                    if op_cond == ">=" and v_cond >= v_fait: return True
                except ValueError:                        
                    print("Problème de conversion entre int et string")
                        
        return False
            
    return False

