from dataclasses import dataclass

from application.portas import RepositorioAgendamentos,RepositorioClientes,RepositorioBarbeiros
from domain.agendamento import Agendamento
from domain.barbeiro import Barbeiro
from domain.cliente import Cliente
from application.errors.erros import NaoEncontrado
 


@dataclass(frozen=True)
class FichaAgendamento:
    agendamento:Agendamento
    cliente:Cliente
    barbeiro:Barbeiro


class ConsultarAgendamento:
    def __init__(self,repositorio:RepositorioAgendamentos,clientes:RepositorioClientes, barbeiros:RepositorioBarbeiros):
        self.repositorio = repositorio
        self.clientes = clientes
        self.barbeiros = barbeiros 

    def executar(self, agendamento_id:str) -> FichaAgendamento:

        agendamento = self.repositorio.buscar(agendamento_id)
        
        if agendamento is None:
            raise NaoEncontrado("Agendamento não encontrado")

        cliente = self.clientes.buscar(agendamento.cliente_id)

        if cliente is None:
            raise NaoEncontrado("Cliente não encontrado")

        barbeiro = self.barbeiros.buscar(agendamento.barbeiro_id)

        if barbeiro is None:
            raise NaoEncontrado("Barbeiro não encontrado")

        return FichaAgendamento(agendamento=agendamento,cliente=cliente, barbeiro=barbeiro)

    

        