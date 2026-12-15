from domain.barbeiro import Barbeiro

class RepositorioBarbeirosEmMemoria:
    def __init__(self,cadastros: list[Barbeiro]):
        self._cadastros = {c.id : c for c in cadastros }

    def buscar(self,id) -> Barbeiro | None: 
        return self._cadastros.get(id)