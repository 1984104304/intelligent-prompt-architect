# Failure diagnosis

1. Identify the requested outcome and actual failure. Compare actual artifacts, settings, prompt, reference bindings, model/tool limits and execution records where available.
2. Separate evidence from hypotheses. Candidate causes include ambiguity, missing source, wrong revision, contradictory constraints, reference mismatch, unsupported capability, insufficient tool execution, model variability, downstream rendering, or evaluation mismatch.
3. Prefer a targeted fix to repeated emphasis. Example: wrong source image → verify identity and binding, not “be extremely accurate” repeated five times.
4. Write a minimal corrective prompt preserving approved work. Add a preflight only for a real failure mode, and a stop condition for unresolved critical inputs. If a tool cannot provide the requested guarantee, state this and suggest an honest alternative.
5. Define verification: compare actual output with a reference, test a reproducible behavior, check source and render, or obtain independent review. If evidence is missing, request the smallest useful artifact or write a conditional diagnostic plan.

Do not claim to have identified a root cause without supporting evidence. Do not run the diagnosis or underlying task in optimize-only mode unless explicitly authorized.
