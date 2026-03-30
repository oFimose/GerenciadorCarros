## CÓDIGO MODELS.PY

class Carro:
    def __init__(self, marca, modelo, ano, cor, logradouro, bairro, cidade, estado):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        self.logradouro = logradouro
        self.bairro = bairro
        self.cidade = cidade
        self.estado = estado

    def to_dict(self):
        return {
            "marca": self.marca,
            "modelo": self.modelo,
            "ano": self.ano,
            "cor": self.cor,
            "logradouro": self.logradouro,
            "bairro" : self.bairro,
            "cidade": self.cidade,
            "estado": self.estado
        }
