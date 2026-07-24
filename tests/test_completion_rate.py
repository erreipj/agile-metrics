import pandas as pd
import pytest
from src.completion_rate import calculate_completion_rate, calculate_average_completion_rate
from tests.fixtures import make_issues_df

COLS = {
    'status': 'Status',
    'status_done_value': 'Done',
    'sprint': 'Sprint',
}


def test_calculate_completion_rate_columns():
    """Vérifie que le DataFrame retourné a les bonnes colonnes."""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    assert list(result.columns) == ['sprint', 'completion_rate']


def test_calculate_completion_rate_values():
    """Vérifie que les valeurs de completion_rate sont correctes."""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    # Sprint 0 : 3 Done sur 3 total = 100%
    # Sprint 1 : 1 Done sur 3 total = 33.3%
    assert list(result['completion_rate']) == [100.0, 33.3]


def test_calculate_completion_rate_row_count():
    """Vérifie que le nombre de lignes correspond au nombre de sprints."""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    assert len(result) == 2


def test_calculate_completion_rate_only_done():
    """Vérifie que seuls les tickets Done sont comptés au numérateur."""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    # Sprint 1 a 2 tickets non Done (In Progress + Testing)
    sprint1 = result[result['sprint'] == 'SCRUM Sprint 1']['completion_rate'].values[0]
    assert sprint1 < 100.0


def test_calculate_completion_rate_perfect_sprint():
    """Vérifie le cas d'un sprint complété à 100%."""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    sprint0 = result[result['sprint'] == 'SCRUM Sprint 0']['completion_rate'].values[0]
    assert sprint0 == 100.0


def test_calculate_average_completion_rate():
    """Vérifie que la moyenne est correcte."""
    df = make_issues_df()
    completion = calculate_completion_rate(df, COLS)
    avg = calculate_average_completion_rate(completion)
    assert avg == pytest.approx(66.65, abs=0.01)


def test_calculate_completion_rate_empty_df():
    """Vérifie le comportement avec un DataFrame vide."""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'story_points': []
    })
    result = calculate_completion_rate(df, COLS)
    assert len(result) == 0