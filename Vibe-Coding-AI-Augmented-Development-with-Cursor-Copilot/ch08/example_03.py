# vibeguard_gate/lockfile_guard.py (Part 3: Hallucination Gate)
def find_hallucinated_imports(
    source: str, lock_text: str, local_modules: set[str] | None = None
) -> list[str]:
    imported = extract_top_imports(source)
    allowed = (
        set(sys.stdlib_module_names)
        | parse_lockfile_packages(lock_text)
        | (local_modules or set())
    )
    return sorted(pkg for pkg in imported if pkg not in allowed)
