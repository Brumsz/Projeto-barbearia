from fastapi.testclient import TestClient
from decimal import Decimal
from datetime import datetime

from adapters.entrada.api.app import criar_app
from adapters.saida.memoria.repositorio_memoria import RepositorioAgendamentoEmMemoria
from adapters.saida.memoria.repositorio_servicos_memoria import RepositorioServicosEmMemoria
from application.use_cases.agendar_horario import AgendarHorario
from application.use_cases.cancelar_agendamento import CancelarAgendamento
from application.use_cases.confirmar_pagamento import ConfirmarPagamento
from application.use_cases.registrar_pagamento import RegistrarPagamento
from domain.servico import TipoDeServico,Servico
from domain.pagamento import Pagamento, MetodoPagamento


#auxiliares

class RelogioFixo:
    def __init__(self, momento: datetime):
        self._momento = momento

    def agora(self) -> datetime:
        return self._momento

def casos_de_uso():

    repositorio = RepositorioAgendamentoEmMemoria()
    servicos = RepositorioServicosEmMemoria([Servico(TipoDeServico.BARBA, Decimal("20.00"))])

    return {'agendar' : AgendarHorario(repositorio,RelogioFixo(datetime(2026, 11, 18, 8, 0)),servicos), 'cancelar': CancelarAgendamento(repositorio), 'registrar': RegistrarPagamento(repositorio), 'confirmar':ConfirmarPagamento(repositorio)}

def agendarbarba(cliente_teste:TestClient,id:str,barbeiro_id:str):
    resposta = cliente_teste.post('/agendamentos',json={
        'id' : f'{id}',
        'cliente_id' : 'c1',
        'barbeiro_id' : f'{barbeiro_id}',
        'tipo' : 'barba',
        'inicio' : '2026-11-20T09:00:00'
    })

    return resposta

def registrar_pagamento_barba(cliente_teste:TestClient, id:str):
    registrar = cliente_teste.post(f'/agendamentos/{id}/pagamento',json={
        'valor': '20.00',
        'data':'2026-11-20T09:00:00',
        'metodo':'pix'
    })

    return registrar

def confirmar_pagamento(cliente_teste:TestClient, id:str):
    confirmar = cliente_teste.patch(f'/agendamentos/{id}/pagamento',json={
        'status' : 'pago' 
    })

    return confirmar

def cancelar_agendamento(cliente_teste:TestClient, id:str):
    cancelar = cliente_teste.patch(f'/agendamentos/{id}',json={
        'status':'cancelado'
    })

    return cancelar


#=====================================================================================

#Rota post agendamentos ==============================================================
def test_post_agendamento_devolve_201_e_o_corpo():
    
    cliente_teste = TestClient(criar_app(casos_de_uso()))
    resposta = agendarbarba(cliente_teste,'1a','b1')

    corpo = resposta.json()
    print(corpo)

    assert resposta.status_code == 201
    assert corpo['id'] == '1a'
    assert corpo['tipo'] == 'barba'
    assert corpo['status'] == 'ativo'
    assert corpo['preco'] == '20.00'


def test_post_agendamento_mesmo_horario():
    cliente_teste = TestClient(criar_app(casos_de_uso()))
    agendamento1 = agendarbarba(cliente_teste,'1a','b1')

    assert agendamento1.status_code == 201

    agendamento2 = agendarbarba(cliente_teste,'2a','b1')

    assert agendamento2.status_code == 409
    assert 'Horário Indisponivel!' in agendamento2.json()['detail']



def test_post_agendamento_servico_nao_cadastrado():
    cliente_teste = TestClient(criar_app(casos_de_uso()))
    resposta = cliente_teste.post('/agendamentos',json={
        'id' : '1a',
        'cliente_id' : 'c1',
        'barbeiro_id' : 'b1',
        'tipo' : 'cabelo',
        'inicio' : '2026-11-20T09:00:00'
    })

    assert resposta.status_code == 404
    assert 'Serviço não cadastrado' in resposta.json()['detail']
    
