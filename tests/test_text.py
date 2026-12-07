from prozorro_monitor.domain.text import normalize_title


def test_normalize_title_removes_extra_spaces():
    assert normalize_title("  Prozorro   Monitor  ") == "prozorro monitor"


def test_normalize_title_converts_to_lowercase():
    assert normalize_title("PROZORRO MONITOR") == "prozorro monitor"


def test_normalize_title_handles_empty_string():
    assert normalize_title("") == ""


def test_normalize_title_handles_whitespace_only():
    assert normalize_title("     ") == ""
