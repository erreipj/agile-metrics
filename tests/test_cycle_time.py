import pandas as pd
import pytest
from src.cycle_time import calculate_cycle_time, calculate_average_cycle_time
from tests.fixtures import make_issues_df

COLS_WITHOUT_IN_PROGRESS = {
    'status': 'Status',
    'status_done_value': 'Done',
    'sprint': 'Sprint',
    'resolved': 'Resolved',
    'in_progress_date': ''
}

COLS_WITH_IN_PROGRESS = {
    'status': 'Status',
    'status_done_value': 'Done',
    'sprint': 'Sprint',
    'resolved': 'Resolved',
    'in_progress_date': 'InProgressDate'
}


def make_issues_df_with_in_progress():
    """
    DataFrame with the column InProgressDate populated.
    """
    return pd.DataFrame({
        'Status': ['Done', 'Done', 'Done', 'In Progress', 'Testing', 'Done'],
        'Sprint': ['SCRUM Sprint 0', 'SCRUM Sprint 0', 'SCRUM Sprint 0',
                   'SCRUM Sprint 1', 'SCRUM Sprint 1', 'SCRUM Sprint 1'],
        'InProgressDate': pd.to_datetime([
            '2026-05-05T00:00:00.000+0200',
            '2026-05-06T00:00:00.000+0200',
            '2026-05-07T00:00:00.000+0200',
            '2026-05-08T00:00:00.000+0200',
            '2026-05-09T00:00:00.000+0200',
            '2026-05-10T00:00:00.000+0200',
        ], utc=True),
        'Resolved': pd.to_datetime([
            '2026-05-21T10:00:00.000+0200',
            '2026-05-22T10:00:00.000+0200',
            '2026-05-23T10:00:00.000+0200',
            None,
            None,
            '2026-06-05T10:00:00.000+0200',
        ], utc=True),
    })


def test_cycle_time_returns_none_without_in_progress_date():
    """Check that function returns None if in_progress_date is not configured"""
    df = make_issues_df()
    result = calculate_cycle_time(df, COLS_WITHOUT_IN_PROGRESS)
    assert result is None


def test_cycle_time_columns():
    """Check that the dataframe has the right columns"""
    df = make_issues_df_with_in_progress()
    result = calculate_cycle_time(df, COLS_WITH_IN_PROGRESS)
    assert list(result.columns) == ['sprint', 'cycle_time']


def test_cycle_time_values():
    """Check that the dataframe has the good values"""
    df = make_issues_df_with_in_progress()
    result = calculate_cycle_time(df, COLS_WITH_IN_PROGRESS)
    # Sprint 0 : (16 + 16 + 16) / 3 = 16.0 jours
    # Sprint 1 : 26 jours (SF-6 uniquement Done)
    assert list(result['cycle_time']) == [16.0, 26.0]


def test_cycle_time_row_count():
    """Check that the dataframe has the number of rows with sprints with done ticket."""
    df = make_issues_df_with_in_progress()
    result = calculate_cycle_time(df, COLS_WITH_IN_PROGRESS)
    assert len(result) == 2


def test_cycle_time_only_done():
    """Check that only done tickets are taken into account"""
    df = make_issues_df_with_in_progress()
    result = calculate_cycle_time(df, COLS_WITH_IN_PROGRESS)
    assert len(result) == 2


def test_calculate_average_cycle_time():
    """Check the value of average"""
    df = make_issues_df_with_in_progress()
    cycle_time = calculate_cycle_time(df, COLS_WITH_IN_PROGRESS)
    avg = calculate_average_cycle_time(cycle_time)
    assert avg == pytest.approx(21.0, abs=0.01)


def test_cycle_time_empty_df():
    """Check the behavior with empty data"""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'InProgressDate': pd.to_datetime([]),
        'Resolved': pd.to_datetime([]),
    })
    result = calculate_cycle_time(df, COLS_WITH_IN_PROGRESS)
    assert len(result) == 0