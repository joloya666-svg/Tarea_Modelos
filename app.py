from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# 1. Inicializar la aplicación
app = Flask(__name__)

# 2. Configuración de la conexión a MySQL
# Formato: mysql+libreria://usuario:contraseña@servidor/nombre_base_datos
# Aquí ya está puesta tu clave '1234' y la base 'db_tarea_cursos'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:1234@localhost/db_tarea_cursos'

# Desactivamos el rastreo de modificaciones para ahorrar memoria (buena práctica)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 3. Crear el objeto de la base de datos
db = SQLAlchemy(app)

# Bloque de prueba (solo imprime un mensaje si ejecutas este archivo directo)
if __name__ == '__main__':
    print("Configuración de base de datos cargada correctamente.")