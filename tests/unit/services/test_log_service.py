from src.services.log_service import LogService


def test_should_create_named_logger():

    logger = LogService().get_logger("corporateflow.teste")

    assert logger.name == "corporateflow.teste"
