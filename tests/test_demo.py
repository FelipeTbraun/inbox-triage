import json
from pathlib import Path

from inbox.sources.demo import carregar_demo

JSON_DEMO = Path(__file__).parent.parent / "data" / "emails_demo.json"


def _item(id_, data="2026-11-20T09:30:00"):
    return {
        "id": id_,
        "remetente": "a@b.example",
        "assunto": "Assunto",
        "trecho": "Trecho",
        "recebido_em": data,
    }


def test_carrega_os_40_emails_da_demonstracao():
    emails, erros = carregar_demo(JSON_DEMO)
    assert len(emails) == 40
    assert erros == []


def test_todos_os_emails_de_demo_tem_resposta_esperada():
    emails, _ = carregar_demo(JSON_DEMO)
    assert all(e.esperado is not None for e in emails)


def test_ids_sao_unicos():
    emails, _ = carregar_demo(JSON_DEMO)
    ids = [e.id for e in emails]
    assert len(ids) == len(set(ids))


def test_item_invalido_e_reportado_sem_derrubar(tmp_path):
    arquivo = tmp_path / "e.json"
    arquivo.write_text(
        json.dumps([_item("1"), _item("2", data="ontem"), _item("3")]),
        encoding="utf-8",
    )
    emails, erros = carregar_demo(arquivo)
    assert [e.id for e in emails] == ["1", "3"]
    assert len(erros) == 1
    assert "Item 2" in erros[0]
    assert "recebido_em" in erros[0]


def test_json_quebrado_devolve_erro(tmp_path):
    arquivo = tmp_path / "e.json"
    arquivo.write_text("{isso nao e json", encoding="utf-8")
    emails, erros = carregar_demo(arquivo)
    assert emails == []
    assert "JSON inválido" in erros[0]


def test_arquivo_que_nao_e_lista_devolve_erro(tmp_path):
    arquivo = tmp_path / "e.json"
    arquivo.write_text('{"id": "1"}', encoding="utf-8")
    emails, erros = carregar_demo(arquivo)
    assert emails == []
    assert "lista" in erros[0]


def test_preserva_acentos(tmp_path):
    arquivo = tmp_path / "e.json"
    item = _item("1")
    item["assunto"] = "Rematrícula: prazo final"
    arquivo.write_text(json.dumps([item], ensure_ascii=False), encoding="utf-8")
    emails, _ = carregar_demo(arquivo)
    assert emails[0].assunto == "Rematrícula: prazo final"