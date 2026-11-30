$ py -c "from vibe_kit.prompt_compiler import PromptSpec, compile_prompt, parse_compiled_spec; raw = compile_prompt(PromptSpec('Py 3.12', 'Verify HMAC', 'Use compare_digest', 'Assert 200')); print(parse_compiled_spec(raw).verification)"
Assert 200
