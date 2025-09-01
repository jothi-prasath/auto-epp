"""
Validation tests to ensure the testing infrastructure is set up correctly.

These tests verify that pytest, coverage, and all fixtures work as expected.
"""

import pytest
import sys
from unittest.mock import patch


def test_pytest_is_working():
    """Basic test to verify pytest is functioning."""
    assert True


def test_import_auto_epp_module():
    """Test that the auto_epp module can be imported."""
    import auto_epp
    assert auto_epp.__version__ == "0.1.0"
    assert hasattr(auto_epp, 'main')


def test_fixtures_are_working(temp_dir, mock_config_file):
    """Test that pytest fixtures are working correctly."""
    assert temp_dir is not None
    assert len(temp_dir) > 0
    assert "[Settings]" in mock_config_file
    assert "epp_state_for_AC" in mock_config_file


@pytest.mark.unit
def test_unit_marker():
    """Test that unit marker works."""
    assert True


@pytest.mark.integration  
def test_integration_marker():
    """Test that integration marker works."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test that slow marker works."""
    assert True


def test_mock_fixtures(mock_root_user, mock_amd_driver):
    """Test that mock fixtures work correctly."""
    import os
    
    # Test root user mock
    assert os.geteuid() == 0
    
    # Test AMD driver mock (file read mocking)
    with open('/sys/devices/system/cpu/cpu0/cpufreq/scaling_driver') as f:
        content = f.read()
        assert 'amd-pstate-epp' in content


def test_coverage_integration():
    """Test that coverage measurement is working."""
    from auto_epp.main import CONFIG_FILE
    assert CONFIG_FILE == "/etc/auto-epp.conf"


def test_pytest_mock_dependency():
    """Test that pytest-mock is available."""
    try:
        import pytest_mock
        assert pytest_mock is not None
    except ImportError:
        pytest.fail("pytest-mock should be available")