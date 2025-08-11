from typing import Protocol, TypedDict, List

class MemoryItem(TypedDict):
    id: str | None
    kind: str
    text: str
    meta: dict

class MemoryQuery(TypedDict):
    text: str | None
    kind: str | None
    limit: int

class MemoryStore(Protocol):
    def write(self, item: MemoryItem) -> str: ...
    def read(self, query: MemoryQuery) -> List[MemoryItem]: ...
    def delete(self, id: str) -> None: ...
