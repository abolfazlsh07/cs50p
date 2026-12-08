from .hello import hello


def test_default(capsys):
    hello()
    assert capsys.readouterr().out == "hello, world\n"


def test_name(capsys):
    hello("David")
    assert capsys.readouterr().out == "hello, David\n"