from flask import Flask, render_template
from models.usuario_model import db, Usuario
from dotenv import load_dotenv
import os

# CARGA DEL ARCHIVO .ENV

load_dotenv("ejemplo.env")

# CREACIÓN DE LA APLICACIÓN FLASK

app = Flask(__name__)

# CONFIGURACIÓN DE LA BASE DE DATOS

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}/"
    f"{os.getenv('DB_NAME')}"
)

# Evita advertencias innecesarias de SQLAlchemy
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# INICIALIZACIÓN DE SQLALCHEMY

db.init_app(app)

# DEFINICIÓN DE RUTAS (CONTROLADOR)
@app.route('/')
def index():
    # Llamada al MODELO para obtener todos los usuarios
    usuarios = Usuario.obtener_todos()

    # Se envían los datos a la vista index.html
    return render_template('index.html', usuarios=usuarios)

# EJECUCIÓN DE LA APLICACIÓN
if __name__ == '__main__':
    app.run(debug=True)


