from database import Database
from movimientos import Movimiento
from formularios import (obtener_material, obtener_usuario)
import sys
db=Database()

#USUARIOS
def guardar_user():
    nuevo_usuario=obtener_usuario()
    usuario=db.buscar_user(nuevo_usuario)
    if usuario:
        print ("usuario ya registrado. ")
        return
    db.guardar_user(nuevo_usuario)
    nuevo_usuario.mostrar_usuario()

def mostrar_user(nombre_user):
    usuario=db.buscar_user(nombre_user)
    if not usuario:
        print("usuario no encontrado. ")
        return
    usuario.mostrar_usuario()

def cambiar_contrasena(nombre_user, nueva_contrasena):

    usuario=db.buscar_user(nombre_user)
    if not usuario:
        print("usuario no encontrado. ")
        return
    usuario.cambiar_contrasena(nueva_contrasena)
    db.actualizar_user(usuario)

def mostrar_usuarios():
    usuarios=db.listado_usuario()
    for usuario in usuarios:
        usuario.mostrar_usuario()

def activar_usuario(nombre_user):
    usuario=db.buscar_user(nombre_user)
    if not usuario:
        print("Usuario no encontrado.")
        return
    usuario.activar_user()
    db.actualizar_user(usuario)


def desactivar_usuario(nombre_user):
    usuario=db.buscar_user(nombre_user)
    if not usuario:
        print("Usuario no encontrado.")
        return
    usuario.desactivar_user()
    db.actualizar_user(usuario)

#MATERIALES
def guardar_material():
    material=obtener_material()
    db.guardar_material(material)
    material.mostrar_material()

def mostrar_material(codigo_mat):
    material= db.buscar_material(codigo_mat)
    if not material:
        print("Material no encontrado.")
        return
    material.mostrar_material()

def mod_existencias(codigo_mat):
    material = db.buscar_material(codigo_mat)

    if not material:
        print("Material no encontrado")
        return

    material.mostrar_material()
    while True:
        try:
            cant = int(input("Ingrese la cantidad a modificar: "))
            break
        except ValueError:
            print("Ingrese un número entero válido.")
    material.movimiento(cant)
    db.actualizar_material(material)

    movimiento = Movimiento(
        codigo=material.codigo,
        cant=cant
    )

    db.guardar_mov(movimiento)

def mostrar_materiales():
    materiales=db.listado_material()
    for datos in materiales:
        datos.mostrar_material()

def activar_material(codigo_mat):
    material = db.buscar_material(codigo_mat)
    if not material:
        print("Material no encontrado.")
        return
    material.activar_material()
    db.actualizar_material(material)

def desactivar_material(codigo_mat):
    material= db.buscar_material(codigo_mat)
    if not material:
        print("Material no encontrado.")
        return
    material.desactivar_material()
    db.actualizar_material(material)


#movimientos

def mostrar_movimientos():

    movimientos = db.listado_mov()

    for movimiento in movimientos:

        print(
            movimiento.num_ident,
            movimiento.codigo,
            movimiento.cant
        )


def buscar_movimientos(codigo):
    movimientos = db.buscar_mov(codigo)

    if not movimientos:
        print("No se encontraron movimientos.")
        return

    for datos in movimientos:
        print(
            datos.num_ident,
            datos.codigo,
            datos.cant
        )


def menu_aux():
    while True:

                print("\n--- MENU AUXILIAR ---")
                print("1. Mostrar materiales")
                print("2. Buscar material")
                print("3. Mostrar movimientos")
                print("4. Buscar movimientos")
                print("5. Cerrar sesión")
                print("6. Salir del programa")

                opcion = input("Opción: ")

                if opcion == "1":
                    mostrar_materiales()

                elif opcion == "2":
                    codigo = input("Código: ")
                    mostrar_material(codigo)

                elif opcion == "3":
                    mostrar_movimientos()

                elif opcion == "4":
                    codigo = input("Código: ")
                    buscar_movimientos(codigo)

                elif opcion == "5":
                    print("Sesión cerrada")
                    break  # Regresa al login

                elif opcion == "6":
                    print("Programa finalizado")
                    sys.exit()

                else:
                    print("Opción inválida")
def menu_lider():
    while True:

                print("\n--- MENU LIDER ---")
                print("1. Mostrar materiales")
                print("2. Buscar material")
                print("3. Modificar existencias")
                print("4. Mostrar movimientos")
                print("5. Buscar movimientos")
                print("6. Cerrar sesión")
                print("7. Salir del programa")

                opcion = input("Opción: ")

                if opcion == "1":
                    mostrar_materiales()

                elif opcion == "2":
                    codigo = input("Código: ")
                    mostrar_material(codigo)

                elif opcion == "3":
                    codigo = input("Código: ")
                    mod_existencias(codigo)

                elif opcion == "4":
                    mostrar_movimientos()

                elif opcion == "5":
                    codigo = input("Código: ")
                    buscar_movimientos(codigo)

                elif opcion == "6":
                    print("Sesión cerrada")
                    break

                elif opcion == "7":
                    print("Programa finalizado")
                    sys.exit()
                else:
                    print("Opción inválida")

def menu_gerencia():
    while True:

                print("\n--- MENU GERENCIA ---")
                print("1. Mostrar materiales")
                print("2. Buscar material")
                print("3. Modificar existencias")
                print("4. Alta material")
                print("5. Activar material")
                print("6. Desactivar material")
                print("7. Mostrar movimientos")
                print("8. Buscar movimientos")
                print("9. Mostrar usuarios")
                print("10. Crear usuario")
                print("11. Activar usuario")
                print("12. Desactivar usuario")
                print("13. Cerrar sesión")
                print("14. Salir del programa")

                opcion = input("Opción: ")

                if opcion == "1":
                    mostrar_materiales()

                elif opcion == "2":
                    codigo = input("Código: ")
                    mostrar_material(codigo)

                elif opcion == "3":
                    codigo = input("Código: ")
                    mod_existencias(codigo)

                elif opcion == "4":
                    guardar_material()

                elif opcion == "5":
                    codigo = input("Código: ")
                    activar_material(codigo)

                elif opcion == "6":
                    codigo = input("Código: ")
                    desactivar_material(codigo)

                elif opcion == "7":
                    mostrar_movimientos()

                elif opcion == "8":
                    codigo = input("Código: ")
                    buscar_movimientos(codigo)

                elif opcion == "9":
                    mostrar_usuarios()

                elif opcion == "10":
                    guardar_user()

                elif opcion == "11":
                    usuario = input("Usuario: ")
                    activar_usuario(usuario)

                elif opcion == "12":
                    usuario = input("Usuario: ")
                    desactivar_usuario(usuario)

                elif opcion == "13":
                    print("Sesión cerrada")
                    break

                elif opcion == "14":
                    print("Programa finalizado")
                    sys.exit()
                else:
                    print("Opción inválida")
