# Sistema Acadêmico Distribuído

Projeto Final da disciplina **Sistemas Distribuídos** — Bacharelado em Sistemas de
Informação (UFOPA). Aplicação baseada em **microsserviços** que demonstra
comunicação entre serviços independentes, cada um com sua própria API REST e
seu próprio banco de dados.

O sistema é composto por **três microsserviços independentes**:

| Serviço          | Porta | Responsabilidade                                    | Banco           |
|------------------|-------|-----------------------------------------------------|-----------------|
| **Alunos**       | 8001  | CRUD de alunos                                      | `alunos.db`     |
| **Disciplinas**  | 8002  | CRUD de disciplinas                                | `disciplinas.db`|
| **Matrículas**   | 8003  | Matricula alunos em disciplinas (consome os outros)| `matriculas.db` |

---

## 1. Arquitetura

```
                          ┌───────────────────────────┐
                          │        CLIENTE (HTTP)      │
                          │       navegador / curl      │
                          └─────────────┬─────────────┘
                                        │
        ┌───────────────────────────────┼───────────────────────────────┐
        │                               │                               │
        ▼                               ▼                               ▼
┌────────────────┐            ┌────────────────────┐          ┌────────────────────┐
│ Serviço Alunos │            │ Serviço Disciplinas│          │ Serviço Matrículas │
│   :8001        │            │      :8002         │          │      :8003         │
│  FastAPI       │            │   FastAPI          │          │   FastAPI          │
│  SQLite        │            │   SQLite           │          │   SQLite           │
│  (alunos.db)   │            │ (disciplinas.db)   │          │ (matriculas.db)    │
└────────────────┘            └────────────────────┘          └─────────┬──────────┘
        ▲                               ▲                               │
        │     GET /alunos/{id}          │   GET /disciplinas/{id}       │
        └───────────────────────────────┴───────────────────────────────┘
                 Comunicação entre serviços via HTTP (httpx)
```

### Princípios de Sistemas Distribuídos aplicados

- **Serviços independentes:** cada microsserviço executa em seu próprio processo
  e porta, podendo ser iniciado, parado e escalado isoladamente.
- **Banco de dados por serviço (Database per Service):** cada serviço é dono dos
  seus dados. O serviço de Matrículas **não** acessa os bancos dos outros — ele
  pergunta via HTTP.
- **Comunicação por mensagens HTTP/REST:** o serviço de Matrículas valida e
  enriquece seus dados consultando os serviços de Alunos e Disciplinas em tempo
  real (acoplamento fraco).
- **Tolerância a falhas básica:** se um serviço dependente estiver fora do ar, o
  serviço de Matrículas responde `503 Service Unavailable` em vez de quebrar.

---

## 2. Tecnologias

- **Python 3.12**
- **FastAPI** — framework web / API REST
- **Uvicorn** — servidor ASGI
- **SQLite** — banco de dados (um por serviço)
- **HTTPX** — cliente HTTP para a comunicação entre serviços

---

## 3. Estrutura de pastas

```
Sistema_Academico_Distribuido/
├── servico_alunos/
│   ├── main.py            # API REST (endpoints CRUD)
│   ├── models.py          # modelos Pydantic + validação
│   └── database.py        # acesso ao SQLite (alunos.db)
├── servico_disciplinas/
│   ├── main.py
│   ├── models.py
│   └── database.py
├── servico_matriculas/
│   ├── main.py            # consome Alunos e Disciplinas via HTTP
│   ├── models.py
│   └── database.py
├── interface.html          # Interface web (SPA) que consome os 3 serviços
├── servir_interface.py     # Servidor estático (stdlib) — entrega a interface em :8080
├── iniciar.py              # Inicializador único (3 serviços + interface) — multiplataforma
├── INICIAR.bat             # Atalho de duplo-clique (Windows) que chama iniciar.py
├── requirements.txt        # dependências do projeto
├── iniciar_servicos.ps1    # alternativa em PowerShell (sobe os 3 serviços + interface)
└── README.md
```

---

## 4. Como executar

### Jeito mais simples (recomendado)

1. Instale as dependências uma vez:
   ```bash
   pip install -r requirements.txt
   ```
2. Inicie **tudo** (os 3 serviços + a interface) com um único comando:
   ```bash
   python iniciar.py
   ```
   No Windows você também pode dar **duplo-clique em `INICIAR.bat`**.

   A interface abre sozinha em **http://localhost:8080**. Para encerrar, feche a
   janela ou pressione `Ctrl+C`.

### Jeito manual (um terminal por serviço)

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

2. Abra **três terminais**, um para cada serviço:

   ```bash
   # Terminal 1
   cd servico_alunos
   uvicorn main:app --port 8001

   # Terminal 2
   cd servico_disciplinas
   uvicorn main:app --port 8002

   # Terminal 3
   cd servico_matriculas
   uvicorn main:app --port 8003
   ```

   No Windows, você pode subir os três serviços **e a interface web** de uma vez:
   ```powershell
   ./iniciar_servicos.ps1
   ```

