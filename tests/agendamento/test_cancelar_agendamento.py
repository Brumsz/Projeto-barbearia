import pytest
from datetime import datetime
from decimal import Decimal

from adapters.saida.memoria.repositorio_memoria import RepositorioAgendamentoEmMemoria
from adapters.saida.memoria.repositorio_servicos_memoria import  RepositorioServicosEmMemoria
from application.use_cases.agendar_horario import AgendarHorario
from domain.servico import Servico,TipoDeServico
from application.use_cases.cancelar_agendamento import CancelarAgendamento
from domain.pagamento import Pagamento,StatusPagamento,MetodoPagamento
from domain.agendamento import Agendamento,StatusAgendamento
from domain.horario import Horario
from tests.fakes import RelogioFixo



def test_cancelar_agendamento(repositorio,agendar,cancelar):
    agendar.executar('1a','c1','b1',TipoDeServico.BARBA,datetime(2026, 12, 20, 9, 0))
    cancelar.executar("1a")
    assert repositorio.buscar('1a').status == StatusAgendamento.CANCELADO

def test_cancelar_agendamento_nao_encontrado(cancelar):
    
    with pytest.raises(ValueError):
        cancelar.executar("01b")

def test_cancelar_agendamento_pago(repositorio,agendar,cancelar):
    
    agendar.executar('02b','97a','9ea',TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))

    agendamento = repositorio.buscar('02b')
    agendamento.pagamento = Pagamento(Decimal("30.00"), datetime(2026, 10, 20, 9, 0), MetodoPagamento.PIX)
    agendamento.pagamento.confirmar_pagamento()

    with pytest.raises(ValueError):
        cancelar.executar("02b")


def test_horario_cancelado_esta_disponivel(repositorio,agendar,cancelar):
    agendar.executar('01b','90a','2ea',TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))
    cancelar.executar("01b")

    assert not repositorio.horario_ocupado('2ea',Horario(datetime(2026, 10, 20, 9, 0)))