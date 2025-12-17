from models.usuario_model import Usuario

def listar_usuarios():
    return Usuario.obtener_todos()

