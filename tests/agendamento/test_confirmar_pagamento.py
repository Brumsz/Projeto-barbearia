import pytest
from datetime import datetime
from decimal import Decimal

from domain.agendamento import StatusPagamento
from domain.pagamento import Pagamento,MetodoPagamento
from domain.servico import TipoDeServico 
from application.errors.erros import NaoEncontrado
from domain.erros import ConflitoDeEstado


    
def test_confirmar_pagamento(agendar,registrar,confirmar):
    agendamento = agendar.executar("01", "c1", "b1", TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))
    pagamento = Pagamento(Decimal('20.00'), datetime(2026, 10, 20, 9, 0), MetodoPagamento.DINHEIRO)

    registrar.executar('01',pagamento)
    assert pagamento.status == StatusPagamento.PENDENTE

    confirmar.executar('01')

    assert agendamento.pagamento.status == StatusPagamento.PAGO


def test_confirmar_pagamento_em_agendamento_criado(repositorio,agendar,registrar,confirmar):
    agendar.executar("01", "c1", "b1", TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))
    pagamento = Pagamento(Decimal('20.00'), datetime(2026, 10, 20, 9, 0), MetodoPagamento.DINHEIRO)

    registrar.executar('01',pagamento)
    confirmar.executar('01')

    assert repositorio.buscar('01').pagamento.status == StatusPagamento.PAGO


def test_confirmar_pagamento_em_agendamento_inexistente(confirmar):

    with pytest.raises(NaoEncontrado,match='Agendamento não encontrado'):
        confirmar.executar('01')


     

    

    

