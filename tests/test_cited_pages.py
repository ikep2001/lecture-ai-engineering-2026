import pytest

from app.gate import check_answer


@pytest.mark.parametrize("answer, expected", [
    ("固定します（第2回・PDF p.52）", True),
    ("固定します（第2回・PDF p.99）", False),
    ("第2回 PDF p.51, p.52", True),
    ("第2回・PDF p.52, p.99", False),
    ("第2回・PDF p.52、p.99", False),
    ("第2回・PDF p.52と第3回・PDF p.12", True),
    ("第2回・PDF p.52と第3回・PDF p.51", False),
    ("出典なし", False),
])
def test_cited_pages(answer, expected):
    hits = {(2, 51), (2, 52), (3, 12)}
    checks = check_answer(answer, ["search_materials"], [], 2, hits)
    assert checks["cited_pages"] is expected
