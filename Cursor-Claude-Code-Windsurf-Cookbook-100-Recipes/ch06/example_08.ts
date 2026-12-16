import { act, renderHook } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { useJobStream } from "../useJobStream";

class FakeEventSource {
  static latest: FakeEventSource;
  listeners: Record<string, ((e: MessageEvent) => void)[]> = {};
  close = vi.fn();

  constructor(public url: string) {
    FakeEventSource.latest = this;
  }
  addEventListener(type: string, cb: (e: MessageEvent) => void) {
    this.listeners[type] = this.listeners[type] || [];
    this.listeners[type].push(cb);
  }
  emit(type: string, payload: unknown) {
    const event = new MessageEvent(type, { data: JSON.stringify(payload) });
    (this.listeners[type] || []).forEach((cb) => cb(event));
  }
}

describe("useJobStream", () => {
  beforeEach(() => {
    vi.stubGlobal("EventSource", FakeEventSource);
  });

  it("transitions status from PROCESSING to COMPLETED and closes on unmount", () => {
    const { result, unmount } = renderHook(() => useJobStream("job_441"));

    act(() => FakeEventSource.latest.emit("job_update", { job_id: "job_441", status: "PROCESSING" }));
    expect(result.current.status).toBe("PROCESSING");

    act(() => FakeEventSource.latest.emit("job_update", { job_id: "job_441", status: "COMPLETED" }));
    expect(result.current.status).toBe("COMPLETED");

    unmount();
    expect(FakeEventSource.latest.close).toHaveBeenCalledTimes(1);
  });
});
