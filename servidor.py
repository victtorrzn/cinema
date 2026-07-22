from flask import *
from modelos.usuario import Usuario
from blueprints.usuario_bp import usuario_bp
from dao.usuario_DAO import UsuarioDAO

app = Flask(__name__)
app.secret_key = '123'

app.register_blueprint(usuario_bp)


usuarios = []
filmes = ['harry potter', 'crepusculo', 'as aventuras de Tutú e seu fiel escudeiro']
poltronas = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']


admin = Usuario('admin', 'admin', '123','admin')
usuarios.append(admin)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    login = request.form.get('login')
    senha = request.form.get('senha')
    usuarios.append(Usuario(nome, login, senha, 'usuario'))
    texto = 'Usuario cadastrado com sucesso'
    return render_template('index.html', mensagem=texto)


@app.route('/logar', methods=['POST'])
def login():
    login = request.form.get('login')
    senha = request.form.get('senha')
    logado = False
    tipo_usuario = None

    for u in usuarios:
        if login == u.get_login() and senha == u.get_senha():
            logado = True
            tipo_usuario = u.get_tipo()
            session['usuario'] = u.get_login()
            break
    if logado:
        if tipo_usuario == 'admin':
            return render_template('admin.html', usuarios=usuarios, filmes=filmes, poltronas=poltronas)
        else:
            return render_template('ingresso.html', lista=filmes, poltronas=poltronas)
    else:
        texto = 'Login ou senha incorretos'
        return render_template('index.html', mensagem=texto)


@app.route('/ingresso')
def mostrar_filmes():
    if 'usuario' not in session:
        return render_template('index.html')
    return render_template('ingresso.html', lista=filmes, poltronas=poltronas)

@app.route('/compraringresso', methods=['POST'])
def comprar_ingresso():
    nome_filme = request.form.get('nomefilme')
    poltrona = request.form.get('poltronas')
    session['filme_compra'] = nome_filme
    session['poltrona_compra'] = poltrona
    return render_template('lanche.html')


@app.route('/finalizarcompra', methods=['POST'])
def finalizar_compra():
    nome_filme = session.get('filme_compra')
    poltrona = session.get('poltrona_compra')
    lanches = request.form.getlist('lanches')
    return render_template('notacompra.html',filme=nome_filme,poltrona=poltrona,lanches=lanches)


@app.route('/admin')
def admin():
    if 'usuario' not in session:
        return render_template('index.html')
    return render_template('admin.html', usuarios=usuarios, filmes=filmes, poltronas=poltronas)

@app.route('/adicionarfilme', methods=['POST'])
def adicionarfilme():
    filme = request.form.get('filme')
    if filme:
        filmes.append(filme)
    return render_template('admin.html', usuarios=usuarios, filmes=filmes, poltronas=poltronas)

@app.route('/removerfilme', methods=['POST'])
def removerfilme():
    filme = request.form.get('filme')
    if filme in filmes:
        filmes.remove(filme)
    return render_template('admin.html', usuarios=usuarios, filmes=filmes, poltronas=poltronas)

@app.route('/adicionarpoltrona', methods=['POST'])
def adicionarpoltrona():
    poltrona = request.form.get('poltrona')
    if poltrona:
        poltronas.append(poltrona)
    return render_template('admin.html', usuarios=usuarios, filmes=filmes, poltronas=poltronas)

@app.route('/removerpoltrona', methods=['POST'])
def removerpoltrona():
    poltrona = request.form.get('poltrona')
    if poltrona in poltronas:
        poltronas.remove(poltrona)
    return render_template('admin.html', usuarios=usuarios, filmes=filmes, poltronas=poltronas)

@app.route('/deletarusuario', methods=['POST'])
def deletarusuario():
    login = request.form.get('login')
    for u in usuarios:
        if u.get_login() == login and u.get_login() != 'admin':
            usuarios.remove(u)
            break
    usuarios_bd = UsuarioDAO.listar_todos()
    return render_template('admin.html', usuarios=usuarios, filmes=filmes, poltronas=poltronas, usuarios_bd=usuarios_bd)

@app.route('/sair')
def sair():
    return render_template('index.html')

if __name__ == '__main__':
    app.run()