from typing import List
from modelos import Livro
import livro_repositorio

class LivroNaoEncontrado(Exception):
    """Exceção customizada disparada quando um identificador válido não é localizado no acervo."""
    pass

def listar_todos_livros_servico() -> List[Livro]:
    """Serviço responsável por listar todos os livros cadastrados."""
    return livro_repositorio.listar_livros_repositorio()

def consultar_livro_por_id_servico(livro_id: int) -> Livro:
    """
    Serviço que busca um livro específico.
    Lança a exceção de domínio LivroNaoEncontrado caso o livro não conste na base.
    """
    livro = livro_repositorio.buscar_livro_por_id_repositorio(livro_id)
    if livro is None:
        raise LivroNaoEncontrado(f"Livro com ID {livro_id} não localizado no acervo.")
    return livro