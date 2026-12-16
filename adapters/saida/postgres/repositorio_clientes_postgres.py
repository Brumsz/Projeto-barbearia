import psycopg

from domain.cliente import Cliente
from domain.email import Email



class RepositorioDeClientesPostgres:
    def __init__(self, conexao_factory:psycopg.Connection):
        self._conectar = conexao_factory

    def buscar(self,id) -> Cliente | None: 
        with self._conectar() as conn:
            cliente_achado = conn.execute(
                "SELECT c.id, c.nome, c.email, c.telefone FROM clientes c "
                "WHERE c.id = %s"
                , (id,)
            ).fetchone()
            if cliente_achado is None:
                return None

            id_,nome, email, telefone = cliente_achado
            return Cliente(id=id_,nome=nome, email=Email(email),telefone=telefone )