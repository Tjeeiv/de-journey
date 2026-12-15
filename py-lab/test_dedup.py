from dedup import deduplicate

def test_exact_duplicate():
    data = [
        {"subject_id": 1, "test_name": "Sugar",
         "visit_date": "2026-01-10", "result_value": 120,
         "load_ts": "2026-01-10 10:00:00"},

        {"subject_id": 1, "test_name": "Sugar",
         "visit_date": "2026-01-10", "result_value": 120,
         "load_ts": "2026-01-10 10:00:00"}
    ]

    result= deduplicate(data)
    assert len(result) == 1

def test_correction():
    data = [
        {"subject_id": 1, "test_name": "Sugar",
         "visit_date": "2026-01-10", "result_value": 120,
         "load_ts": "2026-01-10 10:00:00"},

        {"subject_id": 1, "test_name": "Sugar",
         "visit_date": "2026-01-10", "result_value": 150,
         "load_ts": "2026-01-10 12:00:00"}
    ]

    result = deduplicate(data)
    assert len(result) == 1
    assert result[0]["result_value"] == 150

def test_two_different_visits():
    data = [
        {"subject_id": 1, "test_name": "Sugar",
         "visit_date": "2026-01-10", "result_value": 120,
         "load_ts": "2026-01-10 10:00:00"},

        {"subject_id": 1, "test_name": "Sugar",
         "visit_date": "2026-01-15", "result_value": 140,
         "load_ts": "2026-01-15 10:00:00"}
    ]

    result = deduplicate(data)
    assert len(result) == 2

def test_empty_list():
    data = []

    result = deduplicate(data)
    assert result == []

 