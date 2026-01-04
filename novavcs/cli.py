import sys
from .core import init_repo, hash_file, write_object
from .objects import Commit, Tree
from .index import add_file, read_index, clear_index
from .history import update_head, log, checkout
from .branches import create_branch, list_branches, switch_branch
from .diff import diff_file


def run():
    args = sys.argv[1:]
    if not args:
        print("nova <command>")
        return

    cmd = args[0]

    if cmd == "init":
        init_repo()

    elif cmd == "add":
        oid = hash_file(args[1])
        add_file(args[1], oid)
        print(f"Added {args[1]}")

    elif cmd == "status":
        index = read_index()
        if not index:
            print("Nothing staged")
        else:
            print("Staged:")
            for f in index:
                print(f"  {f}")

    elif cmd == "commit":
        index = read_index()
        if not index:
            print("Nothing to commit")
            return

        tree_oid = write_object(Tree(index))
        parent = update_head.__globals__["get_head"]()
        commit_oid = write_object(Commit(args[1], tree_oid, parent))

        update_head(commit_oid)
        clear_index()
        print(f"Committed {commit_oid}")

    elif cmd == "log":
        log()

    elif cmd == "checkout":
        checkout(args[1])

    elif cmd == "branch":
        create_branch(args[1])

    elif cmd == "branches":
        list_branches()

    elif cmd == "switch":
        switch_branch(args[1])

    elif cmd == "diff":
        diff_file(args[1])

    else:
        print("Unknown command")
