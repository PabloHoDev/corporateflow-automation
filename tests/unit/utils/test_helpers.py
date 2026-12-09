from datetime import datetime

import pytest

from src.utils.helpers import current_timestamp, format_duration


def test_current_timestamp_returns_now():

    antes = datetime.now()
    agora = current_timestamp()

    assert antes <= agora <= datetime.now()


@pytest.mark.parametrize(
    ("segundos", "esperado"),
    [
        (0, "00:00:00"),
        (59, "00:00:59"),
        (61, "00:01:01"),
        (3725, "01:02:05"),
    ],
)
def test_format_duration(segundos, esperado):

    assert format_duration(segundos) == esperado
