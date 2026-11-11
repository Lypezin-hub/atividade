from repository.paciente_repository import PacienteRepository
from dto.paciente_dto import PacienteDTO
from model.paciente import Paciente
from fastapi import HTTPException

class PacienteService:
    def __init__(self, repository: PacienteRepository):
        self.repository = repository

    def cadastrar(self, dto: PacienteDTO) -> PacienteDTO:
        if self.repository.exists_by_cpf(dto.cpf):
            raise HTTPException(status_code=400, detail="CPF já registado no sistema.")
        paciente = Paciente(nome=dto.nome, cpf=dto.cpf)
        self.repository.save(paciente)
        return dto
