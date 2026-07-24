import pandas as pd
import pytest
from src.velocity import calculate_velocity, calculate_average_velocity
from tests.fixtures import make_issues_df

COLS = {
    'status': 'Status',
    'status_done_value': 'Done',
    'sprint': 'Sprint',
    'story_points': 'story_points'
}


def test_calculate_velocity_columns():
    """Vérifie que le DataFrame retourné a les bonnes colonnes."""
    df = make_issues_df()
    result = calculate_velocity(df, COLS)
    assert list(result.columns) == ['sprint', 'velocity']


def test_calculate_velocity_values():
    """Vérifie que les valeurs de velocity sont correctes."""
    df = make_issues_df()
    result = calculate_velocity(df, COLS)
    # Sprint 0 : SF-1 (3pts) + SF-2 (5pts) + SF-3 (2pts) = 10pts
    # Sprint 1 : SF-6 (2pts) = 2pts
    assert list(result['velocity']) == [10.0, 2.0]


def test_calculate_velocity_row_count():
    """Vérifie que le nombre de lignes correspond au nombre de sprints."""
    df = make_issues_df()
    result = calculate_velocity(df, COLS)
    assert len(result) == 2


def test_calculate_velocity_only_done():
    """Vérifie que seuls les tickets Done sont comptés."""
    df = make_issues_df()
    result = calculate_velocity(df, COLS)
    # SF-4 (In Progress) et SF-5 (Testing) ne doivent pas être comptés
    total_points = result['velocity'].sum()
    assert total_points == 12.0  # 3+5+2+2


def test_calculate_average_velocity():
    """Vérifie que la moyenne est correcte."""
    df = make_issues_df()
    velocity = calculate_velocity(df, COLS)
    avg = calculate_average_velocity(velocity)
    assert avg == pytest.approx(6.0, abs=0.01)


def test_calculate_velocity_empty_df():
    """Vérifie le comportement avec un DataFrame vide."""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'story_points': []
    })
    result = calculate_velocity(df, COLS)
    assert len(result) == 0