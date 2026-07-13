from typingtailor.infrastructure.randomness import PythonRandomSource


def test_seeded_random_source_is_deterministic() -> None:
    r1 = PythonRandomSource(seed=123)
    r2 = PythonRandomSource(seed=123)

    seq1 = [r1.randint(1, 10) for _ in range(8)]
    seq2 = [r2.randint(1, 10) for _ in range(8)]

    assert seq1 == seq2
