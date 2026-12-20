import pytest
from unit_conversion import convert_units

def test_glucose_conversion():
    assert convert_units(
        "Glucose", 100, "mg/dL", "mmol/L"
    ) == pytest.approx(5.55)


def test_cholesterol_conversion():
    assert convert_units(
        "Cholesterol", 200, "mg/dL", "mmol/L"
    ) == pytest.approx(5.172)


def test_creatinine_conversion():
    assert convert_units(
        "Creatinine", 1, "mg/dL", "µmol/L"
    ) == pytest.approx(88.4)


def test_same_unit():
    assert convert_units(
        "Glucose", 100, "mg/dL", "mg/dL"
    ) == 100


def test_none_value():
    assert convert_units(
        "Glucose", None, "mg/dL", "mmol/L"
    ) is None


def test_unknown_conversion():
    with pytest.raises(ValueError):
        convert_units("ALT", 40, "U/L", "mmol/L")


def test_creatinine_invalid_unit_format():
    with pytest.raises(ValueError):
        convert_units(
            "Creatinine", 1, "mg/dl", "umol/L"
        )

def test_creatinine_invalid_unit_format():
    assert convert_units(
        "Creatinine", 1, "mg/dl", "umol/L"
    ) == pytest.approx(88.4)


def test_unlisted_unit_spelling():
    with pytest.raises(ValueError):
        convert_units(
            "Creatinine", 1, "MG/DL", "µmol/L"
        )