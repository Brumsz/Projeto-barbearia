import pytest
from datetime import datetime
from decimal import Decimal

from adapters.saida.memoria.repositorio_memoria import RepositorioAgendamentoEmMemoria
from adapters.saida.memoria.repositorio_servicos_memoria import  RepositorioServicosEmMemoria
from application.use_cases.agendar_horario import AgendarHorario
from domain.agendamento import Agendamento,StatusPagamento
from domain.pagamento import Pagamento,MetodoPagamento
from domain.servico import Servico,TipoDeServico 
from application.use_cases.registrar_pagamento import RegistrarPagamento
from application.use_cases.confirmar_pagamento import ConfirmarPagamento
from tests.fakes import RelogioFixo


    
def test_confirmar_pagamento(repositorio,agendar,registrar,confirmar):
    agendamento = agendar.executar('01', '99d', '2e', TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))
    pagamento = Pagamento(Decimal('20.00'), datetime(2026, 10, 20, 9, 0), MetodoPagamento.DINHEIRO)

    registrar.executar('01',pagamento)
    assert pagamento.status == StatusPagamento.PENDENTE

    confirmar.executar('01')

    assert agendamento.pagamento.status == StatusPagamento.PAGO


def test_confirmar_pagamento_em_agendamento_criado(repositorio,agendar,registrar,confirmar):
    agendar.executar("01b", "02A", "12w", TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))
    pagamento = Pagamento(Decimal('20.00'), datetime(2026, 10, 20, 9, 0), MetodoPagamento.DINHEIRO)

    registrar.executar('01b',pagamento)
    confirmar.executar('01b')

    assert repositorio.buscar('01b').pagamento.status == StatusPagamento.PAGO


def test_confirmar_pagamento_em_agendamento_inexistente(confirmar):

    with pytest.raises(ValueError,match='não encontrado'):
        confirmar.executar('01')


     

    

    

