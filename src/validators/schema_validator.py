import pandas as pd

from src.exceptions.file_validation_error import (
    FileValidationError
)
from src.interfaces.validator_protocol import Validator


class SchemaValidator(Validator):

    REQUIRED_COLUMNS = {
        "SOLICITANTE",
        "COD. SERVICO",
        "SERVICO",
        "FORNECEDOR",
        "UF FORNECEDOR",
        "CIDADE FORNECEDOR",
        "VALOR",
        "DATA PAGAMENTO",
        "TIPO DE SOLICITACAO",
        "SETOR",
        "STATUS"
    }

    def validate(
        self,
        dataframe: pd.DataFrame
    ) -> None:

        if dataframe.empty:
            raise FileValidationError(
                "Input file contains no records."
            )

        missing_columns = (
            self.REQUIRED_COLUMNS -
            set(dataframe.columns)
        )

        if missing_columns:
            raise FileValidationError(
                (
                    "Missing required columns: "
                    f"{missing_columns}"
                )
            )