import pytest
from decimal import Decimal
from datetime import datetime


from domain.servico import TipoDeServico
from domain.pagamento import Pagamento,MetodoPagamento
from domain.erros import ConflitoDeEstado, ValorDiferenteDoServico
from application.errors.erros import NaoEncontrado



def test_registrar_pagamento(agendar,registrar):
    agendamento = agendar.executar("01", "c1", "b1",TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))
    pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)

    registrar.executar('01',pagamento)

    assert agendamento.pagamento is pagamento


def test_registrar_pagamento_de_agendamento_cancelado(agendar,registrar,cancelar):
    agendar.executar("01", "c1", "b1",TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))
    cancelar.executar('01')

    pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)
    
    with pytest.raises(ConflitoDeEstado, match='Agendamento cancelado não pode ser pago!'):
        registrar.executar('01',pagamento)


def test_registrar_pagamento_ja_registrado(agendar,registrar):
    agendamento = agendar.executar("01", "c1", "b1",TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))
    pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)
    registrar.executar('01',pagamento)

    segundo_pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 10),MetodoPagamento.DINHEIRO)

    with pytest.raises(ConflitoDeEstado, match='Não é possivel registrar um pagamento ja registrado!'):
        registrar.executar('01',segundo_pagamento)


def test_registrar_pagamento_valor_diferente_do_servico(agendar,registrar):
    agendamento = agendar.executar("01", "c1", "b1",TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))

    pagamento = Pagamento(Decimal('30.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)

    with pytest.raises(ValorDiferenteDoServico, match='Valor do pagamento tem que ser o mesmo valor do serviço!'):
        registrar.executar('01',pagamento)


def test_registrar_pagamento_em_agendamento_inexistente(registrar):

    pagamento = Pagamento(Decimal('20.00'),datetime(2026, 10, 20, 9, 0),MetodoPagamento.DINHEIRO)

    with pytest.raises(NaoEncontrado, match='Agendamento não encontrado' ):
        registrar.executar('01',pagamento)      