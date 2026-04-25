"""
conftest.py
-----------
Shared pytest fixtures for the Cleanix test suite.
"""
from __future__ import annotations

import pandas as pd
import pytest

from cleanix import CleaningConfig, Report


@pytest.fixture
def sample_messy_df() -> pd.DataFrame:
    """A realistic messy DataFrame for integration tests."""
    return pd.DataFrame(
        {
            "employee_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 3, 5],
            "age":    [25, 30, None, 35, 30, 25, 200, 28, None, 22, 35, 30],
            "salary": ["50000", "60000", "55000", None, "60000", "50000",
                       "70000", "52000", "48000", "45000", "55000", "60000"],
            "gender": ["M", "F", "M", "F", "F", "M", "M", "F", "M", "F", "M", "F"],
            "join_date": ["2020-01-15", "2019-03-22", "2021-06-01", "2020-11-30",
                          "2019-03-22", "2020-01-15", "2022-04-10", "2021-08-19",
                          "2023-01-01", "2022-12-15", "2021-06-01", "2019-03-22"],
            "notes": [None] * 12,
            "dept":  ["Eng", "HR", "Eng", "Sales", "HR", "Eng",
                      "Sales", "HR", "Eng", "HR", "Eng", "HR"],
        }
    )


@pytest.fixture
def clean_df() -> pd.DataFrame:
    """A clean DataFrame with no issues."""
    return pd.DataFrame(
        {
            "id":     [1, 2, 3, 4, 5],
            "name":   ["Alice", "Bob", "Charlie", "Diana", "Eve"],
            "score":  [85.5, 92.0, 78.5, 96.0, 88.5],
            "active": [True, False, True, True, False],
        }
    )


@pytest.fixture
def fresh_report() -> Report:
    return Report()


@pytest.fixture
def default_config() -> CleaningConfig:
    return CleaningConfig()


@pytest.fixture
def custom_config() -> CleaningConfig:
    return CleaningConfig(
        missing_drop_threshold=0.3,
        numeric_conversion_threshold=0.7,
        outlier_iqr_factor=2.0,
        verbose=True,
    )
