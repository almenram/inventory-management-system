from menu import (menu_aux, menu_lider, menu_gerencia)
from database import Database
from iniciar_admin import (iniciar_admin)
from database import (iniciar_tablas)
db = Database()


def inicio_sesion():
    usuario_actual = input("Ingrese su usuario: ")
    contrasena_actual = input("Ingrese su contraseña: ")
    return usuario_actual, contrasena_actual

iniciar_tablas()
iniciar_admin()


while True:

    usuario_actual, contrasena_actual = inicio_sesion()

    usuario_en_db = db.buscar_user(usuario_actual)

    if usuario_en_db and contrasena_actual == usuario_en_db.password:

        print(f"\nBienvenido {usuario_actual}")

        rol = usuario_en_db.rol.lower()

        # AUXILIAR
        if rol == "auxiliar":
            menu_aux()
            

        # LIDER
        elif rol == "lider":
            menu_lider()


        # GERENCIA
        elif rol == "gerencia":
            menu_gerencia()
            

        else:
            print("Rol no válido")

    else:
        print("Usuario o contraseña incorrectos")