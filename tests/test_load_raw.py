import json

import load_raw


def write_run(product_dir, name, candles, complete=True):
    """One fake Coinbase run directory with one page of [time, low, high, open, close, volume]."""
    run_dir = product_dir / name
    run_dir.mkdir(parents=True)
    (run_dir / "page.json").write_text(json.dumps(candles))
    if complete:
        (run_dir / "_SUCCESS").touch()


def test_runs_are_combined_and_newest_wins(tmp_path, monkeypatch):
    monkeypatch.setattr(load_raw, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(load_raw, "RAW_DIR", tmp_path)
    product_dir = tmp_path / "coinbase" / "BTC-USD"
    day1, day2, day3 = 1704067200, 1704153600, 1704240000  # 2024-01-01 .. 03 UTC
    write_run(product_dir, "run1", [[day1, 1, 2, 1, 1.0, 5], [day2, 1, 2, 1, 1.0, 5]])
    write_run(product_dir, "run2", [[day2, 1, 2, 1, 2.0, 5], [day3, 1, 2, 1, 3.0, 5]])
    write_run(product_dir, "run3", [[day3, 1, 2, 1, 99.0, 5]], complete=False)  # crashed run

    df = load_raw.load_all_coinbase("BTC-USD").sort_values("date")

    assert df["date"].dt.day.tolist() == [1, 2, 3]
    assert df["close"].tolist() == [1.0, 2.0, 3.0]
