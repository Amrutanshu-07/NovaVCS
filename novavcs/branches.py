from .utils import repo_path
from .history import get_head


def create_branch(name: str):
    ref = repo_path("refs", name)
    if ref.exists():
        print("Branch already exists")
        return

    ref.write_text(get_head() or "")
    print(f"Created branch '{name}'")


def list_branches():
    for ref in repo_path("refs").iterdir():
        print(ref.name)


def switch_branch(name: str):
    ref = repo_path("refs", name)
    if not ref.exists():
        print("Branch does not exist")
        return

    repo_path("HEAD").write_text(f"ref: refs/{name}")
    print(f"Switched to branch '{name}'")
