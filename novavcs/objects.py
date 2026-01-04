import json
from dataclasses import dataclass
from .utils import sha1


@dataclass
class VCSObject:
    type: str
    data: bytes

    def serialize(self) -> bytes:
        header = f"{self.type} {len(self.data)}\0".encode()
        return header + self.data

    def oid(self) -> str:
        return sha1(self.serialize())


class Blob(VCSObject):
    def __init__(self, data: bytes):
        super().__init__("blob", data)


class Tree(VCSObject):
    def __init__(self, entries: dict):
        super().__init__("tree", json.dumps(entries).encode())


class Commit(VCSObject):
    def __init__(self, message: str, tree: str, parent: str | None):
        meta = {
            "tree": tree,
            "parent": parent,
            "message": message
        }
        super().__init__("commit", json.dumps(meta).encode())
