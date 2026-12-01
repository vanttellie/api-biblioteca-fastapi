# API de Consulta ao Acervo da Biblioteca

Projeto desenvolvido para a **4ª Atividade Avaliativa da disciplina de Arquitetura de Software**.
A aplicação consiste em uma API RESTful construída em **Python** com **FastAPI** e **Pydantic**, projetada para permitir a consulta pública do catálogo de uma biblioteca com separação clara de responsabilidades entre camadas.

---

## Arquitetura e Separação de Responsabilidades

O projeto adota uma arquitetura em camadas desacopladas:

* **`modelos.py` (Domínio / Contratos):** Define a entidade `Livro` herdando de `BaseModel` do Pydantic, assegurando tipagem forte e validações de integridade (`gt=0`, textos não vazios e booleanos).
* **`livro_repositorio.py` (Acesso a Dados):** Gerencia a coleção de livros em memória e expõe funções puras de consulta (`listar_livros_repositorio` e `buscar_livro_por_id_repositorio`).
* **`livro_servico.py` (Regras de Negócio):** Isola a lógica da aplicação e a exceção de domínio `LivroNaoEncontrado`. Garante baixo acoplamento entre as regras e o framework web.
* **`livros.py` (Controlador / Camada Web API):** Configura a instância do FastAPI, define as rotas HTTP, aplica validações de rota via `Path(gt=0)` e faz o mapeamento das exceções de negócio em respostas HTTP (como `404 Not Found`).

---

## Como Executar o Projeto

### Pré-requisitos
* Python 3.10 ou superior instalado.

### Passo a passo

1. **Clonar o repositório:**
```bash
git clone https://github.com/vanttellie/api-biblioteca-fastapi.git
cd api-biblioteca-fastapi
```

2. **Criar e ativar o ambiente virtual:**
* No Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

* No Linux / macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. **Instalar as dependências:**
```bash
pip install -r requirements.txt
```

4. **Iniciar o servidor da API:**
```bash
python -m uvicorn livros:app --reload
```

---

## Documentação Interativa e Testes (Swagger UI)

Com o servidor em execução, acesse a documentação interativa e os testes no navegador através do endereço local com `/docs` no final:

* **Swagger UI:** localhost:8000/docs
* **Redoc:** localhost:8000/redoc

---

## Rotas e Cenários de Teste

* **GET /livros:** Retorna status `200 OK` com a lista completa do acervo em JSON (ou `[]` se vazio).
* **GET /livros/1:** Retorna status `200 OK` com os dados do livro correspondente ao ID informado.
* **GET /livros/999:** Retorna status `404 Not Found` (ID válido, mas inexistente no acervo).
* **GET /livros/0:** Retorna status `422 Unprocessable Entity` (ID menor ou igual a zero, rejeitado pelo Pydantic).
* **GET /livros/abc:** Retorna status `422 Unprocessable Entity` (ID com formato de texto em vez de número inteiro).
