from .utils import repo_path


def read_index():
    index_file = repo_path("index")
    if not index_file.exists():
        return {}

    entries = {}
    for line in index_file.read_text().splitlines():
        path, oid = line.split(" ", 1)
        entries[path] = oid
    return entries


def write_index(index: dict):
    repo_path("index").write_text(
        "\n".join(f"{k} {v}" for k, v in index.items())
    )


def add_file(filepath: str, oid: str):
    index = read_index()
    index[filepath] = oid
    write_index(index)


def clear_index():
    index_file = repo_path("index")
    if index_file.exists():
        index_file.unlink()
