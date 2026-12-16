import psycopg

from domain.barbeiro import Barbeiro
from domain.email import Email

class RepositorioDeBarbeirosPostgres:
    def __init__(self, conexao_factory:psycopg.Connection):
        self._conectar = conexao_factory
    
    def buscar(self,id) -> Barbeiro | None: 
        with self._conectar() as conn:
            barbeiro_achado = conn.execute(
                "SELECT b.id, b.nome, b.email, b.telefone FROM barbeiros b "
                "WHERE b.id = %s"
                , (id,)
            ).fetchone()
            if barbeiro_achado is None:
                return None

            id_,nome, email, telefone = barbeiro_achado
            return Barbeiro(id=id_,nome=nome, email=Email(email),telefone=telefone )
           

        