# csv_utils.py
import csv
from typing import List, Dict, Any
from collections import Counter


# ----------------------------
# Función para guardar cualquier lista de diccionarios en un CSV
def save_csv(filename: str, data: List[Dict[str, Any]], fieldnames: List[str]) -> None:
    """
    Guarda una lista de diccionarios en un archivo CSV.

    Parámetros:
        filename (str): Nombre del archivo CSV a generar.
        data (List[Dict[str, Any]]): Lista de diccionarios con los datos a guardar.
        fieldnames (List[str]): Lista con los nombres de las columnas.
    """
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()  # Escribir cabecera
        writer.writerows(data)  # Escribir los registros


# ----------------------------
# Función para generar un resumen de usuarios y guardar en CSV
def save_summary(filename: str, flat_users: List[Dict[str, Any]], unique_users: List[Dict[str, Any]]) -> None:
    """
    Genera un CSV con un resumen estadístico de los usuarios.

    Estadísticas incluidas:
    - Total descargados
    - Total únicos
    - Total hombres y mujeres
    - Top 3 nacionalidades con su cantidad
    - Usuarios menores de 30 años
    - Contraseñas que incluyen '1234'

    Parámetros:
        filename (str): Nombre del archivo CSV de resumen.
        flat_users (List[Dict[str, Any]]): Lista de todos los usuarios descargados (posiblemente con duplicados).
        unique_users (List[Dict[str, Any]]): Lista de usuarios únicos.
    """
    total_descargados: int = len(flat_users)
    total_unicos: int = len(unique_users)

    # Contar cantidad de hombres y mujeres
    gender_counts: Dict[str, int] = Counter(u.get('gender') for u in unique_users)

    # Contar nacionalidades
    nat_counts: Dict[str, int] = Counter(u.get('nat') for u in unique_users)
    top3_nats: List[tuple] = nat_counts.most_common(3)  # Tres nacionalidades con más usuarios

    # Contar usuarios menores de 30 años
    under_30: int = sum(1 for u in unique_users if u.get('dob_age', 0) < 30)

    # Contar contraseñas que contienen "1234"
    passwords_with_1234: int = sum(1 for u in unique_users if '1234' in str(u.get('login_password', '')))

    # Preparar diccionario con todas las estadísticas
    summary: Dict[str, Any] = {
        'total_descargados': total_descargados,
        'total_unicos': total_unicos,
        'total_hombres': gender_counts.get('male', 0),
        'total_mujeres': gender_counts.get('female', 0),
        'usuarios_menores_30': under_30,
        'passwords_con_1234': passwords_with_1234
    }

    # Añadir las top 3 nacionalidades al diccionario
    for i, (nat, count) in enumerate(top3_nats, 1):
        summary[f'top{i}_nat'] = nat
        summary[f'top{i}_count'] = count

    # Guardar el resumen en un CSV usando la función save_csv
    save_csv(filename, [summary], list(summary.keys()))
