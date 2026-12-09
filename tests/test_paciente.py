import pytest
from pydantic import ValidationError

from dto.paciente_dto import PacienteEntrada
from repository.paciente_repository import PacienteRepository
from service.paciente_service import (
    CPFJaCadastrado,
    PacienteNaoEncontrado,
    PacienteService,
)


def test_cadastrar_paciente_com_sucesso():
    # Arrange
    service = PacienteService(PacienteRepository())
    dados = PacienteEntrada(nome="  Ana Silva  ", cpf="123.456.789-00", idade=25)

    # Act
    paciente = service.cadastrar(dados)

    # Assert
    assert paciente.id == 1
    assert paciente.nome == "Ana Silva"
    assert paciente.cpf == "12345678900"
    assert paciente.idade == 25


def test_impedir_cadastro_com_cpf_duplicado():
    # Arrange
    service = PacienteService(PacienteRepository())
    dados = PacienteEntrada(nome="Ana Silva", cpf="12345678900", idade=25)
    service.cadastrar(dados)

    # Act & Assert
    with pytest.raises(CPFJaCadastrado):
        service.cadastrar(
            PacienteEntrada(nome="Ana Maria", cpf="123.456.789-00", idade=30)
        )


@pytest.mark.parametrize("idade_limite", [0, 130])
def test_cadastrar_paciente_com_idades_de_fronteira(idade_limite):
    # Arrange
    service = PacienteService(PacienteRepository())
    cpf = f"1112223330{idade_limite % 10}"
    dados = PacienteEntrada(nome="Paciente Limite", cpf=cpf, idade=idade_limite)

    # Act
    paciente = service.cadastrar(dados)

    # Assert
    assert paciente.idade == idade_limite


@pytest.mark.parametrize(
    "payload",
    [
        {"nome": "A", "cpf": "12345678900", "idade": 25},
        {"nome": "Ana Silva", "cpf": "1234567890", "idade": 25},
        {"nome": "Ana Silva", "cpf": "12345678900", "idade": -1},
        {"nome": "Ana Silva", "cpf": "12345678900", "idade": 131},
    ],
)
def test_rejeitar_entradas_invalidas_no_dto(payload):
    # Arrange, Act & Assert
    with pytest.raises(ValidationError):
        PacienteEntrada(**payload)


def test_listar_e_buscar_paciente_por_id():
    # Arrange
    service = PacienteService(PacienteRepository())
    cadastrado = service.cadastrar(
        PacienteEntrada(nome="Carlos Souza", cpf="98765432100", idade=40)
    )

    # Act
    lista = service.listar()
    encontrado = service.buscar(cadastrado.id)

    # Assert
    assert len(lista) == 1
    assert encontrado.id == cadastrado.id
    assert encontrado.nome == "Carlos Souza"


def test_buscar_paciente_inexistente_deve_lancar_excecao():
    # Arrange
    service = PacienteService(PacienteRepository())

    # Act & Assert
    with pytest.raises(PacienteNaoEncontrado):
        service.buscar(999)
