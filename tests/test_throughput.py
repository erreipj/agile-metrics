import pandas as pd
import pytest
from src.throughput import throughput, avg_throughput
from tests.fixtures import make_sprint_df


COLS = {
    'sprint_name': 'sprintName',
    'completed_issues_count': 'completedIssuesCount',
    'sprint_length': 'sprintLength'
}


def test_calculate_throughput_columns():
    """Vérifie que le DataFrame retourné a les bonnes colonnes."""
    df = make_sprint_df()
    result = throughput(df, COLS)
    assert list(result.columns) == ['sprintName', 'throughput']


def test_calculate_throughput_values():
    """Vérifie que les valeurs de throughput sont correctes."""
    df = make_sprint_df()
    result = throughput(df, COLS)
    assert list(result['throughput']) == [9.1, 9.3, 10.5]


def test_calculate_throughput_row_count():
    """Vérifie que le nombre de lignes est correct."""
    df = make_sprint_df()
    result = throughput(df, COLS)
    assert len(result) == 3


def test_calculate_average_throughput():
    """Vérifie que la moyenne est correcte."""
    df = make_sprint_df()
    df_throughput = throughput(df, COLS)
    avg = avg_throughput(df_throughput)
    assert avg == pytest.approx(9.63, abs=0.01)


def test_calculate_average_throughput_single_sprint():
    """Vérifie le cas avec un seul sprint."""
    df = pd.DataFrame({
        'sprintName': ['Sprint 1'],
        'completedIssuesCount': [13],
        'sprintLength': [10]
    })
    df_throughput = throughput(df, COLS)
    avg = avg_throughput(df_throughput)
    assert avg == 9.1


def test_calculate_throughput_empty_df():
    """Vérifie le comportement avec un DataFrame vide."""
    df = pd.DataFrame({
        'sprintName': [],
        'completedIssuesCount': [],
        'sprintLength': []
    })
    result = throughput(df, COLS)
    assert len(result) == 0