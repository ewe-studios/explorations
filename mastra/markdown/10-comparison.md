# Mastra vs Pi vs Hermes -- Comparison

## At a Glance

| Aspect | Pi | Hermes | Mastra |
|--------|-----|--------|--------|
| Language | TypeScript, Rust, Swift and C# | Python | TypeScript |
| Runtime | Node.js (ESM) | Python 3.11+ | Node.js (ESM) |
| License | MIT | MIT | Apache-2.0 |
| Author | Earendil and contributors | Nous Research | Mastra AI |
| Packages | 12 package directories and 3 apps | Single Python package | pnpm monorepo (20+ packages) |
| Focus | Terminal coding agent and Roam sessions | Multi-platform conversational agent | Framework for building agents |

## Architecture

### Pi

Pi has two execution paths in revision `d5c6ac060b`. Both use pi-ai.

```text
Terminal and SDK → pi-coding-agent → pi-agent-core → pi-ai
Roam page → Chord server → session worker → pi-durable → pi-ai
```

The terminal restores branches of JSONL history. Roam can also recover pending task phases, subscriptions to live views and sessions with several agent conversations. See [Pi session internals](../../src.pi/pi/markdown/07-durable-internals.md).

### Hermes

Hermes is a **single Python package** with internal module separation:

```
run_agent.py (AIAgent class)
  ├── agent/ (LLM adapters, prompt builder, error classifier)
  ├── tools/ (40+ tools)
  ├── gateway/ (10+ platform adapters)
  ├── memory/ (8+ providers)
  └── plugins/ (memory, context, image gen)
```

Everything ships together. The agent is designed to run standalone on any infrastructure.

### Mastra

Mastra is a **pnpm workspace monorepo** with `@mastra/core` at the center:

```
@mastra/core (agent, loop, LLM, memory, tools, processors)
  ↓
@mastra/memory  @mastra/rag  @mastra/server  @mastra/cli  @mastra/deployer  @mastra/playground
  ↓
integrations/ (provider-specific integrations)
```

It's a framework -- you compose the pieces for your use case. No flagship application.

## Agent Loop

| Aspect | Pi | Hermes | Mastra |
|--------|-----|--------|--------|
| Pattern | Agent-core loop or Durable scheduler | Sync while-loop | Workflow-based stream |
| File | agent-loop.ts or harness/generation.ts | `run_agent.py:run_conversation()` | `loop/loop.ts` |
| Pause/resume | Durable checkpoints and wake conditions | No | Yes (workflow suspension) |
| Streaming | Provider events and live views | Sync OpenAI SDK | Workflow stream transform |
| Tool concurrency | Parallel or sequential batches | `ThreadPoolExecutor` (max 8) | `toolCallConcurrency` param |

Pi's terminal loop preflights tool calls, runs the permitted batch, then supplies results in assistant order. A sequential-only tool makes the whole batch sequential. Durable tracks the generation and its children as stored tasks, with explicit joins and retry decisions.

**Hermes's loop** is sync with async wrappers:

```python
# Hermes
def run_conversation():
    while True:
        response = client.chat.completions.create(...)  # Sync SDK
        if response.tool_calls:
            with ThreadPoolExecutor(max_workers=8) as exec:
                results = list(exec.map(execute, tool_calls))
        else: break
```

**Mastra's loop** is workflow-based:

```typescript
// Mastra
function loop({ models, messageList, tools }) {
  return workflowLoopStream({
    // MODEL_STEP → TOOL_STEP → MODEL_STEP → ... → OUTPUT_PROC
  });
}
```

## Tool System

| Aspect | Pi | Hermes | Mastra |
|--------|-----|--------|--------|
| Definition | TypeScript functions | Python functions | `createTool()` with schemas |
| Schema | pi-schema | Custom JSON schema | Zod / JSON Schema / AI SDK |
| Validation | Runtime validation | Manual validation | Schema-based validation |
| Approval | Durable gates | Not built-in | `requireApproval: true` |
| Suspension | Durable tool parks | Not built-in | `suspend()` / `resume()` |
| Background | Durable background tasks | `ThreadPoolExecutor` parallel | Pubsub-based distributed |
| Provider tools | Via AI package | Via adapter | Via router passthrough |

Mastra exposes suspension through the tool context.

```typescript
const approvalTool = createTool({
  suspendSchema: z.object({ action: z.string() }),
  resumeSchema: z.object({ approved: z.boolean() }),
  execute: async (input, context) => {
    if (!context.isSuspended) {
      context.suspend({ action: input.action });
      return;  // Pauses here, waits for user
    }
    return { approved: context.getResumeData().approved };
  },
});
```

## Model Routing

| Aspect | Pi | Hermes | Mastra |
|--------|-----|--------|--------|
| Approach | pi-ai provider collections | Per-provider adapter class | Model router with gateways |
| Providers | Catalog and custom providers | 30+ | 200+ |
| Resolution | models.getModel(provider, id) | `get_adapter(model_name)` | `findGatewayForModel("openai/gpt-5")` |
| Fallbacks | Model switching in AI package | Credential pool rotation | Agent-level fallback chain |
| Offline mode | Depends on model endpoint | No | Yes (`MASTRA_OFFLINE=true`) |
| Gateway plugins | Custom providers and Radius | No | Yes (Mastra, Netlify, models.dev) |

**Mastra's gateway architecture** is the most flexible:

