import json
from pathlib import Path

from pydantic import ValidationError

from inbox.models import Email


def carregar_demo(caminho: Path) -> tuple[list[Email], list[str]]:
    """Retorna (e-mails válidos, mensagens de erro dos itens inválidos)."""
    emails: list[Email] = []
    erros: list[str] = []
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            itens = json.load(arquivo)
    except json.JSONDecodeError as e:
        return [], [f"JSON inválido: {e}"]
    if not isinstance(itens, list):
        return [], ["O arquivo precisa conter uma lista de e-mails."]
    
    for numero, item in enumerate(itens, start=1):
        try:
            emails.append(Email.model_validate(item))
        except ValidationError as e:
            primeiro = e.errors()[0]
            campo = ".".join(str(parte) for parte in primeiro["loc"]) or "?"
            erros.append(f"Item {numero}: campo '{campo}' inválido ({primeiro['msg']})")
    return emails, erros