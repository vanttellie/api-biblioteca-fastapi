from pydantic import BaseModel, Field

class Livro(BaseModel):
    """
    Modelo de dados que representa um Livro no acervo da biblioteca.
    Utiliza o Pydantic para validação estrutural e restrições de integridade.
    """
    id: int = Field(gt=0, strict=True, description="Identificador único, inteiro maior que zero")
    titulo: str = Field(min_length=1, description="Título da obra, texto obrigatório e não vazio")
    autor: str = Field(min_length=1, description="Autor da obra, texto obrigatório e não vazio")
    ano_publicacao: int = Field(gt=0, description="Ano de publicação, inteiro maior que zero")
    disponivel: bool = Field(description="Indica se o exemplar está disponível para empréstimo")