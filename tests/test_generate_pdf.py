import os
from src.generate_pdf import generate_pdf

RESULTS = {
    'velocity_avg': 42.3,
    'cycle_time_avg': 5.2,
    'lead_time_avg': 8.1,
    'completion_rate_avg': 87.5,
    'wip_avg': 6.4,
    'throughput_avg': 9.0,
    'monte_carlo_p50': 6,
    'monte_carlo_p85': 8,
    'monte_carlo_p95': 10,
    'backlog_size': 50,
}

RESULTS_NO_CYCLE_TIME = {**RESULTS, 'cycle_time_avg': None}


def test_generate_pdf_creates_file(tmp_path):
    """Check that a PDF file is created in the given folder."""
    generate_pdf(RESULTS, str(tmp_path))
    assert os.path.exists(tmp_path / 'report.pdf')


def test_generate_pdf_returns_path(tmp_path):
    """Check that the returned path matches the generated file."""
    pdf_path = generate_pdf(RESULTS, str(tmp_path))
    assert pdf_path == os.path.join(str(tmp_path), 'report.pdf')


def test_generate_pdf_valid_pdf_header(tmp_path):
    """Check that the generated file is a valid PDF (starts with %PDF)."""
    generate_pdf(RESULTS, str(tmp_path))
    with open(tmp_path / 'report.pdf', 'rb') as f:
        header = f.read(4)
    assert header == b'%PDF'


def test_generate_pdf_no_cycle_time(tmp_path):
    """Check that generation does not crash when cycle_time_avg is None."""
    generate_pdf(RESULTS_NO_CYCLE_TIME, str(tmp_path))
    assert os.path.exists(tmp_path / 'report.pdf')


def test_generate_pdf_missing_charts_does_not_crash(tmp_path):
    """Check that generation succeeds even when chart PNGs are missing."""
    pdf_path = generate_pdf(RESULTS, str(tmp_path))
    assert os.path.exists(pdf_path)