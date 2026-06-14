"""SPARQL -> Cypher Translation Task.

Each function returns a Cypher **string** whose executed result is
equivalent to the corresponding W9A SPARQL query.
"""


def q1() -> str:
    """Return all (book, title) pairs."""
    return """
    MATCH (b:Book)
    RETURN b.id AS book, b.title AS title
    """


def q2() -> str:
    """Return books with year > 2010."""
    return """
    MATCH (b:Book)
    WHERE b.year > 2010
    RETURN b.id AS book, b.year AS year
    """


def q3() -> str:
    """Return (book, author_name) pairs."""
    return """
    MATCH (b:Book)-[:AUTHORED_BY]->(a:Author)
    RETURN b.id AS book, a.name AS author_name
    """


def q4() -> str:
    """Return (book, topic) with OPTIONAL match."""
    return """
    MATCH (b:Book)
    OPTIONAL MATCH (b)-[:ON_TOPIC]->(t:Topic)
    RETURN b.id AS book, t.name AS topic
    """


def q5() -> str:
    """Return TRUE if any book has >1 author."""
    return """
    MATCH (b:Book)-[:AUTHORED_BY]->(a:Author)
    WITH b, count(a) AS cnt
    WHERE cnt > 1
    RETURN count(b) > 0 AS result
    """