from datetime import datetime

from src.services.report_service import ReportService


def test_should_generate_report(criar_resultado):

    started_at = datetime(2026, 3, 10, 8, 0, 0)

    report = ReportService().generate_report(
        results=[criar_resultado()],
        started_at=started_at
    )

    assert len(report.results) == 1
    assert report.started_at == started_at
    assert report.finished_at >= started_at
