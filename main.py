from fastapi import FastAPI
from controller.paciente_controller import router

app = FastAPI()
app.include_router(router)
