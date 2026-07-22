# Agenda Médica

Aplicação web para consulta de agendamentos médicos.

A aplicação permite login de usuário e exibe os agendamentos disponíveis em uma tabela interativa (Tabulator), com busca por paciente, CPF ou médico, e tratamento robusto de falhas de integração com uma API externa simulada.

## Tecnologias

- Python 3.12 + Flask
- SQLite
- Docker e Docker Compose
- HTML/CSS/JavaScript
- Tabulator

## Arquitetura

O projeto é composto por **dois serviços** independentes, orquestrados via Docker Compose:

- **`app`** (porta `5000`) — a aplicação principal. Cuida do login, autenticação, sessão, e serve a página da agenda. É responsável por consumir a API externa simulada e tratar qualquer falha antes de repassar os dados ao usuário.
- **`api`** (porta `5001`) — uma API simulada, representando um sistema externo de agendamentos (fora do nosso controle). Devolve dados mockados de agendamentos, e pode simular cenários de falha via parâmetro `?cenario=`.

 A API simulada representa um sistema de terceiros, sujeito a falhas (indisponibilidade, dados malformados, timeout), e a app principal atua como uma camada de proteção, garantindo que essas falhas nunca cheguem "cruas" até o usuário final.

O banco de dados (SQLite) é criado automaticamente dentro do container da `app` sempre que ela inicia.

## Como rodar

1. Copie o arquivo de variáveis de ambiente de exemplo:
```bash
   cp .env.example .env
```

2. Gere uma `SECRET_KEY` e adicione ao `.env`:
```bash
   python -c "import secrets; print(secrets.token_hex(32))"
```

3. Suba os containers:
```bash
   docker compose up --build
```

4. Acesse a aplicação em [http://localhost:5000/login](http://localhost:5000/login)

## Usuário de teste

O banco já é criado e populado automaticamente ao iniciar o container (via `db/seed.sql` + `init_db.py`), sem necessidade de nenhum passo manual:

| Usuário/E-mail | Senha |
|---|---|
| `teste` ou `teste@teste.com` | `senha123` |

A senha é armazenada como hash (`werkzeug.security.generate_password_hash`), nunca em texto puro, o valor em `seed.sql` é o hash gerado a partir da senha acima.

### Criando um novo usuário manualmente

Caso queira gerar um hash para adicionar outro usuário ao `seed.sql`:

```bash
python gerar_hash.py suasenha
```

## Testando os cenários de falha

Na tela da agenda, um menu (`<select>`) permite forçar diferentes comportamentos da API simulada, para validar o tratamento de erros da aplicação:

| Opção         | Comportamento simulado                                |
| ------------- | ----------------------------------------------------- |
| Nenhum        | Resposta normal, com os agendamentos mockados         |
| Vazia         | A API retorna uma lista vazia (nenhum agendamento)    |
| Indisponível  | A API retorna erro 503 (serviço indisponível)         |
| Inválida      | A API retorna uma resposta que não é um JSON válido   |
| Semi-Inválida | A API retorna agendamentos válidos e alguns inválidos |

Além disso, a aplicação trata automaticamente:
- Timeout e erro de conexão com a API
- Campos obrigatórios ausentes em agendamentos individuais (descartando só o item inválido, mantendo os demais)
- Busca vazia ou sem correspondência

## Busca de agendamentos

O campo de busca na tela da agenda filtra por **paciente, CPF ou médico** simultaneamente, com debounce de 400ms (a busca é feita automaticamente após o usuário parar de digitar, sem necessidade de botão ou Enter). A filtragem acontece no backend, não no navegador.

## Estrutura do projeto

```
agenda-medica/
├── app/                    # Aplicação principal (Flask)
│   ├── agenda/             # Blueprint: rotas e serviços da agenda
│   ├── auth/               # Blueprint: rotas e serviços de login
│   ├── static/js/          # JavaScript (Tabulator, busca, fetch)
│   ├── templates/          # Templates HTML (Jinja2)
│   └── models.py            # Dataclasses (User, Appointment)
├── api/                    # API simulada (serviço separado)
│   ├── apidata.py          # Dados mockados da API
│   ├── app.py
│   ├── Dockerfile          #Dockerfile da API Mockada
│   └── requirements.txt
├── db/
│   └── seed.sql             # Criação da tabela + usuário de teste
├── init_db.py              # Executa o seed.sql contra o banco
├── gerar_hash.py           # Gera hash de senha para novos usuários
├── run.py                  # Ponto de entrada da app principal
├── Dockerfile              # Dockerfile da app principal
├── docker-compose.yml
├── .env.example
└── requirements.txt
```

## Obs.:

- **Sessão via cookie assinado** (Flask `session`), sem necessidade de tokens/JWT para o escopo do desafio.