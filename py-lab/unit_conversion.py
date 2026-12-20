
CONVERSION_FACTORS = {
    ("Glucose", "mg/dL", "mmol/L"): 0.0555,
    ("Cholesterol", "mg/dL", "mmol/L"): 0.02586,
    ("Creatinine", "mg/dL", "µmol/L"): 88.4,
}

UNIT_ALIASES = {
    "mg/dl": "mg/dL",
    "umol/L": "µmol/L",
    "μmol/L": "µmol/L",
}


def convert_units(test_name, value, from_unit, to_unit):

    if value is None:
        return None

    # Normalize units before comparing
    from_unit = UNIT_ALIASES.get(from_unit, from_unit)
    to_unit = UNIT_ALIASES.get(to_unit, to_unit)

    if from_unit == to_unit:
        return value

    key = (test_name, from_unit, to_unit)

    if key not in CONVERSION_FACTORS:
        raise ValueError(
            f"Unknown conversion: {test_name} "
            f"from {from_unit} to {to_unit}"
        )

    return value * CONVERSION_FACTORS[key]
