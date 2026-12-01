from task_3_middle import is_prime


def test_prime_numbers():
    assert is_prime(2)
    assert is_prime(7)
    assert is_prime(13)


def test_composite_numbers():
    assert not is_prime(4)
    assert not is_prime(9)
    assert not is_prime(15)


def test_numbers_less_than_two():
    assert not is_prime(0)
    assert not is_prime(1)
    assert not is_prime(-5)