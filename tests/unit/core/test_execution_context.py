from datetime import datetime

from src.core.execution_context import (
    ExecutionContext
)


def test_should_create_execution_context(app_config):

    started_at = datetime.now()

    context = ExecutionContext(
        configuration=app_config,
        started_at=started_at
    )

    assert context.configuration is app_config
    assert context.started_at == started_at
    assert context.results == []
    assert context.metadata == {}
