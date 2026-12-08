
from pathlib import Path

from prozorro_monitor.pipeline import load_vacancies


def test_legacy_output_is_stable():
    rows = load_vacancies(Path("data/vacancies.json"))

    assert len(rows) == 8
    assert rows[0].title == "python developer"
    assert rows[0].salary == 1500
    assert rows[1].salary is None
