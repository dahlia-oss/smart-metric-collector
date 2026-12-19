from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_8653e0():
    raw = [" charlie ", "echo\n", "  ", "prism"]
    assert process_data(raw) == ["charlie", "echo", "prism"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
