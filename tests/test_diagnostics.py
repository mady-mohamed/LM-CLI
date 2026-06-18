from lms_cli.core.diagnostics import run_diagnostics


def test_run_diagnostics_reports_ok():
    assert run_diagnostics() == {"status": "ok"}
