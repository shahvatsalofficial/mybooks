import math
from typing import Iterable


def estimate_series_count(
    label_samples: dict[str, Iterable[str]],
    buckets: int = 1,
) -> int:
    cardinality = buckets
    for values in label_samples.values():
        distinct = len(set(values))
        cardinality *= max(distinct, 1)
    return cardinality
