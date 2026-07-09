import os

def test_data_directory_exists():
    """Verify that the raw data directory is structured correctly."""
    assert os.path.exists('data/raw/') or os.path.exists('../data/raw/'), "Data directory structure is missing!"

def test_notebooks_exist():
    """Verify that the EDA notebooks exist."""
    assert os.path.exists('notebooks/eda-fraud-data.ipynb'), "eda-fraud-data notebook is missing!"
    assert os.path.exists('notebooks/eda-creditcard.ipynb'), "eda-creditcard notebook is missing!"# tests/test_pipeline.py
import os

def test_data_directory_exists():
    """Verify that the raw data directory is structured correctly."""
    assert os.path.exists('data/raw/') or os.path.exists('../data/raw/'), "Data directory structure is missing!"

def test_notebooks_exist():
    """Verify that the EDA notebooks exist."""
    assert os.path.exists('notebooks/eda-fraud-data.ipynb'), "eda-fraud-data notebook is missing!"
    assert os.path.exists('notebooks/eda-creditcard.ipynb'), "eda-creditcard notebook is missing!"
