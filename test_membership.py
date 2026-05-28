import pytest
import pandas as pd
import os

def test_csv_exists():
    assert os.path.exists("membership_data.csv")

def test_csv_not_empty():
    df = pd.read_csv("membership_data.csv")
    assert not df.empty

def test_required_columns():
    df = pd.read_csv("membership_data.csv")

    required_columns = [
        "membership_type",
        "member_count",
        "total_members",
        "fetched_at"
    ]

    for col in required_columns:
        assert col in df.columns