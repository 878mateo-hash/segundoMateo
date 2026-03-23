from herencia1.equipo_de_construccion import EquipoDeConstucccion
class excavadora(EquipoDeConstucccion):
    def __init__(self, nombre, codigo, peso, estado, capacidadcuchara):
        super().__init__(nombre, codigo, peso, estado)
        self.capacidadcuchara=capacidadcuchara 
        
    def __str__(self):
        return super().__str__()+""+self.capacidadcuchara
    
    def excarvar(self):
        print("Excarvando")
    
    
    