Proyecto ETL y Visualización de Usuarios
Descripción
Este proyecto descarga datos de usuarios desde la API pública Random User API
, realiza un proceso ETL (Extracción, Transformación y Carga) y genera CSVs con información de los usuarios. Además, levanta una web local con Flask para mostrar un resumen y estadísticas de los datos descargados, incluyendo:
Total de usuarios descargados y únicos.
Distribución por género.
Top 3 nacionalidades.
Usuarios menores de 30 años.
Contraseñas que incluyen "1234".
El proyecto está diseñado para ser modular, separando la lógica ETL y CSV en un archivo independiente (csv_utils.py) y la visualización en Flask (app.py).

Estructura del proyecto
P1_sistema/
│
├─ main.py             # Script principal que ejecuta ETL y levanta la web
├─ app.py              # Aplicación Flask para visualizar resultados
├─ csv_utils.py        # Funciones para generar CSVs y resúmenes
├─ venv/               # Entorno virtual
└─ templates/
   └─ index.html       # Plantilla HTML para la web

Requisitos
Python >= 3.10
Paquetes de Python:
requests
pandas
flask
Instalación
Clonar el repositorio:
git clone <URL_DEL_REPOSITORIO> FALTA !!!!!!!!!!!!!!!!!!!!!!
cd P1_sistema

Crear y activar un entorno virtual (opcional pero recomendado):
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

Instalar las dependencias:
pip install requests pandas flask

Uso
Ejecuta el script principal:
python main.py
La web estará disponible en http://127.0.0.1:5000

Notas
El CSV usuarios_unicos.csv contiene los usuarios únicos con los campos seleccionados: nombre, apellido, edad, contraseña y nacionalidad.
El CSV resumen_usuarios.csv contiene estadísticas y resúmenes de los datos descargados.
Se recomienda usar el proyecto en un entorno de desarrollo. Para producción, se deberían configurar servidores WSGI como Gunicorn o uWSGI.