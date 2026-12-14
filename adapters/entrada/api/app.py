from fastapi import FastAPI
from adapters.entrada.api.agendamento.rotas_agendamento import criar_router
from adapters.entrada.api.erros_http import registrar_handlers

def criar_app(casos: dict) -> FastAPI:
    app = FastAPI()
    app.include_router(criar_router(casos))
    registrar_handlers(app)
    return app