#=====================================================================================

#Rota Path cancelar agendamento=======================================================
def test_path_cancelar_agendamento():
    cliente_teste = TestClient(criar_app(casos_de_uso()))
    resposta = agendarbarba(cliente_teste,'1a','b1')

    assert resposta.status_code == 201

    resposta_cancelar = cancelar_agendamento(cliente_teste,'1a')

    assert resposta_cancelar.status_code == 200
    assert resposta_cancelar.json()['status'] =='cancelado'



def test_cancelar_agendamento_nao_cadastrado():
    cliente_teste = TestClient(criar_app(casos_de_uso()))

    resposta_cancelar = cancelar_agendamento(cliente_teste,'1a')

    assert resposta_cancelar.status_code == 404
    assert 'Agendamento não encontrado' in resposta_cancelar.json()['detail']



def test_patch_cancelar_com_status_invalido_devolve_422():
    cliente_teste = TestClient(criar_app(casos_de_uso()))
    resposta = agendarbarba(cliente_teste,'1a','b1')

    resposta_cancelar = cliente_teste.patch('/agendamentos/1a',json={
            'status':'ativo'
        })

    assert resposta_cancelar.status_code == 422



def test_path_cancelar_agendamento_pago_devolve_409():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    resposta = agendarbarba(cliente_teste,'1a','b1') 

    assert resposta.status_code == 201

    registrar = registrar_pagamento_barba(cliente_teste, '1a')
    assert registrar.status_code == 201

    confirmar = confirmar_pagamento(cliente_teste, '1a')
    assert confirmar.status_code == 200

    resposta_cancelar = cancelar_agendamento(cliente_teste, '1a')

    assert resposta_cancelar.status_code == 409
    assert 'Não é possível cancelar um agendamento já pago' in resposta_cancelar.json()['detail']

#=====================================================================================

#Rota post registrar pagamento========================================================
def test_post_pagamento_registrado_devolve_201():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    resposta = agendarbarba(cliente_teste,'1a','b1') 

    assert resposta.status_code == 201

    registrar = registrar_pagamento_barba(cliente_teste, '1a')

    assert registrar.status_code == 201
    assert registrar.json()['pagamento']['status'] == 'pendente'



def test_post_registro_id_inexistente_devolve_404():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    resposta = agendarbarba(cliente_teste,'1a','b1') 

    assert resposta.status_code == 201

    registrar = registrar_pagamento_barba(cliente_teste, '2a')

    assert registrar.status_code == 404
    assert 'Agendamento não encontrado' in registrar.json()['detail']



def test_post_registro_pagamento_existente_devolve_409():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    resposta = agendarbarba(cliente_teste,'1a','b1') 

    assert resposta.status_code == 201

    primeiro_pagamento = registrar_pagamento_barba(cliente_teste, '1a')
    assert primeiro_pagamento.status_code == 201

    segundo_pagamento = registrar_pagamento_barba(cliente_teste, '1a')

    assert segundo_pagamento.status_code == 409
    assert 'Não é possivel registrar um pagamento ja registrado!' in segundo_pagamento.json()['detail']



def test_post_registrar_pagemento_cancelado_devolve_409():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    resposta = agendarbarba(cliente_teste,'1a','b1') 

    assert resposta.status_code == 201

    resposta_cancelar = cancelar_agendamento(cliente_teste, '1a')

    assert resposta_cancelar.status_code == 200

    resposta_pagamento = registrar_pagamento_barba(cliente_teste, '1a')
    
    assert resposta_pagamento.status_code == 409
    assert 'Agendamento cancelado não pode ser pago!' in resposta_pagamento.json()['detail']



