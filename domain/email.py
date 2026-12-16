from dataclasses import dataclass

@dataclass
class Email:
    email:str

    def __post_init__(self):
        

        self.email = self.normalizador_email()

        if not self.email:
            raise ValueError('Preencha o campo email')

        email_valido = self.validador_de_email()

        if not email_valido:
            raise ValueError('Email invalido')
    
    def validador_de_email(self):

        quantidade_de_arrobas = self.email.count("@")
        if quantidade_de_arrobas != 1:
            return False

        #separar o email em antes do @, o @ e depois do @
        email_primeira_parte, arroba, email_segunda_parte = self.email.partition("@")
        if email_primeira_parte == '' or email_segunda_parte == '':
            return False

        # validar o dominio
        dominio_primeira_parte, ponto, dominio_segunda_parte = email_segunda_parte.partition(".")
        if '.' not in ponto:
            return False
        elif dominio_primeira_parte == '' or dominio_segunda_parte == '':
            return False

        return True


    def normalizador_email(self):
        email_normalizado = self.email.lower().strip()

        return email_normalizado