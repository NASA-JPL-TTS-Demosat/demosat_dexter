"""
Test file for demosat_dexter that runs core Dexter tests.

This imports and runs the base Dexter test suite to ensure
demosat_dexter is compatible with the core Dexter framework.
"""
import pytest
import sys
from pathlib import Path

def test_run_dexter_tests():
    """
    Run the core Dexter test suite using pytest programmatically.
    """
    # Get the dexter test directory path
    import tts_dexter.test
    test_dir = Path(tts_dexter.test.__file__).parent
    
    # Run pytest on the dexter test directory
    exit_code = pytest.main([str(test_dir), '-v'])
    
    # Assert that all tests passed
    assert exit_code == 0, f"Dexter core tests failed with exit code {exit_code}. See Dexter unit test outputs for more information."
