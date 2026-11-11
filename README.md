# Projeto Clínica - Arquitetura em Camadas

Implementação de registo de pacientes seguindo a arquitetura de camadas (Controller, Service, Repository, Model).

## Fluxo (Decisão Arquitetural)
O Controller atua apenas como tradutor da requisição HTTP.
O Service orquestra o caso de uso, aplicando a regra de negócio que impede CPFs duplicados.
O Repository isola a comunicação com a base de dados.

```mermaid
sequenceDiagram
    participant Cliente as Cliente / UI
    participant C as Controller
    participant S as Service
    participant R as Repository
    participant B as Banco de Dados
    
    Cliente->>C: POST /pacientes (JSON DTO)
    Note over C: Valida formato
    C->>S: cadastrar(dto)
    Note over S: Verifica CPF duplicado
    S->>R: exists_by_cpf(cpf)
    R-->>S: false
    S->>R: save(paciente)
    R->>B: INSERT INTO...
    B-->>R: Registo Guardado
    R-->>S: Entidade Guardada
    S-->>C: DTO de Resposta
    C-->>Cliente: 200 OK (JSON)
```
