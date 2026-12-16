def compare_templates(templates: list[PromptTemplate], model: DeterministicChainModel, cases: list[EvalCase]) -> None:
    for tpl in templates:
        passed = 0
        for c in cases:
            sys_p, usr_p = tpl.render(
                ticket_text=c.ticket_text,
                **({"language": "en"} if "language" in tpl.required_vars else {}),
            )
            parsed = parse_kv(model.complete(sys_p, usr_p))
            if parsed["category"] == c.expected_category and parsed["priority"] == c.expected_priority:
                passed += 1
        acc = round((passed / len(cases)) * 100, 1)
        print(f"{tpl.name} v{tpl.version} ({tpl.fingerprint}): {acc}%")
