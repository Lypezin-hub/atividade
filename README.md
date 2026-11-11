# Projeto Clínica — Arquitetura em Camadas

**Atividade:** Aula 9 — Arquitetura em Camadas e MVC  
**Funcionalidade escolhida (User Story):** como atendente, quero cadastrar e consultar pacientes para manter os dados básicos organizados.

## Objetivo

Organizar a funcionalidade de pacientes separando responsabilidades entre Controller, Service, Repository, Model e DTO. O exemplo utiliza FastAPI e armazenamento em memória, sem banco de dados externo, para manter a atividade simples e fácil de executar.

## Arquitetura

```text
Cliente
  |
  v
Controller (HTTP / validação da entrada)
  |
  v
Service (caso de uso e regras de negócio)
  |
  v
Repository (acesso e armazenamento dos dados)
  |
  v
Model (entidade Paciente)
```

### Responsabilidades

- **Controller:** recebe as requisições HTTP, chama o Service e transforma erros conhecidos em respostas HTTP. Não contém regra de negócio.
- **Service:** executa o caso de uso de cadastro e impede CPF duplicado.
- **Repository:** concentra as operações de armazenamento e consulta. Nesta atividade, os dados ficam em memória.
- **Model:** representa a entidade Paciente.
- **DTO:** define os dados recebidos e devolvidos pela API.

## Estrutura de pastas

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

## Como executar

Recomendado: Python 3.10 ou superior.

```bash
python -m venv .venv
```

No Windows:

```powershell
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie a API:

```bash
uvicorn main:app --reload
```

Abra `http://127.0.0.1:8000/docs` para testar os endpoints.

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Verifica se a API está funcionando |
| POST | `/pacientes/` | Cadastra um paciente |
| GET | `/pacientes/` | Lista os pacientes cadastrados |
| GET | `/pacientes/{paciente_id}` | Busca um paciente pelo ID |

Exemplo de JSON para cadastro:

```json
{
  "nome": "Ana Silva",
  "cpf": "123.456.789-00",
  "idade": 25
}
```

O CPF é armazenado apenas com números. Se já existir um paciente com o mesmo CPF, a API retorna HTTP 409.

## Testes

Execute:

```bash
pytest
```

Os testes verificam o cadastro e a regra de negócio que impede CPFs duplicados.

## Etapas sugeridas de commits

Para que o histórico do Git represente as etapas da atividade, faça commits separados ao enviar os arquivos:

1. `docs: documenta a arquitetura em camadas`
2. `refactor: separa controller, service e repository`
3. `test: adiciona testes para cadastro de pacientes`

> Observação: o histórico de commits e a Pull Request precisam ser criados no GitHub pelo responsável pelo repositório. Colocar os arquivos no ZIP não cria esses registros automaticamente.

## Decisão arquitetural

A separação foi adotada para reduzir o acoplamento e manter cada parte com uma responsabilidade clara. Assim, o Controller fica responsável pelo HTTP, o Service concentra a regra de negócio e o Repository isola o armazenamento. Essa organização facilita manutenção e testes, conforme o conteúdo da Aula 9.
