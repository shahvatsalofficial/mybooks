const nextAttempts = (job.attempts ?? 0) + 1;
const nextStatus = nextAttempts >= 3 ? "failed" : "queued";
await admin
  .from("content_queue")
  .update({ status: nextStatus, attempts: nextAttempts, last_error: "Channel timeout" })
  .eq("id", job.id);
