
import pytest
from datetime import date
from filename import parse_lab_filename


def test_valid_with_version():
    assert parse_lab_filename("labs_STUDY01_SITE205_20260109_v2.csv") == {
        "study": "STUDY01",
        "site": "SITE205",
        "file_date": date(2026, 1, 9),
        "version": 2,
    }


def test_wrong_prefix_raises():
    with pytest.raises(ValueError):
        parse_lab_filename("vitals_STUDY01_SITE205_20260109.csv")


def test_valid_without_version():
    assert parse_lab_filename("labs_STUDY01_SITE205_20260109.csv") == {
        "study": "STUDY01",
        "site": "SITE205",
        "file_date": date(2026, 1, 9),
        "version": 1,
    }


def test_bad_date_raises():
    with pytest.raises(ValueError):
        parse_lab_filename("labs_STUDY01_SITE205_20260230.csv")


def test_wrong_extension_raises():
    with pytest.raises(ValueError):
        parse_lab_filename("labs_STUDY01_SITE205_20260109.xlsx")


def test_missing_part_raises():
    with pytest.raises(ValueError):
        parse_lab_filename("labs_STUDY01_20260109.csv")
