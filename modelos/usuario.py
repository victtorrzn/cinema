from config import db


class Usuario(db.Model):
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)
    _nome = db.Column('nome', db.String(150), nullable=False)
    _login = db.Column('login', db.String(150), unique=True, nullable=False)
    _senha = db.Column('senha', db.String(255), nullable=False)
    _tipo = db.Column('tipo', db.String(100), nullable=False)

    def __init__(self, nome, login, senha, tipo='usuario'):
        self._nome = nome
        self._login = login
        self._senha = senha
        self._tipo = tipo

    def get_nome(self):
        return self._nome

    def get_login(self):
        return self._login

    def get_senha(self):
        return self._senha

    def get_tipo(self):
        return self._tipo