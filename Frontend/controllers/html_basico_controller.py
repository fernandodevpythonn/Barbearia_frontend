from flask import render_template
from controllers.base_controller import BaseController

class HTMLBasicoController(BaseController):
    def __init__(self,app):
        self.rotas = [
            ('/','pagina_inicial', self.pagina_inicial),
            ('/login','login',self.pagina_login),
            ('/cadastro','cadastro',self.pagina_cadastro),
            ('/home','home',self.pagina_home)
        ]
        super().__init__(app)
        
    def pagina_inicial(self):
        return render_template("basico/pagina_inicial.html")
    
    def pagina_home(self):
        return render_template("basico/home.html")
    
    def pagina_login(self):
        return render_template("login/pagina_login.html")
    
    def pagina_cadastro(self):
        return render_template("login/pagina_cadastro.html")