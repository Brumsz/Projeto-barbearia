from dataclasses import dataclass
from enum import Enum

from domain.servico import Servico
from domain.horario import Horario
from domain.pagamento import Pagamento
from domain.pagamento import StatusPagamento
from domain.erros import AgendamentoJaPago,PagamentoJaRegistrado,PagamentoJaConfirmado,ValorDiferenteDoServico,SemRegistro,AgendamentoCancelado


class StatusAgendamento(Enum):
    ATIVO = "ativo"
    CANCELADO = "cancelado"

@dataclass
class Agendamento():
    id: str
    cliente_id:str
    barbeiro_id:str
    servico: Servico
    horario: Horario
    status: StatusAgendamento = StatusAgendamento.ATIVO
    pagamento: Pagamento | None = None

    def __post_init__(self):
        if not self.cliente_id or not self.barbeiro_id:
            raise ValueError('Agendamento precisa de um barbeiro e de um cliente')

    def cancelar(self) -> None:
        if self.pagamento is not None and self.pagamento.status == StatusPagamento.PAGO:
            raise AgendamentoJaPago('Não é possível cancelar um agendamento já pago')
        self.status = StatusAgendamento.CANCELADO

    def registrar_pagamento(self,pagamento:Pagamento)-> None:
        if self.status  == StatusAgendamento.CANCELADO:
            raise AgendamentoCancelado('Agendamento cancelado não pode ser pago!')
        if self.pagamento is not None:
            raise PagamentoJaRegistrado('Não é possivel registrar um pagamento ja registrado!')
        if pagamento.valor != self.servico.preco:
            raise ValorDiferenteDoServico('Valor do pagamento tem que ser o mesmo valor do serviço!')
        
        self.pagamento = pagamento

    def confirmar_pagamento(self) ->None:
        if self.pagamento is None:
            raise SemRegistro('Não é possivel confirmar pagamento sem registro!')
        if self.status  == StatusAgendamento.CANCELADO:
            raise AgendamentoCancelado('Agendamento cancelado não pode ser pago!')
        if self.pagamento.status == StatusPagamento.PAGO:
            raise PagamentoJaConfirmado('Pagamento já foi confirmado!')
        
        self.pagamento.confirmar_pagamento()


        

        
        