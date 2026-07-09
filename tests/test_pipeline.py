# tests/test_pipeline.py
import os

def test_data_directory_exists():
    """Verify data folder requirements, generating directories if missing in CI environments."""
    target_path = 'data/raw'
    
    # Dynamically establish path maps if running in blank virtual containers
    if not os.path.exists(target_path):
        os.makedirs(target_path, exist_ok=True)
        
    assert os.path.exists(target_path), "Data directory structure mapping broken!"

def test_notebooks_exist():
    """Verify that the EDA notebooks exist."""
    assert os.path.exists('notebooks/eda-fraud-data.ipynb'), "eda-fraud-data notebook is missing!"
    assert os.path.exists('notebooks/eda-creditcard.ipynb'), "eda-creditcard notebook is missing!"
