# Intelligent Prompt Architect (IPA)

**Turn rough ideas into actionable instructions, without turning every sentence into a wall of text.**

[中文说明](README.zh-CN.md) · [Skill](skills/intelligent-prompt-architect/SKILL.md) · [Evaluation](evals/README.md)

IPA is a portable, context-aware Agent Skill for prompt refinement and failure diagnosis. It is an instruction package, not a standalone LLM, automatic memory service, or guaranteed performance booster. It uses the receiving agent's available context and tools; it requires no extra API key or service of its own.

## Quick start

For an Agent Skills-compatible host, install the entire `skills/intelligent-prompt-architect/` directory using that host's supported skill installation mechanism. For Codex, copy that directory into the target repository's `.agents/skills/` directory (or the supported user-level skill directory), and invoke `$intelligent-prompt-architect`. See the [official guide](https://learn.chatgpt.com/docs/build-skills).

For plain Chat or Work, upload or paste `SKILL.md` and any relevant reference files; explicitly ask the agent to follow them. This is a manual fallback, not a claim that every Chat or Work account can install local skills. For native distribution, package the skill using the host's supported plugin tools.

Example: `Optimize this instruction, context mode, do not execute: revise only the heading in the approved design; leave everything else unchanged.`

IPA returns a copy-ready instruction in the user's language. Optional modes: quick, deep, context, engineering, diagnosis. Automatic mode picks the shortest adequate strategy. Add “explain changes” for rationale, or “optimize then execute” to explicitly authorize execution where available.

## What makes it different

- Change/preserve boundaries for ongoing projects.
- Evidence-aware context recovery; no invented files, versions or tools.
- Host-specific execution contracts and conditional preflight.
- Targeted failure diagnosis instead of longer emphasis.
- Privacy, permission and untrusted-content safeguards.
- Progressive disclosure: the concise core loads detailed references only when useful.

## Repository layout

```
skills/intelligent-prompt-architect/  # portable skill directory
  SKILL.md                          # core workflow
  references/                       # context, modes, tasks, diagnosis, gates
  assets/                           # optional output template
scripts/                            # local validation and scoring
tests/                             # unit tests
evals/                             # synthetic cases and blind evaluation protocol
.github/workflows/                  # structural CI
```

## Validation

Python 3.10+; standard library only. From the repository root:

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
python scripts/score.py --help
```

See [evaluation instructions](evals/README.md) for actual model comparisons. Offline checks validate structure and scoring logic only. No comparative model benchmark or native-host end-to-end test has been completed for v0.1.0.

## Sources and license

Original implementation under [MIT](LICENSE). The design follows the public [Agent Skills specification](https://agentskills.io/specification) and [OpenAI skill-building guidance](https://learn.chatgpt.com/docs/build-skills). No upstream project source code is bundled. All examples are fictional and do not require access to a particular user's private data.

Contributions: see [CONTRIBUTING.md](CONTRIBUTING.md).
