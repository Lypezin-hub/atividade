from pydantic import BaseModel, Field, field_validator

class PacienteEntrada(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    cpf: str = Field(min_length=11, max_length=14)
    idade: int = Field(ge=0, le=130)

    @field_validator("cpf")
    @classmethod
    def validar_cpf_em_digitos(cls, valor):
        digitos = "".join(caractere for caractere in valor if caractere.isdigit())
        if len(digitos) != 11:
            raise ValueError("O CPF deve conter 11 números.")
        return digitos

class PacienteSaida(BaseModel):
    id: int
    nome: str
    cpf: str
    idade: int
