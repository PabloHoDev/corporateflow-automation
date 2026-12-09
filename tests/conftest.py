from datetime import datetime
from pathlib import Path

import pytest

from src.models.app_config import AppConfig
from src.models.input_file import InputFile
from src.models.processing_result import ProcessingResult


@pytest.fixture
def app_config(tmp_path: Path) -> AppConfig:
    return AppConfig(
        input_directory=tmp_path / "input",
        output_directory=tmp_path / "output",
        backup_directory=tmp_path / "backups",
        log_directory=tmp_path / "logs",
        create_backup=True,
        overwrite_existing=False,
        continue_on_error=True,
        log_level="INFO",
        save_log_file=False,
    )


@pytest.fixture
def input_file(tmp_path: Path) -> InputFile:
    agora = datetime(2026, 3, 10, 8, 0, 0)
    return InputFile(
        file_name="entrada.xlsx",
        stem="entrada",
        extension=".xlsx",
        path=tmp_path / "entrada.xlsx",
        size_bytes=2048,
        created_at=agora,
        modified_at=agora,
        discovered_at=agora,
    )


@pytest.fixture
def criar_resultado(input_file: InputFile):
    def criar(success: bool = True, **campos) -> ProcessingResult:
        return ProcessingResult(
            input_file=input_file,
            success=success,
            started_at=datetime(2026, 3, 10, 8, 0, 0),
            finished_at=datetime(2026, 3, 10, 8, 0, 30),
            **campos,
        )

    return criar
