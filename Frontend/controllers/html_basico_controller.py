from flask import render_template
from controllers.base_controller import BaseController

class HTMLBasicoController(BaseController):
    def __init__(self,app):
        self.rotas = [
            ('/','home', self.pagina_inicial),
            ('/login','login',self.pagina_login),
            ('/cadastro','cadastro',self.pagina_cadastro)
        ]
        super().__init__(app)
    def pagina_inicial(self):
        return render_template("pagina_inicial.html")
    def pagina_login(self):
        return render_template("login.html")
    def pagina_cadastro(self):
        return render_template("cadastro.html")