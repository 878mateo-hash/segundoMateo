from herencia1.equipo_de_construccion import EquipoDeConstucccion
class grua(EquipoDeConstucccion):
    def __init__(self, nombre, codigo, peso, estado, alturaMaxima):
        super().__init__(nombre, codigo, peso, estado)
        self.alturaMaxima=alturaMaxima
        
    def __str__(self):
        return super().__str__()+""+self.alturaMaxima
    
    def levantarCarga(self):
        print("levantando carga")
  
        