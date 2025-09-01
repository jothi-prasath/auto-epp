#!/usr/bin/env python3
"""
auto-epp: AMD CPU Energy Performance Preference Manager

A Python script that manages the energy performance preferences (EPP) 
of your AMD CPU using the AMD-Pstate driver.
"""

from .main import main

__version__ = "0.1.0"
__all__ = ["main"]