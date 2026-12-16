from prompt_registry import PromptTemplate

TRIAGE_V2 = PromptTemplate(
    name="ticket_triage",
    version="2.0.0",
    system=TRIAGE_V1.system,
    user_template="Target language: {language}\n<ticket>\n{ticket_text}\n</ticket>",
    required_vars=("language", "ticket_text"),
)

sys_p, usr_p = TRIAGE_V2.render(language="en", ticket_text="Cannot reset password.")
print("V2 fingerprint:", TRIAGE_V2.fingerprint)
print(usr_p)
