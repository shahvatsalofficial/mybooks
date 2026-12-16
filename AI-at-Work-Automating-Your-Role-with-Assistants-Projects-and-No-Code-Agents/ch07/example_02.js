let text = $json.resume_text || "";
text = text.replace(/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/g, "[EMAIL_REDACTED]");
text = text.replace(/(\+?\d[\d\s\-()]{7,}\d)/g, "[PHONE_REDACTED]");
text = text.replace(/https?:\/\/(www\.)?linkedin\.com\/in\/[^\s]+/gi, "[LINKEDIN_REDACTED]");

return [{ json: { candidate_id: $json.candidate_id, anonymized_text: text } }];
