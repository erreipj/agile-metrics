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
    """Check that the dataframe has the right columns"""
    df = make_issues_df()
    result = calculate_lead_time_exact(df, COLS)
    assert list(result.columns) == ['sprint', 'lead_time']


def test_calculate_lead_time_values():
    """Check that the dataframe has the right values"""
    df = make_issues_df()
    result = calculate_lead_time_exact(df, COLS)
    # Sprint 0 : moyenne de (20 + 20 + 20) jours = 20.0
    # Sprint 1 : 30 jours (SF-6 uniquement Done)
    assert list(result['lead_time']) == [20.0, 30.0]


def test_calculate_lead_time_row_count():
    """Check that the number of rows matches the number of sprint with done tickets"""
    df = make_issues_df()
    result = calculate_lead_time_exact(df, COLS)
    assert len(result) == 2


def test_calculate_lead_time_only_done():
    """Check that only done tickets are taken into account"""
    df = make_issues_df()
    result = calculate_lead_time_exact(df, COLS)
    # SF-4 (In Progress) et SF-5 (Testing) ne doivent pas apparaître
    assert len(result) == 2


def test_calculate_average_lead_time():
    """Check the average value"""
    df = make_issues_df()
    lead_time = calculate_lead_time_exact(df, COLS)
    avg = calculate_average_lead_time(lead_time)
    assert avg == pytest.approx(25.0, abs=0.01)


def test_calculate_lead_time_empty_df():
    """Check behavior with empty data"""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'Created': [],
        'Resolved': [],
    })
    result = calculate_lead_time_exact(df, COLS)
    assert len(result) == 0