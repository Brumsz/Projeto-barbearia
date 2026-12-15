import pytest

from domain.servico import TipoDeServico 
from datetime import datetime
from application.use_cases.consultar_agendamento import ConsultarAgendamento
from application.errors.erros import NaoEncontrado



#consultar agendamento========================================================

def test_consultar_agendamento_devolve_nomes(repositorio, agendar,consultar_agendamento):
    agendar.executar('a1','c1','b1',TipoDeServico.BARBA,datetime(2026, 10, 20, 9, 0))

    resultado = consultar_agendamento.executar('a1')


    assert resultado.agendamento.id == 'a1'
    assert resultado.cliente.nome == 'João'
    assert resultado.barbeiro.nome == 'Kaique'


def test_consultar_agendamento_inexistente(repositorio, consultar_agendamento):

    with pytest.raises(NaoEncontrado):
        consultar_agendamento.executar('a1')


