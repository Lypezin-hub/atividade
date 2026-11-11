from fastapi import APIRouter, HTTPException, status
from dto.paciente_dto import PacienteEntrada, PacienteSaida
from service.paciente_service import PacienteService, CPFJaCadastrado, PacienteNaoEncontrado

router = APIRouter(prefix="/pacientes", tags=["Pacientes"])
service = PacienteService()

@router.post("/", response_model=PacienteSaida, status_code=status.HTTP_201_CREATED)
def cadastrar_paciente(dados: PacienteEntrada):
    try:
        return service.cadastrar(dados)
    except CPFJaCadastrado as erro:
        raise HTTPException(status_code=409, detail=str(erro))

@router.get("/", response_model=list[PacienteSaida])
def listar_pacientes():
    return service.listar()

@router.get("/{paciente_id}", response_model=PacienteSaida)
def buscar_paciente(paciente_id: int):
    try:
        return service.buscar(paciente_id)
    except PacienteNaoEncontrado as erro:
        raise HTTPException(status_code=404, detail=str(erro))
