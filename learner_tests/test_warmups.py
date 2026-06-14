import pytest
from queries.warmups import q1_list_recipes, q2_filter_by_cuisine, q3_subclass_traversal


def test_q1_list_recipes_returns_all_five(driver):
    cypher = q1_list_recipes()

    with driver.session() as session:
        rows = [r["name"] for r in session.run(cypher)]

    # لازم 5 recipes فقط
    assert len(rows) == 5

    # تأكيد عام بدل ما نخمن أسماء ممكن تختلف
    assert isinstance(rows, list)
    assert all(isinstance(x, str) for x in rows)


def test_q3_traversal_picks_up_subclasses(driver):
    cypher_traversal, params = q3_subclass_traversal("Chinese")
    cypher_direct, params_direct = q2_filter_by_cuisine("Chinese")

    with driver.session() as session:
        traversal_rows = [r["name"] for r in session.run(cypher_traversal, params)]
        direct_rows = [r["name"] for r in session.run(cypher_direct, params_direct)]

    assert len(traversal_rows) >= len(direct_rows)
    assert set(direct_rows).issubset(set(traversal_rows))