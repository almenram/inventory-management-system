class Material:
    def __init__(
            
        self,
        Id,
        codigo, 
        descripccion,
        existencias,
        alm,
        status

    ):
        self.Id = Id
        self.codigo = codigo
        self.descripccion = descripccion
        self.existencias = existencias
        self.alm = alm
        self.status = status

   
    def movimiento(self, cantidad):
        if self.existencias + cantidad < 0:
            print("Existencias insuficientes")
            return False

        self.existencias += cantidad
        return True



   
    def mostrar_material(self):
        print(
            f"CODIGO: {self.codigo}"
        )

        print(
            f"DESCRIPCCION: {self.descripccion}"
        )

        print(
            f"EXISTENCIAS: {self.existencias}"

        )

        print(
            f"ALM: {self.alm}"
        )

    def desactivar_material(self):
        if self.status == 0:
            print("material no activo")

        else:
            self.status = 0
            print ("material inactivo")
    
    def activar_material(self):
            if self.status == 1:
                 print ("material activo")
            
            else:
                
                self.status=1
                print ("material activado")

    

    
  

