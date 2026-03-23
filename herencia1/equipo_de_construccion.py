class EquipoDeConstucccion(object):
    def __init__(self, nombre, codigo, peso, estado):
        self.nombre=nombre
        self.codigo=codigo
        self.peso=peso
        self.estado=estado
        
    def __str__(self):
        return self.nombre+""+self.codigo+" "+str(self.peso)+" "+self.estado
    
    def activar(self):
        print("Activando")
        
    def detener(self):
        print("Deteniendo")   
        
    def mostrarinformacion(self):
        print("Mostrando informacion")     