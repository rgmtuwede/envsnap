from envsnap.store import SnapshotStore

def test_save_and_load(tmp_path, monkeypatch):
    monkeypatch.setattr("envsnap.store.SNAP_DIR", tmp_path)
    s = SnapshotStore()
    s.save("test", {"FOO": "bar", "BAZ": "123"})
    env = s.load("test")
    assert env["FOO"] == "bar"
    assert env["BAZ"] == "123"

def test_list_all(tmp_path, monkeypatch):
    monkeypatch.setattr("envsnap.store.SNAP_DIR", tmp_path)
    s = SnapshotStore()
    s.save("a", {"X": "1"})
    s.save("b", {"Y": "2"})
    snaps = s.list_all()
    assert len(snaps) == 2
