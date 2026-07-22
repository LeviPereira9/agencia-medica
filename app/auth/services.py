import sqlite3
import os
from werkzeug.security import check_password_hash
from ..models import User
from ..agenda.messages import ErrorMessages

DB_PATH = os.path.join("db", "agenda.db")

def validate_login(login: str, password: str):
    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)
        connection.row_factory= sqlite3.Row

        cursor = connection.cursor()
        cursor.execute(
            "SELECT * FROM tb_usuarios WHERE Nm_Usuario = ? OR Ds_Email = ?",
            (login, login)
        )

        user = cursor.fetchone()
        connection.close()

        if user is None:
            return None, "Usuário ou senha inválidos."
        
        if not check_password_hash(user["Hs_Senha"], password):
            return None, "Usuário ou senha inválidos."
        
        return User.from_row(user), None
    except sqlite3.OperationalError:
        return None, ErrorMessages.SQL_CONNECTION_ERROR.value
    
    finally:
        if connection:
            connection.close()