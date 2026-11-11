from model.paciente import Paciente

class PacienteRepository:
    def __init__(self):
        self.db = [] 

    def exists_by_cpf(self, cpf: str) -> bool:
        for paciente in self.db:
            if paciente.cpf == cpf:
                return True
        return False

    def save(self, paciente: Paciente) -> Paciente:
        paciente.id = len(self.db) + 1
        self.db.append(paciente)
        return paciente
