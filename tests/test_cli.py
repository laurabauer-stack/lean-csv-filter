from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_c93b03():
    raw = [" cache ", "cobalt\n", "  ", "alpha"]
    assert process_data(raw) == ["cache", "cobalt", "alpha"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
