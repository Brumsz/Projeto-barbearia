from application.portas import RepositorioAgendamentos
from application.errors.erros import NaoEncontrado
 

class CancelarAgendamento:
    def __init__(self, repositorio:RepositorioAgendamentos):
        self.repositorio = repositorio

    def executar(self, agendamento_id:str):

        agendamento_encontrado = self.repositorio.buscar(agendamento_id)

        if agendamento_encontrado is None:
            raise  NaoEncontrado('Agendamento não encontrado')

        agendamento_encontrado.cancelar()

        self.repositorio.atualizar(agendamento_encontrado)

        return agendamento_encontrado


        


        

        


    