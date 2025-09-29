"""
Pytest configuration file for the Drawing Detail Extraction project.
This file ensures that the root directory is in the Python path for all tests.
"""
import sys
import os

# Add the project root directory to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)