```
"openai/gpt-5" → findGatewayForModel() → MastraGateway → createOpenAI()
"anthropic/claude" → findGatewayForModel() → ModelsDevGateway → createAnthropic()
"local/llama" → findGatewayForModel() → Custom Gateway → createOpenAI({ baseURL })
```

## Memory

| Aspect | Pi | Hermes | Mastra |
|--------|-----|--------|--------|
| Model | Message history + compaction | Multi-provider (Honcho, Mem0) | Thread-based + semantic recall |
| Working memory | Durable documents | MemoryManager.get_context() | Template-based, LLM-updated |
| Semantic search | N/A | Provider-dependent | Built-in vector integration |
| Compaction | Token-budget model | 4-phase compression | Token limiting via processors |
| Storage | CLI JSONL or Durable adapters | SQLite/JSON/Provider | Storage ABC (pluggable) |
| Processor integration | N/A | N/A | Memory as input processor |

## Processing Pipeline

| Aspect | Pi | Hermes | Mastra |
|--------|-----|--------|--------|
| Concept | CLI extensions and skills, Roam plugin facets | Plugins | Processor pipeline |
| Pre-LLM | Prompt templates | Prompt builder | Input processors |
| Post-LLM | Response parsing | Tool result handling | Output processors |
| Error recovery | Retry in loop | Error classifier + retry | Error processors |
| Workflow integration | N/A | N/A | Processors can be workflows |

**Mastra's processor pipeline** is unique -- each processor is a first-class citizen:

```
Input: Memory → Skills → Workspace Instructions → LLM
Output: Structured Output → Custom Formatter → Tool Result Reminder → Client
Error: Prefill Handler → Fallback Handler → Retry/Fail
```

## Background Execution

| Aspect | Pi | Hermes | Mastra |
|--------|-----|--------|--------|
| Model | Concurrent execution | Parallel execution | Distributed execution |
| Mechanism | Durable scheduler in Roam workers | `ThreadPoolExecutor` | Pubsub + worker processes |
| Task tracking | Persisted task graph | N/A | BackgroundTaskManager |
| Status checking | Task graph and conversation views | N/A | Built-in `check_background_task` tool |
| Cancellation | Explicit abort or subagent Stop | N/A | AbortController + timeout |

## Sub-Agent Delegation

| Aspect | Pi | Hermes | Mastra |
|--------|-----|--------|--------|
| Support | Roam subagents plugin, optional CLI extensions | Sub-agent patterns | First-class with hooks |
| Message filtering | Conversation and sender routing | Manual | `onMessageFilter` hook |
| Pre-delegation hook | N/A | N/A | `onDelegationStart` |
| Post-delegation hook | N/A | N/A | `onDelegationComplete` |
| Cancellation | Explicit abort or subagent Stop | N/A | `bail()` function |

## Strengths

### Pi
- **Recoverable sessions** use stored task checkpoints and conversation views
- **Terminal-first**: Excellent TUI with differential rendering
- **Compaction**: Built-in context management with token budgets
- **Extensions**: Rich extension ecosystem (skills, themes, prompts)
- **Learning resources**: Well-documented with clear code examples

### Hermes
- **Multi-platform**: 10+ messaging platforms out of the box
- **Self-improving**: GEPA-based prompt/skill evolution
- **Memory**: 8+ memory providers with context compression
- **RL training**: Built-in trajectory generation for reinforcement learning
- **Cost tracking**: Detailed token usage and pricing across providers
- **Prompt caching**: Sophisticated Anthropic cache optimization

### Mastra
- **Workflow-based loop**: Pause/resume conversations, suspension points
- **200+ providers**: Model router with gateway plugins
- **Processor pipeline**: Input/output/error transformation chain
- **Background tasks**: Pubsub-based distributed execution
- **Sub-agent delegation**: Rich hooks for message filtering and feedback
- **Type safety**: End-to-end TypeScript generics from Agent to tools to processors

## When to Use Which

| Use Case | Recommendation |
|----------|---------------|
| Interactive terminal coding agent | Pi |
| Multi-platform chatbot (Telegram, Discord, etc.) | Hermes |
| Custom agent with workflow orchestration | Mastra |
| RL training data generation | Hermes |
| Enterprise agent with approval workflows | Mastra |
| Simple, composable LLM API wrapper | Pi |
| Agent with semantic memory search | Mastra |
| Agent that runs on any infrastructure | Hermes |
| Agent with background async tasks | Pi Durable or Mastra |
| Agent with context compression | Pi or Hermes |
| Agent with sub-agent delegation | Pi Roam or Mastra |

## Shared Concepts

All three frameworks share these fundamental patterns:

1. **Agent class as orchestrator**: Central class managing LLM calls, tools, memory
2. **Tool calling**: LLM can call external tools with validated schemas
3. **Streaming**: Support for streaming LLM responses
4. **Model fallbacks**: Automatic failover to backup models
5. **Observability**: Token tracking, cost estimation, logging
6. **Multi-provider**: Support for OpenAI, Anthropic, Google, local models
7. **Type safety**: TypeScript (Pi, Mastra) or type hints (Hermes)

## Related Documents

- [00-overview.md](./00-overview.md) -- Mastra overview
- [Pi overview](../../src.pi/pi/exploration.md)
- [../hermes/markdown/00-overview.md](../hermes/markdown/00-overview.md) -- Hermes overview
