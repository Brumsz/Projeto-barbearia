from dataclasses import dataclass

@dataclass
class Cliente:
    id:str
    nome:str
    email:str
    telefone:str | None = None

    def __post_init__(self):
        if not self.nome:
            raise ValueError('Preencha o campo nome')
        elif not self.email:
            raise ValueError('Preencha o campo email')


    
