import pytest
from decimal import Decimal
from datetime import datetime
from fastapi.testclient import TestClient

from domain.barbeiro import Barbeiro
from domain.cliente import Cliente
from domain.servico import Servico, TipoDeServico
from adapters.saida.memoria.repositorio_memoria import RepositorioAgendamentoEmMemoria
from adapters.saida.memoria.repositorio_servicos_memoria import RepositorioServicosEmMemoria
from adapters.saida.memoria.repositorio_cadastros_memoria import RepositorioCadastrosEmMemoria
from tests.fakes import RelogioFixo
from application.use_cases.agendar_horario import AgendarHorario 
from application.use_cases.registrar_pagamento import RegistrarPagamento
from application.use_cases.confirmar_pagamento import ConfirmarPagamento
from application.use_cases.cancelar_agendamento import CancelarAgendamento
from adapters.entrada.api.app import criar_app
from application.use_cases.consultar_agendamento import ConsultarAgendamento

#Teste MEMORIA=======================================================================================
@pytest.fixture
def repositorio():
    return RepositorioAgendamentoEmMemoria()

@pytest.fixture
def servicos():
    return RepositorioServicosEmMemoria([Servico(TipoDeServico.BARBA,Decimal("20.00"))])

@pytest.fixture
def cadastros():
    return RepositorioCadastrosEmMemoria([Barbeiro('b1','Kaique'),Cliente('c1','João')])

@pytest.fixture
def relogio():
    return RelogioFixo(datetime(2026,9,10,10,0))

@pytest.fixture
def agendar(repositorio,servicos,relogio,cadastros):
    return AgendarHorario(repositorio,relogio,servicos,cadastros)

@pytest.fixture
def registrar(repositorio):
    return RegistrarPagamento(repositorio)

@pytest.fixture
def confirmar(repositorio):
    return ConfirmarPagamento(repositorio)

@pytest.fixture
def cancelar(repositorio):
    return CancelarAgendamento(repositorio)

@pytest.fixture
def consultar_agendamento(repositorio,cadastros):
    return ConsultarAgendamento(repositorio,cadastros)


#Teste API===================================================================================

@pytest.fixture
def casos(repositorio,agendar,cancelar,registrar,confirmar,consultar_agendamento):
    return {'agendar' : agendar, 'cancelar': cancelar, 'registrar': registrar, 'confirmar':confirmar, 'consultar':consultar_agendamento}

@pytest.fixture
def cliente_teste(casos):
    return TestClient(criar_app(casos))

