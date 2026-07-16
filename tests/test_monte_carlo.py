import numpy as np
import pandas as pd
import pytest
from src.monte_carlo import calculate_monte_carlo, calculate_percentile
from tests.fixtures import make_sprint_df

MC_CONFIG = {
    'backlog_size': 50,
    'simulations': 1000
}

COLS = {
    'completed_issues_count': 'completedIssuesCount'
}

def test_monte_carlo_returns_array():
    """Vérifie que le résultat est bien un array numpy."""
    df = make_sprint_df()
    result = calculate_monte_carlo(df, COLS, MC_CONFIG)
    assert isinstance(result, np.ndarray)


def test_monte_carlo_correct_number_of_simulations():
    """Vérifie que le nombre de simulations correspond à la config."""
    df = make_sprint_df()
    result = calculate_monte_carlo(df, COLS, MC_CONFIG)
    assert len(result) == MC_CONFIG['simulations']


def test_monte_carlo_positive_sprints():
    """Vérifie que toutes les simulations donnent un nombre de sprints positif."""
    df = make_sprint_df()
    result = calculate_monte_carlo(df, COLS, MC_CONFIG)
    assert all(result > 0)


def test_monte_carlo_integer_sprints():
    """Vérifie que les sprints sont des entiers."""
    df = make_sprint_df()
    result = calculate_monte_carlo(df, COLS, MC_CONFIG)
    assert result.dtype in [np.int32, np.int64, int]


def test_monte_carlo_seed_reproducibility():
    """Vérifie que le résultat est reproductible avec une graine fixe."""
    df = make_sprint_df()
    np.random.seed(42)
    result1 = calculate_monte_carlo(df, COLS, MC_CONFIG)
    np.random.seed(42)
    result2 = calculate_monte_carlo(df, COLS, MC_CONFIG)
    assert np.array_equal(result1, result2)


def test_percentile_order():
    """Vérifie que p50 <= p85 <= p95."""
    df = make_sprint_df()
    result = calculate_monte_carlo(df, COLS, MC_CONFIG)
    p50, p85, p95 = calculate_percentile(result)
    assert p50 <= p85 <= p95


def test_percentile_positive_values():
    """Vérifie que tous les percentiles sont positifs."""
    df = make_sprint_df()
    result = calculate_monte_carlo(df, COLS, MC_CONFIG)
    p50, p85, p95 = calculate_percentile(result)
    assert p50 > 0
    assert p85 > 0
    assert p95 > 0


def test_percentile_returns_integers():
    """Vérifie que les percentiles sont des entiers."""
    df = make_sprint_df()
    result = calculate_monte_carlo(df, COLS, MC_CONFIG)
    p50, p85, p95 = calculate_percentile(result)
    assert isinstance(p50, int)
    assert isinstance(p85, int)
    assert isinstance(p95, int)


def test_percentile_known_values():
    """Vérifie les percentiles sur un array connu."""
    sprints_needed = np.array([1, 2, 2, 3, 3, 3, 4, 4, 5, 10])
    p50, p85, p95 = calculate_percentile(sprints_needed)
    assert p50 == 3
    assert p85 == 4
    assert p95 == 7