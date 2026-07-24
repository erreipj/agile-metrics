import pandas as pd
import pytest
from src.lead_time import calculate_lead_time_exact, calculate_average_lead_time
from tests.fixtures import make_issues_df

COLS = {
    'status': 'Status',
    'status_done_value': 'Done',
    'sprint': 'Sprint',
    'created': 'Created',
    'resolved': 'Resolved',
}


def test_calculate_lead_time_columns():
    """Vérifie que le DataFrame retourné a les bonnes colonnes."""
    df = make_issues_df()
    result = calculate_lead_time_exact(df, COLS)
    assert list(result.columns) == ['sprint', 'lead_time']


def test_calculate_lead_time_values():
    """Vérifie que les valeurs de lead_time sont correctes."""
    df = make_issues_df()
    result = calculate_lead_time_exact(df, COLS)
    # Sprint 0 : moyenne de (20 + 20 + 20) jours = 20.0
    # Sprint 1 : 30 jours (SF-6 uniquement Done)
    assert list(result['lead_time']) == [20.0, 30.0]


def test_calculate_lead_time_row_count():
    """Vérifie que le nombre de lignes correspond aux sprints ayant des tickets Done."""
    df = make_issues_df()
    result = calculate_lead_time_exact(df, COLS)
    assert len(result) == 2


def test_calculate_lead_time_only_done():
    """Vérifie que seuls les tickets Done sont pris en compte."""
    df = make_issues_df()
    result = calculate_lead_time_exact(df, COLS)
    # SF-4 (In Progress) et SF-5 (Testing) ne doivent pas apparaître
    assert len(result) == 2


def test_calculate_average_lead_time():
    """Vérifie que la moyenne globale est correcte."""
    df = make_issues_df()
    lead_time = calculate_lead_time_exact(df, COLS)
    avg = calculate_average_lead_time(lead_time)
    assert avg == pytest.approx(25.0, abs=0.01)


def test_calculate_lead_time_empty_df():
    """Vérifie le comportement avec un DataFrame vide."""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'Created': [],
        'Resolved': [],
    })
    result = calculate_lead_time_exact(df, COLS)
    assert len(result) == 0