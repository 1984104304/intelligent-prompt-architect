# Mode and execution environment adapters

Choose an environment based on the task and verified capabilities, not the model's name or marketing claims. These are guidance, not guaranteed integrations.

| Mode | Include | Avoid |
|---|---|---|
| Quick | Verb, object, constraint, output | Unnecessary role, process, multiple variants |
| Deep | Goal, audience, domain method, deliverable, checks | Unsupported facts or invented expertise |
| Context | Current approved state, change/preserve, reference resolution, comparison | Resetting the project or silently changing requirements |
| Engineering | Scope, actual inputs, capability check, sequence, validation, failure policy | Fake APIs, guessed paths, premature external actions |
| Diagnosis | Symptom, evidence, candidate causes, targeted tests, patch, regression checks | Claiming causation before evidence |

## Host adapters
- **Chat**: self-contained copy-ready instruction. Use context only if present or authorized. For teaching, adapt difficulty to demonstrated ability. For research, request primary/current sources when recency matters. Do not assume access to local folders or other chats.
- **Work**: describe a substantial objective, required artifacts, allowed external actions, preflight, checkpoints only when genuinely necessary, and completion evidence. Verify workspace, connector and browser abilities before relying on them. Never promise a local write or background execution unless supported.
- **Codex**: specify desired code behavior, scope, repository evidence, test commands discovered in the repository, and completion criteria. Ask the agent to inspect applicable repository instructions. Preserve unrelated changes. Never invent command results or authorize destructive git operations by default.
- **Other agent or image/video model**: tailor input structure to actual supported features; separate visual intent, reference hierarchy, exact constraints and output medium. Do not assume image generation is editable vector design or pixel-perfect text reproduction.

## Length control
Start with the minimal prompt. Add a clause only if it changes an execution decision, prevents a realistic error, or defines a measurable acceptance criterion. Do not impose a fixed token count when precision requires more. If asked for a short prompt, compress without deleting hard constraints.
