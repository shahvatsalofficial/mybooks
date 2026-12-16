const BLOCKED_DOMAINS = new Set(["mailinator.com", "tempmail.com"]);
const domain = parsed.data.email.split("@")[1]?.toLowerCase();
if (!domain || BLOCKED_DOMAINS.has(domain)) {
  return NextResponse.json({ error: "Please use a permanent email address" }, { status: 422 });
}
