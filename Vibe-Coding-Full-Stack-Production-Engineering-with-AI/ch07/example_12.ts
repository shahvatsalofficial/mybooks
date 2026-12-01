export function splitVendorChunks(id: string): string | undefined {
  if (id.includes("node_modules/react")) {
    return "react-vendor";
  }
  if (id.includes("node_modules/recharts") || id.includes("node_modules/d3")) {
    return "charts-vendor";
  }
  return undefined;
}
