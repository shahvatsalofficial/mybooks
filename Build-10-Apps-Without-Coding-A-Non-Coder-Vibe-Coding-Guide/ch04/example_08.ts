if (messageText.length > 500) {
  return NextResponse.json({ status: "ignored", reason: "message_too_long" });
}
