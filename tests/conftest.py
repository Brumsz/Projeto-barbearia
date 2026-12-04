import pytest
from decimal import Decimal
from datetime import datetime
from fastapi.testclient import TestClient

from domain.servico import Servico, TipoDeServico
from adapters.saida.memoria.repositorio_memoria import RepositorioAgendamentoEmMemoria
from adapters.saida.memoria.repositorio_servicos_memoria import RepositorioServicosEmMemoria
from tests.fakes import RelogioFixo
from application.use_cases.agendar_horario import AgendarHorario 
from application.use_cases.registrar_pagamento import RegistrarPagamento
from application.use_cases.confirmar_pagamento import ConfirmarPagamento
from application.use_cases.cancelar_agendamento import CancelarAgendamento
from adapters.entrada.api.app import criar_app

#Teste MEMORIA=======================================================================================
@pytest.fixture
def repositorio():
    return RepositorioAgendamentoEmMemoria()

@pytest.fixture
def servicos():
    return RepositorioServicosEmMemoria([Servico(TipoDeServico.BARBA,Decimal("20.00"))])

@pytest.fixture
def relogio():
    return RelogioFixo(datetime(2026,9,10,10,0))

@pytest.fixture
def agendar(repositorio,servicos,relogio):
    return AgendarHorario(repositorio,relogio,servicos)

@pytest.fixture
def registrar(repositorio):
    return RegistrarPagamento(repositorio)

@pytest.fixture
def confirmar(repositorio):
    return ConfirmarPagamento(repositorio)

@pytest.fixture
def cancelar(repositorio):
    return CancelarAgendamento(repositorio)


#Teste API===================================================================================

@pytest.fixture
def casos(repositorio,agendar,cancelar,registrar,confirmar):
    return {'agendar' : agendar, 'cancelar': cancelar, 'registrar': registrar, 'confirmar':confirmar}

@pytest.fixture
def cliente_teste(casos):
    return TestClient(criar_app(casos))

