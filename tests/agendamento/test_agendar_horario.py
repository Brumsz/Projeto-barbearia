from datetime import datetime
import pytest

from adapters.saida.memoria.repositorio_memoria import RepositorioAgendamentoEmMemoria
from adapters.saida.memoria.repositorio_servicos_memoria import  RepositorioServicosEmMemoria
from application.use_cases.agendar_horario import AgendarHorario
from decimal import Decimal
from domain.servico import Servico, TipoDeServico
from tests.fakes import RelogioFixo


def test_agendar_horario_livre(repositorio,agendar):

    agendamento = agendar.executar("01b", "02A", "12w", TipoDeServico.BARBA , datetime(2026, 10, 20, 9, 0))

    assert agendamento.id == '01b'
    assert len(repositorio.agendamentos) == 1

def test_nao_agenda_no_passado(repositorio,agendar):       

    with pytest.raises(ValueError):                     
        agendar.executar("a1", "c1", "b1", TipoDeServico.BARBA, datetime(2026, 8, 20, 9, 0))  

def test_agendar_usa_preco_do_cadastro(repositorio,agendar):

    agendamento = agendar.executar("01", "c1", "b1", TipoDeServico.BARBA, datetime(2026, 10, 20, 9, 0))
    assert agendamento.servico.preco == Decimal("20.00")


def test_agendar_servico_nao_cadastrado_lanca_erro(agendar):

    with pytest.raises(ValueError, match="não cadastrado"):
        agendar.executar("01", "c1", "b1", TipoDeServico.CABELO, datetime(2026, 10, 20, 9, 0))