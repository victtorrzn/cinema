from flask import*
from dao.usuario_DAO import UsuarioDAO

usuario_bp = Blueprint('usuario_bp', __name__, url_prefix='/usuarios')

@usuario_bp.route('/listar')
def listar_usuarios():
    usuarios = UsuarioDAO.listar_todos()
    return render_template('listarusuarios.html', usuarios=usuarios)