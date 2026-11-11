from dataclasses import dataclass
from typing import Optional

@dataclass
class Paciente:
    id: Optional[int]
    nome: str
    cpf: str
    idade: int
