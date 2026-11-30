def test_fim_prefers_matching_tab() -> None:
    prefix = "def get_invoice(db: Session, tenant_id: str):\n    return "
    suffix = "\n"
    tabs = {
        "README.md": "Install dependencies with pip install fastapi.",
        "repo.py": "def fetch(db: Session, tenant_id: str): return db.query(tenant_id)",
    }
    packed = pack_fim_context(prefix, suffix, tabs, budget=600)
    assert packed.startswith("# ref: repo.py")
    assert packed.index("<PRE>") < packed.index("<SUF>") < packed.index("<MID>")
    print("FIM ordering verified:", packed.splitlines()[0])
