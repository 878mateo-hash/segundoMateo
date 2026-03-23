from herencia2.excavadora import excavadora
from herencia2.grua import grua

def main():
    ex=excavadora("Excavadora ", "EC001", 18000,"Activo", "1.5")
    print(ex)
    ex.excarvar()
    
    gr=grua("Grúa Torre ", "EC002", 12000,"Activo", "60")
    print(gr)
    gr.levantarCarga()
    
if __name__ =="__main__":
    main()