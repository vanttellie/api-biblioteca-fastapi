from typing import List, Annotated
from fastapi import FastAPI, HTTPException, Path, status
from modelos import Livro
from livro_servico import (
    listar_todos_livros_servico,
    consultar_livro_por_id_servico,
    LivroNaoEncontrado
)

app = FastAPI(
    title="API de Consulta ao Acervo da Biblioteca",
    description="Serviço REST modular para consulta de acervo, atendendo à 4ª Atividade Avaliativa de Arquitetura de Software.",
    version="1.0.0"
)

@app.get(
    "/livros",
    response_model=List[Livro],
    status_code=status.HTTP_200_OK,
    summary="Listar todos os livros",
    description="Retorna a lista completa de livros cadastrados no acervo. Retorna lista vazia se não houver registros."
)
def listar_livros() -> List[Livro]:
    """Rota para recuperação do acervo completo."""
    return listar_todos_livros_servico()

@app.get(
    "/livros/{livro_id}",
    response_model=Livro,
    status_code=status.HTTP_200_OK,
    summary="Consultar livro por ID",
    description="Busca um livro pelo seu identificador único. Retorna 404 se não encontrado e 422 se o ID for inválido."
)
def obter_livro_por_id(
    livro_id: Annotated[int, Path(gt=0, description="Identificador único do livro, estritamente maior que zero")]
) -> Livro:
    """
    Rota para consulta unitária por ID.
    O FastAPI valida com status 422 se o ID for <= 0 ou não numérico.
    """
    try:
        return consultar_livro_por_id_servico(livro_id)
    except LivroNaoEncontrado as erro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erro)
        )