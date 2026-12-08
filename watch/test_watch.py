from watch import parse


def test_parse():
    assert parse('<iframe src="https://www.youtube.com/embed/xvFZjo5PgG0"></iframe>') == "https://youtu.be/xvFZjo5PgG0"
    assert parse('<iframe src="https://youtu.be/xvFZjo5PgG0"></iframe>') == "https://youtu.be/xvFZjo5PgG0"
    assert parse('<iframe src="https://example.com/video"></iframe>') is None
    assert parse('<iframe src="https://notyoutube.com/embed/video"></iframe>') is None