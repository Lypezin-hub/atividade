from dto.paciente_dto import PacienteEntrada
from model.paciente import Paciente
from repository.paciente_repository import PacienteRepository

class CPFJaCadastrado(Exception):
    pass

class PacienteNaoEncontrado(Exception):
    pass

class PacienteService:
    def __init__(self, repository=None):
        self.repository = repository or PacienteRepository()

    def cadastrar(self, dados: PacienteEntrada) -> Paciente:
        cpf = "".join(caractere for caractere in dados.cpf if caractere.isdigit())
        if self.repository.existe_por_cpf(cpf):
            raise CPFJaCadastrado("Já existe um paciente cadastrado com este CPF.")
        paciente = Paciente(
            id=None,
            nome=dados.nome.strip(),
            cpf=cpf,
            idade=dados.idade,
        )
        return self.repository.salvar(paciente)

    def listar(self):
        return self.repository.listar()

    def buscar(self, paciente_id: int):
        paciente = self.repository.buscar_por_id(paciente_id)
        if paciente is None:
            raise PacienteNaoEncontrado("Paciente não encontrado.")
        return paciente
