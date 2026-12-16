token_map = {"[VENDOR_01]": "Summit Cold Freight LLC", "[HUB_02]": "Denver Hub #4"}
llm_draft = "Escalate [VENDOR_01] detention variance at [HUB_02] before Friday's close."
final_doc = llm_draft
for token, real_value in token_map.items():
    final_doc = final_doc.replace(token, real_value)
print(final_doc)
