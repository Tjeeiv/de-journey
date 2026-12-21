import pytest
from valid_iso import is_valid_iso_timestamp  #, is_valid_iso_timestamp1


def test_valid_timestamp():
    assert is_valid_iso_timestamp("2026-01-09 10:00:00")


def test_invalid_single_digit_date():
    assert not is_valid_iso_timestamp("2026-1-9 10:00:00")


def test_invalid_date_format():
    assert not is_valid_iso_timestamp("09/01/2026")


def test_empty_string():
    assert not is_valid_iso_timestamp("")


def test_none():
    assert not is_valid_iso_timestamp(None)


def test_invalid_calendar_date():
    assert not is_valid_iso_timestamp("2026-02-30 10:00:00")


def test_iso_t_separator():
    assert not is_valid_iso_timestamp("2026-01-09T10:00:00")


def test_date_only():
    assert not is_valid_iso_timestamp("2026-01-09")


def test_compact_date():
    assert not is_valid_iso_timestamp("20260109")



# def test_iso_t_separator1():
#     assert not is_valid_iso_timestamp1("2026-01-09T10:00:00")


# def test_date_only1():
#     assert not is_valid_iso_timestamp1("2026-01-09")


# def test_compact_date1():
#     assert not is_valid_iso_timestamp1("20260109")