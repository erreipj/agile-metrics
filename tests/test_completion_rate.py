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
    """Check that the dataframe has the right columns"""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    assert list(result.columns) == ['sprint', 'completion_rate']


def test_calculate_completion_rate_values():
    """Check that the values are correct"""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    # Sprint 0 : 3 Done sur 3 total = 100%
    # Sprint 1 : 1 Done sur 3 total = 33.3%
    assert list(result['completion_rate']) == [100.0, 33.3]


def test_calculate_completion_rate_row_count():
    """Check that the number of rows matches the number of sprint"""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    assert len(result) == 2


def test_calculate_completion_rate_only_done():
    """Check that only done ticket are taken into account in the numerator"""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    # Sprint 1 a 2 tickets non Done (In Progress + Testing)
    sprint1 = result[result['sprint'] == 'SCRUM Sprint 1']['completion_rate'].values[0]
    assert sprint1 < 100.0


def test_calculate_completion_rate_perfect_sprint():
    """Check the case of a 100% done sprint"""
    df = make_issues_df()
    result = calculate_completion_rate(df, COLS)
    sprint0 = result[result['sprint'] == 'SCRUM Sprint 0']['completion_rate'].values[0]
    assert sprint0 == 100.0


def test_calculate_average_completion_rate():
    """Check that the average is correct"""
    df = make_issues_df()
    completion = calculate_completion_rate(df, COLS)
    avg = calculate_average_completion_rate(completion)
    assert avg == pytest.approx(66.65, abs=0.01)


def test_calculate_completion_rate_empty_df():
    """Check the behavior with no data"""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'story_points': []
    })
    result = calculate_completion_rate(df, COLS)
    assert len(result) == 0