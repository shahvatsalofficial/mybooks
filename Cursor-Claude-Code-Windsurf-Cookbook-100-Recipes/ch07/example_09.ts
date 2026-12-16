export class RetentionTracker {
  private active = new Set<string>();
  private registry = new FinalizationRegistry<string>((label) => {
    this.active.delete(label);
  });

  track(target: object, label: string): void {
    this.active.add(label);
    this.registry.register(target, label);
  }

  getRetainedLabels(): string[] {
    return Array.from(this.active);
  }
}

export const streamRetentionTracker = new RetentionTracker();
