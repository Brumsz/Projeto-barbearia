import pytest
from datetime import datetime
from decimal import Decimal

from domain.servico import TipoDeServico
from domain.pagamento import Pagamento,MetodoPagamento
from domain.agendamento import StatusAgendamento
from domain.horario import Horario
from application.errors.erros import NaoEncontrado
from domain.erros import ConflitoDeEstado


def test_cancelar_agendamento(repositorio,agendar,cancelar):
    agendar.executar("01", "c1", "b1",TipoDeServico.BARBA,datetime(2026, 12, 20, 9, 0))
    cancelar.executar("01")
    assert repositorio.buscar('01').status == StatusAgendamento.CANCELADO

def test_cancelar_agendamento_nao_encontrado(cancelar):
    
    with pytest.raises(NaoEncontrado, match='Agendamento não encontrado'):
        cancelar.executar("01b")

def test_cancelar_agendamento_pago(repositorio,agendar,cancelar):
    
    agendar.executar("01", "c1", "b1",TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))

    agendamento = repositorio.buscar('01')
    agendamento.pagamento = Pagamento(Decimal("30.00"), datetime(2026, 10, 20, 9, 0), MetodoPagamento.PIX)
    agendamento.pagamento.confirmar_pagamento()

    with pytest.raises(ConflitoDeEstado):
        cancelar.executar("01")


def test_horario_cancelado_esta_disponivel(repositorio,agendar,cancelar):
    agendar.executar("01", "c1", "b1",TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))
    cancelar.executar("01")

    assert not repositorio.horario_ocupado('b1',Horario(datetime(2026, 10, 20, 9, 0)))