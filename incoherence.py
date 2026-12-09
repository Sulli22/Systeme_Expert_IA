
          
def incoherence_EnsFait(basefait):
   
    

    for vfait in basefait.faits:
            var_vfait=vfait.attribut
           

            for fait in basefait.faits:
                var_fait=fait.attribut
               
                if(vfait!=fait):
                     
                     if(var_fait==var_vfait):
                        return (True)
            
    return False   


def incoherence_ajout_fait(vfait,basefait):
    var_vfait=vfait.attribut

    for fait in basefait.faits:
        var_fait=fait.attribut
               
        
                     
        if(var_fait==var_vfait):
            return (True)
        
            
    return False   



      

    
        
        
