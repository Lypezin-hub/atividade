from pydantic import BaseModel

class PacienteDTO(BaseModel):
    nome: str
    cpf: str
