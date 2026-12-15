from domain.cliente import Cliente

class RepositorioClientesEmMemoria:
    def __init__(self,cadastros: list[ Cliente]):
        self._cadastros = {c.id : c for c in cadastros }

    def buscar(self,id) -> Cliente | None: 
        return self._cadastros.get(id)