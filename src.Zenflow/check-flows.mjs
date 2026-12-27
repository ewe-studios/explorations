// Run from src.Zenflow with Node 26. Only run against a trusted local checkout.
// These assertions describe the reviewed behavior, including defects.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { stripTypeScriptTypes } from 'node:module';
import { join } from 'node:path';
import { runInNewContext } from 'node:vm';

const root = process.argv[2] ?? '/Volumes/MacSSD/GitSources/src.Zernio/zernflow';
const read = path => readFileSync(join(root, path), 'utf8');
const canvas = read('components/flow-builder/flow-canvas.tsx');
const palette = read('components/flow-builder/node-palette.tsx');
const templates = read('app/(dashboard)/dashboard/flows/templates/templates-view.tsx');

function load(source, names, dependencies = {}) {
  const body = stripTypeScriptTypes(source)
    .replace(/^import .*;$/gm, '')
    .replace(/^export /gm, '');
  return runInNewContext(body + '\n({' + names.join(',') + '})', dependencies);
}

const { getDefaultData } = load(canvas.slice(canvas.indexOf('function getDefaultData'),
  canvas.indexOf('function FlowCanvasInner')), ['getDefaultData']);
const { simulateFlow } = load(read('lib/flow-engine/simulator.ts'), ['simulateFlow']);
const { adaptMessage } = load(read('lib/flow-engine/platform-adapter.ts'), ['adaptMessage']);
const sends = [];
const { executeFlow } = load(read('lib/flow-engine/engine.ts'), ['executeFlow'], {
  adaptMessage,
  createZernioClient: () => ({
    messages: { sendInboxMessage: async request => {
      sends.push(request);
      return { data: { data: { messageId: 'M5' } } };
    } },
  }),
});

// A small, strict substitute for the rows touched by the examples.
function store(flow, waiting) {
  const writes = [];
  const rows = {
    flows: flow, channels: { platform: 'instagram', late_account_id: 'A7' },
    workspaces: { late_api_key_encrypted: 'fixture' }, tags: { id: 'T' },
    contacts: { is_subscribed: true }, flow_sessions: waiting,
  };
  const db = { from(table) {
    const query = {
      select() { return query; },
      eq(field, value) {
        if (table === 'flows' && field === 'id') assert.equal(value, flow.id);
        return query;
      },
      single() {
        assert.ok(Object.hasOwn(rows, table), table);
        return { data: rows[table] };
      },
    };
    for (const method of ['insert', 'upsert', 'update', 'delete']) {
      query[method] = data => {
        writes.push({ table, method, data });
        if (table === 'flow_sessions') rows[table] = { id: 'session', ...rows[table], ...data };
        return query;
      };
    }
    return query;
  } };
  return { db, writes };
}

const trigger = { id: 'start', type: 'trigger', data: { triggerType: 'default' } };
const node = (type, data, id = 'step') => ({ type, data, id });
const link = (source, target, sourceHandle) => ({ source, target, sourceHandle });
const graph = (step, nodes = [], edges = []) => ({
  id: 'A', workspace_id: 'W1', status: 'published',
  nodes: [trigger, step, ...nodes], edges: [link('start', 'step'), ...edges],
});
const simulate = flow => simulateFlow(flow.nodes, flow.edges, { incomingMessage: 'price' });
async function run(flow, waiting = null) {
  const { db, writes } = store(flow, waiting);
  await executeFlow(db, {
    workspaceId: 'W1', channelId: 'C3', contactId: 'K4', conversationId: 'L9',
    lateConversationId: 'R8', lateAccountId: 'A7', incomingMessage: { text: 'price' },
    flowId: waiting ? 'B' : 'A', triggerId: 'rule',
  });
  return writes;
}

const actions = [...palette.matchAll(/type: "action",\s+nodeType: "(\w+)"/g)].map(m => m[1]);
assert.equal(actions.length, 11);
for (const name of actions) {
  const flow = graph(node('action', getDefaultData('action', name)));
  const writes = await run(flow);
  assert.ok(writes.some(w => w.data?.event_type === 'node_executed' && w.data.metadata.nodeId === 'step'));
  assert.ok(writes.some(w => w.data?.event_type === 'flow_completed'));
  assert.ok(writes.every(w => ['analytics_events', 'flow_sessions'].includes(w.table)));
  assert.ok(!writes.some(w => w.data?.waiting_for_input));
}
const preview = simulate(graph(node('action', { actionType: 'addTag', tagName: 'lead' })));
assert.equal(preview.steps[1].result.detail, 'Add tag: lead');

const handles = [...read('components/flow-builder/nodes/condition-node.tsx')
  .matchAll(/\bid="(yes|no)"/g)].map(m => m[1]);
assert.deepEqual(handles, ['yes', 'no']);
for (const pass of [true, false]) {
  const branch = names => graph(node('condition', {
    logic: 'and', conditions: [{ field: 'platform', operator: 'equals', value: pass ? 'instagram' : 'reddit' }],
  }), [node('subscribe', {}, 'positive'), node('unsubscribe', {}, 'negative')],
  [link('step', 'positive', names[0]), link('step', 'negative', names[1])]);
  const writes = await run(branch(handles));
  assert.ok(!writes.some(w => w.table === 'contacts'));
  const previewSteps = simulate(branch(handles)).steps;
  assert.equal(previewSteps[1].result.result, pass);
  assert.equal(previewSteps[2].nodeId, 'positive');
  assert.ok(writes.some(w => w.data?.event_type === 'flow_completed'));
  const control = await run(branch(['true', 'false']));
  assert.equal(control.find(w => w.table === 'contacts').data.is_subscribed, pass);
}

const tag = templates.match(/type: "addTag",\s*position: [^\n]+\s*data: (\{[^}]*\})/);
const tagData = runInNewContext('('+tag[1]+')');
for (const [data, operation] of [[tagData, 'delete'], [{ ...tagData, action: 'add' }, 'upsert']]) {
  const writes = await run(graph(node('addTag', data)));
  assert.equal(writes.find(w => w.table === 'contact_tags').method, operation);
}

const texts = [...templates.matchAll(/type: "sendMessage",\s*position: [^\n]+\s*data: \{\s*label: [^\n]+\s*text: (".*"),\s*\}/g)];
assert.equal(texts.length, 6);
for (const match of texts) {
  const flow = graph(node('sendMessage', { text: JSON.parse(match[1]) }));
  assert.equal(simulate(flow).steps[1].result.texts[0], '(empty message)');
  await assert.rejects(run(flow), /data.messages is not iterable/);
}
assert.equal(sends.length, 0);
await run(graph(node('sendMessage', { messages: [{ text: 'The pass costs $12' }] })));
assert.equal(sends[0].path.conversationId, 'R8');
assert.equal(sends[0].body.accountId, 'A7');
assert.equal(sends[0].body.message, 'The pass costs $12');

const waiting = { id: 'session', flow_id: 'A', current_node_id: 'step', contact_id: 'K4',
  channel_id: 'C3', status: 'active', waiting_for_input: true, variables: {} };
const resumed = await run(graph(node('smartDelay', {}), [node('subscribe', {}, 'after')],
  [link('step', 'after')]), waiting);
assert.equal(resumed.find(w => w.data?.event_type === 'node_executed').data.flow_id, 'B');
assert.equal(resumed.find(w => w.data?.event_type === 'flow_completed').data.flow_id, 'A');
console.log('Confirmed palette dispatch, condition edges, template tags and sends, and resume attribution.');
