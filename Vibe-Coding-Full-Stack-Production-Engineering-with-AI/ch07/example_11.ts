import { lazy, Suspense } from "react";

const AnalyticsView = lazy(() => import("./pages/AnalyticsView"));

export function DashboardShell() {
  return (
    <Suspense fallback={<div className="skeleton">Loading analytics...</div>}>
      <AnalyticsView />
    </Suspense>
  );
}
