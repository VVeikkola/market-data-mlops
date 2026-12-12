from datetime import UTC, date, datetime, timedelta

import pytest

from config import load_config

GOOD_CONFIG = """
[date_range]
start_date = 2024-01-01

[tiingo]
symbols = ["NVDA"]

[coinbase]
products = ["BTC-USD"]

[validation]
max_abs_daily_return = 0.5
max_invalid_share = 0.05
"""


def write_config(tmp_path, text):
    """Write config text to a temporary file and return its path."""
    path = tmp_path / "config.toml"
    path.write_text(text)
    return path


def test_good_config_loads(tmp_path):
    path = write_config(tmp_path, GOOD_CONFIG)

    config = load_config(path)

    assert config.start_date == date(2024, 1, 1)
    assert config.tiingo_symbols == ["NVDA"]
    assert config.max_invalid_share == 0.05


def test_end_date_is_yesterday(tmp_path):
    config = load_config(write_config(tmp_path, GOOD_CONFIG))

    assert config.end_date == datetime.now(UTC).date() - timedelta(days=1)


def test_start_date_today_fails(tmp_path):
    today = datetime.now(UTC).date()
    text = GOOD_CONFIG.replace("start_date = 2024-01-01", f"start_date = {today}")
    path = write_config(tmp_path, text)

    with pytest.raises(ValueError, match="must be before today"):
        load_config(path)


def test_empty_symbol_list_fails(tmp_path):
    text = GOOD_CONFIG.replace('symbols = ["NVDA"]', "symbols = []")
    path = write_config(tmp_path, text)

    with pytest.raises(ValueError, match="tiingo.symbols must be a non-empty list"):
        load_config(path)
