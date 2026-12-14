from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from application.errors.erros import NaoEncontrado, HorarioIndisponivel
from domain.erros import ConflitoDeEstado,ValorDiferenteDoServico


def tratar_nao_encontrado(request: Request, exc: NaoEncontrado):
    return JSONResponse(status_code=404, content={"detail": str(exc)})

def tratar_conflito_de_estado(request: Request, exc: ConflitoDeEstado):
    return JSONResponse(status_code=409, content={"detail":str(exc)})

def tratar_horario_indisponivel(request:Request, exc:HorarioIndisponivel):
    return JSONResponse(status_code=409, content={"detail":str(exc)})

def tratar_valor_diferente(request:Request, exc:ValorDiferenteDoServico):
    return JSONResponse(status_code=400, content={"detail":str(exc)})



def registrar_handlers(app: FastAPI):
    app.add_exception_handler(NaoEncontrado,tratar_nao_encontrado)
    app.add_exception_handler(ConflitoDeEstado,tratar_conflito_de_estado)
    app.add_exception_handler(HorarioIndisponivel,tratar_horario_indisponivel)
    app.add_exception_handler(ValorDiferenteDoServico,tratar_valor_diferente)




