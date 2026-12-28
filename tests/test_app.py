"""Run with:  python -m pytest -v"""
from unittest.mock import patch

import pandas as pd
import pytest
import requests

import fetch_data
from app_model.country_data import CountryData
from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, load_csv, update_record
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user


@pytest.fixture
def conn(tmp_path):
    """A throwaway database for each test, so the real one is never touched."""
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    csv = tmp_path / "data.csv"
    csv.write_text("country,continent,cases\nIndia,Asia,100\nFrance,Europe,50\n")
    load_csv(conn, csv)
    yield conn
    conn.close()


def sample():
    return CountryData(pd.DataFrame({
        "continent": ["Asia", "Asia", "Europe"],
        "cases": [10.0, 30.0, 50.0],
    }))


def test_password_is_hashed(conn):
    register_user(conn, "sam", "password123")
    assert get_user(conn, "sam")[2] != "password123"


def test_login_right_and_wrong_password(conn):
    register_user(conn, "sam", "password123")
    assert login_user(conn, "sam", "password123")[0]
    assert not login_user(conn, "sam", "wrongpass1")[0]


def test_duplicate_username_ignores_case(conn):
    register_user(conn, "sam", "password123")
    assert not register_user(conn, "SAM", "password123")[0]


def test_password_length_edge(conn):
    assert not register_user(conn, "a", "1234567")[0]
    assert register_user(conn, "b", "12345678")[0]


def test_add_update_delete_record(conn):
    add_record(conn, {"country": "Japan", "continent": "Asia", "cases": 7})
    assert len(get_all_records(conn)) == 3
    assert update_record(conn, 3, "cases", 9) == 1
    assert get_all_records(conn).iloc[2]["cases"] == 9
    assert delete_record(conn, 3) == 1
    assert len(get_all_records(conn)) == 2


def test_unknown_column_is_rejected(conn):
    with pytest.raises(ValueError):
        update_record(conn, 1, "cases = 0 --", 1)


def test_tidy_data_drops_missing_rows():
    row = {name: 1 for name in fetch_data.KEEP}
    df = pd.DataFrame([row, {**row, "cases": None}])
    assert len(fetch_data.tidy_data(df)) == 1


def test_get_data_returns_none_when_api_fails():
    with patch("fetch_data.requests.get", side_effect=requests.ConnectionError):
        assert fetch_data.get_data("http://example.com", {}) is None


def test_class_filter_and_count():
    assert sample().filter("continent", ["Asia"], "cases").count() == 2


def test_class_top_group():
    assert sample().top_group("continent", "cases") == "Europe"


def test_class_top_group_when_empty():
    empty = sample().filter("continent", [], "cases")
    assert empty.top_group("continent", "cases") is None
