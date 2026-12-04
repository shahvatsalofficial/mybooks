if __name__ == "__main__":
    import sys
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("manifest_bundle.json")
    raise SystemExit(evaluate_bundle(target))
