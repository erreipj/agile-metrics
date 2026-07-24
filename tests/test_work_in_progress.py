import pandas as pd
import pytest
from src.work_in_progress import work_in_progress, avg_work_in_progress
from tests.fixtures import make_issues_df

COLS = {
    'status': 'Status',
    'status_done_value': 'Done',
    'sprint': 'Sprint',
}


def test_calculate_wip_columns():
    """Vérifie que le DataFrame retourné a les bonnes colonnes."""
    df = make_issues_df()
    result = work_in_progress(df, COLS)
    assert list(result.columns) == ['sprint', 'wip']


def test_calculate_wip_values():
    """Vérifie que les valeurs de WIP sont correctes."""
    df = make_issues_df()
    result = work_in_progress(df, COLS)
    # Sprint 0 : 0 tickets non Done
    # Sprint 1 : 2 tickets non Done (SF-4 In Progress + SF-5 Testing)
    assert list(result['wip']) == [2]


def test_calculate_wip_row_count():
    """Vérifie que le nombre de lignes correspond aux sprints ayant du WIP."""
    df = make_issues_df()
    result = work_in_progress(df, COLS)
    assert len(result) == 1


def test_calculate_wip_excludes_done():
    """Vérifie que les tickets Done ne sont pas comptés."""
    df = make_issues_df()
    result = work_in_progress(df, COLS)
    # Sprint 1 a 2 tickets non Done
    sprint1 = result[result['sprint'] == 'SCRUM Sprint 1']['wip'].values[0]
    assert sprint1 == 2


def test_calculate_average_wip():
    """Vérifie que la moyenne est correcte."""
    df = make_issues_df()
    wip = work_in_progress(df, COLS)
    avg = avg_work_in_progress(wip)
    assert avg == pytest.approx(2.0, abs=0.01)


def test_calculate_wip_empty_df():
    """Vérifie le comportement avec un DataFrame vide."""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'story_points': []
    })
    result = work_in_progress(df, COLS)
    assert len(result) == 0