import { mkdir, writeFile } from 'node:fs/promises';
import { planTests } from '../src/ai/planner';

async function main() {
  const requirement = process.argv.slice(2).join(' ').trim();
  if (!requirement) throw new Error('Supply a quoted requirement after npm run ai:plan --');
  const plan = await planTests(requirement, process.env.OPENAI_API_KEY || '');
  await mkdir('test-plans', { recursive: true });
  const path = 'test-plans/draft-' + Date.now() + '.json';
  await writeFile(path, JSON.stringify(plan, null, 2) + '\n', { flag: 'wx' });
  console.log('Review the draft in ' + path);
}

main().catch(error => {
  console.error(error instanceof Error && error.name === 'Error'
    ? error.message : 'Unable to generate a valid test plan. Check input length and provider availability.');
  process.exitCode = 1;
});
