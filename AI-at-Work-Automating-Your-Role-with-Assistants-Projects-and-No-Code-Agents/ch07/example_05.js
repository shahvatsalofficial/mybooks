const injectionPattern = /(ignore previous instructions|system prompt|score.*5\/5)/i;
const injection_flag = injectionPattern.test(text);
return [{ json: { candidate_id: $json.candidate_id, anonymized_text: text, injection_flag } }];
