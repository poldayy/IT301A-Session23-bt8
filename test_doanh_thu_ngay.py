import time
from doanh_thu_ngay import build_prefix, period_total, answer_all

def test_sample_queries():
    revenue = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63]
    queries = [(1, 10), (3, 5), (7, 7), (1, 1), (10, 10)]
    expected = [
        "Ngày 1 đến 10: 550 triệu đồng",
        "Ngày 3 đến 5: 186 triệu đồng",
        "Ngày 7 đến 7: 47 triệu đồng",
        "Ngày 1 đến 1: 42 triệu đồng",
        "Ngày 10 đến 10: 63 triệu đồng",
    ]
    assert answer_all(revenue, queries) == expected

def test_single_days():
    revenue = [42, 38, 51]
    prefix = build_prefix(revenue)
    assert period_total(prefix, 1, 1) == 42
    assert period_total(prefix, 2, 2) == 38
    assert period_total(prefix, 3, 3) == 51

def test_adjacent_days():
    revenue = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63]
    assert answer_all(revenue, [(3, 4)]) == ["Ngày 3 đến 4: 111 triệu đồng"]

def test_empty_queries():
    revenue = [42, 38, 51]
    assert answer_all(revenue, []) == []

def test_large_input_performance():
    n = 20000
    revenue = [1] * n
    queries = [(1, n)] * n
    start = time.time()
    result = answer_all(revenue, queries)
    elapsed = time.time() - start
    assert len(result) == n
    assert result[0] == f"Ngày 1 đến {n}: {n} triệu đồng"
    assert elapsed < 1.0
