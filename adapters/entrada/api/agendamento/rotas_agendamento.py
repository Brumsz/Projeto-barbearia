from fastapi import APIRouter, HTTPException

from adapters.entrada.api.schemas import AgendamentoEntrada, AgendamentoSaida, AtualizarStatusAgendamento, PagamentoEntrada, PagamentoSaida, AtualizarStatusPagamento,AgendamentoConsultaSaida
from domain.servico import TipoDeServico
from domain.pagamento import Pagamento,MetodoPagamento
from domain.agendamento import Agendamento
from application.use_cases.consultar_agendamento import FichaAgendamento


#Função auxiliar para transformar Pagamento em PagamentoSaida
def pagamento_para_saida(pagamento:Pagamento):
    pagamento_saida = PagamentoSaida(valor=pagamento.valor, data=pagamento.data, metodo=pagamento.metodo_de_pagamento.value, status= pagamento.status.value )
    return pagamento_saida

#Função axuliar para transformar Agendamento em AgendamentoSaida
def para_saida(agendamento:Agendamento)->AgendamentoSaida:
    tipo = agendamento.servico.servico.value
    horario = agendamento.horario.inicio
    status = agendamento.status.value
    preco = agendamento.servico.preco

    pagamento = None
    if agendamento.pagamento is not None: 
        pagamento = pagamento_para_saida(agendamento.pagamento)
    

    agendamento_saida = AgendamentoSaida(id=agendamento.id, cliente_id=agendamento.cliente_id, barbeiro_id=agendamento.barbeiro_id, tipo=tipo, preco=preco, horario=horario, status=status, pagamento=pagamento)

    return agendamento_saida

#Função axuliar para transformar FichaAgendamento em AgendamentoConsultaSaida
def ficha_para_saida(ficha:FichaAgendamento) -> AgendamentoConsultaSaida:
    agendamento_saida = para_saida(ficha.agendamento)
    dicionario_saida = agendamento_saida.model_dump()
    ficha_agendamento = AgendamentoConsultaSaida(**dicionario_saida,cliente_nome=ficha.cliente.nome, barbeiro_nome=ficha.barbeiro.nome)

    return ficha_agendamento

def criar_router(casos: dict) -> APIRouter:
    router = APIRouter(prefix="/agendamentos")

    @router.post("", status_code=201, response_model=AgendamentoSaida)
    def criar_agendamento(dados: AgendamentoEntrada):
        tipo = TipoDeServico(dados.tipo)
        agendamento = casos['agendar'].executar(dados.id, dados.cliente_id, dados.barbeiro_id, tipo, dados.inicio)
    

        return para_saida(agendamento)
        
    @router.patch("/{id}",status_code=200,response_model=AgendamentoSaida)
    def cancelar_agendamento(id:str, dados:AtualizarStatusAgendamento ):
        
        agendamento = casos['cancelar'].executar(id)
        return para_saida(agendamento)

    @router.post("/{id}/pagamento",status_code=201,response_model=AgendamentoSaida)
    def registrar_pagamento(id:str, dados: PagamentoEntrada):
        pagamento = Pagamento(dados.valor, dados.data, MetodoPagamento(dados.metodo))
        agendamento_registrado = casos['registrar'].executar(id, pagamento)

        return para_saida(agendamento_registrado)        

    @router.patch("/{id}/pagamento",status_code=200,response_model=AgendamentoSaida)
    def confirmar_pagamento(id:str, dados:AtualizarStatusPagamento):
        agendamento_com_pagamento_confirmado = casos['confirmar'].executar(id)

        return para_saida(agendamento_com_pagamento_confirmado)

    @router.get("/{id}",status_code=200,response_model=AgendamentoConsultaSaida)
    def ficha_agendamento(id:str):
        ficha_de_agendamento = casos['consultar'].executar(id)

        return ficha_para_saida(ficha_de_agendamento)
    
    

    return router

