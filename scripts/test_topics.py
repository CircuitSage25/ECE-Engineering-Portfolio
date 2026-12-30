"""Test topic writes against an in-memory GitHub API stand-in."""
from contextlib import redirect_stdout
from io import StringIO
from topics import OWNER, TOPICS, sync, merged


def test_sync():
    state = {f"repos/{OWNER}/{name}/topics": ["existing"] for name in TOPICS}
    writes = []
    user = "other-account"

    def request(path, payload=None):
        if path == "user":
            return {"login": user}
        if payload is not None:
            writes.append(path)
            state[path] = payload["names"]
        return {"names": state[path][:]}

    try:
        sync(True, request)
    except SystemExit:
        pass
    else:
        raise AssertionError("Accepted the wrong account")
    assert not writes
    user = OWNER
    with redirect_stdout(StringIO()):
        sync(False, request)
        assert not writes
        sync(True, request)
        assert set(writes) == set(state)
        sync(True, request)
        assert len(writes) == len(TOPICS)
    for name, wanted in TOPICS.items():
        assert set(state[f"repos/{OWNER}/{name}/topics"]) == {"existing", *wanted.split()}
    try:
        merged([f"topic-{i}" for i in range(20)], "overflow")
    except ValueError:
        pass
    else:
        raise AssertionError("Failed to enforce GitHub topic limit")
    print("PASS account, dry run, additions, preservation, topic cap and repeat run")


if __name__ == "__main__":
    test_sync()
