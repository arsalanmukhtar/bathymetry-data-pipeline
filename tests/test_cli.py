"""Tests for CLI functionality."""

import pytest
from bathy_pipeline.cli import main


def test_cli_help(capsys):
    """Test CLI help output."""
    with pytest.raises(SystemExit):
        main()
    captured = capsys.readouterr()
    assert "Bathymetry data processing pipeline" in captured.out