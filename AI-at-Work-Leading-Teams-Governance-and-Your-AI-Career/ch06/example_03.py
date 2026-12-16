assets = [
    {"channel": "LinkedIn_Post", "word_limit": 140, "cta": "Read the 3-minute lane breakdown"},
    {"channel": "Sales_Battlecard", "word_limit": 180, "cta": "Use on cold-chain objections"},
    {"channel": "Nurture_Email", "word_limit": 95, "cta": "Book a 15-minute route audit"},
]
for a in assets:
    print(f"{a['channel']:17} | Limit={a['word_limit']:3} words | CTA='{a['cta']}'")
