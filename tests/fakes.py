from datetime import datetime
from fastapi.testclient import TestClient

class RelogioFixo:
    def __init__(self, momento: datetime):
        self._momento = momento

    def agora(self) -> datetime:
        return self._momento

#auxiliares teste de api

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