---
name: template_first_api_building
description: |
  Build against an unfamiliar embedded or app scripting API by obtaining a real working example first, inventorying its proven primitives, and probing capabilities before writing the full implementation. Use whenever an API lacks complete documentation or its exact shapes (globals, constructors, argument types, call order) are uncertain.
---

# Template-First API Building

## Get a real example before writing code

- Ask the user to paste or export one working in-app example, starter template or sample project before writing the first full implementation against an unfamiliar embedded or app scripting API.

- Read the example as the authority on globals, constructor shapes, argument types and call order, and treat remembered or guessed API shapes as unverified until an example or a probe confirms them.

- Search official documentation and check installed skills for relevant guidance, and fall back to a capability probe when no real example or trustworthy documentation exists.

## Inventory the proven primitives

- List the exact calls, globals and value formats the example actually uses, such as whether colors are strings or objects and whether padding takes numbers or a string.

- Build the first version only from that proven inventory, and mark every call outside the inventory as a hypothesis that needs its own small test before it enters the build.

- Keep the inventory in the working notes for the task, so later features extend the proven set instead of reintroducing guessed calls.

## Probe capabilities instead of iterating guesses

- Write one small diagnostic that tests each uncertain capability on its own, such as whether a drawing context, a custom font constructor or a nested layout container exists, and read the result before designing around it.

- Stop after two failed attempts that share the same guessed assumption, state the assumption plainly, and switch to an example request or a diagnostic rather than shipping a third variation.

- Record a capability the diagnostic rules out as ruled out for that environment, and design the fallback from proven primitives instead of retrying the ruled out path in new clothing.

## Build in thin proven steps

- Ship the smallest version that uses only proven primitives and gets the core content on screen, then add one feature at a time with a check after each addition.

- Verify each step with the user visible result, such as a screenshot or the rendered widget, rather than with the fact that the code parses or computes values internally.

- Present the result by naming which parts rest on proven primitives and which parts remain untested, so the user can judge what still needs a real world check.

## Finding tools and references

- Check the agent's available tools, installed skills, and official documentation for the task.
- If the task requires an integration and none is available, look for a maintained API or MCP server and follow the host environment's setup instructions. If setup is unavailable, use the inputs and tools you have for the steps they support and report any checks you could not perform.

## Alternatives for better results

- Ask the user to run a one minute diagnostic inside the app when a capability question blocks the design, because one screenshot of probe output settles what several guessed rebuilds cannot.

- Generate a needed visual on the server side and display it through a proven image path when the environment rules out drawing or custom fonts, rather than forcing the missing capability.
