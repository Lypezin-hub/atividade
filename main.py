from fastapi import FastAPI
from controller.paciente_controller import router as paciente_router

app = FastAPI(
    title="Projeto Clínica - Arquitetura em Camadas",
    description="API simples para cadastro e consulta de pacientes.",
    version="1.0.0",
)

app.include_router(paciente_router)

@app.get("/")
def health_check():
    return {"mensagem": "API da Clínica funcionando"}
