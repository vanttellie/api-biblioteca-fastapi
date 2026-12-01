from typing import List, Optional
from modelos import Livro

# Acervo em memória contendo pelo menos 5 livros cadastrados
ACERVO_LIVROS: List[Livro] = [
    Livro(id=1, titulo="Arquitetura Limpa", autor="Robert C. Martin", ano_publicacao=2019, disponivel=True),
    Livro(id=2, titulo="Design Patterns (GoF)", autor="Erich Gamma et al.", ano_publicacao=1994, disponivel=False),
    Livro(id=3, titulo="Engenharia de Software Moderna", autor="Marco Tulio Valente", ano_publicacao=2020, disponivel=True),
    Livro(id=4, titulo="Refatoração", autor="Martin Fowler", ano_publicacao=1999, disponivel=True),
    Livro(id=5, titulo="Utilizando UML e Padrões", autor="Craig Larman", ano_publicacao=2007, disponivel=False)
]

def listar_livros_repositorio() -> List[Livro]:
    """Retorna todos os livros presentes no acervo em memória."""
    return [livro.model_copy() for livro in ACERVO_LIVROS]

def buscar_livro_por_id_repositorio(livro_id: int) -> Optional[Livro]:
    """Busca um livro pelo identificador único. Retorna None caso não exista."""
    for livro in ACERVO_LIVROS:
        if livro.id == livro_id:
            return livro.model_copy()
    return None