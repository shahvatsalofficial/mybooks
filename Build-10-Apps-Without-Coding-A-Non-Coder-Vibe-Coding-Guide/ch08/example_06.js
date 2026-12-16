export async function routeAndCache(cache, taskType, promptKey, callModel) {
  const cached = await cache.get(promptKey);
  if (cached) return { source: 'cache', model: 'none', answer: cached };
  const model = taskType === 'faq_classify' ? 'gpt-4o-mini' : 'claude-sonnet-4';
  const answer = await callModel(model, promptKey);
  await cache.set(promptKey, answer, { ex: 86400 });
  return { source: 'llm', model, answer };
}
