from bank import value


def test_hello():
    assert value("hello") == 0
    assert value("HELLO") == 0


def test_starts_with_h():
    assert value("howdy") == 20
    assert value("hey") == 20


def test_other_greetings():
    assert value("good morning") == 100
    assert value("what's up") == 100
