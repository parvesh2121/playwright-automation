import test from 'node:test';
import assert from 'node:assert/strict';
import { planTests } from '../src/ai/planner';

const draft = {
  assumptions: [],
  scenarios: [{ title: 'Required email', priority: 'P1', steps: ['Submit empty form'], expected: 'Email field receives focus' }],
};

function reply(data: unknown): typeof fetch {
  return async (_, options) => {
    const request = JSON.parse(String(options?.body));
    assert.equal(request.text.format.strict, true);
    assert.equal(request.store, false);
    return Response.json({ status: 'completed', output: [
      { type: 'message', content: [{ type: 'output_text', text: JSON.stringify(data) }] },
    ] });
  };
}

test('returns structured scenarios', async () => {
  assert.deepEqual(await planTests('Require email', 'fake', reply(draft)), draft);
});

test('rejects empty plans and unexpected fields', async () => {
  for (const data of [{ ...draft, scenarios: [] }, { ...draft, code: 'unexpected' }]) {
    await assert.rejects(planTests('Require email', 'fake', reply(data)), { name: 'ZodError' });
  }
});

test('rejects missing credentials and blank requirements before sending', async () => {
  await assert.rejects(planTests('Require email', '', reply(draft)), /OPENAI_API_KEY/);
  await assert.rejects(planTests(' ', 'fake', reply(draft)), { name: 'ZodError' });
});

test('reports HTTP errors without logging the response body', async () => {
  await assert.rejects(planTests('Require email', 'fake', async () =>
    new Response('private details', { status: 429 })), { message: 'OpenAI request failed with HTTP 429' });
});
