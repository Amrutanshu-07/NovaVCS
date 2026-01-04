# novavcs/diff.py

import difflib
from .history import get_head, read_commit, read_tree, read_blob


def diff_file(filepath: str):
    head = get_head()
    if not head:
        print("No commits yet")
        return

    commit = read_commit(head)
    tree = read_tree(commit["tree"])

    if filepath not in tree:
        print("File not tracked")
        return

    old_lines = read_blob(tree[filepath]).decode().splitlines()

    with open(filepath) as f:
        new_lines = f.read().splitlines()

    diff = difflib.unified_diff(
        old_lines,
        new_lines,
        lineterm=""
    )

    print("\n".join(diff))
