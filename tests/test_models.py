from datetime import datetime

import pytest
from pydantic import ValidationError

from inbox.models import Classificacao, Email, Importancia


def test_email_converte_a_data():
    e = Email(
        id="1",
        remetente="avisos@faculdade-exemplo.edu",
        assunto="Prova na sexta",
        trecho="Lembrete da prova",
        recebido_em="2026-11-20T09:30:00",
    )
    assert isinstance(e.recebido_em, datetime)
    assert e.esperado is None


def test_email_aceita_esperado_quando_informado():
    e = Email(
        id="2",
        remetente="a@b.com",
        assunto="x",
        trecho="y",
        recebido_em="2026-11-20T09:30:00",
        esperado="alta",
    )
    assert e.esperado is Importancia.ALTA


def test_email_rejeita_data_invalida():
    with pytest.raises(ValidationError):
        Email(id="3", remetente="a", assunto="b", trecho="c", recebido_em="ontem")


def test_classificacao_valida_tem_origem_llm_por_padrao():
    c = Classificacao(
        importancia="alta",
        categoria="estudo",
        precisa_responder=False,
        motivo="Aviso de prova",
    )
    assert c.origem == "llm"


def test_classificacao_rejeita_importancia_fora_da_lista():
    with pytest.raises(ValidationError):
        Classificacao(
            importancia="urgente",
            categoria="estudo",
            precisa_responder=False,
            motivo="x",
        )


def test_classificacao_rejeita_origem_invalida():
    with pytest.raises(ValidationError):
        Classificacao(
            importancia="alta",
            categoria="estudo",
            precisa_responder=False,
            motivo="x",
            origem="manual",
        )


def test_classificacao_rejeita_motivo_vazio():
    with pytest.raises(ValidationError):
        Classificacao(
            importancia="alta",
            categoria="estudo",
            precisa_responder=False,
            motivo="",
        )