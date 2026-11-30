$ py -c "from vibe_kit.instructions import resolve_instructions; print(resolve_instructions('services/billing/invoice.py', {'root': '## Stack\n- Python 3.12', 'billing.instructions.md': '---\napplyTo: \"services/billing/*.py\"\n---\nUse Decimal.', 'ui.instructions.md': '---\napplyTo: \"web/*.tsx\"\n---\nUse strict TS.'}))"
['## Stack\n- Python 3.12', 'Use Decimal.']
