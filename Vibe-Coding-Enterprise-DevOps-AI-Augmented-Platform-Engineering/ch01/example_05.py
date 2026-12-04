if __name__ == "__main__":
    import sys
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("sample_plan.json")
    raise SystemExit(evaluate_plan(target, max_deletes=0))
