from working import shorten


def test_shorten():
    assert shorten("This is um a test") == "This is a test"
    assert shorten("Um, thanks for the album.") == ", thanks for the album."