# main.py
import requests
from typing import List, Dict, Any
from collections import Counter
import subprocess
import os
from csv_utils import save_csv, save_summary  # Funciones dedicadas a guardar CSVs

# ----------------------------
# Configuración de la API
url: str = 'https://randomuser.me/api/'  # URL de la API de RandomUser
users_to_read: int = 2000  # Número de usuarios a descargar
full_url: str = f"{url}?results={users_to_read}"  # URL final con el número de resultados


# ----------------------------
# Funciones ETL

def flatten_user(user: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """
    Aplana un diccionario anidado de un usuario a un diccionario plano.

    Parámetros:
        user (Dict[str, Any]): Diccionario del usuario original.
        parent_key (str): Prefijo para las claves (para recursión en diccionarios anidados).
        sep (str): Separador entre las claves anidadas.

    Retorna:
        Dict[str, Any]: Diccionario plano del usuario.
    """
    items: Dict[str, Any] = {}
    for k, v in user.items():
        new_key: str = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.update(flatten_user(v, new_key, sep=sep))
        else:
            items[new_key] = v
    return items


def remove_duplicates(users: List[Dict[str, Any]], unique_key: str = 'email') -> List[Dict[str, Any]]:
    """
    Elimina usuarios duplicados según una clave única (por defecto 'email').

    Parámetros:
        users (List[Dict[str, Any]]): Lista de diccionarios de usuarios.
        unique_key (str): Clave usada para identificar duplicados.

    Retorna:
        List[Dict[str, Any]]: Lista de usuarios únicos.
    """
    seen: set[str] = set()
    unique_users: List[Dict[str, Any]] = []
    for u in users:
        if u.get(unique_key) not in seen:
            unique_users.append(u)
            seen.add(u.get(unique_key))
    return unique_users


def select_fields(users: List[Dict[str, Any]], fields: List[str]) -> List[Dict[str, Any]]:
    """
    Selecciona solo los campos deseados de cada usuario.

    Parámetros:
        users (List[Dict[str, Any]]): Lista de usuarios.
        fields (List[str]): Lista de campos a mantener.

    Retorna:
        List[Dict[str, Any]]: Lista de usuarios con solo los campos seleccionados.
    """
    return [{k: u.get(k) for k in fields} for u in users]


# ----------------------------
# Función principal
def main():
    print("Ejecutando ETL...")

    # Descargar datos desde la API
    data: Dict[str, Any] = requests.get(full_url).json()
    users: List[Dict[str, Any]] = data['results']

    # Aplanar los usuarios
    flat_users: List[Dict[str, Any]] = [flatten_user(u) for u in users]

    # Eliminar duplicados
    unique_users: List[Dict[str, Any]] = remove_duplicates(flat_users)

    # Seleccionar campos a guardar
    fields_to_keep: List[str] = ['name_first', 'name_last', 'dob_age', 'login_password', 'nat']
    selected_unique_users: List[Dict[str, Any]] = select_fields(unique_users, fields_to_keep)

    # Guardar CSVs
    save_csv('usuarios_unicos.csv', selected_unique_users, fields_to_keep)
    save_summary('resumen_usuarios.csv', flat_users, unique_users)
    print("CSV generados correctamente.")

    # Levantar la web con Flask
    # Se llama al app.py usando el Python del virtual environment
    venv_python = os.path.join(os.getcwd(), "venv", "Scripts", "python.exe")
    subprocess.run([venv_python, "app.py"])


# ----------------------------
# Punto de entrada del script
if __name__ == "__main__":
    main()
