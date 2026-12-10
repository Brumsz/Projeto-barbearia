import psycopg

from domain.barbeiro import Barbeiro
from domain.cliente import Cliente

class RepositorioDeCadastrosPostgres:
    def __init__(self, conexao_factory:psycopg.Connection):
        self._conectar = conexao_factory

    def buscar_cliente(self,id) -> Cliente | None: 
        with self._conectar() as conn:
            cliente_achado = conn.execute(
                "SELECT c.id, c.nome FROM clientes c "
                "WHERE c.id = %s"
                , (id,)
            ).fetchone()
            if cliente_achado is None:
                return None

            id_,nome = cliente_achado
            return Cliente(id=id_,nome=nome )
            

    
    def buscar_barbeiro(self,id) -> Barbeiro | None: 
        with self._conectar() as conn:
            barbeiro_achado = conn.execute(
                "SELECT b.id, b.nome FROM barbeiros b "
                "WHERE b.id = %s"
                , (id,)
            ).fetchone()
            if barbeiro_achado is None:
                return None

            id_,nome = barbeiro_achado
            return Barbeiro(id=id_,nome=nome )
           

        