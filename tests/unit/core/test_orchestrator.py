from unittest.mock import Mock

from src.core.orchestrator import (
    Orchestrator
)


def test_should_receive_dependencies(app_config):
    # O Orchestrator ainda não tem o método run(); por enquanto só monta as dependências.
    dependencias = {
        nome: Mock()
        for nome in (
            "file_service",
            "backup_service",
            "excel_service",
            "report_service",
            "schema_validator",
            "business_validator",
            "text_normalizer",
            "city_normalizer",
        )
    }

    orchestrator = Orchestrator(
        app_config=app_config,
        **dependencias
    )

    assert orchestrator.app_config is app_config
    for nome, dependencia in dependencias.items():
        assert getattr(orchestrator, nome) is dependencia
