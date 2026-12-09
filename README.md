# Projeto Clínica — Arquitetura em Camadas

**Atividade:** Aula 9 — Arquitetura em Camadas e MVC

## 1. Objetivo

Desenvolver uma funcionalidade de cadastro e consulta de pacientes utilizando a arquitetura em camadas, organizando o código e separando as responsabilidades do sistema.

## 2. Arquitetura do sistema

A aplicação utiliza a seguinte estrutura:

```text
Cliente
  |
  v
Controller
  |
  v
Service
  |
  v
Repository
  |
  v
Model
```

### Responsabilidades

- **Controller:** recebe as requisições e encaminha as operações.
- **Service:** executa as regras de negócio, como a verificação de CPF duplicado.
- **Repository:** realiza o armazenamento e a consulta dos pacientes.
- **Model:** representa a entidade Paciente.
- **DTO:** define os dados utilizados na comunicação da API.

## 3. Estrutura do projeto

```text
atividade/
├── controller/
├── dto/
├── model/
├── repository/
├── service/
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

## 4. Funcionalidades implementadas

- Cadastro de pacientes.
- Consulta de pacientes cadastrados.
- Busca de paciente pelo ID.
- Validação de CPF duplicado.
- Tratamento de respostas HTTP.

## 5. Tecnologias utilizadas

- Python
- FastAPI
- Pydantic
- Pytest

Os dados são armazenados em memória, sem utilização de banco de dados externo.

## 6. Decisão arquitetural

A arquitetura em camadas foi adotada para separar as responsabilidades do sistema, reduzir o acoplamento e facilitar a manutenção do código.

O Controller gerencia as requisições, o Service concentra as regras de negócio e o Repository é responsável pelo acesso aos dados. Essa divisão torna o projeto mais organizado e facilita a realização de testes.
