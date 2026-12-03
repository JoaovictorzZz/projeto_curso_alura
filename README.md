# Techlog Solutions CRM

Um CRM simples para organizar o cadastro de clientes. O projeto foi desenvolvido com FastAPI e Jinja, com uma interface web para criar uma conta, entrar no sistema e consultar ou editar os dados dos clientes.

## O que você encontra aqui

- Cadastro e login de usuários.
- Lista de clientes e formulários para criar ou atualizar cadastros.
- Documentação interativa da API em `/docs` (disponível após entrar no sistema).
- Banco de dados SQLite local, no arquivo `techlog.db`.

## Tecnologias

- Python 3.14
- FastAPI e Uvicorn
- Jinja2, HTML, CSS e JavaScript
- SQLite
- Pytest para os testes

## Executar localmente

Tenha Python instalado e, no terminal, execute a partir da pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abra <http://127.0.0.1:8000/registro> para criar uma conta. Depois, entre em <http://127.0.0.1:8000/login>.

Para executar os testes, instale também as dependências de desenvolvimento e rode o Pytest:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Executar com Docker

Com o Docker instalado e ativo, construa a imagem e inicie o container:

```powershell
docker build -t techlog:v6 .
docker run --rm -p 8000:8000 techlog:v6
```

O sistema ficará disponível em <http://127.0.0.1:8000>.

O banco `techlog.db` fica dentro do container. Como o comando usa `--rm`, os dados gravados durante a execução são descartados quando o container é removido. Para manter os dados entre execuções, configure um volume do Docker.

## Ferramentas usadas no desenvolvimento

Durante o desenvolvimento, conectei o MCP do GitHub ao agente para apoiar o trabalho com o repositório. Também experimentei a skill `animate` com o agente para orientar as transições e os feedbacks visuais da interface, sem adicionar um framework de animação.

Essas ferramentas apoiaram o desenvolvimento; não são dependências necessárias para executar a aplicação.

## Sobre as senhas

As senhas são armazenadas como hashes Argon2 usando `pwdlib`. A aplicação não guarda nem precisa recuperar a senha original: no login, verifica a senha informada contra o hash salvo.
