# Day 001: What Makes an Agent?

## Foundation Block

- Read Hugging Face Agents Course Unit 0 and the opening section of Unit 1.
- Explain from memory: model, tool, observation, action, and stopping condition.
- Draw the loop as plain text: user input -> model decision -> tool -> observation -> next decision.

## Project Block

- Implement two deterministic Python tools without an Agent framework.
- Create a small router that selects one tool from structured input.
- Add one unsupported request and verify that the router fails safely.

## Completion Evidence

- runnable Python file
- at least three assertions
- captured command output
- one paragraph explaining why a tool-calling loop is more than a single model call