def test_post_registrar_pagamento_com_preco_diferente_devolve_400():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    resposta = agendarbarba(cliente_teste,'1a','b1') 

    assert resposta.status_code == 201

    resposta_pagamento = cliente_teste.post('/agendamentos/1a/pagamento',json={
            'valor': '30.00',
            'data':'2026-11-20T09:00:00',
            'metodo':'pix'
        })
    
    assert resposta_pagamento.status_code == 400
    assert 'Valor do pagamento tem que ser o mesmo valor do serviço!' in resposta_pagamento.json()['detail']



def test_post_registrar_pagamento_servico_inexistente_devolve_422():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    resposta = cliente_teste.post('/agendamentos',json={
            'id' : '1a',
            'cliente_id' : 'c1',
            'barbeiro_id' : 'b1',
            'tipo' : 'sombrancelha',
            'inicio' : '2026-11-20T09:00:00'
        }) 

    assert resposta.status_code == 422

    resposta_pagamento = cliente_teste.post('/agendamentos/1a/pagamento',json={
            'valor': '30.00',
            'data':'2026-11-20T09:00:00',
            'metodo':'pix'
        })

    assert resposta_pagamento.status_code == 404
    
#=====================================================================================

#Rota path confirmar pagamento========================================================

def test_path_confirmar_pagamento_devolve_200():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    agendar = agendarbarba(cliente_teste,'1a','b1') 

    assert agendar.status_code == 201

    registrar = registrar_pagamento_barba(cliente_teste, '1a')

    assert registrar.status_code == 201

    confirmar = confirmar_pagamento(cliente_teste, '1a')

    resposta = confirmar.json()

    assert confirmar.status_code == 200
    assert resposta['pagamento']['status'] == 'pago'



def test_path_confirmar_pagamento_inexistente_devolve_404():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))

    confirmar = confirmar_pagamento(cliente_teste, '1a')
    assert confirmar.status_code == 404
    assert 'Agendamento não encontrado' in confirmar.json()['detail']



def test_path_confirmar_pagamento_sem_registro_devolve_409():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    agendar = agendarbarba(cliente_teste,'1a','b1') 

    assert agendar.status_code == 201

    confirmar = confirmar_pagamento(cliente_teste, '1a')

    assert confirmar.status_code == 409
    assert 'Não é possivel confirmar pagamento sem registro!' in confirmar.json()['detail']



def test_path_confirmar_pagamento_pago_devolve_409():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    agendar = agendarbarba(cliente_teste,'1a','b1') 

    assert agendar.status_code == 201

    registrar = registrar_pagamento_barba(cliente_teste, '1a')
    assert registrar.status_code == 201

    confirmar = confirmar_pagamento(cliente_teste, '1a')
    assert confirmar.status_code == 200

    confirmar_novamente = confirmar_pagamento(cliente_teste, '1a')
    assert confirmar_novamente.status_code == 409
    assert 'Pagamento já foi confirmado!' in confirmar_novamente.json()['detail']



def test_path_confirmar_agendamento_cancelado_devolve_409():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    agendar = agendarbarba(cliente_teste,'1a','b1') 

    assert agendar.status_code == 201

    registrar = registrar_pagamento_barba(cliente_teste, '1a')
    assert registrar.status_code == 201

    cancelar = cancelar_agendamento(cliente_teste, '1a')
    assert cancelar.status_code == 200

    confirmar = confirmar_pagamento(cliente_teste, '1a')
    assert confirmar.status_code == 409
    assert 'Agendamento cancelado não pode ser pago!' in confirmar.json()['detail']



def test_path_confirmar_pagamento_body_invalido_devolve_422():
    casos = casos_de_uso()
    cliente_teste = TestClient(criar_app(casos))
    agendar = agendarbarba(cliente_teste,'1a','b1') 

    assert agendar.status_code == 201

    registrar = registrar_pagamento_barba(cliente_teste, '1a')

    assert registrar.status_code == 201

    confirmar =cliente_teste.patch(f'/agendamentos/{id}/pagamento',json={
        'status' : 'pendente' 
    })
    assert confirmar.status_code == 422





