#Classe Mãe
class ConflitoDeEstado(ValueError):
    pass

class AgendamentoJaPago(ConflitoDeEstado):
    pass

class PagamentoJaRegistrado(ConflitoDeEstado):
    pass

class PagamentoJaConfirmado(ConflitoDeEstado):
    pass

class SemRegistro(ConflitoDeEstado):
    pass

class AgendamentoCancelado(ConflitoDeEstado):
    pass

#===================================================

class ValorDiferenteDoServico(ValueError):
    pass


        


