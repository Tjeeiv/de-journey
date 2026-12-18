
import pandas as pd
import pytest
from chunk_Avg import chunked_average


def test_true_average_across_chunk_sizes(tmp_path):
 
    data = {
        "test_name": ["A", "A", "B", "B", "A"],
        "result_value": [10, 20, 30, 40, 30]
    }

    df = pd.DataFrame(data)

    path = tmp_path / "test_data.csv"
    df.to_csv(path, index=False)

    expected = {
        "A": 20.0,
        "B": 35.0
    }

    result_2 = chunked_average(path, chunk_size=2)
    result_1000 = chunked_average(path, chunk_size=1000)

    assert result_2 == pytest.approx(expected)
    assert result_1000 == pytest.approx(expected)


def test_missing_value_is_ignored(tmp_path):
 
    data = {
        "test_name": ["A", "A", "B", "B", "A", "A"],
        "result_value": [10, 20, 30, 40, 30, None]
    }

    df = pd.DataFrame(data)

    path = tmp_path / "test_missing.csv"
    df.to_csv(path, index=False)

    expected = {
        "A": 20.0,
        "B": 35.0
    }

    result_2 = chunked_average(path, chunk_size=2)
    result_1000 = chunked_average(path, chunk_size=1000)

    assert result_2 == pytest.approx(expected)
    assert result_1000 == pytest.approx(expected)
