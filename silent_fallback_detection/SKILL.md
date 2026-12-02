---
name: silent_fallback_detection
description: |
  Detect failures that look like success: read a sample of the raw per-call outputs behind any score, summary or success report, and check the body itself for fallback language, mock or placeholder content, leftover tool-call markup, or wrong-language text, even when the run log shows zero failures. Use before trusting any pipeline result, batch summary, or agreement/convergence metric.
---

# Silent Fallback Detection

## Inspect the raw output, not the aggregate

- Read a sample of the raw per call outputs behind any score, summary or success report before reporting a result, because a clean log and a plausible aggregate can both hide fallback content in the body.

- Check the output body itself for fallback language, mock or placeholder summaries, leftover tool call markup and text in the wrong language, even when the run log shows zero failures.

- Count how many outputs were recovered, defaulted or truncated, and report that count beside the headline result rather than folding those outputs into the success total.

## Treat a too uniform distribution as a failure signal

- Suspect a silent fallback when many outputs land on exactly the same value, such as every score in a batch coming back as the same middle number, and verify before treating the batch as genuine.

- Compare the spread of expressed values against the spread the input should produce, and rerun a small probe batch when the spread collapses to one value.

- Look for a length or size ceiling behind the collapse, such as responses cut at a fixed character limit, because truncation that breaks structured output is a common route into a default value.

## Trace the fallback path in the code

- Find every place a parse failure, a missing field or an unwired component supplies a value, and name what value it supplies and whether that supply is marked in the output.

- Check that a component reported as integrated is actually called in the live path, because an unwired summarizer or validator can leave earlier placeholder behavior running under a new name.

- Prefer a fix that marks recovered values visibly, raises the truncation ceiling that caused the parse failure and caps verbose reasoning that crowds out the structured answer, then rerun the failing batch and confirm the fallback count fell.

## Run comparisons on equal input

- Give every model or engine variant in a comparison the same full input, including persona, context and source data, and stop the comparison when one side received less input than the other.

- State the input each side actually received when you report a verdict, so a later reader can see whether the comparison was fair.

- Discard and rerun a verdict that rested on unequal input or on fallback values, and say plainly that the earlier verdict is overturned rather than quietly replacing it.

## Finding tools and references

- Check the agent's available tools, installed skills, and official documentation for the task.
- If the task requires an integration and none is available, look for a maintained API or MCP server and follow the host environment's setup instructions. If setup is unavailable, use the inputs and tools you have for the steps they support and report any checks you could not perform.

## Alternatives for better results

- Recompute the result from the raw outputs with a small script instead of trusting the pipeline summary, because a recount exposes defaulted values that an aggregate hides.

- Ask for a second pass from a fresh reviewer who sees only the raw outputs, because knowing the intended result makes fallback content easy to read past.
