def guard_pagination(next_page: int | None, seen: set[int], max_pages: int = 100) -> bool:
    if next_page is None:
        return False
    if len(seen) >= max_pages:
        raise RuntimeError(f"Exceeded max_pages={max_pages}")
    if next_page in seen:
        raise ValueError(f"Pagination cycle detected at page {next_page}")
    seen.add(next_page)
    return True
