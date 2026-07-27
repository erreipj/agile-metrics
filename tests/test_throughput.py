import pandas as pd
import pytest
from src.throughput import calculate_throughput, avg_throughput
from tests.fixtures import make_issues_df

COLS = {
    'status': 'Status',
    'status_done_value': 'Done',
    'sprint': 'Sprint',
}

SPRINT_CONFIG = {
    'sprint_length_days': 14
}


def test_calculate_throughput_columns():
    """Check that the dataframe has the right columns"""
    df = make_issues_df()
    result = calculate_throughput(df, COLS, SPRINT_CONFIG)
    assert list(result.columns) == ['sprint', 'throughput']


def test_calculate_throughput_values():
    """Check that the dataframe has the right values"""
    df = make_issues_df()
    result = calculate_throughput(df, COLS, SPRINT_CONFIG)
    # Sprint 0 : 3 tickets Done / 14 jours * 7 = 1.5 tickets/semaine
    # Sprint 1 : 1 ticket Done / 14 jours * 7 = 0.5 tickets/semaine
    assert list(result['throughput']) == [1.5, 0.5]


def test_calculate_throughput_row_count():
    """Check that the number of rows matches the number of sprints"""
    df = make_issues_df()
    result = calculate_throughput(df, COLS, SPRINT_CONFIG)
    assert len(result) == 2


def test_calculate_throughput_only_done():
    """Check that only done tickets are taken into account"""
    df = make_issues_df()
    result = calculate_throughput(df, COLS, SPRINT_CONFIG)
    # Sprint 0 : 3 Done = 1.5/semaine
    # Sprint 1 : 1 Done = 0.5/semaine
    # SF-4 (In Progress) et SF-5 (Testing) ne doivent pas être comptés
    sprint0 = result[result['sprint'] == 'SCRUM Sprint 0']['throughput'].values[0]
    sprint1 = result[result['sprint'] == 'SCRUM Sprint 1']['throughput'].values[0]
    assert sprint0 == 1.5
    assert sprint1 == 0.5


def test_calculate_average_throughput():
    """Check that the average value is correct"""
    df = make_issues_df()
    df_throughput = calculate_throughput(df, COLS, SPRINT_CONFIG)
    avg = avg_throughput(df_throughput)
    assert avg == pytest.approx(1.0, abs=0.01)


def test_calculate_throughput_empty_df():
    """Check behavior with empty data"""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'story_points': []
    })
    result = calculate_throughput(df, COLS, SPRINT_CONFIG)
    assert len(result) == 0