from collections import defaultdict
from typing import Iterable, Any, TypeVar

T = TypeVar("T")

def count(iter: Iterable[T]) -> dict[T, int]:
    result = defaultdict(int)
    for v in iter:
        result[v] += 1
    return result