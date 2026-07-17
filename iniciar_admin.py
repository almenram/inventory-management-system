from database import Database
from users import User

db = Database()

def iniciar_admin():
    admin = db.buscar_user("admin")

    if admin is None:

            admin = User(
                None,
                "admin",
                "admin123",
                "gerencia", 
                1
                )

            db.guardar_user(admin)
