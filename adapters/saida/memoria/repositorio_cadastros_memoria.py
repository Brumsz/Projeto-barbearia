from domain.agendamento import Agendamento
from domain.cliente import Cliente
from domain.barbeiro import Barbeiro



class RepositorioCadastrosEmMemoria:
    def __init__(self,cadastros: list[ Cliente | Barbeiro]):
        self._cadastros = {c.id : c for c in cadastros }

    def buscar_cliente(self,id) -> Cliente | None: 
        return self._cadastros.get(id)

    def buscar_barbeiro(self,id) -> Barbeiro | None:
        return self._cadastros.get(id)