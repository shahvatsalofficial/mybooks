def test_prompt_compiler_contract() -> None:
    spec = PromptSpec(
        context="Python 3.12, httpx.AsyncClient",
        specification="Send POST with HMAC-SHA256 header.",
        constraints="Never use requests or print().",
        verification="Assert 200 returns True; 400 raises ValueError.",
    )
    rendered = compile_prompt(spec)
    assert "<context>" in rendered and "</verification>" in rendered
    bad = PromptSpec("ctx", "spec", "rules", "   ")
    try:
        compile_prompt(bad)
        assert False, "Expected ValueError"
    except ValueError:
        print("Empty verification rejected as expected")
