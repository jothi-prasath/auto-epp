"""
Shared pytest fixtures for auto-epp testing.

This module provides common fixtures and utilities for testing
the auto-epp AMD CPU energy performance manager.
"""

import os
import tempfile
import pytest
from unittest.mock import patch, mock_open, MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def mock_config_file():
    """Mock configuration file content."""
    return """# see available epp state by running: cat /sys/devices/system/cpu/cpu0/cpufreq/energy_performance_available_preferences
[Settings]
epp_state_for_AC=balance_performance
epp_state_for_BAT=power
"""


@pytest.fixture
def mock_root_user():
    """Mock root user privileges."""
    with patch('os.geteuid', return_value=0):
        yield


@pytest.fixture
def mock_non_root_user():
    """Mock non-root user."""
    with patch('os.geteuid', return_value=1000):
        yield


@pytest.fixture
def mock_amd_driver():
    """Mock AMD pstate-epp driver."""
    with patch('builtins.open', mock_open(read_data='amd-pstate-epp')):
        yield


@pytest.fixture
def mock_non_amd_driver():
    """Mock non-AMD driver."""
    with patch('builtins.open', mock_open(read_data='intel_pstate')):
        yield


@pytest.fixture
def mock_charging_state():
    """Mock system charging state (AC power)."""
    def mock_listdir(path):
        if path == "/sys/class/power_supply/":
            return ["AC0", "BAT0"]
        return []
    
    def mock_open_file(filename, mode='r'):
        if "/type" in filename and "AC0" in filename:
            return mock_open(read_data='Mains\n')()
        elif "/online" in filename and "AC0" in filename:
            return mock_open(read_data='1\n')()
        elif "/type" in filename and "BAT0" in filename:
            return mock_open(read_data='Battery\n')()
        elif "/status" in filename and "BAT0" in filename:
            return mock_open(read_data='Charging\n')()
        return mock_open()()
    
    with patch('os.listdir', side_effect=mock_listdir), \
         patch('builtins.open', side_effect=mock_open_file):
        yield


@pytest.fixture
def mock_battery_state():
    """Mock system on battery power."""
    def mock_listdir(path):
        if path == "/sys/class/power_supply/":
            return ["AC0", "BAT0"]
        return []
    
    def mock_open_file(filename, mode='r'):
        if "/type" in filename and "AC0" in filename:
            return mock_open(read_data='Mains\n')()
        elif "/online" in filename and "AC0" in filename:
            return mock_open(read_data='0\n')()
        elif "/type" in filename and "BAT0" in filename:
            return mock_open(read_data='Battery\n')()
        elif "/status" in filename and "BAT0" in filename:
            return mock_open(read_data='Discharging\n')()
        return mock_open()()
    
    with patch('os.listdir', side_effect=mock_listdir), \
         patch('builtins.open', side_effect=mock_open_file):
        yield


@pytest.fixture
def mock_cpu_count():
    """Mock CPU count."""
    with patch('os.cpu_count', return_value=8):
        yield


@pytest.fixture
def mock_sys_exit():
    """Mock system exit to prevent test termination."""
    with patch('sys.exit') as mock_exit:
        yield mock_exit


@pytest.fixture
def mock_config_parser():
    """Mock configparser for configuration testing."""
    mock_config = MagicMock()
    mock_config.get.side_effect = lambda section, key: {
        ('Settings', 'epp_state_for_AC'): 'balance_performance',
        ('Settings', 'epp_state_for_BAT'): 'power'
    }.get((section, key), 'default')
    
    with patch('configparser.ConfigParser', return_value=mock_config):
        yield mock_config


@pytest.fixture
def mock_file_operations():
    """Mock file operations for testing file I/O."""
    mock_files = {}
    
    def mock_open_with_tracking(filename, mode='r'):
        if 'w' in mode:
            mock_files[filename] = mock_open()()
            return mock_files[filename]
        return mock_open(read_data=mock_files.get(filename, ''))()
    
    with patch('builtins.open', side_effect=mock_open_with_tracking):
        yield mock_files