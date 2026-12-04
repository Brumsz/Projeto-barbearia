import pytest
from decimal import Decimal
from datetime import datetime


from adapters.saida.memoria.repositorio_memoria import RepositorioAgendamentoEmMemoria
from adapters.saida.memoria.repositorio_servicos_memoria import  RepositorioServicosEmMemoria
from application.use_cases.agendar_horario import AgendarHorario
from domain.agendamento import Agendamento
from domain.servico import Servico,TipoDeServico
from domain.pagamento import Pagamento,MetodoPagamento
from application.use_cases.registrar_pagamento import RegistrarPagamento
from tests.fakes import RelogioFixo



def test_registrar_pagamento(repositorio,agendar,registrar):
    agendamento = agendar.executar('01','99d','2e',TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))
    pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)

    registrar.executar('01',pagamento)

    assert agendamento.pagamento is pagamento


def test_registrar_pagamento_de_agendamento_cancelado(agendar,registrar,cancelar):
    agendar.executar('01','99d','2e',TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))
    cancelar.executar('01')

    pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)
    
    with pytest.raises(ValueError, match="cancelado"):
        registrar.executar('01',pagamento)


def test_registrar_pagamento_ja_registrado(repositorio,agendar,registrar):
    agendamento = agendar.executar('01','99d','2e',TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))
    pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)
    registrar.executar('01',pagamento)

    segundo_pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 10),MetodoPagamento.DINHEIRO)

    with pytest.raises(ValueError, match="ja registrado"):
        registrar.executar('01',segundo_pagamento)


def test_registrar_pagamento_valor_diferente_do_servico(repositorio,agendar,registrar):
    agendamento = agendar.executar('01','99d','2e',TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))

    pagamento = Pagamento(Decimal('30.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)

    with pytest.raises(ValueError, match="mesmo valor"):
        registrar.executar('01',pagamento)


def test_registrar_pagamento_em_agendamento_inexistente(repositorio,agendar,registrar):

    pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)

    with pytest.raises(ValueError, match='não encontrado' ):
        registrar.executar('01',pagamento)      