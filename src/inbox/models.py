from datetime import datetime
from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


class Importancia(str, Enum):
    ALTA = "alta"
    MEDIA = "media"
    BAIXA = "baixa"


class Categoria(str, Enum):
    PESSOAL = "pessoal"
    ESTUDO = "estudo"
    FINANCEIRO = "financeiro"
    NEWSLETTER = "newsletter"
    PROMOCAO = "promocao"
    NOTIFICACAO = "notificacao"
    OUTROS = "outros"


class Email(BaseModel):
    """Um e-mail, só com o que o projeto precisa."""

    id: str
    remetente: str
    assunto: str
    trecho: str
    recebido_em: datetime
    esperado: Importancia | None = None  # resposta certa, só nos e-mails de demonstração


class Classificacao(BaseModel):
    """O resultado da triagem de um e-mail."""

    importancia: Importancia
    categoria: Categoria
    precisa_responder: bool
    motivo: str = Field(min_length=1)
    origem: Literal["regra", "llm"] = "llm"