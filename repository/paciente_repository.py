from model.paciente import Paciente

class PacienteRepository:
    """Repositório em memória para fins didáticos."""

    def __init__(self):
        self._pacientes = []
        self._proximo_id = 1

    def existe_por_cpf(self, cpf: str) -> bool:
        return any(paciente.cpf == cpf for paciente in self._pacientes)

    def salvar(self, paciente: Paciente) -> Paciente:
        salvo = Paciente(
            id=self._proximo_id,
            nome=paciente.nome,
            cpf=paciente.cpf,
            idade=paciente.idade,
        )
        self._pacientes.append(salvo)
        self._proximo_id += 1
        return salvo

    def listar(self):
        return list(self._pacientes)

    def buscar_por_id(self, paciente_id: int):
        return next(
            (paciente for paciente in self._pacientes if paciente.id == paciente_id),
            None,
        )
