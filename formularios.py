from materiales import Material
from users import User



def obtener_material():

        codigo = input("Codigo:")
        descripcion = input("Descripcion:")
        alm = input("Almacen:")

        return Material(
                0,
                codigo,
                descripcion,
                0,
                alm,
                1
    )
def obtener_usuario():

        user = input("nuevo usuario: ")
        password = input ("ingrese contrase;a: ")
        rol = input ("ingrese rol: ")

        return User(
                None,
                user,
                password,
                rol,
                1
        )

                
                