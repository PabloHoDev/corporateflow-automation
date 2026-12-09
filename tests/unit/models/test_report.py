from datetime import datetime

from src.models.report import Report


def criar_report(resultados) -> Report:
    return Report(
        started_at=datetime(2026, 3, 10, 8, 0, 0),
        finished_at=datetime(2026, 3, 10, 8, 5, 0),
        results=resultados
    )


def test_should_calculate_total_files(criar_resultado):

    report = criar_report([
        criar_resultado(success=True, processed_records=10, skipped_records=2),
        criar_resultado(success=False, failed_records=3),
    ])

    assert report.total_files == 2
    assert report.successful_files == 1
    assert report.failed_files == 1
    assert report.processed_records == 10
    assert report.skipped_records == 2
    assert report.failed_records == 3
    assert report.success_rate == 50.0


def test_success_rate_is_zero_without_files():

    assert criar_report([]).success_rate == 0.0
