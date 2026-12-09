import pandas as pd
import pytest

from src.validators.schema_validator import SchemaValidator
from src.exceptions.file_validation_error import (
    FileValidationError
)


validator = SchemaValidator()


def linha_valida() -> dict:
    return {
        "SOLICITANTE": "Ana Lima",
        "COD. SERVICO": "SRV-001",
        "SERVICO": "Manutenção predial",
        "FORNECEDOR": "Fornecedor Exemplo LTDA",
        "UF FORNECEDOR": "SP",
        "CIDADE FORNECEDOR": "Campinas",
        "VALOR": 1250.0,
        "DATA PAGAMENTO": "2026-03-10",
        "TIPO DE SOLICITACAO": "REEMBOLSO",
        "SETOR": "COMPRAS",
        "STATUS": "ABERTO",
    }


def test_aceita_planilha_com_todas_as_colunas():
    validator.validate(pd.DataFrame([linha_valida()]))


def test_recusa_planilha_vazia():
    with pytest.raises(FileValidationError, match="no records"):
        validator.validate(pd.DataFrame(columns=list(linha_valida())))


@pytest.mark.parametrize("coluna", sorted(linha_valida()))
def test_recusa_planilha_sem_uma_coluna_obrigatoria(coluna):
    dados = linha_valida()
    del dados[coluna]

    with pytest.raises(FileValidationError, match=coluna):
        validator.validate(pd.DataFrame([dados]))


def test_codigo_e_nome_do_servico_sao_colunas_separadas():
    # Regressão: sem a vírgula entre as duas, o Python juntava os textos numa coluna só.
    assert {"COD. SERVICO", "SERVICO"} <= SchemaValidator.REQUIRED_COLUMNS
