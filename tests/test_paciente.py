from dto.paciente_dto import PacienteEntrada
from repository.paciente_repository import PacienteRepository
from service.paciente_service import PacienteService, CPFJaCadastrado

def test_cadastrar_paciente():
    service = PacienteService(PacienteRepository())
    paciente = service.cadastrar(
        PacienteEntrada(nome="Ana Silva", cpf="123.456.789-00", idade=25)
    )
    assert paciente.id == 1
    assert paciente.nome == "Ana Silva"
    assert paciente.cpf == "12345678900"

def test_impedir_cpf_duplicado():
    service = PacienteService(PacienteRepository())
    dados = PacienteEntrada(nome="Ana Silva", cpf="12345678900", idade=25)
    service.cadastrar(dados)
    try:
        service.cadastrar(dados)
        assert False, "Deveria impedir CPF duplicado"
    except CPFJaCadastrado:
        assert True
