from composicao import montar_caso_de_uso
from adapters.entrada.api.app import criar_app



casos_de_uso = montar_caso_de_uso()
app = criar_app(casos_de_uso)








