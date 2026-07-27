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
    """Check that the dataframe has the right columns"""
    df = make_issues_df()
    result = work_in_progress(df, COLS)
    assert list(result.columns) == ['sprint', 'wip']


def test_calculate_wip_values():
    """Check that the dataframe has the right values"""
    df = make_issues_df()
    result = work_in_progress(df, COLS)
    # Sprint 0 : 0 tickets non Done
    # Sprint 1 : 2 tickets non Done (SF-4 In Progress + SF-5 Testing)
    assert list(result['wip']) == [2]


def test_calculate_wip_row_count():
    """Check that the number of rows match the number of sprint with tickets undone"""
    df = make_issues_df()
    result = work_in_progress(df, COLS)
    assert len(result) == 1


def test_calculate_wip_excludes_done():
    """Check that only done tickets are counted"""
    df = make_issues_df()
    result = work_in_progress(df, COLS)
    # Sprint 1 a 2 tickets non Done
    sprint1 = result[result['sprint'] == 'SCRUM Sprint 1']['wip'].values[0]
    assert sprint1 == 2


def test_calculate_average_wip():
    """Check the average value"""
    df = make_issues_df()
    wip = work_in_progress(df, COLS)
    avg = avg_work_in_progress(wip)
    assert avg == pytest.approx(2.0, abs=0.01)


def test_calculate_wip_empty_df():
    """Check behavior with empty data"""
    df = pd.DataFrame({
        'Status': [],
        'Sprint': [],
        'story_points': []
    })
    result = work_in_progress(df, COLS)
    assert len(result) == 0