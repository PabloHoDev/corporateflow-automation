from datetime import timedelta


def test_should_create_success_result(criar_resultado):

    result = criar_resultado(
        success=True,
        processed_records=100,
        skipped_records=5,
        failed_records=0
    )

    assert result.success is True
    assert result.processed_records == 100
    assert result.skipped_records == 5
    assert result.failed_records == 0
    assert result.error_message is None


def test_should_calculate_duration(criar_resultado):

    assert criar_resultado().duration == timedelta(seconds=30)
