import { AsyncLocalStorage } from 'node:async_hooks';

export interface RequestContext {
  requestId: string;
  tenantId?: string;
}

export const requestStorage = new AsyncLocalStorage<RequestContext>();

export function getRequestId(): string {
  return requestStorage.getStore()?.requestId ?? 'no-request-id';
}
