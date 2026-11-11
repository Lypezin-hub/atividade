from fastapi import APIRouter
from dto.paciente_dto import PacienteDTO
from service.paciente_service import PacienteService
from repository.paciente_repository import PacienteRepository

repositorio = PacienteRepository()
servico = PacienteService(repositorio)
router = APIRouter(prefix="/pacientes")

@router.post("/", response_model=PacienteDTO)
def cadastrar(dto: PacienteDTO):
    return servico.cadastrar(dto)
