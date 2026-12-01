import v8 from "node:v8";

export function captureCleanSnapshot(label: string): string {
  if (typeof global.gc === "function") {
    global.gc();
  }
  return v8.writeHeapSnapshot(`/tmp/heap_${label}_${Date.now()}.heapsnapshot`);
}
