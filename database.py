import sqlite3
from users import User
from materiales import Material
from movimientos import Movimiento
class Database:

    def __init__(self):

        self.conexion = sqlite3.connect(
            "inventario.db"
        )

        self.cursor = self.conexion.cursor()

    def guardar(self):

        self.conexion.commit()

    def cerrar(self):

        self.conexion.close()

    def crear_usuario(self, datos):

        return User(
        datos[0],
        datos[1],
        datos[2],
        datos[3],
        datos[4]
    )


    def crear_movimiento(self, datos):
        return Movimiento(
            datos[1],
            datos[2],
            datos[0]
        )



    def crear_material(self, datos):

        return Material(
        datos[0],
        datos[1],
        datos[2],
        datos[3],
        datos[4],
        datos[5]
    )

    def guardar_user(self, usuario):    
        self.cursor.execute( 
            """ INSERT INTO usuarios VALUES (?,?,?,?,?)""",
            (
                usuario.Id,
                usuario.user,  
                usuario.password,
                usuario.rol,
                usuario.status,

            )

            )
        self.guardar()
   
    def actualizar_user(self,usuario):
        self.cursor.execute(
            """ UPDATE usuarios
        SET 
        password=?,
        rol=?,
        status=?
        WHERE user=?""",
        (
             
            usuario.password,
            usuario.rol,
            usuario.status,
            usuario.user,  
        )
        )

        
        self.guardar()
        
    def buscar_user(self, nombre_usuario):
        self.cursor.execute(
            """SELECT * FROM usuarios
            WHERE user = (?)
            """,

        (
            nombre_usuario,
        )
        )
        datos = self.cursor.fetchone()
        if datos is None:
            return None
        usuario = self.crear_usuario(datos)

        return usuario
     
    def listado_usuario(self):

        self.cursor.execute(
            "SELECT * FROM usuarios"
        )

        registros = self.cursor.fetchall()

        usuarios = []

        for datos in registros:

            usuario = self.crear_usuario(datos)
            usuarios.append(usuario)

        return usuarios
    
    
    
    def guardar_material(self,material):
        self.cursor.execute(
            """INSERT INTO existencias
            (
                Id,
                codigo,
                descripcion,
                existencias,
                alm,
                status
            )
            VALUES (?,?,?,?,?,?)""",                                                                                             
        (
            material.Id,
            material.codigo,
            material.descripccion,
            material.existencias,
            material.alm,
            material.status,

        )
        )
        self.guardar()
    
    def buscar_material(self, codigo):
        self.cursor.execute(
        """SELECT * FROM existencias
        WHERE codigo = ?
        """,

        (
            codigo,           
        )
        )
        datos=self.cursor.fetchone()
        if datos is None:
            return None
        material=Material(datos[0],
                          datos[1],
                          datos[2],
                          datos[3],
                          datos[4],
                          datos[5])
            
        return material
    
    def listado_material(self):
        self.cursor.execute(
            """SELECT * FROM existencias"""
        )
        registros = self.cursor.fetchall()
        materiales=[]
        for datos in registros:

            material = self.crear_material(datos)
            materiales.append(material)

        return materiales

    def actualizar_material(self, material):

        self.cursor.execute(
            """
            UPDATE existencias
            SET
                descripccion = ?,
                existencias = ?,
                alm = ?,
                status = ?
            WHERE codigo = ?
            """,
            (
                material.descripccion,
                material.existencias,
                material.alm,
                material.status,
                material.codigo
            )
        )

        self.guardar()

  
  
  
    def guardar_mov(self, codigo, cant):    
        self.cursor.execute( 
            """ INSERT INTO movimientos (codigo, cant) VALUES (?,?)""",
            (
                codigo,
                
                cant,
            )

            )
        self.guardar()
        
    def listado_mov(self):
        self.cursor.execute(
        "SELECT * FROM movimientos"
    )

        registros = self.cursor.fetchall()

        movimientos = []

        for datos in registros:

            movimiento = self.crear_movimiento(datos)

            movimientos.append(movimiento)

        return movimientos
    
    def buscar_mov(self, codigo):
        self.cursor.execute(
        """SELECT * FROM movimientos
        WHERE codigo = (?)
        """,

        (
            codigo,
        )
        )
        registros = self.cursor.fetchall()
        movimientos=[]
        for datos in registros:

            movimiento = self.crear_movimiento(datos)
            movimientos.append(movimiento)

        return movimientos

db = Database()
def iniciar_tablas():
        db.cursor.execute (
        """ CREATE TABLE IF NOT EXISTS usuarios (
            Id INTEGER PRIMARY KEY AUTOINCREMENT, 
            user TEXT NOT NULL, 
            password TEXT  NOT NULL,
            rol TEXT NOT NULL,
            status INTEGER DEFAULT 1
        )"""
        )


        db.cursor.execute(
        """CREATE TABLE IF NOT EXISTS existencias(
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo INTEGER UNIQUE NOT NULL, 
            descripccion TEXT NOT NULL,
            existencias INTEGER NOT NULL,
            alm TEXT NOT NULL,
            status INTEGER DEFAULT 1

        )"""
        )

        db.cursor.execute( 
        """CREATE TABLE IF NOT EXISTS movimientos (
            num_ident INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL,
            cant INTEGER NOT NULL,

            FOREIGN KEY (codigo)
                REFERENCES existencias(codigo)


        )
        """
        )