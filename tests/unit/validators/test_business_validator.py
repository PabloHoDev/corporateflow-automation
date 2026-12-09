import pandas as pd
import pytest

from src.validators.business_validator import (
    BusinessValidator
)

from src.exceptions.business_rule_error import (
    BusinessRuleError
)


validator = BusinessValidator()


def planilha(**campos) -> pd.DataFrame:
    linha = {"UF FORNECEDOR": "SP", "STATUS": "ABERTO"}
    linha.update(campos)
    return pd.DataFrame([linha])


@pytest.mark.parametrize("status", sorted(BusinessValidator.VALID_STATUS))
def test_aceita_status_valido(status):
    validator.validate(planilha(STATUS=status))


def test_aceita_todas_as_ufs():
    for uf in BusinessValidator.VALID_UFS:
        validator.validate(planilha(**{"UF FORNECEDOR": uf}))


def test_recusa_uf_inexistente():
    with pytest.raises(BusinessRuleError, match="UF"):
        validator.validate(planilha(**{"UF FORNECEDOR": "XX"}))


def test_recusa_status_fora_da_lista():
    with pytest.raises(BusinessRuleError, match="status"):
        validator.validate(planilha(STATUS="CANCELADO"))
