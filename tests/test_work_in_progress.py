import pandas as pd
import pytest
from src.work_in_progress import work_in_progress, avg_work_in_progress
from tests.fixtures import make_sprint_df


COLS = {
    'issues_not_completed': 'issuesNotCompleted',
    'sprint_name': 'sprintName',
}


def test_calculate_wip_columns():
    """Vérifie que le DataFrame retourné a les bonnes colonnes."""
    df = make_sprint_df()
    result = work_in_progress(df, COLS)
    assert list(result.columns) == ['sprint_name', 'wip']


def test_calculate_wip_values():
    """Vérifie que les valeurs de velocity sont correctes."""
    df = make_sprint_df()
    result = work_in_progress(df, COLS)
    assert list(result['wip']) == [0, 1, 3]


def test_calculate_wip_row_count():
    """Vérifie que le nombre de lignes est correct."""
    df = make_sprint_df()
    result = work_in_progress(df, COLS)
    assert len(result) == 3


def test_calculate_average_wip():
    """Vérifie que la moyenne est correcte."""
    df = make_sprint_df()
    wip = work_in_progress(df, COLS)
    avg = avg_work_in_progress(wip)
    assert avg == pytest.approx(1.33, abs=0.01)


def test_calculate_average_wip_single_sprint():
    """Vérifie le cas avec un seul sprint."""
    df = pd.DataFrame({
        'sprintName': ['Sprint 1'],
        'issuesNotCompleted': [0.0]
    })
    wip = work_in_progress(df, COLS)
    avg = avg_work_in_progress(wip)
    assert avg == 0.0


def test_calculate_wip_empty_df():
    """Vérifie le comportement avec un DataFrame vide."""
    df = pd.DataFrame({
        'sprintName': [],
        'issuesNotCompleted': []
    })
    result = work_in_progress(df, COLS)
    assert len(result) == 0