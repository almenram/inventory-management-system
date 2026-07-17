

class User:

    def __init__(
        self,
        Id,
        user,
        password,
        rol,
        status
    ):
        self.Id = Id
        self.user = user
        self.password = password
        self.rol = rol
        self.status = status

    def mostrar_usuario(self):

        print(
            f"Usuario: {self.user}"
        )

        print(
            f"Rol: {self.rol}"
        )
        estado= {
              1:"activo",
              0:"desactivado"
         }

        estado_real= estado.get(self.status)

        print(f"estado: {estado_real}")

    def cambiar_contrasena(self, password):
        self.password=password

    def activar_user(self):
            if self.status == 1:
                 print ("usuario activo")
            
            else:
                
                self.status=1
                print ("usuario activado")

    def desactivar_user(self):
        if self.status == 0:
            print("usuario no activo")

        else:
            self.status = 1
            print ("usuario desactivado")
    
    
    