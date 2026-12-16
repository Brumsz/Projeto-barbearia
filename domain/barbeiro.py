from dataclasses import dataclass
from domain.email import Email


@dataclass
class Barbeiro:
    id:str
    nome:str
    email: Email
    telefone:str | None = None

    def __post_init__(self):
        self.nome = self.nome.strip()
        if not self.nome:
            raise ValueError('Preencha o campo nome')

        


    
        
        

        
        

        