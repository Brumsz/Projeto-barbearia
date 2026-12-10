from datetime import datetime
import pytest

from decimal import Decimal
from domain.servico import TipoDeServico
from application.errors.erros import NaoEncontrado, HorarioIndisponivel



def test_agendar_horario_livre(repositorio,agendar):

    agendar.executar("01", "c1", "b1",TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))

    assert repositorio.buscar('01') 
    assert len(repositorio.agendamentos) == 1

def test_nao_agenda_no_passado(agendar):       

    with pytest.raises(HorarioIndisponivel):                     
        agendar.executar("01", "c1", "b1", TipoDeServico.BARBA, datetime(2026, 8, 20, 9, 0))  

def test_agendar_usa_preco_do_cadastro(agendar):

    agendamento = agendar.executar("01", "c1", "b1", TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))
    assert agendamento.servico.preco == Decimal("20.00")


def test_agendar_servico_nao_cadastrado_lanca_erro(agendar):

    with pytest.raises(NaoEncontrado, match="não cadastrado"):
        agendar.executar("01", "c1", "b1", TipoDeServico.CABELO, datetime(2026, 10, 20, 9, 0))


def test_agendar_cliente_inexistente(agendar):

    with pytest.raises(NaoEncontrado, match='Cliente não encontrado!'):
        agendar.executar("01", "c2", "b1", TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))


def test_agendar_barbeiro_inexistente(agendar):

    with pytest.raises(NaoEncontrado, match='Barbeiro não encontrado!'):
        agendar.executar("01", "c1", "b2", TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))
    