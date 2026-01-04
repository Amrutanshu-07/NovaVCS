import os
from .utils import repo_path, compress
from .objects import Blob


def init_repo():
    repo_path("objects").mkdir(parents=True, exist_ok=True)
    repo_path("refs").mkdir(parents=True, exist_ok=True)

    head = repo_path("HEAD")
    if not head.exists():
        head.write_text("ref: refs/main")

    print("Initialized empty NovaVCS repository")


def write_object(obj):
    oid = obj.oid()
    path = repo_path("objects", oid)
    if not path.exists():
        path.write_bytes(compress(obj.serialize()))
    return oid


def hash_file(filepath: str) -> str:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"nova: pathspec '{filepath}' did not match any files")

    if os.path.isdir(filepath):
        raise IsADirectoryError(f"nova: '{filepath}' is a directory")

    with open(filepath, "rb") as f:
        data = f.read()

    return write_object(Blob(data))
