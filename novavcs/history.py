# novavcs/history.py

import json
from .utils import repo_path, decompress


def get_head():
    head = repo_path("HEAD").read_text()
    ref = head.split(": ")[1]
    ref_path = repo_path(ref)
    return ref_path.read_text() if ref_path.exists() else None


def update_head(oid: str):
    ref = repo_path("HEAD").read_text().split(": ")[1]
    repo_path(ref).write_text(oid)


def read_object_raw(oid: str):
    """
    Returns (object_type, raw_data_bytes)
    """
    raw = decompress(repo_path("objects", oid).read_bytes())
    header, data = raw.split(b"\0", 1)
    obj_type = header.split(b" ", 1)[0].decode()
    return obj_type, data


def read_blob(oid: str) -> bytes:
    obj_type, data = read_object_raw(oid)
    if obj_type != "blob":
        raise RuntimeError(f"Object {oid} is not a blob")
    return data


def read_tree(oid: str) -> dict:
    obj_type, data = read_object_raw(oid)
    if obj_type != "tree":
        raise RuntimeError(f"Object {oid} is not a tree")
    return json.loads(data.decode())


def read_commit(oid: str) -> dict:
    obj_type, data = read_object_raw(oid)
    if obj_type != "commit":
        raise RuntimeError(f"Object {oid} is not a commit")
    return json.loads(data.decode())


def log():
    oid = get_head()
    while oid:
        try:
            commit = read_commit(oid)
        except Exception:
            # Stop traversal if object is not a valid commit
            break

        print(f"\ncommit {oid}")
        print(commit["message"])

        oid = commit["parent"]


def checkout(oid: str):
    commit = read_commit(oid)
    tree = read_tree(commit["tree"])

    for path, blob_oid in tree.items():
        data = read_blob(blob_oid)
        with open(path, "wb") as f:
            f.write(data)

    update_head(oid)
    print(f"Checked out {oid}")