3. Os serviços ficam disponíveis em:
   - http://localhost:8001  (Alunos)
   - http://localhost:8002  (Disciplinas)
   - http://localhost:8003  (Matrículas)

---

## 4.1. Interface web (localhost)

Há uma **interface web** que consome os três microsserviços direto do navegador
(via `fetch`/HTTP, exatamente como qualquer cliente do sistema). Ela é entregue
por um servidor estático simples da biblioteca padrão do Python (sem dependências
extras), em **http://localhost:8080**.

O script `iniciar_servicos.ps1` já sobe a interface junto com os serviços. Para
abri-la isoladamente (com os 3 serviços já no ar):

```bash
python servir_interface.py
```

Depois acesse **http://localhost:8080** (abre automaticamente no navegador).

A interface oferece:
- **Visão geral** — painel com totais e o diagrama da arquitetura;
- **CRUD completo** de Alunos e Disciplinas (criar, editar, excluir, listar/buscar);
- **Matrículas** — ao matricular, o serviço de Matrículas valida o aluno e a
  disciplina consultando os outros serviços via HTTP (a comunicação distribuída
  fica visível na própria tela);
- **Status em tempo real** de cada serviço (online/offline) e tema claro/escuro.

> A interface apenas consome as APIs — toda a regra de negócio e a comunicação
> entre serviços continua nos microsserviços, como o trabalho exige.

---

## 5. Endpoints (API REST)

### Serviço de Alunos — `:8001`
| Método | Rota                  | Descrição                 |
|--------|-----------------------|---------------------------|
| GET    | `/alunos`             | Lista todos os alunos     |
| GET    | `/alunos/{id}`        | Detalha um aluno          |
| POST   | `/alunos`             | Cria um aluno             |
| PUT    | `/alunos/{id}`        | Atualiza um aluno         |
| DELETE | `/alunos/{id}`        | Remove um aluno           |

Exemplo de corpo (POST/PUT):
```json
{ "nome": "Maria Silva", "matricula": "2021001", "email": "maria@ufopa.edu.br", "curso": "Sistemas de Informação" }
```

### Serviço de Disciplinas — `:8002`
| Método | Rota                    | Descrição                    |
|--------|-------------------------|------------------------------|
| GET    | `/disciplinas`          | Lista todas as disciplinas   |
| GET    | `/disciplinas/{id}`     | Detalha uma disciplina       |
| POST   | `/disciplinas`          | Cria uma disciplina          |
| PUT    | `/disciplinas/{id}`     | Atualiza uma disciplina      |
| DELETE | `/disciplinas/{id}`     | Remove uma disciplina        |

Exemplo de corpo (POST/PUT):
```json
{ "nome": "Sistemas Distribuídos", "codigo": "SD2024", "carga_horaria": 60, "professor": "Prof. João" }
```

### Serviço de Matrículas — `:8003`
| Método | Rota                              | Descrição                                            |
|--------|-----------------------------------|------------------------------------------------------|
| GET    | `/matriculas`                     | Lista todas as matrículas (referências)              |
| GET    | `/matriculas/{id}`                | Detalha a matrícula com dados completos (via HTTP)   |
| POST   | `/matriculas`                     | Cria matrícula (valida aluno e disciplina via HTTP)  |
| DELETE | `/matriculas/{id}`                | Cancela uma matrícula                                |
| GET    | `/alunos/{aluno_id}/matriculas`   | Lista as disciplinas de um aluno (via HTTP)          |

Exemplo de corpo (POST):
```json
{ "aluno_id": 1, "disciplina_id": 1 }
```

> Ao criar uma matrícula, o serviço **consulta o Serviço de Alunos e o Serviço de
> Disciplinas via HTTP** para garantir que ambos existem antes de gravar. É aqui
> que a comunicação entre serviços fica evidente.

Como testar manualmente (exemplo com `curl`):
```bash
curl -X POST http://localhost:8001/alunos -H "Content-Type: application/json" \
  -d "{\"nome\":\"Maria Silva\",\"matricula\":\"2021001\",\"email\":\"maria@ufopa.edu.br\",\"curso\":\"Sistemas de Informação\"}"

curl -X POST http://localhost:8002/disciplinas -H "Content-Type: application/json" \
  -d "{\"nome\":\"Sistemas Distribuídos\",\"codigo\":\"SD2024\",\"carga_horaria\":60,\"professor\":\"Prof. João\"}"

curl -X POST http://localhost:8003/matriculas -H "Content-Type: application/json" \
  -d "{\"aluno_id\":1,\"disciplina_id\":1}"
```

---

## 6. Validação de dados

A validação é feita pelo **Pydantic** (tipos, campos obrigatórios, tamanho, e-mail
válido, carga horária > 0) e por **regras de negócio** nos serviços:
- matrícula institucional do aluno única;
- código de disciplina único;
- um aluno não pode se matricular duas vezes na mesma disciplina;
- matrícula só é criada se aluno e disciplina existirem (validação distribuída).
