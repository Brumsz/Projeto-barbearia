from datetime import datetime

from application.portas import RepositorioAgendamentos, RepositorioBarbeiros, RepositorioServicos, Relogio, RepositorioClientes
from domain.agendamento import Agendamento
from domain.horario import Horario
from domain.servico import TipoDeServico
from application.errors.erros import HorarioIndisponivel,NaoEncontrado



class AgendarHorario:
    def __init__(self,repositorio:RepositorioAgendamentos,relogio:Relogio, repositorio_servicos: RepositorioServicos, repositorio_clientes: RepositorioClientes, repositorio_barbeiros:RepositorioBarbeiros):
        self.repositorio = repositorio
        self.relogio = relogio
        self.repositorio_servicos = repositorio_servicos
        self.repositorio_clientes = repositorio_clientes
        self.repositorio_barbeiros = repositorio_barbeiros

    def executar(self,id:str, cliente_id:str, barbeiro_id:str, tipo:TipoDeServico, inicio:datetime):

        if self.repositorio_clientes.buscar(cliente_id) is None:
            raise NaoEncontrado("Cliente não encontrado!")
                
        if self.repositorio_barbeiros.buscar(barbeiro_id) is None:
            raise NaoEncontrado("Barbeiro não encontrado!")

        servico = self.repositorio_servicos.obter_por_tipo(tipo)
        if servico is None:
            raise NaoEncontrado("Serviço não cadastrado")

        horario= Horario(inicio)

        if inicio < self.relogio.agora():
            raise HorarioIndisponivel("Não é possível agendar no passado")

        if self.repositorio.horario_ocupado(barbeiro_id, horario ):
            raise HorarioIndisponivel('Horário Indisponivel!')

        agendamento = Agendamento(id, cliente_id, barbeiro_id, servico, horario)
        
        self.repositorio.salvar(agendamento)
        return agendamento

    